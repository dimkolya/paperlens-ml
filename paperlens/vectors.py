"""Persistent Qdrant index. SQLite is the recoverable source of documents and embeddings."""

import hashlib
from functools import cache
from itertools import batched

import numpy as np

from . import library, qdrant
from .qdrant import QdrantError
from .settings import EMBED_DIM

COLLECTION = "paperlens"
PATH = "/collections/" + COLLECTION
NEIGHBORS = 512
HNSW_EF = 2048
BUILTIN_SCOPE = {"must": [{"key": "builtin", "match": {"value": True}}]}


def point_id(key, n, title, builtin):
    """Stable across restarts, reorderings and recovery. The title affects the embedding."""
    data = f"{library.SIGNATURE}:{key}:{n}:{int(builtin)}:{title}".encode()
    return int.from_bytes(hashlib.blake2b(data, digest_size=8).digest(), "big")


def where_docs(keys):
    return {"must": [{"key": "doc", "match": {"any": sorted(keys)}}]}


class Store:
    def __init__(self, client):
        self.client = client
        self.ready = False

    def request(self, method, suffix="", data=None):
        return self.client.request(method, PATH + suffix, data)

    def prepare(self):
        if not self.request("GET", "/exists")["exists"]:
            self.request(
                "PUT",
                data={
                    "vectors": {"size": EMBED_DIM, "distance": "Cosine"},
                    "hnsw_config": {"m": 16, "ef_construct": 128, "max_indexing_threads": 4},
                    "optimizers_config": {"default_segment_number": 2, "indexing_threshold": 0},
                },
            )
        info = self.request("GET")
        vectors = info["config"]["params"]["vectors"]
        if vectors.get("size") != EMBED_DIM or vectors.get("distance") != "Cosine":
            raise QdrantError("Неверная размерность или метрика коллекции PaperLens в Qdrant.")
        for field, kind in (("doc", "keyword"), ("builtin", "bool")):
            if field not in info["payload_schema"]:
                self.request("PUT", "/index?wait=true", {"field_name": field, "field_schema": kind})

    def ids(self, key=None):
        body = {"limit": 2048, "with_vector": False, "with_payload": False}
        if key is not None:
            body["filter"] = where_docs([key])
        while True:
            result = self.request("POST", "/points/scroll", body)
            for p in result["points"]:
                yield p["id"]
            body["offset"] = result["next_page_offset"]
            if body["offset"] is None:
                break

    def count(self):
        return self.request("POST", "/points/count", {"exact": True})["count"]

    def status(self):
        try:
            info = self.request("GET")
            count = self.count()
            return dict(
                ready=self.ready and info["status"] != "red" and count == self.size,
                engine="Qdrant",
                version=qdrant.VERSION,
                collection=COLLECTION,
                points=count,
                indexed=info["indexed_vectors_count"],
                size=EMBED_DIM,
                distance="Cosine",
                state=info["status"],
            )
        except QdrantError as exc:
            return dict(ready=False, engine="Qdrant", error=str(exc))

    def _points(self, docs, missing):
        with library.connection() as db:
            for d in docs:
                key = d["key"]
                ids = {
                    n: p
                    for n in range(1, d["pieces"] + 1)
                    if (p := point_id(key, n, d["title"], d["builtin"])) in missing
                }
                if not ids:
                    continue
                rows = db.execute("SELECT n,page,vector FROM chunks WHERE doc=? ORDER BY n", (key,))
                for n, page, blob in rows:
                    if n not in ids:
                        continue
                    v = np.frombuffer(blob, dtype="<f4")
                    if len(v) != EMBED_DIM or not np.isfinite(v).all() or not v.any():
                        raise QdrantError("Проверьте сохранённые векторы документа " + d["short"])
                    yield {
                        "id": ids[n],
                        "vector": v.tolist(),
                        "payload": {
                            "doc": key,
                            "n": n,
                            "page": page,
                            "arxiv": d["arxiv"],
                            "builtin": bool(d["builtin"]),
                        },
                    }

    def sync(self, key=None, log=print):
        """Reconcile point IDs, including partial imports and equal-count replacements."""
        with library.LOCK:
            if not self.ready:
                key = None
                self.prepare()
            self.ready = False
            all_docs = library.listing()
            docs = [d for d in all_docs if key is None or d["key"] == key]
            expected = {
                point_id(d["key"], n, d["title"], d["builtin"])
                for d in docs
                for n in range(1, d["pieces"] + 1)
            }
            if len(expected) != sum(d["pieces"] for d in docs):
                raise QdrantError("Совпали идентификаторы фрагментов в Qdrant.")
            actual = set(self.ids(key))
            missing = expected - actual
            done = 0
            if len(missing) > 256:
                log(f"Копирую сохранённые векторы в Qdrant: {len(missing)}.")
            pending = self._points(docs, missing) if missing else ()
            for points in batched(pending, 256):
                self.request("PUT", "/points?wait=true", {"points": points})
                done += len(points)
                if done % 8192 == 0:
                    log(f"Qdrant: {done} из {len(missing)}.")
            if done != len(missing):
                raise QdrantError("Неполная копия эмбеддингов в SQLite. Проверьте индекс.")
            for stale in batched(actual - expected, 1024):
                self.request("POST", "/points/delete?wait=true", {"points": stale})
            self.size = sum(d["pieces"] for d in all_docs)
            if self.count() != self.size:
                raise QdrantError(
                    "Число точек в Qdrant не совпадает с библиотекой. Повторите запуск."
                )
            if key is None:
                # Build HNSW once after the initial load, including an interrupted first run.
                info = self.request("GET")
                if (
                    info["status"] == "grey"
                    or not info["config"]["optimizer_config"]["indexing_threshold"]
                ):
                    self.request("PATCH", data={"optimizers_config": {"indexing_threshold": 10000}})
            self.ready = True
            return done

    def _batch(self, searches):
        result = self.request("POST", "/points/query/batch", {"searches": searches})
        return [{p["id"]: p["score"] for p in r["points"]} for r in result]

    def search(self, embeddings, scope, extra):
        """Use HNSW for discovery. Fill missing scores exactly, only inside the candidate union."""
        if not self.ready:
            self.sync()
        queries = [
            {"query": v.tolist(), "with_payload": False, "with_vector": False} for v in embeddings
        ]
        filters = {"filter": scope} if scope else {}
        scores = self._batch(
            [{**q, **filters, "limit": NEIGHBORS, "params": {"hnsw_ef": HNSW_EF}} for q in queries]
        )
        pool = set(extra).union(*scores)
        if not all(scores) or len(scores) != len(queries):
            raise QdrantError(
                "Qdrant не нашёл фрагменты в выбранных документах. Перезапустите PaperLens."
            )
        # Lexical matches may be absent from every dense top-k. Never impute zero for them.
        missing = []
        columns = []
        for i, query in enumerate(queries):
            for ids in batched(pool.difference(scores[i]), 2048):
                columns.append(i)
                conditions = [*(scope or {}).get("must", []), {"has_id": ids}]
                missing.append(
                    {
                        **query,
                        "filter": {"must": conditions},
                        "limit": len(ids),
                        "params": {"exact": True},
                    }
                )
        if missing:
            completed = self._batch(missing)
            if len(completed) != len(columns):
                raise QdrantError("Qdrant вернул неполный пакет оценок.")
            for i, values in zip(columns, completed, strict=True):
                scores[i].update(values)
        if any(s.keys() != pool for s in scores):
            raise QdrantError(
                "Часть фрагментов пропала из Qdrant. Перезапустите PaperLens для сверки."
            )
        return scores


@cache
def store():
    db = Store(qdrant.start())
    db.sync()
    return db
