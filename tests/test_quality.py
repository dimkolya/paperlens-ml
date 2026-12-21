"""Regression checks for answers and for updates to a running collection."""

import unittest
from unittest.mock import patch

import numpy as np

from paperlens import answers, evidence, library, models, retrieval, server

from .test_research import mock_qdrant, row


class IndexUpdateTests(unittest.TestCase):
    def setUp(self):
        retrieval.invalidate()
        self.addCleanup(retrieval.invalidate)

    def test_append_matches_full_rebuild(self):
        def papers():
            return [row("P", 1, "Red green blue."), row("P", 2, "Red train."), row("Q", 1, "Blue.")]

        def personal():
            return [row("File", 1, "Green green. Personal red.", identifier=None)]

        base = retrieval.Index(papers())
        updated = retrieval.Index(personal(), base)
        rebuilt = retrieval.Index(papers() + personal())
        self.assertEqual(updated.point_ids, rebuilt.point_ids)
        self.assertEqual(updated.by_id, rebuilt.by_id)
        self.assertIs(base.lexical.layers[0], updated.lexical.layers[0])
        self.assertNotIn("File", base.documents)
        self.assertEqual(updated.ranges, rebuilt.ranges)
        for query in [{"green"}, {"red", "blue", "personal"}, {"train"}, {"absent"}]:
            np.testing.assert_allclose(updated.lexical.score(query), rebuilt.lexical.score(query))
        with (
            mock_qdrant(rebuilt.rows),
            patch.object(models, "embed_queries", return_value=np.array([[0.8, 0.6]])),
            patch.object(retrieval, "plan", return_value=retrieval.Plan()),
        ):

            def compare(index):
                return index.retrieve("Red green")["sources"]

            self.assertEqual(compare(updated), compare(rebuilt))

    def test_update_does_not_reload_catalogue(self):
        docs = [row("Paper")]

        def snapshot(*, builtin):
            return [dict(d) for d in docs if d["builtin"] == int(builtin)]

        with patch.object(library, "passages", side_effect=snapshot) as load:
            original = retrieval.current_index()
            docs.append(row("Mine", identifier=None))
            retrieval.invalidate(uploads_only=True)
            self.assertIn("Mine", retrieval.current_index().documents)
            self.assertIs(retrieval.current_index(builtin_only=True), original)
            docs.pop()
            retrieval.invalidate(uploads_only=True)
            self.assertIs(retrieval.current_index(), original)
            self.assertEqual(sum(call.kwargs["builtin"] for call in load.call_args_list), 1)

    def test_personal_only(self):
        with patch.object(library, "passages", side_effect=[[], [row("Mine", identifier=None)]]):
            self.assertEqual(list(retrieval.current_index().documents), ["Mine"])
            with self.assertRaises(ValueError):
                retrieval.current_index(builtin_only=True)

    def test_second_operation_returns_busy_without_losing_lock(self):
        client = server.create_app().test_client()
        with server.MODEL_LOCK:
            for endpoint in ("ask", "unload", "arxiv", "files"):
                r = client.post("/api/" + endpoint, headers={"X-PaperLens": "1"}, json={})
                self.assertEqual(r.status_code, 409)
        with patch.object(models, "unload", return_value=[]):
            self.assertEqual(
                client.post("/api/unload", headers={"X-PaperLens": "1"}).status_code, 200
            )

    def test_release_after_model_error(self):
        client = server.create_app().test_client()
        data = {"ticket": "test", "question": "Зачем нужен поиск?"}
        with patch.object(answers, "respond", side_effect=models.ModelError("offline")):
            r = client.post("/api/ask", headers={"X-PaperLens": "1"}, json=data)
            self.assertEqual(r.status_code, 503)
        self.assertFalse(server.MODEL_LOCK.locked())
        self.assertEqual(client.get("/api/progress/test").json, {"step": ""})


class CitationTests(unittest.TestCase):
    def test_values_must_come_from_the_selected_sentence(self):
        hit = dict(
            row("Study", text="Our base batch size is 32. We compare to a model using 64."), id=1
        )
        lookup, _ = answers.evidence_table([hit])
        for mode in (False, True):
            for batch in (32, 64):
                data = {
                    "claims": [{"evidence": 1, "text": f"Размер батча {batch}", "role": "setup"}]
                }
                out = answers.verify(data, lookup, advice=mode)
                self.assertEqual(bool(out), batch == 32)
                if out:
                    self.assertEqual(out[0]["text"], "Размер батча 32.")

    def test_resources_are_not_interchangeable(self):
        self.assertFalse(evidence.supported("Нужно 48 ГБ.", "We test 48 layers."))
        self.assertFalse(evidence.supported("Ускорение на 12%.", "They tested 12 settings."))
        self.assertTrue(evidence.supported("Расход 10,5 ГБ.", "Memory usage was 10.5 GB."))
        self.assertTrue(
            evidence.supported("Качество выросло на 4,3%.", "A relative gain of 4.3 percent.")
        )

    def test_numeric_tables_cannot_supply_a_recipe(self):
        self.assertTrue(evidence.dense_table("RANK 8 8 8 16 32 64 128 256"))
        self.assertFalse(evidence.dense_table("We train for 100 epochs with a batch size of 256."))

    def test_memory_limit_uses_cited_sentence(self):
        claim = {"quote": "We used a GPU with 48 GB memory."}
        self.assertIn("12 ГБ", evidence.memory_note("На 12 ГБ?", [claim]))
        self.assertEqual("", evidence.memory_note("На 48 ГБ?", [claim]))
        self.assertFalse(evidence.memory_question("Что такое разделение на батчи?"))

    def test_short_answer_keeps_dataset_name(self):
        hit = dict(row("Dataset", text="We evaluate on CIFAR-100."), id=1)
        lookup, _ = answers.evidence_table([hit])
        data = {"claims": [{"evidence": 1, "text": "Набор данных CIFAR-100"}]}
        self.assertEqual(answers.verify(data, lookup)[0]["text"], "Набор данных CIFAR-100.")

    def test_table_citation_stops_before_continuation_of_other_column(self):
        caption = "Model Precision Recall TF-IDF 0.815 0.632 Table 2: Performance (test set)."
        continuation = "the validation split contained other examples."
        text = f"Results. {caption} {continuation}"
        spans = [text[start:end] for start, end in evidence.spans(text)]
        self.assertEqual(spans, ["Results.", caption, continuation])

    def test_limit_is_not_rounded_up(self):
        sentences = {
            1: "Our implementation enables training on a GPU with 12.4 GB of memory.",
            2: "Training fits in 12 GB on a single GPU.",
            3: "A 24 GB card outperforms two 12 GB cards.",
            4: "Memory savings are considerable.",
        }
        limits = evidence.resource_options("А если на 12 ГБ?", sentences)
        for role, options in limits.items():
            with self.subTest(role=role):
                self.assertEqual(options, [2])

    def test_question_about_inference_is_not_about_training(self):
        for text, keep in [
            ("We train on 1000 steps.", False),
            ("We use a 1000 step diffusion schedule.", False),
            ("The largest model requires 4 sampling steps.", True),
        ]:
            with self.subTest(text=text):
                self.assertEqual(
                    evidence.applicable(
                        "setup",
                        "image generation",
                        {"text": text},
                        0,
                        len(text),
                        focus="fast sampling methods",
                    ),
                    keep,
                )

    def test_metric_request_rejects_training_recipe(self):
        text = "During training we used a batch size of 64."
        for focus, keep in [("evaluation metrics", False), ("optimizer selection", True)]:
            self.assertEqual(
                evidence.applicable(
                    "setup", "object detection", {"text": text}, 0, len(text), focus=focus
                ),
                keep,
            )

    def test_multiple_names_must_appear_in_the_same_context(self):
        names = ["XL", "LoRA"]
        phrase = "XL is compatible with LoRA."
        self.assertTrue(evidence.joint_context(names, {"text": phrase}, 0, 10))
        self.assertFalse(
            evidence.joint_context(names, {"text": "XL is compatible with QLoRA."}, 0, 10)
        )
        self.assertFalse(
            evidence.joint_context(names, {"text": "XL model. " + " " * 200 + "LoRA."}, 0, 10)
        )

    def test_identifier_cannot_be_invented_or_truncated(self):
        self.assertTrue(evidence.literal("CIFAR-100.", "Dataset: CIFAR-100."))
        self.assertFalse(evidence.literal("CIFAR-10", "Dataset: CIFAR-100."))
        self.assertFalse(evidence.literal("CIFAR-100", "Sample size 100."))

    def test_negated_comparison_keeps_the_subject(self):
        quote = "No alternative beats it on TestSet."
        self.assertTrue(evidence.supported("Он не уступил другим методам.", quote))
        self.assertFalse(evidence.supported("Ни один другой метод ему не уступил.", quote))
        self.assertTrue(evidence.supported("Ни один другой метод его не превзошёл.", quote))

    def test_proposed_method_is_not_an_experimental_configuration(self):
        text = "We propose a hybrid retrieval method."
        self.assertFalse(evidence.applicable("setup", "retrieval", {"text": text}, 0, len(text)))
        text = "We use an optimizer to tune the trade-off parameter."
        self.assertFalse(evidence.applicable("check", "optimization", {"text": text}, 0, len(text)))

    def test_controlled_factor_is_not_a_cause(self):
        quote = "A is better even without accounting for the slow training of B."
        self.assertFalse(evidence.supported("A лучше из-за медленного обучения B.", quote))
        self.assertTrue(evidence.supported("A лучше даже без учета времени обучения B.", quote))

    def test_hypothesis_is_not_a_certain_explanation(self):
        quote = "All methods had worse FID, likely due to lower diversity."
        self.assertFalse(evidence.supported("FID хуже из-за снижения разнообразия.", quote))
        self.assertTrue(
            evidence.supported("FID хуже, вероятно, из-за снижения разнообразия.", quote)
        )
        self.assertTrue(evidence.supported("FID хуже у всех методов.", quote))

    def test_default_is_not_an_alternative_by_itself(self):
        quote = "X is a robust default but other methods sometimes perform better."
        hit = {"text": quote}
        self.assertTrue(evidence.applicable("choice", "", hit, 0, len(quote)))
        self.assertFalse(evidence.applicable("alternative", "", hit, 0, len(quote)))
