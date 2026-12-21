"""Offline checks for Qdrant queries, lifecycle and reconciliation. No network or models."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import numpy as np

from paperlens import library, models, qdrant, retrieval, vectors
from paperlens.settings import EMBED_DIM
from tests.test_research import row


def one_point(pid, score):
    return {"points": [{"id": pid, "score": score}]}


class SearchTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.store = vectors.Store(self.client)
        self.store.ready = True
        self.scope = vectors.where_docs(["B", "A"])

    def test_exact_rescore_covers_lexical_only_and_other_translation(self):
        self.client.request.side_effect = [
            [one_point(4, 0.9), one_point(5, 0.8)],
            [
                {"points": [{"id": 5, "score": 0.1}, {"id": 6, "score": -0.5}]},
                {"points": [{"id": 4, "score": 0.3}, {"id": 6, "score": 0.6}]},
            ],
        ]
        scores = self.store.search(np.eye(2), self.scope, {6})
        self.assertEqual(scores, [{4: 0.9, 5: 0.1, 6: -0.5}, {5: 0.8, 4: 0.3, 6: 0.6}])
        first, second = [c.args for c in self.client.request.call_args_list]
        self.assertEqual(first[:2], ("POST", vectors.PATH + "/points/query/batch"))
        self.assertEqual(first[2]["searches"][0]["filter"], self.scope)
        self.assertIn("hnsw_ef", first[2]["searches"][1]["params"])
        for request, missing in zip(second[2]["searches"], [{5, 6}, {4, 6}], strict=True):
            self.assertTrue(request["params"]["exact"])
            self.assertEqual(request["filter"]["must"][0], self.scope["must"][0])
            self.assertEqual(set(request["filter"]["must"][1]["has_id"]), missing)
            self.assertFalse(request["with_vector"])

    def test_one_round_trip_if_nothing_missing(self):
        self.client.request.return_value = [one_point(42, 0.1)]
        self.assertEqual(self.store.search(np.ones((1, 2)), None, {42}), [{42: 0.1}])
        self.assertEqual(self.client.request.call_count, 1)
        self.assertNotIn("filter", self.client.request.call_args.args[2]["searches"][0])

    def test_incomplete_response_is_an_error_not_an_invented_score(self):
        self.client.request.side_effect = [[one_point(1, 0.9)], [{"points": []}]]
        with self.assertRaises(qdrant.QdrantError):
            self.store.search(np.ones((1, 2)), None, {2})

    def test_builtin_only_scope_and_ranking_follow_qdrant(self):
        rows = [row("P", 1), row("P", 2)]
        for r in rows:
            del r["vector"]
        index = retrieval.Index(rows)
        first, second = index.point_ids
        with (
            patch.object(vectors, "store") as backend,
            patch.object(models, "embed_queries", return_value=np.eye(2)[:1]),
        ):
            backend.return_value.search.return_value = [{first: 0.1, second: 0.92}]
            result = index.retrieve("query", baseline=True)
            query = backend.return_value.search.call_args.args
            self.assertEqual(query[1]["must"], [{"key": "builtin", "match": {"value": True}}])
            self.assertEqual(result["vector_db"], "Qdrant")
            self.assertEqual(result["sources"][0]["n"], 2)
            self.assertEqual(result["sources"][0]["cosine"], 0.92)

    def test_wrong_metric_or_size_never_overwrites_a_collection(self):
        for size, metric in ((1024, "Cosine"), (EMBED_DIM, "Dot")):
            self.client.request.side_effect = [
                {"exists": True},
                {"config": {"params": {"vectors": {"size": size, "distance": metric}}}},
            ]
            with self.assertRaises(qdrant.QdrantError):
                self.store.prepare()
            self.assertTrue(all(c.args[0] == "GET" for c in self.client.request.call_args_list))


class SyncTests(unittest.TestCase):
    def setUp(self):
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(library, "DB", Path(tmp) / "index.sqlite"))
        library.initialize()
        with patch.object(models, "embed", return_value=np.eye(1, EMBED_DIM, dtype="<f4")):
            self.key, _ = library.index_document(b"Repeatable private test document.", "test.txt")
        self.pid = vectors.point_id(self.key, 1, "test", False)
        self.store = vectors.Store(Mock())
        self.store.ready = True
        self.request = self.store.client.request

    def test_equal_counts_but_wrong_id_are_repaired_without_inference(self):
        self.request.side_effect = [
            {"points": [{"id": 37}], "next_page_offset": None},
            {"status": "completed"},
            {"status": "completed"},
            {"count": 1},
        ]
        with patch.object(models, "embed", side_effect=AssertionError):
            self.assertEqual(self.store.sync(self.key), 1)
        scroll, put, delete, count = [c.args for c in self.request.call_args_list]
        self.assertEqual(scroll[2]["filter"], vectors.where_docs([self.key]))
        point = put[2]["points"][0]
        self.assertEqual(point["id"], self.pid)
        self.assertEqual(len(point["vector"]), EMBED_DIM)
        self.assertNotIn("text", point["payload"])
        self.assertNotIn("filename", point["payload"])
        self.assertEqual(delete[2]["points"], (37,))
        self.assertTrue(count[2]["exact"])
        self.assertTrue(self.store.ready)
        self.assertNotIn("vector", library.passages()[0])

    def test_scroll_handles_zero_offset_and_reuses_all_existing_points(self):
        self.request.side_effect = [
            {"points": [], "next_page_offset": 0},
            {"points": [{"id": self.pid}], "next_page_offset": None},
            {"count": 1},
        ]
        with patch.object(self.store, "_points", side_effect=AssertionError):
            self.assertEqual(self.store.sync(self.key), 0)
        self.assertEqual(self.request.call_count, 3)

    def test_failed_write_forces_reconciliation_before_search(self):
        self.request.side_effect = [
            {"points": [], "next_page_offset": None},
            qdrant.QdrantError("interrupted"),
        ]
        with self.assertRaises(qdrant.QdrantError):
            self.store.sync(self.key)
        self.assertFalse(self.store.ready)
        with patch.object(self.store, "sync", side_effect=qdrant.QdrantError("retry")) as retry:
            with self.assertRaisesRegex(qdrant.QdrantError, "retry"):
                self.store.search(np.ones((1, 2)), None, set())
            retry.assert_called_once_with()

    def test_id_tracks_document_title_partition_and_model(self):
        self.assertNotEqual(self.pid, vectors.point_id(self.key, 1, "renamed", False))
        self.assertNotEqual(self.pid, vectors.point_id(self.key, 1, "test", True))
        with patch.object(library, "SIGNATURE", "new/5"):
            self.assertNotEqual(self.pid, vectors.point_id(self.key, 1, "test", False))


class ServiceTests(unittest.TestCase):
    def test_busy_port_does_not_send_key_to_another_service(self):
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(qdrant, "HOME", Path(tmp)),
            patch.object(qdrant, "_listening", return_value=True),
            patch.object(qdrant, "_private_server", return_value=False),
            patch.object(qdrant.Client, "request") as send,
            patch.object(qdrant, "install") as install,
        ):
            (Path(tmp) / "api-key").write_text("a" * 64, encoding="ascii")
            with self.assertRaisesRegex(qdrant.QdrantError, "занят"):
                qdrant.start()
            install.assert_not_called()
            send.assert_not_called()

    def test_invalid_archive_never_becomes_an_executable(self):
        import io

        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(qdrant, "ROOT", Path(tmp)),
            patch.object(qdrant, "urlopen", return_value=io.BytesIO(b"wrong file")),
            patch("builtins.print"),
        ):
            with self.assertRaisesRegex(qdrant.QdrantError, "сумма"):
                qdrant.install()
            self.assertFalse(any(f.is_file() for f in Path(tmp).rglob("*")))
