"""Download the small, reviewed reading list. Never run on startup with a warm cache."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
CACHE = Path(os.environ.get("PAPERLENS_DATA", ROOT / "data")).resolve() / "papers"
LIMIT = 45 * 1024 * 1024


def get_pdf(url: str, target: Path) -> int:
    agent = "PaperLens/1.0 (small, manually selected reading list)"
    if sys.platform == "win32" and (curl := shutil.which("curl.exe")):
        result = subprocess.run(
            [curl, "-q", "--fail", "--silent", "--show-error", "--max-time", "100",
             "--proto", "=https", "--max-filesize", str(LIMIT), "--user-agent", agent,
             "--output", str(target), "--write-out", "%{http_code}", url],
            text=True, capture_output=True,
        )
        if result.returncode:
            if result.stdout.isdigit() and int(result.stdout) >= 400:
                return int(result.stdout)
            raise OSError(result.stderr.strip())
        return int(result.stdout)
    with urlopen(Request(url, headers={"User-Agent": agent}), timeout=90) as response:
        payload = response.read(LIMIT + 1)
        if len(payload) > LIMIT:
            raise OSError("PDF слишком большой")
        target.write_bytes(payload)
        return response.status


def download():
    CACHE.mkdir(parents=True, exist_ok=True)
    failed = []
    last = 0.0
    for paper in CATALOG:
        key = paper["id"]
        assert re.fullmatch(r"\d{4}\.\d{4,5}", key)
        version = int(paper["version"])
        path = CACHE / f"{key}v{version}.pdf"
        expected = paper.get("sha256")
        if path.is_file() and (not expected or hashlib.sha256(path.read_bytes()).hexdigest() == expected):
            continue
        pending = path.with_suffix(".part")
        try:
            time.sleep(max(0, last + 4 - time.monotonic()))
            print(f"arXiv {key}v{version}   {paper['short']}", flush=True)
            url = f"https://arxiv.org/pdf/{key}v{version}"
            try:
                status = get_pdf(url, pending)
            except OSError as err:
                if getattr(err, "code", None) is not None:
                    raise
                print("  Повтор после ошибки соединения…", flush=True)
                time.sleep(8)
                status = get_pdf(url, pending)
            if status in (403, 429):
                raise SystemExit(f"arXiv HTTP {status}. Остановлено. Повторите позднее.")
            if status != 200:
                raise OSError(f"HTTP {status}")
            payload = pending.read_bytes()
            if not payload.startswith(b"%PDF-") or b"%%EOF" not in payload[-4096:]:
                raise OSError("получен неполный PDF")
            if expected and hashlib.sha256(payload).hexdigest() != expected:
                raise OSError("файл отличается от контрольной суммы")
            pending.replace(path)
        except OSError as exc:
            if getattr(exc, "code", 0) in (403, 429):
                raise SystemExit("Лимит arXiv. Повторите позднее.") from exc
            print(f"  Ошибка: {exc}", flush=True)
            failed.append(key)
        finally:
            last = time.monotonic()
            pending.unlink(missing_ok=True)
    if failed:
        raise SystemExit("Недоступны: " + ", ".join(failed) + ". Полученные статьи сохранены.")
    print("Коллекция arXiv сохранена на диске.")


if __name__ == "__main__":
    download()
