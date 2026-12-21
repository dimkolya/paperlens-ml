"""Loopback-only HTTP service. Never exposes a user-supplied path."""
import io
import re
import threading

from flask import Flask, Response, jsonify, request, send_file, send_from_directory
from werkzeug.exceptions import HTTPException

from . import answers, arxiv, library, models, retrieval
from .documents import DocumentError
from .settings import MAX_BYTES, ROOT

MODEL_LOCK = threading.Lock()
WEB = ROOT / "web"


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.update(MAX_CONTENT_LENGTH=MAX_BYTES+1024*1024,
                      TRUSTED_HOSTS=["127.0.0.1", "localhost"])
    app.json.ensure_ascii = False
    stages = {}

    @app.before_request
    def origin_check():
        # A link in the presentation may navigate to the static landing page.
        # Never grant this exception to an API endpoint or an embedded frame.
        if (request.method == "GET" and request.path == "/"
                and request.headers.get("Sec-Fetch-Mode") == "navigate"
                and request.headers.get("Sec-Fetch-Dest") == "document"):
            return None
        origin = request.headers.get("Origin")
        if (origin and origin != request.host_url.rstrip("/")) or \
                request.headers.get("Sec-Fetch-Site") == "cross-site":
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
            "base-uri 'none'; frame-ancestors 'self'; form-action 'none'")
        return reply

    @app.errorhandler(HTTPException)
    def http_error(exc):
        message = {413: "Размер файла превышает 45 МиБ.", 404: "Материал не найден.",
                   400: "Не удалось прочитать запрос."}.get(exc.code, "Запрос отклонён.")
        return jsonify(error=message), exc.code

    @app.errorhandler(ValueError)
    def validation(exc):
        return jsonify(error=str(exc)), 400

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
        return jsonify(service="PaperLens", models=models.status(), docs=library.listing())

    @app.get("/api/files/<key>")
    def file(key):
        row = library.content(key)
        if not row:
            return jsonify(error="Документ уже удалён."), 404
        name = row["filename"]
        is_pdf = name.lower().endswith(".pdf")
        return send_file(io.BytesIO(row["original"]), download_name=name,
                         mimetype="application/pdf" if is_pdf else "application/octet-stream",
                         as_attachment=not is_pdf, conditional=True)

    @app.post("/api/files")
    def upload():
        f = request.files.get("document")
        if not f or not f.filename:
            raise DocumentError("Выберите документ.")
        name = re.split(r"[/\\]", f.filename)[-1]
        name = re.sub(r"[\x00-\x1f\x7f]", "", name).strip()
        if not name or len(name) > 180:
            raise DocumentError("Сократите имя файла до 180 символов.")
        data = f.read(MAX_BYTES+1)
        if not MODEL_LOCK.acquire(False):
            return jsonify(error="Система занята. Дождитесь окончания обработки."), 409
        try:
            key, created = library.index_document(data, name)
            if created:
                retrieval.invalidate()
            return jsonify(key=key, created=created, docs=library.listing())
        finally:
            MODEL_LOCK.release()

    @app.post("/api/arxiv")
    def add_arxiv():
        data = request.get_json()
        ref = arxiv.identifier(data.get("reference") if isinstance(data, dict) else None)
        if not MODEL_LOCK.acquire(False):
            return jsonify(error="Дождитесь окончания обработки."), 409
        try:
            key, created = arxiv.import_paper(ref)
            if created:
                retrieval.invalidate()
            return jsonify(key=key, created=created, docs=library.listing())
        finally:
            MODEL_LOCK.release()

    @app.delete("/api/files/<key>")
    def delete(key):
        if not MODEL_LOCK.acquire(False):
            return jsonify(error="Дождитесь окончания обработки."), 409
        try:
            if not library.remove(key):
                return jsonify(error="Этот документ нельзя удалить из подборки."), 400
            retrieval.invalidate()
            return jsonify(docs=library.listing())
        finally:
            MODEL_LOCK.release()

    @app.post("/api/unload")
    def unload():
        if not MODEL_LOCK.acquire(False):
            return jsonify(error="Дождитесь окончания обработки."), 409
        try:
            return jsonify(stopped=models.unload())
        finally:
            MODEL_LOCK.release()

    @app.get("/api/progress/<ticket>")
    def progress(ticket):
        return jsonify(step=stages.get(ticket, ""))

    @app.post("/api/ask")
    def ask():
        body = request.get_json()
        if not isinstance(body, dict) or not isinstance(body.get("question"), str):
            raise ValueError("Введите текст вопроса.")
        ticket = body.get("ticket", "")
        if not isinstance(ticket, str) or not re.fullmatch(r"[a-z0-9-]{0,64}", ticket):
            raise ValueError("Некорректный идентификатор запроса.")
        if not MODEL_LOCK.acquire(False):
            return jsonify(error="Уже выполняется другой запрос. Подождите немного."), 409
        try:
            def report(step):
                if ticket:
                    stages[ticket] = step

            return jsonify(answers.respond(body["question"], previous=body.get("previous", ""),
                                           progress=report, hint=body.get("hint", "")))
        finally:
            stages.pop(ticket, None)
            MODEL_LOCK.release()

    return app
