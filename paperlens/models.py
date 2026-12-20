"""Ollama transport. No proxy and no remote model endpoints."""
import json
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

import numpy as np

from .settings import CHAT, EMBED, OLLAMA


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
    result = request("embed", {"model": EMBED, "input": texts, "keep_alive": "25m",
                               "truncate": False, "options": {"num_ctx": 4096}})
    vec = np.asarray(result.get("embeddings"), dtype=np.float32)
    if (vec.ndim != 2 or len(vec) != len(texts) or not np.isfinite(vec).all()
            or np.any(np.linalg.norm(vec, axis=1) < 1e-8)):
        raise ModelError("Ollama вернула некорректные векторы. Повторите индексирование.")
    return vec / np.linalg.norm(vec, axis=1, keepdims=True)


def embed_query(question):
    instruction = "Given a question, retrieve relevant passages that directly answer it."
    return embed([f"Instruct: {instruction}\nQuery: {question}"])[0]


def generate(system, prompt, schema, budget=680):
    args = {
        "model": CHAT, "stream": False, "keep_alive": "25m",
        "format": schema, "options": {"temperature": 0, "seed": 37,
                                     "num_ctx": 8192, "num_predict": budget},
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": prompt}],
    }
    if CHAT.startswith("qwen3:"):
        args["think"] = False
    response = request("chat", args)
    try:
        return json.loads(response["message"]["content"])
    except (ValueError, KeyError, TypeError) as exc:
        raise ModelError("Модель не завершила ответ. Попробуйте сократить вопрос.") from exc
