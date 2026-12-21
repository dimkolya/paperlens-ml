"""Parse documents without leaving the local machine. One chunk never spans PDF pages."""

import io
import re
import unicodedata
import zipfile
from pathlib import Path

from defusedxml.ElementTree import fromstring
from pypdf import PdfReader

from .settings import ARTICLE_BYTES, MAX_BYTES, MAX_CHUNKS, MAX_PAGES

EXTS = {".pdf", ".docx", ".txt", ".md"}
WIDTH = 1100
OVERLAP = 160


class DocumentError(ValueError):
    pass


def clean(text):
    # Some PDF fonts expose surrogate code units in place of unsupported characters.
    if re.search(r"[\ud800-\udfff]", text):
        text = text.encode("utf-16-le", "surrogatepass").decode("utf-16-le", "replace")
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "").replace("\0", "")
    text = re.sub(r"(?m)^\s*arXiv:\d{4}\.\d{4,5}.*$", "", text)
    text = re.sub(r"(?<=\w)-[ \t]*\r?\n[ \t]*(?=[a-zа-яё])", "", text)
    return re.sub(r"\s+", " ", text).strip()


def pages(data, suffix):
    if suffix == ".pdf":
        reader = PdfReader(io.BytesIO(data), strict=False)
        if reader.is_encrypted:
            raise DocumentError("Для индекса нужен PDF без пароля.")
        if len(reader.pages) > MAX_PAGES:
            raise DocumentError(f"В PDF больше {MAX_PAGES} страниц. Разделите его на части.")
        for page in reader.pages:
            yield page.extract_text() or ""
    elif suffix == ".docx":
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            part = archive.getinfo("word/document.xml")
            if part.file_size > 18_000_000 or len(archive.infolist()) > 3000:
                raise DocumentError("Текстовая часть DOCX слишком велика.")
            tree = fromstring(archive.read(part))
            yield "\n".join(
                "".join(t.text or "" for t in p.iterfind(".//{*}t"))
                for p in tree.iterfind(".//{*}p")
            )
    else:
        text = data.decode("utf-8-sig")
        if "\x00" in text:
            raise DocumentError("Проверьте кодировку файла. Нужен текст UTF-8.")
        yield text


def chunks(text):
    """Prefer sentence boundaries. Pick the next start from a short overlapping tail."""
    start = 0
    while start < len(text):
        end = min(start + WIDTH, len(text))
        if end < len(text):
            low = start + int(WIDTH * 0.68)
            stop = max(text.rfind(delim, low, end) for delim in (". ", "? ", "! "))
            if stop < 0:
                stop = text.rfind(" ", low, end)
            if stop >= 0:
                end = stop + 1
        value = text[start:end].strip()
        if value:
            yield value
        if end >= len(text):
            break
        tail = end - OVERLAP
        sentence = text.find(". ", tail, end - 38)
        space = text.find(" ", tail, end)
        start = sentence + 2 if sentence >= 0 else space + 1 if space >= 0 else tail


def parse(data: bytes, filename: str, *, article=False):
    suffix = Path(filename).suffix.lower()
    if suffix not in EXTS:
        raise DocumentError("Выберите PDF, DOCX, TXT или MD.")
    limit = ARTICLE_BYTES if article else MAX_BYTES
    if not data or len(data) > limit:
        raise DocumentError(f"Выберите непустой файл размером до {limit // 2**20} МиБ.")
    sections, count = [], 0
    try:
        for count, page in enumerate(pages(data, suffix), start=1):
            text = clean(page)
            if article and count == 1:  # Skip title, affiliations and email addresses.
                text = re.split(r"\babstract\b", text, maxsplit=1, flags=re.I)[-1].lstrip(" .:–—")
            if not text:
                continue
            for value in chunks(text):
                sections.append((count if suffix == ".pdf" else None, value))
                if len(sections) > MAX_CHUNKS:
                    raise DocumentError("Слишком много текста. Загрузите документ по частям.")
    except DocumentError:
        raise
    except UnicodeDecodeError as exc:
        raise DocumentError("Сохраните текстовый файл в UTF-8 и повторите загрузку.") from exc
    except Exception as exc:
        raise DocumentError(
            "Не удалось прочитать документ. Проверьте формат и целостность."
        ) from exc
    if sum(len(t) for _, t in sections) < 12:
        raise DocumentError("Мало текста. Для отсканированных страниц сначала выполните OCR.")
    return count if suffix == ".pdf" else None, sections
