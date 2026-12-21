"""PaperLens Windows/CLI entry point. Repeat runs use only the local cache."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path
from urllib.request import ProxyHandler, build_opener

from waitress import create_server

from paperlens import library, models, qdrant, retrieval, vectors
from paperlens.server import create_app
from paperlens.settings import CATALOG, CHAT, HOST, PORT

URL = f"http://{HOST}:{PORT}/"


def already_running():
    try:
        with build_opener(ProxyHandler({})).open(URL + "api/status", timeout=5) as response:
            return json.load(response).get("service") == "PaperLens"
    except (OSError, ValueError, AttributeError):
        return False


def ensure_models(prepare):
    state = models.status()
    exe = shutil.which("ollama")
    if not exe and os.name == "nt":
        candidate = Path(os.getenv("LOCALAPPDATA", "")) / "Programs/Ollama/ollama.exe"
        if candidate.exists():
            exe = str(candidate)
    if not state["running"] and exe:
        print("Запускаю локальный процесс Ollama…")
        subprocess.Popen(
            [exe, "serve"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        for _ in range(25):
            time.sleep(0.5)
            state = models.status()
            if state["running"]:
                break
    if not state["running"]:
        raise RuntimeError("Установите и запустите Ollama с https://ollama.com/download/windows")
    if state["missing"] and prepare:
        for name in state["missing"]:
            print("Загрузка модели", name)
            models.request("pull", {"model": name, "stream": False}, timeout=3600)
        state = models.status()
    if not state["ready"]:
        raise RuntimeError("Нужны модели " + ", ".join(state["missing"]) + ". Запустите Setup.cmd.")


def main():
    parser = argparse.ArgumentParser(description="PaperLens")
    parser.add_argument(
        "--prepare", action="store_true", help="Download Qdrant, missing models and papers."
    )
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--quick", action="store_true", help="Prepare just the starter collection.")
    parser.add_argument("--check", action="store_true", help="Check local models and index only.")
    args = parser.parse_args()
    if not args.prepare and not args.check and already_running():
        print(f"PaperLens уже запущен. {URL}")
        if not args.no_browser:
            webbrowser.open(URL)
        return
    ensure_models(args.prepare)
    if args.prepare:
        import fetch_papers

        qdrant.install()

        library.initialize()
        library.migrate_embeddings()
        cached = {doc["key"] for doc in library.listing() if doc["builtin"]}

        def index_ready(meta, path):
            if meta["sha256"] not in cached:
                print("Индексирую", meta["short"], flush=True)
                library.index_document(path.read_bytes(), path.name, meta)
                cached.add(meta["sha256"])

        failed = fetch_papers.download(quick=args.quick, on_ready=index_ready)
        if failed:
            print("Доступна частичная библиотека. Повторите Setup.cmd для недостающих статей.")
        if not cached:
            raise RuntimeError("Статьи недоступны. Проверьте подключение и повторите Setup.cmd.")
    library.bootstrap()
    print("Подключаю локальную базу Qdrant…", flush=True)
    index = vectors.store()
    print(f"Qdrant {qdrant.VERSION} · {qdrant.HOST}:{qdrant.PORT} · {index.size} векторов")
    docs = library.listing()
    if sum(d["builtin"] for d in docs) != len(CATALOG):
        print("Коллекция arXiv неполная. Для её загрузки запустите Setup.cmd.")
    if args.prepare or args.check:
        if docs:
            print("Подготовка поиска по локальным фрагментам…", flush=True)
            retrieval.current_index()
        print("Модели и локальный индекс проверены.")
        return
    server = create_server(
        create_app(),
        host=HOST,
        port=PORT,
        threads=6,
        max_request_body_size=48 * 1024 * 1024,
        channel_timeout=300,
    )
    print(
        f"\nPaperLens   {URL}\nМодель      {CHAT}\nОставьте окно открытым. Для остановки нажмите Ctrl+C."
    )
    if docs:
        # The first question shares the same index lock if preparation is still underway.
        threading.Thread(target=retrieval.current_index, name="load-index", daemon=True).start()
    if not args.no_browser:
        webbrowser.open(URL)
    try:
        server.run()
    finally:
        server.close()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Остановлено.")
    except (RuntimeError, ValueError, OSError) as exc:
        print("Ошибка:", exc)
        sys.exit(1)
