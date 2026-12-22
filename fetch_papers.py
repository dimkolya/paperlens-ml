"""Fetch only versioned public sources, validate files, and resume a partial installation."""

import argparse
import hashlib
import re
import time
from http.client import HTTPException
from urllib.error import HTTPError

from paperlens import arxiv
from paperlens.settings import ARTICLE_BYTES, CATALOG, DATA

CACHE = DATA / "papers"
# A small, explicit reading list for the optional quick installation only.
STARTER = {
    "Transformer",
    "BERT",
    "RAG",
    "LoRA",
    "QLoRA",
    "ResNet",
    "ViT",
    "CLIP",
    "GAN",
    "DDPM",
    "LDM",
    "Adam",
    "Diffusion Optimizers",
    "DiT",
    "DiT Muon",
    "Flow Optimizers",
    "Min-SNR",
    "DreamBooth",
    "FlashAttention",
    "8-bit Optimizers",
    "AdamW",
    "DPM-Solver",
    "RoFormer",
    "GQA",
    "Mixtral",
    "Mamba",
    "Linear Transformer",
    "Performer",
    "GLA",
    "Hedgehog",
    "DeltaNet",
    "Gated DeltaNet",
}


def get_pdf(url, target):
    try:
        data = arxiv.read(url, ARTICLE_BYTES)
    except HTTPError as exc:
        return exc.code
    target.write_bytes(data)
    return 200


def verify(data, expected):
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-4096:]:
        raise OSError("получен неполный PDF")
    if hashlib.sha256(data).hexdigest() != expected:
        raise OSError("файл отличается от контрольной суммы")


def download(quick=False, on_ready=None):
    """Single download at a time. Return failed IDs so the working subset stays usable."""
    CACHE.mkdir(parents=True, exist_ok=True)
    failed = []
    items = [p for p in CATALOG if p["short"] in STARTER] if quick else CATALOG
    for i, paper in enumerate(items, 1):
        key = paper["id"]
        version = int(paper["version"])
        if not re.fullmatch(arxiv.ID, key) or version < 1:
            raise ValueError("Некорректная запись каталога.")
        path = CACHE / f"{key}v{version}.pdf"
        expected = paper["sha256"]
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected:
            if on_ready:
                on_ready(paper, path)
            continue
        pending = path.with_suffix(".part")
        print(f"[{i}/{len(items)}] arXiv {key}v{version}   {paper['short']}", flush=True)
        for attempt in range(3):
            try:
                status = get_pdf(f"{arxiv.BASE}/pdf/{key}v{version}", pending)
                if status in (403, 429):
                    raise SystemExit(f"arXiv HTTP {status}. Остановлено. Повторите позднее.")
                if status != 200:
                    raise OSError(f"HTTP {status}")
                verify(pending.read_bytes(), expected)
                pending.replace(path)
                break
            except (OSError, HTTPException, ValueError) as exc:
                if getattr(exc, "code", 0) in (403, 429):
                    raise SystemExit("Лимит arXiv. Повторите позднее.") from exc
                if attempt == 2 or isinstance(exc, ValueError):
                    print(f"  Ошибка загрузки: {exc}", flush=True)
                    failed.append(key)
                    break
                print(f"  Повтор после ошибки: {exc}", flush=True)
                time.sleep(5 * (attempt + 1))
            finally:
                pending.unlink(missing_ok=True)
        if on_ready and key not in failed:
            on_ready(paper, path)
    if failed:
        print("Недоступны: " + ", ".join(failed) + ". Полученные статьи сохранены.")
    print(f"Готово PDF: {len(items) - len(failed)} из {len(items)}.")
    return failed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Скачать проверенные версии PDF с arXiv")
    parser.add_argument(
        "--quick", action="store_true", help=f"Стартовая подборка из {len(STARTER)} статей"
    )
    if download(parser.parse_args().quick):
        raise SystemExit(1)
