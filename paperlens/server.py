"""Loopback-only HTTP service. Never exposes a user-supplied path."""

import io
import re
import threading
from functools import wraps

from flask import Flask, jsonify, request, send_file, send_from_directory
from werkzeug.exceptions import HTTPException

from . import answers, arxiv, library, models, retrieval, vectors
from .documents import DocumentError
from .settings import MAX_BYTES, ROOT

MODEL_LOCK = threading.Lock()
WEB = ROOT / "web"


def exclusive(operation):
    """Serialize inference and changes to the index across all open tabs."""

    @wraps(operation)
    def run(*args, **kwargs):
        if not MODEL_LOCK.acquire(blocking=False):
            return jsonify(error="Уже выполняется другой запрос. Дождитесь его завершения."), 409
        try:
            return operation(*args, **kwargs)
        finally:
            MODEL_LOCK.release()

    return run


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.update(
        MAX_CONTENT_LENGTH=MAX_BYTES + 1024 * 1024, TRUSTED_HOSTS=["127.0.0.1", "localhost"]
    )
    app.json.ensure_ascii = False
    stages = {}

    @app.before_request
    def origin_check():
        # A link in the presentation may navigate to the static landing page.
        # Never grant this exception to an API endpoint or an embedded frame.
        if (
            request.method == "GET"
            and request.path == "/"
            and request.headers.get("Sec-Fetch-Mode") == "navigate"
            and request.headers.get("Sec-Fetch-Dest") == "document"
        ):
            return None
        origin = request.headers.get("Origin")
        if (origin and origin != request.host_url.rstrip("/")) or request.headers.get(
            "Sec-Fetch-Site"
        ) == "cross-site":
            return jsonify(error="Используйте локальную вкладку PaperLens."), 403
        if request.method != "GET" and request.headers.get("X-PaperLens") != "1":
            return jsonify(error="Откройте приложение в браузере."), 403

    @app.after_request
    def headers(reply):
        reply.headers["X-Content-Type-Options"] = "nosniff"
        reply.headers["X-Frame-Options"] = "SAMEORIGIN"
        reply.headers["Referrer-Policy"] = "no-referrer"
        reply.headers["Cache-Control"] = "no-store"
        reply.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self'; "
            "img-src 'self' data:; connect-src 'self'; object-src 'none'; "
            "base-uri 'none'; frame-ancestors 'self'; form-action 'none'"
        )
        return reply

    @app.errorhandler(HTTPException)
    def http_error(exc):
        message = {
            413: "Размер файла превышает 45 МиБ.",
            404: "Материал не найден.",
            400: "Не удалось прочитать запрос.",
        }.get(exc.code, "Запрос отклонён.")
        return jsonify(error=message), exc.code

    @app.errorhandler(ValueError)
    def validation(exc):
        return jsonify(error=str(exc)), 400

    @app.errorhandler(vectors.QdrantError)
    @app.errorhandler(models.ModelError)
    def model_down(exc):
        return jsonify(error=str(exc)), 503

    @app.get("/")
    def home():
        return send_from_directory(WEB, "index.html")

    @app.get("/assets/<path:name>")
    def assets(name):
        return send_from_directory(WEB, name)

    @app.get("/api/status")
    def status():
        return jsonify(
            service="PaperLens",
            models=models.status(),
            docs=library.listing(),
            vectors=vectors.store().status(),
        )

    def ensure_index():
        state = vectors.store().status()
        if not state["ready"]:
            raise vectors.QdrantError(
                state.get("error") or "Перезапустите PaperLens для сверки с Qdrant."
            )

    def changed(key):
        retrieval.invalidate(uploads_only=True)
        try:
            vectors.store().sync(key)
        except vectors.QdrantError as exc:
            raise vectors.QdrantError(
                "Изменение сохранено в SQLite. Перезапустите PaperLens для синхронизации с Qdrant."
            ) from exc

    @app.get("/api/files/<key>")
    def file(key):
        row = library.content(key)
        if not row:
            return jsonify(error="Документ уже удалён."), 404
        name = row["filename"]
        is_pdf = name.lower().endswith(".pdf")
        return send_file(
            io.BytesIO(row["original"]),
            download_name=name,
            mimetype="application/pdf" if is_pdf else "application/octet-stream",
            as_attachment=not is_pdf,
            conditional=True,
        )

    @app.post("/api/files")
    @exclusive
    def upload():
        f = request.files.get("document")
        if not f or not f.filename:
            raise DocumentError("Выберите документ.")
        name = re.split(r"[/\\]", f.filename)[-1]
        name = re.sub(r"[\x00-\x1f\x7f]", "", name).strip()
        if not name or len(name) > 180:
            raise DocumentError("Сократите имя файла до 180 символов.")
        data = f.read(MAX_BYTES + 1)
        ensure_index()
        key, created = library.index_document(data, name)
        if created:
            changed(key)
        return jsonify(key=key, created=created, docs=library.listing())

    @app.post("/api/arxiv")
    @exclusive
    def add_arxiv():
        data = request.get_json()
        ref = arxiv.identifier(data.get("reference") if isinstance(data, dict) else None)
        ensure_index()
        key, created = arxiv.import_paper(ref)
        if created:
            changed(key)
        return jsonify(key=key, created=created, docs=library.listing())

    @app.delete("/api/files/<key>")
    @exclusive
    def delete(key):
        ensure_index()
        if not library.remove(key):
            return jsonify(error="Этот документ нельзя удалить из подборки."), 400
        changed(key)
        return jsonify(docs=library.listing())

    @app.post("/api/unload")
    @exclusive
    def unload():
        return jsonify(stopped=models.unload())

    @app.get("/api/progress/<ticket>")
    def progress(ticket):
        return jsonify(stages.get(ticket, {"step": ""}))

    @app.post("/api/ask")
    @exclusive
    def ask():
        body = request.get_json()
        if not isinstance(body, dict) or not isinstance(body.get("question"), str):
            raise ValueError("Введите текст вопроса.")
        ticket = body.get("ticket", "")
        if not isinstance(ticket, str) or not re.fullmatch(r"[a-z0-9-]{0,64}", ticket):
            raise ValueError("Некорректный идентификатор запроса.")
        try:

            def report(step):
                if ticket:
                    stages[ticket] = step

            return jsonify(
                answers.respond(
                    body["question"],
                    previous=body.get("previous", ""),
                    progress=report,
                    hint=body.get("hint", ""),
                )
            )
        finally:
            stages.pop(ticket, None)

    return app
