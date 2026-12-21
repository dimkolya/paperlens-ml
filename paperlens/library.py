"""Document store and recoverable embedding cache for the Qdrant collection."""

import hashlib
import json
import sqlite3
import threading
import time
from contextlib import contextmanager
from pathlib import Path

from . import models
from .documents import DocumentError, parse
from .settings import CATALOG, DATA, DB, EMBED, INDEX_VERSION

LOCK = threading.RLock()
SIGNATURE = EMBED + "/" + INDEX_VERSION
COLS = "key,short,title,filename,arxiv,authors,year,topic,pages,pieces,builtin"
SCHEMA = """
CREATE TABLE IF NOT EXISTS docs(
 key TEXT PRIMARY KEY, short TEXT, title TEXT, filename TEXT, arxiv TEXT,
 authors TEXT, year INTEGER, topic TEXT, pages INTEGER, pieces INTEGER,
 builtin INTEGER, terms TEXT, stamp TEXT, original BLOB
);
CREATE TABLE IF NOT EXISTS chunks(
 doc TEXT REFERENCES docs(key) ON DELETE CASCADE,
 n INTEGER, page INTEGER, text TEXT, vector BLOB,
 PRIMARY KEY (doc,n)
);
"""


@contextmanager
def connection():
    DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def initialize():
    with connection() as conn:
        conn.executescript(SCHEMA)


def listing():
    with connection() as conn:
        return [
            dict(row)
            for row in conn.execute(
                f"SELECT {COLS} FROM docs WHERE stamp=? ORDER BY builtin ASC,rowid", (SIGNATURE,)
            )
        ]


def content(key):
    with connection() as conn:
        return conn.execute("SELECT filename,original FROM docs WHERE key=?", (key,)).fetchone()


def vector_rows(key, title, chunks, progress=None):
    """Use exactly the same document representation on first import and migration."""
    for start in range(0, len(chunks), 16):
        batch = chunks[start : start + 16]
        vectors = models.embed_documents(title, [text for _, text in batch])
        for i, ((page, text), vec) in enumerate(zip(batch, vectors, strict=True), start + 1):
            yield key, i, page, text, vec.astype("<f4").tobytes()
        if progress:
            progress(start + len(batch), len(chunks))


def migrate_embeddings(log=print):
    """Re-embed cached text without downloading, re-parsing or renaming documents.

    Each document and its new signature commit together. An interrupted upgrade is
    safe to resume and listing()/passages() never expose mixed vector spaces.
    """
    with LOCK, connection() as db:
        stale = db.execute(
            "SELECT key,title,short,stamp,pieces FROM docs WHERE stamp<>? ORDER BY rowid",
            (SIGNATURE,),
        ).fetchall()
        pending = [row for row in stale if row["stamp"].endswith("/" + INDEX_VERSION)]
        for i, row in enumerate(pending, 1):
            key = row["key"]
            log(f"{EMBED} · {i}/{len(pending)} · {row['short']}")
            chunks = db.execute(
                "SELECT page,text FROM chunks WHERE doc=? ORDER BY n", (key,)
            ).fetchall()
            if not chunks or len(chunks) != row["pieces"]:
                raise DocumentError("Неполный индекс. Повторите импорт документа.")
            vectors = [(v, k, n) for k, n, _, _, v in vector_rows(key, row["title"], chunks)]
            with db:
                updated = db.execute(
                    "UPDATE docs SET stamp=? WHERE key=? AND stamp=?",
                    (SIGNATURE, key, row["stamp"]),
                )
                if updated.rowcount:
                    changed = db.executemany(
                        "UPDATE chunks SET vector=? WHERE doc=? AND n=?", vectors
                    )
                    if changed.rowcount != len(chunks):
                        raise DocumentError("Не все фрагменты удалось обновить.")


def index_document(data, filename, meta=None, progress=None):
    """Atomic replacement. Failed parsing/embedding never discards the previous document."""
    with LOCK:
        key = hashlib.sha256(data).hexdigest()
        with connection() as db:
            prior = db.execute(f"SELECT {COLS},stamp FROM docs WHERE key=?", (key,)).fetchone()
            if prior and prior["stamp"] == SIGNATURE and (not meta or prior["builtin"]):
                return key, False
        pages, chunks = parse(data, filename, article=bool(meta))
        doc = meta or {}
        title = doc.get("title", Path(filename).stem[:160])
        short = doc.get("short", title[:50])
        arxiv = f"{doc['id']}v{doc['version']}" if meta else None
        values = (
            key,
            short,
            title,
            filename,
            arxiv,
            doc.get("authors"),
            doc.get("year"),
            doc.get("topic", "Мои файлы"),
            pages,
            len(chunks),
            int(bool(meta) and not doc.get("personal")),
            json.dumps(doc.get("terms", []), ensure_ascii=False),
            SIGNATURE,
            data,
        )
        rows = list(vector_rows(key, title, chunks, progress))
        with connection() as db:
            db.execute("DELETE FROM docs WHERE key=?", (key,))
            db.execute("INSERT INTO docs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", values)
            db.executemany("INSERT INTO chunks VALUES (?,?,?,?,?)", rows)
        return key, True


def remove(key):
    with LOCK, connection() as conn:
        changed = conn.execute("DELETE FROM docs WHERE key=? AND builtin=0", (key,))
        return bool(changed.rowcount)


def passages(*, builtin=None, with_vectors=False):
    """Read only the requested partition, in stable document and page order."""
    where = "d.stamp=?"
    params = [SIGNATURE]
    if builtin is not None:
        where += " AND d.builtin=?"
        params.append(int(builtin))
    with connection() as db:
        rows = db.execute(
            f"""
        SELECT c.doc,c.n,c.page,c.text,{"c.vector," if with_vectors else ""}d.short,d.title,d.arxiv,d.terms,
               d.filename,d.year,d.authors,d.builtin,d.topic
        FROM chunks c JOIN docs d ON c.doc=d.key WHERE {where} ORDER BY d.rowid,c.n
        """,
            params,
        )
        return [dict(row) for row in rows]


def sync_metadata():
    """Update catalogue topics and aliases without touching uploads or embeddings."""
    with connection() as conn:
        old = {
            r["key"]: (r["topic"], r["terms"])
            for r in conn.execute("SELECT key,topic,terms FROM docs WHERE builtin=1")
        }
        for item in CATALOG:
            key = item["sha256"]
            fields = (item["topic"], json.dumps(item.get("terms", []), ensure_ascii=False))
            if key in old and fields != old[key]:
                conn.execute(
                    "UPDATE docs SET topic=?,terms=? WHERE key=? AND builtin=1", (*fields, key)
                )


def bootstrap(log=print):
    initialize()
    migrate_embeddings(log)
    sync_metadata()
    known = {doc["key"] for doc in listing() if doc["builtin"]}
    missing = 0
    for m in CATALOG:
        if m["sha256"] in known:
            continue
        name = f"{m['id']}v{m['version']}.pdf"
        path = DATA / "papers" / name
        if not path.is_file():
            missing += 1
            continue
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != m["sha256"]:
            raise DocumentError(
                f"{name}: контрольная сумма не совпадает. Запустите fetch_papers.py."
            )
        started = time.monotonic()
        log(f"Чтение и индексация: {m['short']} …")
        index_document(data, name, m)
        log(f"  {m['short']} готово за {time.monotonic() - started:.1f} с")
    if missing:
        log(f"Отсутствует статей из каталога: {missing}. Для полной коллекции запустите Setup.cmd.")
    with connection() as db:
        stale = db.execute(
            "SELECT filename,original FROM docs WHERE stamp<>? AND builtin=0", (SIGNATURE,)
        ).fetchall()
    for item in stale:
        index_document(item["original"], item["filename"])
    docs = listing()
    log(f"Документов: {len(docs)}. Фрагментов: {sum(d['pieces'] for d in docs)}.")


if __name__ == "__main__":
    bootstrap()
