"""Survey routing, primary paper selection and sentence-level attribution, entirely offline."""

import json
import unittest
from unittest.mock import Mock, patch

from paperlens import answers, models, overview, planner, reranker


def passage(i, name, text="This method uses random features.", n=1):
    return dict(id=i, doc=name, short=name, title=name, text=text, n=n, semantic=0.6)


class RoutingTests(unittest.TestCase):
    def tearDown(self):
        planner.plan.cache_clear()

    def test_survey_lead_in_is_normalized_without_changing_method_names(self):
        target = "какие виды LoRA бывают?"
        for text in (target, "Какие виды LoRA бывают?", "**Какие виды LoRA бывают?**"):
            self.assertEqual(planner.search_text(text), target)
        self.assertEqual(
            planner.search_text("What types of MoE exist?"), "what types of MoE exist?"
        )
        for text in ("Какие веса заморожены?", "K-FAC или AdamW?", "**A** и **B**", "****"):
            self.assertEqual(planner.search_text(text), text)

    def test_raw_question_and_active_parent_are_preserved_for_display(self):
        question = "**Какие из них используют гейты?**"
        parent = "Какие виды ML бывают?"
        with patch.object(
            answers, "_respond", return_value={"previous": "какие виды ML бывают?"}
        ) as fn:
            result = answers.respond(question, previous=parent)
        self.assertEqual(fn.call_args.args[0], "Какие из них используют гейты?")
        self.assertEqual(fn.call_args.args[2], "какие виды ML бывают?")
        self.assertEqual((result["question"], result["previous"]), (question, parent))
        with patch.object(answers, "_respond", return_value={"previous": ""}):
            self.assertEqual(answers.respond(question, previous=parent)["previous"], "")

    def test_survey_phrasings_do_not_depend_on_topic(self):
        examples = [
            "какие виды Linear Attention бывают?",
            "Виды линейного внимания",
            "Какие существуют разновидности линейного внимания?",
            "Какие бывают оптимизаторы?",
            "Какие основные способы ускорить диффузию?",
            "What are the main families of sequence mixers?",
            "List the different types of optimizers",
            "Обзор методов позиционного кодирования",
        ]
        for q in examples:
            with (
                self.subTest(q=q),
                patch.object(models, "generate", return_value={"intent": "fact"}),
            ):
                self.assertEqual(planner.plan(q).intent, "overview")

    def test_factual_comparison_and_recommendation_keep_their_own_routes(self):
        for question, intent in [
            ("Какие два метода использовали в эксперименте?", "fact"),
            ("Сколько типов внимания существует?", "fact"),
            ("Какие варианты применили в этой статье?", "fact"),
            ("Чем GLA отличается от DeltaNet?", "compare"),
            ("Какие есть варианты и что лучше выбрать?", "advice"),
        ]:
            with (
                self.subTest(q=question),
                patch.object(
                    models,
                    "generate",
                    return_value={"intent": "compare" if intent == "compare" else "fact"},
                ),
            ):
                self.assertEqual(planner.plan(question).intent, intent)

    def test_a_subset_of_a_previous_survey_still_needs_multiple_sources(self):
        prior = "Какие виды линейного внимания бывают?"
        with patch.object(
            models, "generate", return_value={"intent": "fact", "continuation": True}
        ):
            self.assertEqual(
                planner.plan("А какие из них используют забывание?", prior).intent, "overview"
            )
            self.assertEqual(planner.plan("Как работает второй метод?", prior).intent, "fact")
            self.assertEqual(
                planner.plan("Какие из них лучше выбрать для обучения?", prior).intent, "advice"
            )
        with patch.object(
            models, "generate", return_value={"intent": "fact", "continuation": False}
        ):
            self.assertEqual(planner.plan("Какие из них упомянуты в статье?", prior).intent, "fact")

    def test_failed_plan_still_recognizes_the_question(self):
        with patch.object(models, "generate", side_effect=models.ModelError("offline")):
            self.assertEqual(planner.plan("Какие варианты внимания бывают?").intent, "overview")


class SurveyTests(unittest.TestCase):
    def test_phrase_requires_several_independent_documents(self):
        query = "What are the main types of linear attention mechanisms?"
        documents = [
            passage(i, f"Source {i}", "We examine linear-attention feature maps.")
            for i in range(10)
        ]
        self.assertEqual(overview.topic_phrase(query, documents), "linear attention")
        self.assertEqual(overview.topic_phrase(query, documents[:1] * 9), "")
        self.assertEqual(
            overview.topic_phrase("What types of optimizers are there?", documents), ""
        )
        mixture = [passage(i, str(i), "This is a mixture of experts.") for i in range(6)]
        self.assertEqual(
            overview.topic_phrase("Families of mixture of experts", mixture), "mixture of experts"
        )

    def test_topic_narrowing_with_fallback_for_a_small_collection(self):
        docs = [passage(i, str(i), "Core mechanism in the full paper.") for i in range(8)]
        alternative = passage(91, "alternative", "Achieves the same computational cost.")
        possible = docs + [alternative]
        index = Mock(rows=possible, ranges={d["doc"]: [i] for i, d in enumerate(possible)})
        menu, candidates = overview.topical(index, "core mechanism", possible, possible)
        self.assertEqual(menu, docs)
        self.assertEqual(candidates, docs)
        self.assertEqual(
            overview.topical(index, "other term", possible, possible), (possible, possible)
        )
        small = possible[2:]
        self.assertEqual(overview.topical(index, "core mechanism", small, small), (small, small))

    def test_shortlist_must_come_from_original_scope_and_queries_are_local(self):
        result = {"queries": [], "sources": [passage(1, "A")], "english": "topics"}
        index = Mock()
        index.catalogue.return_value = [passage(1, "A"), passage(2, "B"), passage(3, "C")]
        index.refine.return_value = [passage(4, "A", n=5)]
        searches = [
            {"id": True, "query": "bad"},
            {"id": 0, "query": "out of bounds"},
            {"id": 2, "query": "https://example.invalid"},
            {"id": 1, "query": "  primary   definition  "},
            {"id": 1, "query": "second definition"},
            {"id": 99, "query": "missing"},
        ]
        with patch.object(models, "generate", return_value={"searches": searches}):
            pool = overview.expand(index, "question", result, {"A"}, result["sources"][:])
        self.assertEqual(result["queries"], ["primary definition"])
        self.assertEqual(index.refine.call_count, 1)
        self.assertEqual(pool[1]["id"], 2)
        self.assertEqual(result["found_papers"], 1)
        index.refine.return_value = [passage(4, "C", n=2)]
        with patch.object(
            overview, "choose", return_value=[("C", "unselected"), ("A", "wrong result")]
        ):
            self.assertEqual(overview.expand(index, "q", result, {"A"}, pool), [])
        self.assertEqual(len(result["sources"]), 2)

    def test_survey_rerank_diversifies_before_repeats(self):
        rows = [passage(1, "A"), passage(2, "A", n=2), passage(3, "B")]
        with patch.object(
            models, "generate", return_value={"order": [2, 1, 3], "verdict": "enough"}
        ):
            result = reranker.rank("topics", {"mode": "overview", "named": []}, rows)
        self.assertEqual([h["id"] for h in result.hits], [2, 3, 1])

    def test_survey_reserves_the_abstract_only_for_unranked_works(self):
        rows = [
            passage(1, "A", n=4),
            passage(2, "A"),
            dict(passage(3, "B", n=92), purpose="B"),
            passage(4, "B"),
            *(passage(i, "C", n=i) for i in range(5, 19)),
        ]
        with patch.object(models, "generate", return_value={"order": [1], "verdict": "partial"}):
            result = reranker.rank("topics", {"mode": "overview", "named": []}, rows)
        self.assertEqual([x["id"] for x in result.hits[:2]], [1, 4])
        self.assertEqual(len(result.hits), 14)

    def test_narrow_an_unsupported_detail_without_reusing_the_old_draft(self):
        hits = {
            1: passage(1, "Alpha", "We use memory."),
            2: passage(2, "Beta", "This model is recurrent. We erase old entries."),
        }
        raw = {
            "claims": [
                {"evidence": 1, "text": "Alpha использует память."},
                {"evidence": 2, "text": "Beta стирает всё с периодом 999."},
            ]
        }
        first = {"anchors": [{"row": 1, "first": 1, "last": 1}]}
        cropped = {"sentence": 2, "text": "Beta стирает старые записи."}
        with patch.object(models, "generate", side_effect=[first, cropped]) as model:
            cited, lookup = overview.pin(raw, hits, "Как методы используют память?")
        retry = model.call_args_list[-1].args[1]
        self.assertNotIn("999", retry)
        self.assertNotIn("Alpha", retry)
        claims = answers.verify(cited, lookup, survey=True)
        self.assertEqual(claims[1]["text"], cropped["text"])
        self.assertEqual(claims[1]["quote"], "We erase old entries.")
        for invalid in [True, -1, 0, 3, 1.0, "2", None]:
            with patch.object(models, "generate", return_value=dict(cropped, sentence=invalid)):
                self.assertIsNone(overview.narrow("?", json.loads(retry)))
        with patch.object(models, "generate", side_effect=[first, models.ModelError("timeout")]):
            cited, lookup = overview.pin(raw, hits, "Как методы используют память?")
        self.assertEqual(set(lookup), {1})

    def test_two_paraphrases_of_the_same_sentence_count_once(self):
        h = passage(1, "Example")
        lookup = {i: (h, 0, len(h["text"])) for i in (1, 2)}
        raw = {
            "claims": [
                {"evidence": 1, "text": "Метод берёт случайные признаки."},
                {"evidence": 2, "text": "Используются случайные признаки."},
            ]
        }
        self.assertEqual(len(answers.verify(raw, lookup, survey=True)), 1)

    def test_only_real_continuous_spans_from_own_source(self):
        text = "First sentence. Second one. Third one. Fourth one."
        hits = {41: passage(41, "A", text), 26: passage(26, "B")}
        raw = {
            "claims": [
                {"evidence": 41, "text": "Способ A."},
                {"evidence": 26, "text": "Способ B."},
                {"evidence": -1, "text": "Нет."},
            ]
        }
        spans = {
            "anchors": [
                {"row": True, "first": 1, "last": 1},
                {"row": 1, "first": 1, "last": 4},
                {"row": 1, "first": 2, "last": 3},
                {"row": 1, "first": 1, "last": 1},
                {"row": 2, "first": 2, "last": 3},
                {"row": 3, "first": 1, "last": 1},
            ]
        }
        with patch.object(models, "generate", return_value=spans):
            cited, lookup = overview.pin(raw, hits)
        rows = answers.verify(cited, lookup, survey=True)
        self.assertEqual([r["source"] for r in rows], [41])
        self.assertEqual(rows[0]["quote"], "Second one. Third one.")
        self.assertEqual(text[rows[0]["start"] : rows[0]["end"]], rows[0]["quote"])

    def test_acronym_definition_must_be_contiguous_and_within_three_sentences(self):
        text = "We introduce Example Method (EM). EM erases prior state. Another finding. Last one."
        hit = passage(1, "Study", text)
        raw = {
            "claims": [{"evidence": 1, "text": "Example Method (EM) стирает предыдущее состояние."}]
        }
        for last, first in [(2, 0), (3, 0), (4, text.index("EM erases"))]:
            anchors = {"anchors": [{"row": 1, "first": 2, "last": last}]}
            with patch.object(models, "generate", return_value=anchors):
                _, lookup = overview.pin(raw, {1: hit})
            self.assertEqual(lookup[1][1], first)

    def test_follow_up_only_edits_quotes_that_identify_the_selected_method(self):
        hit = dict(passage(1, "Example Method", "EM uses a recurrent state."), arxiv="x")
        related = dict(passage(2, "Beta", "Beta-2 uses a different rule."), arxiv="y")
        lookup = {1: (hit, 0, len(hit["text"])), 2: (related, 0, len(related["text"]))}
        draft = {
            "claims": [{"evidence": 1, "text": "Память."}, {"evidence": 2, "text": "Сравнение."}]
        }
        rewritten = {
            "items": [
                {"id": True, "text": "Подмена."},
                {"id": 2, "text": "Beta использует другое правило."},
                {"id": 3, "text": "Неизвестный номер."},
                {"id": 1, "text": "Example Method использует рекуррентное состояние."},
                {"id": 1, "text": "Повтор."},
            ]
        }
        aliases = {"Example Method": ["em"], "Beta": []}
        with patch.object(models, "generate", return_value=rewritten) as model:
            out = overview.edit("А из этих?", draft, lookup, aliases=aliases)
        self.assertNotIn("Beta-2", model.call_args.args[1])
        self.assertEqual(out, {"claims": [{"evidence": 1, "text": rewritten["items"][3]["text"]}]})
        with patch.object(models, "generate", side_effect=models.ModelError("timeout")):
            fallback = overview.edit("?", draft, lookup, aliases=aliases)
        self.assertEqual(fallback["claims"], draft["claims"][:1])

    def test_editor_does_not_assign_a_general_principle_to_the_citing_paper(self):
        hit = passage(1, "Later Study", "Linear attention uses feature maps.")
        lookup = {1: (hit, 0, len(hit["text"]))}
        draft = {
            "claims": [
                {"evidence": 1, "text": "Линейное внимание использует отображения признаков."}
            ]
        }
        with patch.object(models, "generate", return_value={}) as model:
            out = overview.edit("Обзор", draft, lookup)
        self.assertNotIn("Later Study", model.call_args.args[1])
        self.assertEqual(out, draft)

    def test_edit_cannot_add_a_measurement(self):
        hit = passage(1, "Alpha", "We train the model.")
        lookup = {1: (hit, 0, len(hit["text"]))}
        draft = {"claims": [{"evidence": 1, "text": "Alpha обучают."}]}
        out = {"items": [{"id": 1, "text": "Alpha обучают 800 шагов."}]}
        with patch.object(models, "generate", return_value=out):
            edited = overview.edit("?", draft, lookup)
        self.assertEqual(answers.verify(edited, lookup, survey=True), [])

    def test_related_work_in_a_cited_paper_is_not_another_list_member(self):
        self.assertTrue(overview.same_subject("Alpha меняет веса.", "Alpha"))
        self.assertTrue(overview.same_subject("У Alpha меняются веса.", "Alpha"))
        self.assertTrue(overview.same_subject("Adaptive Layer (AL) меняет веса.", "AL"))
        self.assertFalse(overview.same_subject("Gated Alpha меняет веса.", "Alpha"))
        self.assertFalse(overview.same_subject("Alpha-2 меняет веса.", "Alpha"))
        self.assertFalse(overview.same_subject("Beta использует метод Alpha.", "Alpha"))

    def test_subset_resolves_cited_works_only_for_an_explicit_reference(self):
        index = Mock()
        index.documents = {"a": {"short": "Alpha"}, "b": {"short": "Beta"}, "c": {"short": "Gamma"}}
        prev = "Какие виды линейного внимания бывают?"
        q = "А какие из них используют забывание?"
        hint = "Beta\nAlpha\nMissing"
        self.assertEqual(answers.previous_papers(q, prev, hint, index, None), {"a", "b"})
        self.assertEqual(answers.previous_papers(q, prev, hint, index, {"b", "c"}), {"b"})
        self.assertIsNone(answers.previous_papers(q, prev, "", index, None))
        self.assertIsNone(answers.previous_papers(q, prev, "Unknown", index, None))
        self.assertIsNone(
            answers.previous_papers("Какие ещё способы есть?", prev, hint, index, None)
        )
        self.assertIsNone(answers.previous_papers(q, "", hint, index, None))

    def test_follow_up_only_requests_examples_with_the_desired_property(self):
        hit = passage(7, "Alpha", "This method uses fixed features.")
        index = Mock()
        index.retrieve.return_value = dict(
            sources=[hit],
            named=[],
            queries=[],
            mode="overview",
            english="Which methods use fixed features?",
            previous="Какие бывают методы?",
        )
        index.catalogue.return_value = []
        index.refine.return_value = []
        rank = {"order": [7], "verdict": "enough"}
        with patch.object(
            models, "generate", side_effect=[rank, rank, {"variants": []}, rank, {"variants": []}]
        ) as model:
            answers.respond("Какие из них используют фиксированные признаки?", index=index)
        write = model.call_args_list[2]
        self.assertEqual(write.args[0], overview.FOLLOW_UP)
        task = json.loads(write.args[1])
        self.assertIn("Which methods use fixed features?", task["question"])
        self.assertNotIn("Какие бывают методы?", task["question"])

    def test_bare_numbers_require_every_row_to_repeat_its_own_different_id(self):
        hits = {i: passage(i, "Alpha", "Alpha has 12 layers.") for i in (21, 17, 15)}
        repeated = [{"text": f"У Alpha 12 слоёв {i}.", "evidence": i} for i in hits]
        self.assertTrue(overview.repeated_labels(repeated, hits))
        self.assertFalse(overview.repeated_labels(repeated[:2], hits))
        self.assertFalse(overview.repeated_labels(repeated[:1] * 4, hits))
        self.assertFalse(overview.repeated_labels([*repeated, None], hits))
        numbers = [*repeated[:2], {"text": "Размер батча 256.", "evidence": 15}]
        self.assertFalse(overview.repeated_labels(numbers, hits))
        anchors = [{"row": i, "first": 1, "last": 1} for i in (1, 2, 3)]
        with patch.object(models, "generate", return_value={"anchors": anchors}):
            cited, _ = overview.pin({"claims": repeated}, hits)
            self.assertEqual([c["text"] for c in cited["claims"]], ["У Alpha 12 слоёв."] * 3)
            cited, _ = overview.pin({"claims": numbers}, hits)
            self.assertEqual(cited["claims"][-1]["text"], "Размер батча 256.")

    def test_only_matching_explicit_reference_is_removed(self):
        item = passage(31, "Alpha", "We train Alpha with 12 heads.")
        for text, valid in [
            ("У Alpha 12 голов (ID 31).", True),
            ("У Alpha 12 голов (Excerpt 31).", True),
            ("У Alpha 12 голов (фрагмент №31).", True),
            ("У Alpha 12 голов (Excerpt 13).", False),
            ("У Alpha 12 голов (ID 104).", False),
            ("У Alpha 12 голов (73).", False),
        ]:
            with (
                self.subTest(text=text),
                patch.object(
                    models,
                    "generate",
                    return_value={"anchors": [{"row": 1, "first": 1, "last": 1}]},
                ),
            ):
                cited, lookup = overview.pin(
                    {"claims": [{"evidence": 31, "text": text}]}, {31: item}
                )
                claims = answers.verify(cited, lookup, survey=True)
                self.assertEqual(bool(claims), valid)
                if valid:
                    self.assertEqual(claims[0]["text"], "У Alpha 12 голов.")

    def test_cannot_join_names_from_different_papers(self):
        item = passage(21, "Performer")
        self.assertTrue(
            overview.attributed("Performer использует FAVOR+.", item, "We introduce FAVOR+.")
        )
        self.assertFalse(
            overview.attributed("Performer и Hedgehog используют признаки.", item, item["text"])
        )
        self.assertFalse(
            overview.attributed(
                "Gated Linear Attention использует ворота.",
                passage(1, "Gated DeltaNet"),
                "An extension of linear attention.",
            )
        )

    def test_an_optimizer_name_cannot_be_a_prefix_of_another(self):
        item = passage(31, "AdamW", "We evaluated AdamW.")
        self.assertFalse(overview.attributed("Adam обновляет градиенты.", item, item["text"]))
        self.assertTrue(overview.attributed("Оценивали AdamW.", item, item["text"]))
        self.assertTrue(
            overview.attributed(
                "Подход из Linear Transformer.", item, "These linear-transformers work here."
            )
        )

    def test_unsupported_numbers_links_and_bad_claim_ids_fail_closed(self):
        h = passage(1, "Foo")
        lookup = {2: (h, 0, len(h["text"]))}
        for c in [
            {"text": "Foo использует 42 признака.", "evidence": 2},
            {"text": "См. https://example.invalid", "evidence": 2},
            {"text": "Есть признаки.", "evidence": True},
            {"text": "Есть признаки.", "evidence": 999},
        ]:
            self.assertEqual(answers.verify({"claims": [c]}, lookup, survey=True), [])
        with patch.object(models, "generate") as gen:
            self.assertEqual(overview.pin({"claims": [None, {"evidence": 2}]}, {1: h}), ({}, {}))
            gen.assert_not_called()

    def test_review_uses_separate_papers_and_independent_anchor_and_audit(self):
        context = [
            passage(1, "Alpha", "We use fixed features."),
            passage(2, "Beta", "We learn the features."),
        ]
        index = Mock()
        index.retrieve.return_value = dict(
            sources=context, mode="overview", named=[], queries=[], english="features"
        )
        index.catalogue.return_value = []
        index.refine.return_value = []
        rank = {"order": [1, 2], "verdict": "enough"}
        draft = {
            "principle": {"evidence": 1, "text": "Alpha использует фиксированные признаки."},
            "variants": [{"evidence": 2, "text": "Beta обучает признаки."}],
        }
        pins = {"anchors": [{"row": i, "first": 1, "last": 1} for i in (1, 2)]}
        edited = {
            "items": [
                {"id": 1, "text": "У Alpha признаки заданы."},
                {"id": 2, "text": "Beta обучает признаки."},
            ]
        }
        with patch.object(
            models,
            "generate",
            side_effect=[rank, rank, draft, pins, edited, {"supported": [2, 123]}],
        ) as model:
            result = answers.respond("Какие виды признаков бывают?", index=index)
        self.assertEqual(result["rounds"], 2)
        self.assertEqual([c["source"] for c in result["claims"]], [2])
        self.assertIn("один пример", result["limitation"])
        self.assertEqual(
            [c.kwargs.get("reason", False) for c in model.call_args_list],
            [False, False, True, False, False, False],
        )
        self.assertEqual(
            [c["id"] for c in json.loads(model.call_args_list[2].args[1])["excerpts"]], [1, 2]
        )
        audit = model.call_args_list[-1].args
        self.assertEqual(audit[0], overview.JUDGE)
        self.assertEqual(set(json.loads(audit[1])["pairs"][0]), {"id", "paper", "claim", "quote"})
        self.assertEqual(result["flow"][-1]["state"], "answer")
