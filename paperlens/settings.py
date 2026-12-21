import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(os.environ.get("PAPERLENS_DATA", ROOT / "data")).resolve()
DB = DATA / "library.sqlite3"
CATALOG = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
EMBED = "qwen3-embedding:0.6b"
CHAT = os.environ.get("PAPERLENS_MODEL", "gemma4:12b")
if CHAT not in ("qwen3:8b", "qwen3.5:9b", "gemma4:12b", "gemma3:4b", "qwen3:4b", "llama3.1:8b"):
    raise ValueError("Укажите поддерживаемую локальную модель в PAPERLENS_MODEL.")
PORT = int(os.environ.get("PAPERLENS_PORT", "8765"))
HOST = "127.0.0.1"
OLLAMA = "http://127.0.0.1:11434"
MAX_BYTES = 45 * 1024 * 1024
ARTICLE_BYTES = 90 * 1024 * 1024
MAX_PAGES = 400
MAX_CHUNKS = 1600
INDEX_VERSION = "5"
