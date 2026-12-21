"""Run a private native Qdrant on loopback. Only the pinned release download uses the internet."""

import atexit
import hashlib
import http.client
import json
import os
import platform
import secrets
import shutil
import socket
import subprocess
import tarfile
import tempfile
import time
import zipfile
from pathlib import Path
from urllib.request import urlopen

from .settings import DATA, HOST, ROOT

VERSION = "1.21.0"
PORT = int(os.environ.get("PAPERLENS_QDRANT_PORT", "6333"))
HOME = DATA / "qdrant"
RELEASE = f"https://github.com/qdrant/qdrant/releases/download/v{VERSION}/qdrant-"
# SHA-256 digests of the published archives, not just the executable.
ASSETS = {
    ("Windows", "x86_64"): (
        "x86_64-pc-windows-msvc.zip",
        "204f52da70a6dc6b2efb8e28566a622c5cc5dad8b869578543d6c03c3677446a",
    ),
    ("Linux", "x86_64"): (
        "x86_64-unknown-linux-musl.tar.gz",
        "3d31e85e54cf6e461680dafdbe7d45ac6e16635ba6e7fa721e1b65c707d03e69",
    ),
    ("Linux", "arm64"): (
        "aarch64-unknown-linux-musl.tar.gz",
        "dbd156b5242d99c132e29bf51d23fa54e2aa6dc6cb8efdb3d203703a201a1556",
    ),
    ("Darwin", "x86_64"): (
        "x86_64-apple-darwin.tar.gz",
        "d76176e76870bcaac26305c618dcd5fa8949e88f0961c518127f75337be8dd46",
    ),
    ("Darwin", "arm64"): (
        "aarch64-apple-darwin.tar.gz",
        "42fa18e85665494fa2df53581f7ef109a3a80b09ff3442e635ca7968cf1ee7b7",
    ),
}


class QdrantError(RuntimeError):
    """The local vector index is unavailable or inconsistent."""


def install():
    machine = platform.machine().lower()
    arch = {"amd64": "x86_64", "aarch64": "arm64"}.get(machine, machine)
    asset = ASSETS.get((platform.system(), arch))
    if not asset:
        raise QdrantError("Для этой платформы нет сборки Qdrant. Используйте Windows x64.")
    name, digest = asset
    executable = "qdrant.exe" if os.name == "nt" else "qdrant"
    target = ROOT / ".run" / f"qdrant-{VERSION}" / executable
    if target.is_file():
        return target
    print(f"Загружаю Qdrant {VERSION} с GitHub…", flush=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        archive = Path(tmp) / name
        binary = Path(tmp) / executable
        for attempt in range(3):
            try:
                with urlopen(RELEASE + name, timeout=90) as response, archive.open("wb") as file:
                    shutil.copyfileobj(response, file)
                break
            except (OSError, http.client.HTTPException) as exc:
                if attempt == 2:
                    raise QdrantError(
                        "Не удалось скачать Qdrant. Проверьте сеть и повторите запуск."
                    ) from exc
                time.sleep(1 + attempt)
        with archive.open("rb") as file:
            if hashlib.file_digest(file, "sha256").hexdigest() != digest:
                raise QdrantError("Контрольная сумма архива Qdrant не совпала. Запуск отменён.")
        if name.endswith(".zip"):
            with zipfile.ZipFile(archive) as release:
                binary.write_bytes(release.read(executable))
        else:
            with tarfile.open(archive, "r:gz") as release:
                member = next(m for m in release if m.isfile() and Path(m.name).name == executable)
                with release.extractfile(member) as src:
                    binary.write_bytes(src.read())
        binary.chmod(0o700)
        binary.replace(target)
    return target


class Client:
    def __init__(self, port, key):
        self.port = port
        self.key = key

    def request(self, method, path, body=None, timeout=30):
        # Direct HTTPConnection deliberately ignores system proxies and never follows redirects.
        conn = http.client.HTTPConnection(HOST, self.port, timeout=timeout)
        headers = {"Content-Type": "application/json", "api-key": self.key}
        data = None if body is None else json.dumps(body, separators=(",", ":"), allow_nan=False)
        try:
            conn.request(method, path, data, headers)
            reply = conn.getresponse()
            raw = reply.read()
            if reply.status in (401, 403):
                raise QdrantError(
                    f"Доступ к Qdrant на порту {self.port} отклонён. Проверьте PAPERLENS_QDRANT_PORT."
                )
            if reply.status != 200:
                raise QdrantError(
                    f"Ошибка Qdrant (HTTP {reply.status}). Проверьте data/qdrant/server.log."
                )
            return json.loads(raw)["result"]
        except (OSError, http.client.HTTPException, KeyError, ValueError, TypeError) as exc:
            raise QdrantError(
                "Нет ответа от Qdrant. Перезапустите PaperLens для восстановления индекса."
            ) from exc
        finally:
            conn.close()


def _stop(process):
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=8)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def _private_server():
    """Don't send our key to another app or reuse a Qdrant without authentication."""
    conn = http.client.HTTPConnection(HOST, PORT, timeout=3)
    try:
        conn.request("GET", "/")
        reply = conn.getresponse()
        info = json.loads(reply.read())
        if info.get("title") != "qdrant - vector search engine" or info.get("version") != VERSION:
            return False
        conn.request("GET", "/collections")
        return conn.getresponse().status in (401, 403)
    except (OSError, ValueError, http.client.HTTPException, AttributeError):
        return False
    finally:
        conn.close()


def _listening():
    try:
        with socket.create_connection((HOST, PORT), timeout=1):
            return True
    except OSError:
        return False


def start():
    """Only reuse the same data directory's authenticated instance, e.g. for evaluate.py."""
    if not 1024 <= PORT <= 65535:
        raise QdrantError("Выберите PAPERLENS_QDRANT_PORT от 1024 до 65535.")
    secret = HOME / "api-key"
    if _listening():
        if secret.is_file() and _private_server():
            client = Client(PORT, secret.read_text("ascii"))
            try:
                client.request("GET", "/collections", timeout=3)
                return client
            except QdrantError:
                pass
        raise QdrantError(f"Порт {PORT} занят. Задайте свободный порт через PAPERLENS_QDRANT_PORT.")
    exe = install()
    config = HOME / "config"
    config.mkdir(parents=True, exist_ok=True)
    if not secret.exists():
        with secret.open("x", encoding="ascii") as f:
            secret.chmod(0o600)
            f.write(secrets.token_hex(32))
    key = secret.read_text("ascii")
    if len(key) != 64 or not all(c in "0123456789abcdef" for c in key):
        raise QdrantError("Проверьте локальный ключ Qdrant в data/qdrant.")
    # Rust's relative paths can otherwise hit the Win32 path limit inside segment indexes.
    storage = str(HOME / "db")
    if os.name == "nt" and not storage.startswith("\\\\"):
        storage = "\\\\?\\" + storage
    settings = {
        "log_level": "WARN",
        "service": {"host": HOST, "http_port": PORT, "grpc_port": None, "enable_cors": False},
        "storage": {"storage_path": storage, "wal": {"wal_capacity_mb": 8}},
    }
    (config / "config.yaml").write_text(json.dumps(settings), "ascii")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("QDRANT_")}
    env.pop("RUN_MODE", None)
    env["QDRANT__SERVICE__API_KEY"] = key
    with (HOME / "server.log").open("ab") as log:
        proc = subprocess.Popen(
            [str(exe), "--disable-telemetry"],
            cwd=HOME,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
        )
    atexit.register(_stop, proc)
    client = Client(PORT, key)
    deadline = time.monotonic() + 60
    while proc.poll() is None and time.monotonic() < deadline:
        if _listening() and _private_server():
            try:
                client.request("GET", "/collections", timeout=3)
                return client
            except QdrantError:
                pass
        time.sleep(0.15)
    _stop(proc)
    raise QdrantError("Не удалось запустить Qdrant. Подробности в data/qdrant/server.log.")
