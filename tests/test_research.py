"""Deterministic tests for the multi-paper flow. Does not open network connections."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import numpy as np

from paperlens import (
    advisor,
    answers,
    arxiv,
    evidence,
    library,
    models,
    planner,
    retrieval,
    vectors,
)
from paperlens.server import create_app
from paperlens.settings import CATALOG


def row(name, n=1, text="Here we evaluate training setups.", key=None, identifier="2305.14283v2"):
    return {
        "doc": key or name,
        "short": name,
        "arxiv": identifier,
        "terms": "[]",
        "title": name,
        "text": text,
        "n": n,
        "builtin": int(bool(identifier)),
        "filename": name + ".pdf",
        "page": n,
        "authors": "Example",
        "year": 2023,
        "vector": np.asarray([0.8, 0.6], dtype="<f4").tobytes(),
    }


def mock_qdrant(rows):
    # All rows in these lexical/selection tests use the same normalized embedding.
    mock = Mock()
    ids = [vectors.point_id(r["doc"], r["n"], r["title"], r["builtin"]) for r in rows]
    mock.search.side_effect = lambda v, scope, extra: [dict.fromkeys(ids, 1.0) for _ in v]
    return patch.object(vectors, "store", return_value=mock)


class PlanTests(unittest.TestCase):
    def tearDown(self):
        planner.plan.cache_clear()

    def test_choice_and_follow_up(self):
        with patch.object(
            models,
            "generate",
            return_value={
                "intent": "advice",
                "keywords": [None, "GPU", "GPU"],
                "queries": ["GPU memory", "GPU memory with optimizers", "extra"],
            },
        ) as fake:
            p = planner.plan("А если на 12 ГБ?", "Какой оптимизатор мне лучше использовать?")
            self.assertEqual(p.intent, "advice")
            self.assertEqual(len(p.queries), 2)
            self.assertEqual(p.keywords, ("GPU",))
            self.assertIn("оптимизатор", json.loads(fake.call_args.args[1])["previous_question"])

    def test_recommendations_have_fallback(self):
        with patch.object(models, "generate", side_effect=models.ModelError("bad output")):
            p = planner.plan("какой оптимизатор мне лучше использовать для диффузионки")
            self.assertEqual(p.intent, "advice")
            self.assertEqual(p.queries, ())

    def test_exact_versioned_url_only(self):
        self.assertEqual(retrieval.arxiv_url("2212.09748v2"), "https://arxiv.org/abs/2212.09748v2")
        for value in ("2212.09748", None, "file:///example", "2212.09748v2/other"):
            self.assertIsNone(retrieval.arxiv_url(value))

    def test_longest_overlapping_method_name(self):
        names = ["RAG", "LoRA", "LoRA+", "LCM-LoRA", "QLoRA", "LCM", "Self-RAG"]
        docs = {x: row(x) for x in names}
        self.assertEqual(retrieval.targets("LoRA+ и LoRA", docs)[0], ["LoRA", "LoRA+"])
        self.assertEqual(retrieval.targets("Self-RAG", docs)[0], ["Self-RAG"])
        self.assertEqual(retrieval.targets("LCM-LoRA", docs)[0], ["LCM-LoRA"])
        self.assertEqual(retrieval.targets("QLoRA", docs)[0], ["QLoRA"])

    def test_sparse_ranking(self):
        sparse = retrieval.LexicalIndex(
            [
                row("A", text="denoising image image"),
                row("B", text="denoising image"),
                row("C", text="translation"),
            ]
        )
        s = sparse.score({"image", "absent"})
        self.assertGreater(s[0], s[1])
        self.assertGreater(s[1], s[2])
        self.assertEqual(s[2], 0.0)

    def test_survey_uses_independent_mentions_to_find_original_work(self):
        rows = [
            row("Other", text="A different approach."),
            row("MethodZ", text="Our technique."),
            row("StudyA", text="We compare MethodZ to other techniques."),
            row("StudyB", text="We build on MethodZ and evaluate it."),
        ]
        idx = retrieval.Index(rows)
        result = {"mode": "overview", "sources": rows[2:]}
        matches = idx.catalogue(result, None)
        self.assertIn("MethodZ", [m["short"] for m in matches])
        restricted = idx.catalogue(result, {"StudyA", "StudyB"})
        self.assertNotIn("MethodZ", [m["short"] for m in restricted])
        self.assertNotIn(
            "MethodZ", [m["short"] for m in idx.catalogue({**result, "mode": "advice"}, None)]
        )

    def test_second_round_obeys_scope(self):
        rows = [row(name, i) for name in ("Doc A", "Doc B", "Doc C") for i in range(1, 5)]
        idx = retrieval.Index(rows)
        proposal = planner.Plan("advice", "training", queries=("comparisons", "setup"))
        with (
            mock_qdrant(rows),
            patch.object(retrieval, "plan", return_value=proposal),
            patch.object(
                models, "embed_queries", side_effect=lambda q: np.array([[0.8, 0.6]] * len(q))
            ),
        ):
            selected = {"Doc A", "Doc C"}
            initial = idx.retrieve("Как обучить?", selected, limit=3)
            seen = {(h["doc"], h["n"]) for h in initial["sources"]}
            more = idx.refine("training details", selected, [], seen)
            self.assertTrue(more)
            self.assertTrue({h["doc"] for h in initial["sources"] + more} <= selected)
            self.assertFalse(seen.intersection((h["doc"], h["n"]) for h in more))

    def test_advice_evidence_filters_and_provenance(self):
        hit = dict(
            row("Study", text="We use a batch size of 256 with learning rate 1 × 10−4."), id=1
        )
        lookup, _ = answers.evidence_table([hit])
        for answer, ok in [
            ("Начни с батча 256 и шага 1e-4.", True),
            ("В статье использовали скорость обучения 0,0001.", True),
            ("Рекомендуется батч 512.", False),
            ("Посмотри на https://example.invalid", False),
        ]:
            data = {"claims": [{"role": "setup", "text": answer, "evidence": 1}]}
            out = answers.verify(data, lookup, advice=True)
            self.assertEqual(bool(out), ok)
            if out:
                self.assertEqual(out[0]["quote"], hit["text"])

    def test_invalid_passages_are_not_created(self):
        idx = Mock()
        hits = [dict(row("Study", n=i), id=i) for i in range(1, 6)]
        result = {"sources": hits, "named": []}
        from paperlens import reranker

        ranking = reranker.select({"order": [True, -3, 900]}, hits, [], 7)
        self.assertEqual(ranking.order, [])
        chosen = advisor.expand(idx, "проверка", result, None, ranking.hits, ranking.query)
        self.assertTrue(chosen)
        self.assertTrue(all(h in hits for h in chosen))
        idx.refine.assert_not_called()


class AutomaticSearchTests(unittest.TestCase):
    def tearDown(self):
        planner.plan.cache_clear()

    def test_language_background_does_not_turn_visual_result_into_text_result(self):
        rows = [
            row(
                "A",
                text="Our vision system borrows the idea from language processing. "
                "We evaluate image synthesis with FID.",
            ),
            row("B", text="We test language models on text generation."),
            row("C", text="For images we report FID and for language models perplexity."),
        ]
        idx = retrieval.Index(rows)
        self.assertEqual(idx.scope("text diffusion", {"A", "B", "C"}), {"B", "C"})
        self.assertEqual(idx.scope("image generation", {"A", "B", "C"}), {"A", "C"})
        self.assertFalse(idx.scope("diffusion models", {"A", "B", "C"}))

    def test_api_always_searches_the_whole_index(self):
        client = create_app().test_client()
        with patch.object(answers, "respond", return_value={"documents": 42}) as respond:
            r = client.post(
                "/api/ask",
                headers={"X-PaperLens": "1"},
                json={"question": "Что выбрать?", "selected": ["stale"]},
            )
            self.assertEqual(r.json["documents"], 42)
            self.assertEqual(respond.call_args.args, ("Что выбрать?",))
            self.assertNotIn("selected", respond.call_args.kwargs)

    def test_independent_question_drops_old_context(self):
        idx = retrieval.Index([row("Old"), row("New")])
        with (
            mock_qdrant(idx.rows),
            patch.object(
                models,
                "generate",
                return_value={"continuation": False, "intent": "fact", "domain": "language models"},
            ),
            patch.object(models, "embed_queries", return_value=np.array([[0.8, 0.6]])) as embed,
        ):
            r = idx.retrieve("Что такое New?", previous="Какой Old лучше?")
            self.assertEqual(r["named"], ["New"])
            self.assertEqual(r["mode"], "fact")
            self.assertEqual(r["previous"], "")
            self.assertEqual(embed.call_args.args[0], ["Что такое New?"])

    def test_explicit_follow_up_retains_subject(self):
        with patch.object(
            models,
            "generate",
            return_value={"continuation": True, "intent": "fact", "domain": "video"},
        ) as gen:
            plan = planner.plan(
                "А его как запустить?", "Что выбрать для видео?", "Пример из статьи."
            )
        self.assertEqual(plan.intent, "advice")
        self.assertEqual(json.loads(gen.call_args.args[1])["previous_terms"], "Пример из статьи.")

    def test_benchmark_is_not_generalized_past_dataset(self):
        src = {"quote": "Method A is a strong default on Sample42 or Corpus-7."}
        with patch.object(
            models, "generate", return_value={"text": "Метод A хорош на Sample42."}
        ) as gen:
            old = "Лучший вариант для всех данных."
            self.assertEqual(advisor.narrow_claim("Метод?", src, old), "Метод A хорош на Sample42.")
            self.assertEqual(advisor.narrow_claim("Метод?", src, "На Corpus-7."), "На Corpus-7.")
            self.assertEqual(gen.call_count, 1)

    def test_qualified_variant_does_not_transfer_to_baseline(self):
        quote = "Across runs, Periodic Row-wise Sample improves the score."
        text = "Лучший результат у Sample."
        self.assertIn("Periodic Row-wise Sample", evidence.preserve_variant(text, quote))
        self.assertEqual(
            evidence.preserve_variant(text, quote + " We also evaluated Sample."), text
        )

    def test_mixed_study_setup_keeps_user_modality(self):
        hit = row("X", text="Language models were trained using the same parameters.")
        self.assertFalse(evidence.applicable("setup", "image generation", hit, 0, 40))
        self.assertTrue(evidence.applicable("setup", "language modeling", hit, 0, 40))

    def test_dataset_qualifier_stays_with_a_training_run(self):
        scope = "We train on the ExampleSet dataset. We initialize the final layer. "
        hit = dict(row("A", text=scope + "We train all models with AdamW."), id=1)
        other = dict(
            row("B", text="On a different corpus, another optimizer outperforms AdamW."), id=2
        )
        q = "Какой оптимизатор взять для A на ExampleSet?"
        lookup, groups = answers.evidence_table([hit, other])
        with patch.object(models, "generate", return_value={"choice": 3, "alternative": 4}):
            selected = advisor.select(q, groups, lookup, named=["A"])
        self.assertEqual(selected, {"choice": 3})
        self.assertEqual(lookup[3][1:], (0, len(hit["text"])))
        self.assertIn(
            "сравнения", advisor.limitation(q, [{"role": "choice", "quote": hit["text"]}])
        )
        self.assertFalse(advisor.requested_datasets("В чём разница?", scope))
        self.assertFalse(advisor.requested_datasets("ExampleSet-C", scope))

    def test_dataset_specific_settings_require_a_verified_nearby_experiment(self):
        hit = dict(row("AX", text="We train AX on the SmallSet dataset with AdamW."), id=1)
        hit["title"] = "Architecture X"
        run = dict(row("AX", n=2, text="We use a batch size of 64."), id=2)
        run["title"] = hit["title"]

        def check(first, second):
            claims = [
                {
                    "source": i,
                    "role": role,
                    "quote": h["text"],
                    "text": h["text"],
                    "start": 0,
                    "end": len(h["text"]),
                }
                for i, (h, role) in enumerate([(hit, "choice"), (run, "setup")], 1)
            ]
            result = dict(mode="advice", claims=claims, sources=[hit, run], reviewed=[1, 2])
            replies = [{"supported": first}, {"supported": second}]
            with patch.object(models, "generate", side_effect=replies) as judge:
                answers.check("Какой оптимизатор взять для AX на SmallSet?", result)
            groups = [json.loads(c.args[1])["pairs"] for c in judge.call_args_list]
            self.assertEqual(
                [[p["quote"] for p in g] for g in groups], [[hit["text"]], [run["text"]]]
            )
            return [c["role"] for c in result["claims"]]

        self.assertEqual(check([1], [2]), ["choice", "setup"])
        self.assertEqual(check([], [1, 2]), [])
        self.assertEqual(check([1, 2], []), ["choice"])
        run["n"] = 20
        self.assertEqual(check([1], [2]), ["choice"])
        run.update(n=2, doc="other")
        self.assertEqual(check([1], [2]), ["choice"])

    def test_comparison_does_not_inherit_the_task_of_the_previous_sentence(self):
        intro = "We also trained an image generator. "
        result = "In the text experiment, method B improves perplexity by 4 points."
        hit = row("X", text=intro + result)
        span = (hit, len(intro), len(hit["text"]))
        self.assertFalse(evidence.applicable("alternative", "image generation", *span))
        self.assertTrue(evidence.applicable("alternative", "text diffusion", *span))

    def test_broken_math_escape_is_rejected(self):
        hit = dict(row("Memory", text="The key updates the state."), id=1)
        lookup = {1: (hit, 0, len(hit["text"]))}
        for broken in ("\top", "\beta", "\frac"):
            raw = {"claims": [{"text": "Состояние обновляется как k^" + broken, "evidence": 1}]}
            self.assertEqual(answers.verify(raw, lookup), [])
        valid = {"claims": [{"text": "Ключ обновляет состояние.", "evidence": 1}]}
        self.assertEqual(len(answers.verify(valid, lookup)), 1)

    def test_scientific_notation_keeps_the_cited_sign(self):
        quote = "A fixed learning rate of 1 × 10−4 was used."
        for model_output in ("1 × 10⁴", "10⁻⁴", "1×10⁻´4", "1e-4", "1e4"):
            self.assertEqual(evidence.normalize_notation(model_output, quote), "1e-4")
        self.assertEqual(evidence.normalize_notation("1e-7", quote), "")
        self.assertEqual(evidence.normalize_notation("10⁻⁵", "Batch size 256."), "")
        self.assertEqual(evidence.normalize_notation("3e-4", "3.0 × 10−5"), "")
        self.assertEqual(evidence.normalize_notation("256", quote), "256")

    def test_exponents_and_memory_boundaries(self):
        for power in ("1 × 10−4", "1×10⁻⁴", "1 × 10⁻´4"):
            self.assertEqual(evidence.normalize_notation(power), "1e-4")
        self.assertTrue(evidence.numbers("1e-4") <= evidence.numbers("1 × 10⁻⁴"))
        claims = [{"quote": "It uses a 24 GB GPU and a batch of 12."}]
        self.assertIn("12 ГБ", evidence.memory_note("А на 12 ГБ?", claims))
        self.assertEqual(evidence.memory_note("А на 24 ГБ?", claims), "")
        self.assertEqual(evidence.memory_note("А в 12 шагов?", claims), "")

    def test_original_and_direct_comparison_resolved_from_model(self):
        docs = {101: row("XYZ"), 102: row("XYZ Tuning"), 103: row("Survey")}
        reading = {"example_paper": 102, "contrast_paper": 103, "application": "Example (XYZ)"}
        fixed = advisor.match_application(reading, docs, {"sources": []})
        self.assertEqual((fixed["example_paper"], fixed["contrast_paper"]), (101, 102))

    def test_pair_hints_need_a_whole_model_name_and_a_retrieved_comparison(self):
        docs = {101: row("XYZ"), 102: row("XYZ Tuning"), 103: row("XYZ2")}
        result = {"sources": []}
        self.assertEqual(advisor.related_experiments(docs, result), [])
        result["sources"] = [
            dict(docs[103], text="A benchmark of this model."),
            dict(docs[102], text="We study training."),
            dict(docs[102], text="Comparison against baseline."),
            dict(row("XYZ Other"), text="A comparison outside the shortlist."),
        ]
        self.assertEqual(
            advisor.related_experiments(docs, result),
            [
                {"model": "XYZ", "original": 101, "comparison": 102},
            ],
        )
        self.assertEqual(advisor.related_experiments({102: docs[102]}, result), [])

    def test_decision_is_checked_even_if_the_fact_is_supported(self):
        hit = dict(row("A", text="Adapter X improves on adapter Y."), id=1)
        claim = {
            "role": "choice",
            "source": 1,
            "text": "Возьми адаптер X.",
            "start": 0,
            "end": len(hit["text"]),
            "quote": hit["text"],
        }
        result = dict(mode="advice", claims=[claim], sources=[hit], reviewed=[1])
        with patch.object(models, "generate", return_value={"supported": []}) as model:
            answers.check("Какой оптимизатор выбрать?", result)
        self.assertIn("actual decision", model.call_args.args[0])
        self.assertEqual(json.loads(model.call_args.args[1])["pairs"][0]["role"], "choice")
        self.assertEqual(result["claims"], [])

    def test_adapter_benchmark_is_not_an_optimizer_comparison(self):
        hits = [
            dict(row("A", text="On ModelX, AdapterB improves on AdapterA."), id=1),
            dict(
                row(
                    "B",
                    text="We train AdapterA on ModelX using the AdamW optimizer with a learning rate of 5e-5.",
                ),
                id=2,
            ),
        ]
        question = "Какой оптимизатор взять для ModelX с AdapterA на одной видеокарте?"
        lookup, groups = answers.evidence_table(hits)
        names = ["ModelX", "AdapterA"]
        with patch.object(
            models, "generate", return_value={"choice": 1, "setup": 2, "alternative": 1}
        ):
            selected = advisor.select(question, groups, lookup, named=names)
        self.assertEqual(selected, {"setup": 2})
        note = advisor.limitation(question, [{"role": "setup", "quote": hits[1]["text"]}])
        self.assertIn("нельзя выбрать", note)
        self.assertIn("Расход видеопамяти", note)
        self.assertFalse(
            advisor.limitation(question, [{"role": "choice", "quote": hits[1]["text"]}])
        )

    def test_prefer_declared_default_with_measured_results(self):
        snippets = [
            "It is a reasonable default.",
            "It is a reasonable default on ABC-32, where no other method beats it.",
        ]
        lookup, groups = answers.evidence_table(
            [dict(row("A", n=i, text=s), id=i) for i, s in enumerate(snippets, 1)]
        )
        with patch.object(models, "generate", return_value={"choice": 2}) as model:
            advisor.select("Метод?", groups, lookup)
        self.assertEqual(json.loads(model.call_args.args[1])["eligible"]["choice"], [2])

    def test_editing_never_exposes_unrelated_experiments(self):
        sources = {
            "choice": {"paper": "A", "title": "First", "quote": "Test protocol AAA"},
            "setup": {"paper": "B", "title": "Second", "quote": "Test protocol BBB"},
        }
        draft = {"choice": "Выбери A.", "setup": "Настройки B."}
        with patch.object(
            models,
            "generate",
            side_effect=[{"action": "keep"}, {"action": "correct", "text": "Пример B."}],
        ) as check:
            out = advisor.edit("Как обучать?", draft, sources)
        self.assertEqual(out["choice"], draft["choice"])
        self.assertEqual(out["setup"], "Пример B.")
        self.assertNotIn("BBB", check.call_args_list[0].args[1])
        self.assertNotIn("AAA", check.call_args_list[1].args[1])

    def test_named_fact_prompt_only_contains_primary_source(self):
        chosen = dict(row("Test"), id=2)
        other = dict(row("Different"), id=1)
        with patch.object(models, "generate", return_value={"claims": []}) as gen:
            _, lookup = answers.generate("Что такое Test?", [other, chosen], ["Test"])
        self.assertNotIn("Different", gen.call_args.args[1])
        self.assertIn(chosen["arxiv"], gen.call_args.args[1])
        self.assertEqual(lookup[1][0]["id"], 2)

    def test_design_questions_can_use_several_independent_sentences(self):
        for question, limit in [
            ("Как устроена архитектура модели Test?", 3),
            ("How does Test work?", 3),
            ("Сколько слоёв в Test?", 1),
            ("В чём различие двух режимов Test?", 2),
        ]:
            with self.subTest(question=question), patch.object(models, "generate") as gen:
                answers.generate(question, [dict(row("Test"), id=1)], ["Test"])
                schema = gen.call_args.args[2]
                self.assertEqual(schema["properties"]["claims"]["maxItems"], limit)
                self.assertTrue(gen.call_args.kwargs["reason"])

    def test_eligibility_rejects_spurious_ids(self):
        a = dict(row("A"), id=1)
        b = dict(row("B", text="We used a batch size of 72."), id=2)
        lookup, groups = answers.evidence_table([a, b])
        with patch.object(models, "generate", return_value={"choice": 9999, "setup": 1}):
            picked = advisor.select("Пример", groups, lookup, [{"purpose": "recipe", "paper": "B"}])
        self.assertEqual(picked, {})


class ImportTests(unittest.TestCase):
    xml = b"""<feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <id>http://arxiv.org/abs/2212.09748v2</id><title>Example Model</title>
          <published>2022-12-01T00:00:00Z</published><author><name>Test Author</name></author>
          </entry></feed>"""

    def test_only_ids_and_arxiv_links(self):
        for ref in [
            "2212.09748v2",
            "arXiv:2212.09748v2",
            "https://arxiv.org/abs/2212.09748v2",
            "https://arxiv.org/pdf/2212.09748v2.pdf#page=5",
        ]:
            self.assertEqual(arxiv.identifier(ref), "2212.09748v2")
        for ref in [
            None,
            False,
            "https://example.invalid/2212.09748v2",
            "https://arxiv.org.evil/abs/2212.09748",
            "../2212.09748",
            "ftp://arxiv.org/abs/2212.09748",
            "2212.09748;id",
            "2212.09748v2?x=y",
        ]:
            with self.assertRaises(ValueError):
                arxiv.identifier(ref)

    def test_version_match(self):
        self.assertEqual(arxiv.parse_entry(self.xml, "2212.09748")["version"], 2)
        with self.assertRaises(ValueError):
            arxiv.parse_entry(self.xml, "2212.09748v1")
        with self.assertRaises(ValueError):
            arxiv.parse_entry(self.xml, "2212.00001")

    def test_cached_reference_stays_offline(self):
        with (
            patch.object(
                library, "listing", return_value=[{"key": "abc", "arxiv": "2212.09748v2"}]
            ),
            patch.object(arxiv, "read") as remote,
        ):
            self.assertEqual(arxiv.import_paper("2212.09748v2"), ("abc", False))
            remote.assert_not_called()

    def test_personal_import_removable(self):
        pdf = b"%PDF-1.6 test %%EOF"
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(library, "DB", Path(tmp) / "db"),
            patch.object(arxiv, "read", side_effect=[self.xml, pdf]),
            patch.object(library, "parse", return_value=(1, [(1, "Example test passage.")])),
            patch.object(models, "embed", return_value=np.array([[1.0, 0.0]], dtype=np.float32)),
        ):
            library.initialize()
            key, created = arxiv.import_paper("2212.09748")
            self.assertTrue(created)
            self.assertEqual(key, hashlib.sha256(pdf).hexdigest())
            self.assertEqual(library.listing()[0]["arxiv"], "2212.09748v2")
            self.assertTrue(library.remove(key))

    def test_model_release_is_scoped(self):
        with patch.object(
            models,
            "request",
            side_effect=[{"models": [{"name": "another:model"}, {"name": models.CHAT}]}, {}],
        ) as fake:
            self.assertEqual(models.unload(), [models.CHAT])
        self.assertEqual(fake.call_count, 2)
        self.assertEqual(fake.call_args.args[1]["keep_alive"], 0)

    def test_progress_and_unload_have_no_payload_leak(self):
        client = create_app().test_client()
        self.assertEqual(client.get("/api/progress/not-known").json, {"step": ""})
        self.assertEqual(client.post("/api/unload").status_code, 403)
        with patch.object(arxiv, "read") as remote:
            res = client.post(
                "/api/arxiv", headers={"X-PaperLens": "1"}, json={"reference": "http://127.0.0.1/"}
            )
            self.assertEqual(res.status_code, 400)
            remote.assert_not_called()

    def test_starter_collection_still_resolves_in_the_full_catalog(self):
        from fetch_papers import STARTER

        self.assertEqual(len(STARTER), 32)
        self.assertTrue(STARTER <= {p["short"] for p in CATALOG})
        self.assertTrue(
            {"Linear Transformer", "Performer", "AdamW", "DiT", "Gated DeltaNet"} <= STARTER
        )

    def test_unique_and_pinned_catalog(self):
        for field in ("short", "sha256", "id"):
            self.assertEqual(len({str(p[field]).casefold() for p in CATALOG}), len(CATALOG))
        for p in CATALOG:
            self.assertRegex(p["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(p["version"], 0)
            self.assertEqual(arxiv.identifier(p["id"]), p["id"])


if __name__ == "__main__":
    unittest.main()
