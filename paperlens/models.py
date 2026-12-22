"""Ollama transport. No proxy and no remote model endpoints."""

import json
from contextlib import contextmanager
from contextvars import ContextVar
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

import numpy as np

from .settings import CHAT, CONTEXT, EMBED, EMBED_DIM, OLLAMA, THINK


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
        return dict(
            ready=not missing,
            chat=CHAT,
            embedding=EMBED,
            context=CONTEXT,
            thinking=THINK,
            missing=missing,
            running=True,
        )
    except ModelError:
        return dict(
            ready=False,
            chat=CHAT,
            embedding=EMBED,
            context=CONTEXT,
            thinking=THINK,
            missing=[],
            running=False,
        )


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


_usage = ContextVar("paperlens_usage", default=None)


@contextmanager
def measure():
    """Only numeric counts and flags leave the model client. Isolate concurrent requests."""
    stats = dict(context=CONTEXT, calls=0, thinking_calls=0, max_prompt=0, max_total=0, truncated=0)
    token = _usage.set(stats)
    try:
        yield stats
    finally:
        _usage.reset(token)


def generation_options(budget, thinking):
    return {
        "temperature": 1.0 if thinking else 0,
        "seed": 37,
        "num_ctx": CONTEXT,
        "num_predict": budget + 6144 if thinking else budget,
    }


def generate(system, prompt, schema, budget=680, *, reason=False):
    """Reason during synthesis. Short extraction, ranking and validation calls stay deterministic."""
    thinking = reason and THINK
    if thinking:
        system += (
            "\nUse brief reasoning. Aim to finish reasoning in 500 tokens and return compact JSON."
        )
    args = {
        "model": CHAT,
        "stream": False,
        "keep_alive": "3m",
        "format": schema,
        "options": generation_options(budget, thinking),
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
    }
    if THINK:
        args["think"] = thinking
    # A long analysis can consume the whole generation allowance. Never parse a partial answer.
    for attempt in range(2 if thinking else 1):
        response = request("chat", args, timeout=300 if thinking else 180)
        message = response.get("message") or {}
        truncated = response.get("done_reason") == "length"
        usage = _usage.get()
        if usage is not None:
            incoming = response.get("prompt_eval_count", 0)
            total = incoming + response.get("eval_count", 0)
            usage["calls"] += 1
            usage["thinking_calls"] += int(bool(message.get("thinking")))
            usage["max_prompt"] = max(usage["max_prompt"], incoming)
            usage["max_total"] = max(usage["max_total"], total)
            usage["truncated"] += int(truncated)
        if not truncated:
            try:
                return json.loads(message.get("content", ""))
            except (ValueError, TypeError):
                pass
        if not attempt and thinking:
            args["options"]["seed"] = 71
            args["messages"][0]["content"] = (
                system + "\nBe concise and return the requested JSON promptly."
            )
    raise ModelError("Модель не завершила ответ. Попробуйте уточнить вопрос.")
