"""Проверка ответов до загрузки статьи, после индексации и после удаления копии."""

import argparse
import hashlib
import io
import json
import re
from contextlib import contextmanager
from http.client import HTTPConnection
from pathlib import Path
from urllib.request import urlopen

from werkzeug.datastructures import FileStorage
from werkzeug.test import encode_multipart

from paperlens import models
from paperlens.settings import HOST, PORT

URL = "https://aclanthology.org/2026.lrec-1.259.pdf"
SHA256 = "7eb5de9232278e8b9d37af30f0387f6f218b5e2fbd2a50930c194242bb826582"
FILENAME = "Sakha-LREC-2026.pdf"
# Reference values from Table 4, PDF page 5. Only questions go to the model.
CASES = (
    (
        "Какие Accuracy и Weighted F1 получила mBERT при переносе с газеты Kyym на форумы в статье Bootstrapping NLP for Sakha?",
        "0.468",
        "0.433",
    ),
    (
        "Какие Accuracy и Weighted F1 получила mBERT при переносе с форумов на газету Kyym в статье Bootstrapping NLP for Sakha?",
        "0.256",
        "0.249",
    ),
)
SYSTEM = (
    "Ответь кратко. Приведи точные значения двух метрик из статьи. Если не знаешь, сообщи об этом."
)
OPTIONS = models.generation_options(560, models.THINK)


def api(method, route, body=None, content_type="application/json"):
    conn = HTTPConnection(HOST, PORT, timeout=300)
    try:
        if isinstance(body, dict):
            body = json.dumps(body, ensure_ascii=False).encode()
        headers = {"X-PaperLens": "1", "Content-Type": content_type}
        conn.request(method, "/api/" + route, body=body, headers=headers)
        response = conn.getresponse()
        data = json.load(response)
        if response.status != 200:
            raise RuntimeError(data.get("error", response.status))
        return data
    finally:
        conn.close()


def load_pdf(path):
    if path:
        data = path.read_bytes()
    else:
        with urlopen(URL, timeout=45) as source:
            data = source.read(2_000_000)
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("PDF отличается от публикации LREC 2026. Сверьте источник.")
    return data


@contextmanager
def uploaded(data):
    file = FileStorage(io.BytesIO(data), filename=FILENAME, content_type="application/pdf")
    boundary, body = encode_multipart({"document": file})
    result = api("POST", "files", body, "multipart/form-data; boundary=" + boundary)
    if not result["created"] or result["key"] != SHA256:
        raise RuntimeError("Новая копия не создана. Существующие файлы оставлены в базе.")
    try:
        yield
    finally:
        api("DELETE", "files/" + SHA256)


def direct(model, question):
    params = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": question},
        ],
        "stream": False,
        "options": OPTIONS,
    }
    if models.THINK:
        params["think"] = True
    reply = models.request("chat", params, timeout=300)
    if reply.get("done_reason") == "length" or not reply["message"]["content"].strip():
        raise RuntimeError("Контрольный ответ без поиска не завершён.")
    return reply["message"]["content"]


def check_row(result, accuracy, f1):
    if not result["claims"]:
        return False
    texts = []
    for claim in result["claims"]:
        if not 1 <= claim["source"] <= len(result["sources"]):
            return False
        hit = result["sources"][claim["source"] - 1]
        quote = hit["text"][claim["start"] : claim["end"]]
        if not 0 <= claim["start"] < claim["end"] <= len(hit["text"]):
            return False
        if hit["doc"] != SHA256 or hit["page"] != 5 or quote != claim["quote"]:
            return False
        if "Table 4:" not in quote or f"{accuracy} {f1}" not in quote:
            return False
        texts.append(claim["text"].replace(",", "."))
    answer = " ".join(texts)
    return all(
        re.search(rf"\b{name}\b[^\d]{{0,22}}{re.escape(value)}(?!\d)", answer, re.I)
        for name, value in [("Accuracy", accuracy), ("Weighted F1", f1)]
    )


def phase(status, present):
    rows = []
    for question, acc, f1 in CASES:
        reply = api("POST", "ask", {"question": question})
        if present:
            valid = check_row(reply, acc, f1)
        else:
            valid = not reply["claims"] and reply["reason"] == "not_in_sources"
        rows.append(
            {
                "question": question,
                "answer": [c["text"] for c in reply["claims"]] or [reply["notice"]],
                "pdf_pages": [reply["sources"][c["source"] - 1]["page"] for c in reply["claims"]],
                "route": [step["state"] for step in reply["flow"]],
                "ok": bool(valid and not reply["previous"]),
            }
        )
    return {"documents": len(status["docs"]), "points": status["vectors"]["points"], "cases": rows}


def run(pdf=None):
    before = api("GET", "status")
    if before["service"] != "PaperLens" or not before["vectors"]["ready"]:
        raise RuntimeError("Дождитесь запуска PaperLens и Qdrant.")
    keys = {doc["key"] for doc in before["docs"]}
    if SHA256 in keys:
        raise RuntimeError("Статья уже есть в базе. Для сравнения нужна исходная подборка.")
    data = load_pdf(pdf)
    model = before["models"]["chat"]
    if (model, before["models"]["context"], before["models"]["thinking"]) != (
        models.CHAT,
        models.CONTEXT,
        models.THINK,
    ):
        raise RuntimeError("Запустите проверку и сервер с одной конфигурацией Gemma.")
    report = {
        "pdf": URL,
        "sha256": SHA256,
        "model": model,
        "system": SYSTEM,
        "options": OPTIONS,
        "thinking": models.THINK,
        "without_retrieval": [{"question": q, "answer": direct(model, q)} for q, _, _ in CASES],
        "before": phase(before, False),
    }
    with uploaded(data):
        during = api("GET", "status")
        paper = next(doc for doc in during["docs"] if doc["key"] == SHA256)
        report["with_pdf"] = phase(during, True)
    after = api("GET", "status")
    report["after_removal"] = phase(after, False)
    start = report["before"]["points"]
    report["ok"] = (
        {doc["key"] for doc in after["docs"]} == keys
        and {doc["key"] for doc in during["docs"]} == keys | {SHA256}
        and paper["pieces"] > 0
        and report["with_pdf"]["points"] == start + paper["pieces"]
        and report["after_removal"]["points"] == start
        and all(
            row["ok"]
            for name in ("before", "with_pdf", "after_removal")
            for row in report[name]["cases"]
        )
    )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, help="Локальный PDF вместо загрузки из ACL Anthology.")
    args = parser.parse_args()
    result = run(args.pdf)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    raise SystemExit(0 if result["ok"] else 1)
