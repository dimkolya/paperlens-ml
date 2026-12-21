"""Ollama transport. No proxy and no remote model endpoints."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

import numpy as np

from .settings import CHAT, EMBED, EMBED_DIM, OLLAMA


class ModelError(RuntimeError):
    """The local model did not return a usable result."""


def request(path, data=None, timeout=180):
    body = None if data is None else json.dumps(data, ensure_ascii=False).encode()
    req = Request(OLLAMA + "/api/" + path, data=body, headers={"Content-Type": "application/json"})
    try:
        with build_opener(ProxyHandler({})).open(req, timeout=timeout) as response:
            return json.load(response)
    except HTTPError as exc:
        try:
            msg = json.load(exc).get("error") or str(exc)
        except (ValueError, OSError):
            msg = str(exc)
        raise ModelError("Ollama: " + msg[:280]) from exc
    except (OSError, URLError, ValueError, TimeoutError) as exc:
        raise ModelError("Нет ответа от Ollama. Запустите Ollama и повторите попытку.") from exc


def status():
    try:
        names = {m["name"] for m in request("tags", timeout=3).get("models", [])}
        missing = [m for m in (CHAT, EMBED) if m not in names]
        return dict(ready=not missing, chat=CHAT, embedding=EMBED, missing=missing, running=True)
    except ModelError:
        return dict(ready=False, chat=CHAT, embedding=EMBED, missing=[], running=False)


def embed(texts):
    result = request(
        "embed",
        {
            "model": EMBED,
            "input": texts,
            "keep_alive": "3m",
            "truncate": False,
            "options": {"num_ctx": 2048},
        },
    )
    vec = np.asarray(result.get("embeddings"), dtype=np.float32)
    if (
        vec.shape != (len(texts), EMBED_DIM)
        or not np.isfinite(vec).all()
        or np.any(np.linalg.norm(vec, axis=1) < 1e-8)
    ):
        raise ModelError("Ollama вернула некорректные векторы. Повторите индексирование.")
    return vec / np.linalg.norm(vec, axis=1, keepdims=True)


def embed_documents(title, passages):
    """EmbeddingGemma uses distinct prompts for documents and queries."""
    return embed([f"title: {title or 'none'} | text: {text}" for text in passages])


def embed_queries(questions):
    return embed([f"task: search result | query: {q}" for q in questions])


def embed_query(question):
    return embed_queries([question])[0]


def unload():
    """Only ask Ollama to release the two local models used by this instance."""
    running = {m["name"] for m in request("ps", timeout=5).get("models", [])}
    stopped = []
    for name in (CHAT, EMBED):
        if name in running:
            request("generate", {"model": name, "keep_alive": 0, "stream": False}, timeout=30)
            stopped.append(name)
    return stopped


def generate(system, prompt, schema, budget=680):
    args = {
        "model": CHAT,
        "stream": False,
        "keep_alive": "3m",
        "format": schema,
        "options": {"temperature": 0, "seed": 37, "num_ctx": 16384, "num_predict": budget},
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
    }
    if CHAT.startswith("gemma4:"):
        args["think"] = False
    response = request("chat", args)
    try:
        return json.loads(response["message"]["content"])
    except (ValueError, KeyError, TypeError) as exc:
        raise ModelError("Модель не завершила ответ. Попробуйте сократить вопрос.") from exc
