import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(os.environ.get("PAPERLENS_DATA", ROOT / "data")).resolve()
DB = DATA / "library.sqlite3"
CATALOG = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
EMBED = "embeddinggemma:300m"
EMBED_DIM = 768
CHAT = os.environ.get("PAPERLENS_MODEL", "gemma4:12b")
if CHAT not in ("gemma4:12b", "gemma4:e4b", "gemma4:e2b", "gemma3:4b"):
    raise ValueError("Для PAPERLENS_MODEL нужна локальная Gemma 4 (12b, e4b, e2b) или gemma3:4b.")
PORT = int(os.environ.get("PAPERLENS_PORT", "8765"))
HOST = "127.0.0.1"
OLLAMA = "http://127.0.0.1:11434"
MAX_BYTES = 45 * 1024 * 1024
ARTICLE_BYTES = 90 * 1024 * 1024
MAX_PAGES = 400
MAX_CHUNKS = 1600
INDEX_VERSION = "5"
