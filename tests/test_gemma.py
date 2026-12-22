"""EmbeddingGemma formatting and resumable SQLite upgrades. No external model needed."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from paperlens import library, models


def vectors(batch):
    result = np.zeros((len(batch), 768), dtype="<f4")
    result[:, 0] = 1
    return result


class GemmaTests(unittest.TestCase):
    def test_prompts(self):
        with patch.object(models, "embed") as embed:
            models.embed_queries(["Как учить?", "How to train?"])
            embed.assert_called_once_with(
                [
                    "task: search result | query: Как учить?",
                    "task: search result | query: How to train?",
                ]
            )
            models.embed_documents("Study", ["AdamW", "SGD"])
            embed.assert_called_with(["title: Study | text: AdamW", "title: Study | text: SGD"])
            models.embed_documents("", ["Title missing"])
            embed.assert_called_with(["title: none | text: Title missing"])

    def test_only_local_gemma_models_are_requested(self):
        self.assertIn(models.CHAT, ("gemma4:12b", "gemma4:e4b", "gemma4:e2b", "gemma3:4b"))
        self.assertEqual(models.EMBED, "embeddinggemma:300m")
        with patch.object(
            models, "request", return_value={"embeddings": [[0, 3, 4] + [0] * 765]}
        ) as request:
            v = models.embed_query("trial")
            self.assertEqual(request.call_args.args[1]["model"], models.EMBED)
            self.assertFalse(request.call_args.args[1]["truncate"])
            np.testing.assert_allclose(v[:3], [0, 0.6, 0.8])
            self.assertEqual(len(v), 768)

    def test_wrong_dimension_and_truncated_batches_fail(self):
        for batch in ([[1] * 1024], [], [[1] * 768] * 2, [[0] * 768], [[float("nan")] * 768]):
            with patch.object(models, "request", return_value={"embeddings": batch}):
                with self.assertRaises(models.ModelError):
                    models.embed(["one"])

    def test_batch_boundaries_preserve_page_offsets(self):
        chunks = [(i // 5 + 1, str(i)) for i in range(35)]
        calls = []
        with patch.object(models, "embed", side_effect=vectors):
            rows = list(
                library.vector_rows("d", "Study", chunks, lambda n, m: calls.append((n, m)))
            )
        self.assertEqual([(page, text) for _, _, page, text, _ in rows], chunks)
        self.assertEqual([r[1] for r in rows], list(range(1, 36)))
        self.assertEqual(calls, [(16, 35), (32, 35), (35, 35)])


class ThinkingTests(unittest.TestCase):
    def test_only_synthesis_thinks_and_measurements_are_local(self):
        result = {
            "message": {"content": '{"ok":true}', "thinking": "private scratch text"},
            "prompt_eval_count": 450,
            "eval_count": 270,
            "done_reason": "stop",
        }
        with (
            patch.object(models, "THINK", True),
            patch.object(
                models,
                "request",
                side_effect=[
                    result,
                    {"message": {"content": "{}"}, "prompt_eval_count": 650, "eval_count": 13},
                ],
            ) as send,
            models.measure() as stats,
        ):
            answer = models.generate("write", "input", {}, budget=650, reason=True)
            with models.measure() as separate:
                models.generate("rank", "input", {})
            writing, ranking = (call.args[1] for call in send.call_args_list)
        self.assertEqual(answer, {"ok": True})
        self.assertNotIn("private", repr(stats))
        self.assertIsNone(models._usage.get())
        self.assertTrue(writing["think"])
        self.assertGreater(writing["options"]["num_predict"], 650)
        self.assertEqual(writing["options"]["num_ctx"], models.CONTEXT)
        self.assertFalse(ranking["think"])
        self.assertEqual(stats["thinking_calls"], 1)
        self.assertEqual(stats["max_prompt"], 450)
        self.assertEqual(stats["max_total"], 720)
        self.assertEqual(separate["thinking_calls"], 0)
        self.assertEqual(separate["max_prompt"], 650)

    def test_retry_after_cutoff_never_uses_partial_json_or_disables_thinking(self):
        attempts = []

        def serve(path, payload, timeout):
            attempts.append((payload["think"], payload["options"]["seed"]))
            return {
                "message": {
                    "content": '{"truncated":true}' if len(attempts) == 1 else '{"ok":true}'
                },
                "done_reason": "length" if len(attempts) == 1 else "stop",
            }

        with (
            patch.object(models, "THINK", True),
            patch.object(models, "request", side_effect=serve),
            models.measure() as stats,
        ):
            self.assertEqual(models.generate("sys", "prompt", {}, reason=True), {"ok": True})
        self.assertEqual(stats["truncated"], 1)
        self.assertEqual(len(attempts), 2)
        self.assertTrue(all(v[0] for v in attempts))
        self.assertNotEqual(attempts[0][1], attempts[1][1])

    def test_incomplete_answer_cannot_escape_and_retries_are_bounded(self):
        with (
            patch.object(models, "THINK", True),
            patch.object(
                models,
                "request",
                return_value={
                    "message": {"content": "", "thinking": "confidential"},
                    "done_reason": "length",
                },
            ) as call,
            self.assertRaises(models.ModelError) as fault,
        ):
            models.generate("write", "input", {}, reason=True)
        self.assertEqual(call.call_count, 2)
        self.assertNotIn("confidential", str(fault.exception))

    def test_older_model_does_not_get_unsupported_reasoning_switch(self):
        with (
            patch.object(models, "THINK", False),
            patch.object(models, "request", return_value={"message": {"content": "{}"}}) as call,
        ):
            models.generate("write", "input", {}, budget=580, reason=True)
        args = call.call_args.args[1]
        self.assertNotIn("think", args)
        self.assertEqual(args["options"]["num_predict"], 580)


class MigrationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        clone = patch.object(library, "DB", Path(tmp.name) / "test.sqlite")
        clone.start()
        self.addCleanup(clone.stop)
        library.initialize()
        with patch.object(models, "embed", side_effect=vectors):
            self.keys = [
                library.index_document(
                    ("Контрольный документ " + str(n)).encode(), f"file-{n}.txt"
                )[0]
                for n in range(2)
            ]
        with library.connection() as conn:
            conn.execute("UPDATE docs SET stamp=?", ("legacy/" + library.INDEX_VERSION,))
            conn.execute("UPDATE chunks SET vector=?", (b"old",))
            conn.execute(
                "UPDATE docs SET title='Article',arxiv='1234.56789v3',authors='Example',year=2020 WHERE key=?",
                (self.keys[0],),
            )

    def test_resume_reuses_stored_text_and_preserves_metadata(self):
        self.assertEqual(library.listing(), [])
        before = [tuple(library.content(k)) for k in self.keys]
        with (
            patch.object(library, "parse", side_effect=AssertionError),
            patch.object(
                models, "embed", side_effect=[vectors([0]), models.ModelError("interrupted")]
            ) as embed,
        ):
            with self.assertRaises(models.ModelError):
                library.migrate_embeddings(lambda _: None)
            self.assertIn("title: Article | text: ", embed.call_args_list[0].args[0][0])
        self.assertEqual([r["key"] for r in library.listing()], [self.keys[0]])
        with library.connection() as conn:
            self.assertEqual(
                conn.execute("SELECT vector FROM chunks WHERE doc=?", (self.keys[1],)).fetchone()[
                    0
                ],
                b"old",
            )
        with patch.object(models, "embed", side_effect=vectors) as embed:
            library.migrate_embeddings(lambda _: None)
            library.migrate_embeddings(lambda _: None)
            self.assertEqual(embed.call_count, 1)
        self.assertEqual([tuple(library.content(k)) for k in self.keys], before)
        self.assertEqual(library.listing()[0]["arxiv"], "1234.56789v3")
        self.assertEqual(library.listing()[0]["authors"], "Example")
        self.assertEqual(
            [len(h["vector"]) for h in library.passages(with_vectors=True)], [3072, 3072]
        )

    def test_non_contiguous_offsets_rollback_stamp(self):
        with library.connection() as conn:
            conn.execute("UPDATE chunks SET n=5 WHERE doc=?", (self.keys[0],))
        with patch.object(models, "embed", side_effect=vectors):
            with self.assertRaises(library.DocumentError):
                library.migrate_embeddings(lambda _: None)
        self.assertEqual(library.listing(), [])

    def test_unknown_text_format_needs_a_full_reparse(self):
        with library.connection() as conn:
            conn.execute("UPDATE docs SET stamp='legacy/pre-chunking'")
        with patch.object(models, "embed") as embed:
            library.migrate_embeddings(lambda _: None)
            embed.assert_not_called()
        self.assertEqual(library.passages(), [])
