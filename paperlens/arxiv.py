"""Opt-in arXiv import. Local questions and user files never enter these requests."""

import re
import threading
import time
from http.client import IncompleteRead
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from defusedxml.ElementTree import fromstring

from .settings import MAX_BYTES

BASE = "https://export.arxiv.org"
USER_AGENT = "PaperLens/2.0 (local ML reading list)"
ID = r"\d{4}\.\d{4,5}"
REFERENCE = re.compile(
    rf"(?:arxiv:\s*|https?://(?:www\.)?arxiv\.org/(?:abs|pdf|html)/)?"
    rf"({ID}(?:v[1-9]\d{{0,3}})?)(?:\.pdf)?(?:#page=\d+)?",
    re.I,
)
_gate = threading.Lock()
_next = 0.0
_blocked = False


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, new_url):
        return None


def identifier(value):
    match = REFERENCE.fullmatch(value.strip()) if isinstance(value, str) else None
    if not match:
        raise ValueError("Нужна ссылка на arxiv.org или ID вида 2212.09748 либо 2212.09748v2.")
    return match[1].lower()


def read(url, limit):
    """Single connection. Block further requests in this process after HTTP 403 or 429."""
    global _next, _blocked
    if not re.fullmatch(re.escape(BASE) + rf"/(?:pdf/|api/query\?id_list=){ID}(?:v[1-9]\d*)?", url):
        raise ValueError("Некорректный адрес статьи.")
    with _gate:
        if _blocked:
            raise OSError("arXiv временно ограничил запросы. Повторите позднее.")
        time.sleep(max(0, _next - time.monotonic()))
        try:
            request = Request(url, headers={"User-Agent": USER_AGENT})
            with build_opener(NoRedirect()).open(request, timeout=90) as response:
                data = response.read(limit + 1)
                length = response.headers.get("Content-Length")
                if len(data) > limit:
                    raise ValueError(f"Файл превышает лимит {limit // 2**20} МиБ.")
                if length and len(data) != int(length):
                    raise OSError("Неполный ответ arXiv.")
                return data
        except HTTPError as exc:
            if exc.code in (403, 429):
                _blocked = True
            raise
        except IncompleteRead as exc:
            raise OSError("Загрузка прервалась.") from exc
        finally:
            _next = time.monotonic() + 3.5


def parse_entry(xml, expected):
    try:
        feed = fromstring(xml)
        entry = feed.find("{*}entry")
        if entry is None:
            raise ValueError
        key = entry.findtext("{*}id", "").rsplit("/", 1)[-1]
        if not re.fullmatch(ID + r"v[1-9]\d*", key) or expected not in (key, key.split("v")[0]):
            raise ValueError
        base, version = key.split("v")
        title = " ".join(entry.findtext("{*}title", "").split())
        year = int(entry.findtext("{*}published", "")[:4])
        names = [e.findtext("{*}name") for e in entry.findall("{*}author")]
        authors = names[0].split()[-1] + (" et al." if len(names) > 1 else "")
        if not title or not authors:
            raise ValueError
    except Exception as exc:
        raise ValueError("arXiv не вернул статью с таким ID и версией.") from exc
    return dict(
        id=base,
        version=int(version),
        title=title[:480],
        short=(title if len(title) <= 42 else title[:39].rsplit(" ", 1)[0] + "…"),
        authors=authors[:100],
        year=year,
        terms=[],
        topic="Мой arXiv",
        personal=True,
    )


def import_paper(value):
    from . import library

    ref = identifier(value)
    current = {d["arxiv"]: d["key"] for d in library.listing() if d["arxiv"]}
    if ref in current:
        return current[ref], False
    try:
        meta = parse_entry(read(BASE + "/api/query?id_list=" + ref, 2 * 1024**2), ref)
        exact = f"{meta['id']}v{meta['version']}"
        if exact in current:
            return current[exact], False
        pdf = read(BASE + "/pdf/" + exact, MAX_BYTES)
        if not pdf.startswith(b"%PDF-") or b"%%EOF" not in pdf[-4096:]:
            raise ValueError("arXiv вернул неполный PDF.")
    except HTTPError as exc:
        raise ValueError(f"arXiv ответил HTTP {exc.code}. Повторите позднее.") from exc
    except OSError as exc:
        raise ValueError(
            "Не удалось загрузить статью. Проверьте интернет или загрузите PDF с диска."
        ) from exc
    return library.index_document(pdf, exact + ".pdf", meta)
