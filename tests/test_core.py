"""Offline unit and HTTP tests, no model downloads or changes to the main database."""

import hashlib
import io
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import numpy as np
from pypdf import PdfWriter

import fetch_papers
from paperlens import answers, documents, library, models, retrieval, vectors
from paperlens.server import create_app


class DownloadTests(unittest.TestCase):
    def test_verified_cache_avoids_network(self):
        item = fetch_papers.CATALOG[0].copy()
        content = b"%PDF-1.6 test %%EOF"
        item["sha256"] = hashlib.sha256(content).hexdigest()
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(fetch_papers, "CACHE", Path(tmp)),
            patch.object(fetch_papers, "CATALOG", [item]),
            patch("builtins.print"),
            patch.object(fetch_papers, "get_pdf") as get,
        ):
            cached = Path(tmp) / f"{item['id']}v{item['version']}.pdf"
            cached.write_bytes(content)
            fetch_papers.download()
            get.assert_not_called()

    def test_no_retry_on_rate_limit(self):
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(fetch_papers, "CACHE", Path(tmp)),
            patch.object(fetch_papers, "get_pdf", return_value=429) as get,
            patch("builtins.print"),
        ):
            with self.assertRaises(SystemExit):
                fetch_papers.download()
            self.assertEqual(get.call_count, 1)


class ParserTests(unittest.TestCase):
    def test_sentences_overlap_without_unbounded_chunks(self):
        text = "Первое предложение про проверку. Второе предложение, тоже важное. " * 92
        chunks = list(documents.chunks(text))
        self.assertGreater(len(chunks), 4)
        self.assertLessEqual(max(map(len, chunks)), documents.WIDTH)
        self.assertTrue(all(c in text for c in chunks))
        self.assertEqual(list(documents.chunks("ф" * 2300))[-1][-8:], "ф" * 8)

    def test_markdown_and_ligatures(self):
        self.assertEqual(documents.clean("ﬁne\ntun-\ning"), "fine tuning")
        count, chunks = documents.parse("# Пример\nПривет, мир!".encode(), "notes.md")
        self.assertIsNone(count)
        self.assertEqual(chunks, [(None, "# Пример Привет, мир!")])

    def test_docx_including_table(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as archive:
            xml = (
                '<w:document xmlns:w="urn:test"><w:body><w:tbl><w:tr><w:tc>'
                "<w:p><w:r><w:t>Пример таблицы</w:t></w:r></w:p>"
                "</w:tc></w:tr></w:tbl></w:body></w:document>"
            )
            archive.writestr("word/document.xml", xml.encode())
        self.assertEqual(documents.parse(buf.getvalue(), "a.docx")[1][0][1], "Пример таблицы")

    def test_bad_input(self):
        for name, content in [
            ("unsafe.exe", b"test"),
            ("empty.txt", b""),
            ("bad.docx", b"wrong"),
            ("invalid.txt", b"\xff" * 50),
        ]:
            with self.subTest(name=name), self.assertRaises(documents.DocumentError):
                documents.parse(content, name)

    def test_scans_require_ocr(self):
        pdf = PdfWriter()
        pdf.add_blank_page(width=200, height=400)
        buf = io.BytesIO()
        pdf.write(buf)
        with self.assertRaisesRegex(documents.DocumentError, "OCR"):
            documents.parse(buf.getvalue(), "scan.pdf")

    def test_page_boundary(self):
        with patch.object(
            documents, "pages", return_value=["Text on page one.", "", "Text on page three."]
        ):
            n, items = documents.parse(b"x", "book.pdf")
            self.assertEqual(
                (n, items), (3, [(1, "Text on page one."), (3, "Text on page three.")])
            )


class EvidenceTests(unittest.TestCase):
    def test_reject_out_of_bounds_and_preserve_original(self):
        h = {"short": "Doc", "id": 4, "text": "First sentence. Second sentence."}
        lookup, _ = answers.evidence_table([h])
        data = {
            "claims": [
                {"evidence": 100, "text": "Выдуманный номер."},
                {"evidence": True, "text": "Ошибка типа."},
                {"evidence": 2, "text": "Вторая фраза.", "quote": "Invented quotation"},
            ]
        }
        verified = answers.verify(data, lookup)
        self.assertEqual(len(verified), 1)
        self.assertEqual(verified[0]["quote"], "Second sentence.")
        self.assertEqual(verified[0]["source"], 4)

    def test_word_boundaries(self):
        self.assertFalse(retrieval.contains("qlora", "lora"))
        self.assertTrue(retrieval.contains("rag-sequence", "rag"))

    def test_simple_prompt_changes_style_without_inventing_context(self):
        hits = [{"id": 1, "short": "Doc", "text": "A sample used 17 images."}]
        with patch.object(models, "generate", return_value={"claims": []}) as model:
            for question, short in [
                ("Сколько было изображений?", True),
                ("Что означает RGB?", True),
                ("Сколько фотографий? Кто их подписал?", False),
                ("Опиши процедуру подготовки данных", False),
            ]:
                with self.subTest(question=question):
                    _, lookup = answers.generate(question, hits, [])
                    system, body = model.call_args.args[:2]
                    self.assertEqual(answers.BRIEF in system, short)
                    self.assertIn(question, body)
                    self.assertIn(hits[0]["text"], body)
                    self.assertEqual(list(lookup), [1])

    def test_low_score_stops_generation(self):
        with (
            patch.object(retrieval, "current_index") as idx,
            patch.object(models, "generate") as gen,
        ):
            idx.return_value.retrieve.return_value = {"sources": [{"semantic": 0.02}], "named": []}
            self.assertEqual(answers.respond("Какой сейчас год?")["reason"], "low_similarity")
            gen.assert_not_called()


class LocalServerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        mockdb = patch.object(library, "DB", Path(tmp.name) / "tests.sqlite")
        mockdb.start()
        self.addCleanup(mockdb.stop)
        self.addCleanup(retrieval.invalidate)
        retrieval.invalidate()
        library.initialize()
        self.db = self.enterContext(patch.object(vectors, "store")).return_value
        self.db.status.return_value = {"engine": "Qdrant", "ready": True}
        self.client = create_app().test_client()
        self.headers = {"X-PaperLens": "1"}
        self.payload = "В демонстрации участвовало 14 команд.".encode()

    def upload(self):
        with patch.object(models, "embed", return_value=np.array([[1.0, 0.0]], dtype=np.float32)):
            return self.client.post(
                "/api/files",
                headers=self.headers,
                data={"document": (io.BytesIO(self.payload), "пример.txt")},
            )

    def test_roundtrip_duplicate_delete(self):
        response = self.upload()
        self.assertEqual(response.status_code, 200)
        key = response.json["key"]
        self.assertFalse(self.upload().json["created"])
        self.assertEqual(len(library.listing()), 1)
        self.assertEqual(self.client.get("/api/files/" + key).data, self.payload)
        self.assertEqual(len(library.passages()), 1)
        self.assertEqual(
            self.client.delete("/api/files/" + key, headers=self.headers).status_code, 200
        )
        self.assertFalse(library.passages())
        self.assertEqual([x.args for x in self.db.sync.call_args_list], [(key,), (key,)])
        self.assertEqual(self.client.get("/api/files/" + key).status_code, 404)

    def test_unavailable_vector_service_rejects_mutations(self):
        self.db.status.return_value = {"ready": False, "error": "Qdrant unavailable"}
        response = self.upload()
        self.assertEqual(response.status_code, 503)
        self.assertIn("Qdrant", response.json["error"])
        self.assertEqual(library.listing(), [])
        self.db.sync.assert_not_called()

    def test_sync_interruption_keeps_the_recoverable_copy(self):
        self.db.sync.side_effect = vectors.QdrantError("interrupted")
        response = self.upload()
        self.assertEqual(response.status_code, 503)
        self.assertIn("SQLite", response.json["error"])
        self.assertEqual(len(library.listing()), 1)
        self.assertEqual(len(library.passages()), 1)

    def test_embedding_failure_no_partial_upload(self):
        with patch.object(models, "embed", side_effect=models.ModelError("offline")):
            with self.assertRaises(models.ModelError):
                library.index_document(self.payload, "fail.txt")
        self.assertEqual(library.listing(), [])

    def test_origin_and_host(self):
        self.assertEqual(self.client.post("/api/ask", json={}).status_code, 403)
        self.assertEqual(
            self.client.post(
                "/api/ask",
                headers={**self.headers, "Origin": "https://other.invalid"},
                json={"question": "test"},
            ).status_code,
            403,
        )
        self.assertEqual(self.client.get("/", headers={"Host": "other.invalid"}).status_code, 400)

    def test_external_link_opens_only_landing_page(self):
        headers = {
            "Sec-Fetch-Site": "cross-site",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Dest": "document",
        }

        def code(path, h):
            with self.client.get(path, headers=h) as response:
                return response.status_code

        self.assertEqual(code("/", headers), 200)
        self.assertEqual(code("/", {**headers, "Host": "other.invalid"}), 400)
        self.assertEqual(code("/api/status", headers), 403)
        self.assertEqual(code("/api/files/any", headers), 403)
        self.assertEqual(code("/", {**headers, "Sec-Fetch-Dest": "iframe"}), 403)
        self.assertEqual(code("/", {**headers, "Sec-Fetch-Mode": "cors"}), 403)

    def test_scope_and_empty(self):
        self.upload()
        with self.assertRaises(ValueError):
            retrieval.current_index().retrieve("вопрос", selected=set())
        self.assertEqual(
            self.client.post("/api/ask", json={"question": "  "}, headers=self.headers).status_code,
            400,
        )

    def test_status_keys_and_protected_catalog(self):
        with patch.object(models, "status", return_value={"ready": True}):
            self.assertEqual(self.client.get("/api/status").json["docs"], [])
        self.assertEqual(
            self.client.delete("/api/files/missing", headers=self.headers).status_code, 400
        )


if __name__ == "__main__":
    unittest.main()
