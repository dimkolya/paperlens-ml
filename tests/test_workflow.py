"""Check actual branch decisions, never ask a remote model or read personal documents."""

import json
import unittest
import xml.etree.ElementTree as ET
from unittest.mock import Mock, patch

from paperlens import advisor, answers, models, reranker, workflow
from paperlens.settings import ROOT
from paperlens.server import create_app


def hit(i, doc="A", text="The batch size was 64."):
    return {
        "id": i,
        "doc": doc,
        "title": doc,
        "short": doc,
        "n": i,
        "page": i,
        "text": text,
        "semantic": 0.65,
    }


def ranked(ids, verdict="enough", query=""):
    return {"order": ids, "verdict": verdict, "query": query}


def draft(n=1):
    return {"claims": [{"evidence": n, "text": "Размер батча — 64."}]}


def index_with(hits):
    idx = Mock()
    idx.retrieve.return_value = {
        "sources": hits,
        "mode": "fact",
        "english": "Which batch size?",
        "named": [],
        "domain": "models",
        "queries": [],
        "outside": False,
    }
    idx.refine.return_value = []
    return idx


class RerankTests(unittest.TestCase):
    def test_orders_without_reassigning_positions(self):
        rows = [hit(i) for i in [8, 12, 4, 10]]
        result = reranker.select(ranked([12, 10]), rows, [], 3)
        self.assertEqual([x["id"] for x in result.hits], [12, 10, 8])
        self.assertEqual([x["id"] for x in rows], [8, 12, 4, 10])

    def test_compared_method_always_has_a_slot(self):
        rows = [hit(1), hit(2), hit(3), hit(4, "B")]
        result = reranker.select(ranked([3, 1, 2]), rows, ["A", "B"], 2)
        self.assertEqual([x["id"] for x in result.hits], [3, 4])

    def test_best_of_each_requested_study_precedes_repeats(self):
        rows = [hit(1), hit(2), hit(3, "B"), hit(4, "B"), hit(5, "C")]
        out = reranker.select(ranked([4, 3, 5, 2, 1]), rows, ["A", "B"], 5)
        self.assertEqual([x["id"] for x in out.hits], [4, 2, 3, 5, 1])
        self.assertEqual(out.order, [4, 3, 5, 2, 1])

    def test_invalid_verdict_discards_model_order_and_query(self):
        out = reranker.select(ranked([2], "bad", "draft"), [hit(1), hit(2)], [], 7)
        self.assertEqual(out.verdict, "fallback")
        self.assertEqual(out.hits, [hit(1), hit(2)])
        self.assertEqual(out.query, "")

    def test_unused_slots_include_results_from_focused_searches(self):
        rows = [hit(1), hit(2), hit(3), hit(4), hit(5), hit(6)]
        rows[3]["purpose"] = rows[4]["purpose"] = "recipe"
        rows[5]["purpose"] = "comparison"
        out = reranker.select(ranked([2, 1]), rows, [], 4)
        self.assertEqual([x["id"] for x in out.hits], [2, 1, 4, 6])

    def test_rejects_malformed_and_repeated_ids(self):
        out = reranker.select(ranked([True, 4, 4, 0, "1", -1, 7, 999]), [hit(1), hit(4)], [], 7)
        self.assertEqual(out.order, [4])
        self.assertEqual([h["id"] for h in out.hits], [4, 1])

    def test_malformed_output_keeps_hybrid_fallback(self):
        for bad in [None, [], {}, {"order": "1"}, {"order": [False], "verdict": "enough"}]:
            out = reranker.select(bad, [hit(1)], [], 7)
            self.assertEqual(out.verdict, "fallback")
            self.assertEqual(out.hits, [hit(1)])

    def test_queries_are_bounded_and_distinct(self):
        self.assertFalse(reranker.distinct("Size, Batch?", ["batch SIZE"]))
        self.assertFalse(reranker.distinct("!", []))
        self.assertTrue(reranker.distinct("batch size 256", ["batch size 64"]))
        self.assertEqual(reranker.clean_query("visit https://example.invalid"), "")
        self.assertLessEqual(len(reranker.clean_query("A" * 800)), 350)


class AdviceExpansionTests(unittest.TestCase):
    def test_do_not_attribute_a_variant_gain_to_the_baseline(self):
        context = "We test Fast Row-wise Optimizer against vanilla Optimizer. "
        quote = "Figure 3 shows that it improves loss by 7% and beats vanilla Optimizer."
        lookup = {1: (hit(1, text=context + quote), len(context), len(context + quote))}

        def verify(subject):
            claim = {
                "text": subject + " снизил потери на 7%.",
                "evidence": 1,
                "role": "alternative",
            }
            return answers.verify({"claims": [claim]}, lookup, advice=True)

        self.assertEqual(verify("Optimizer"), [])
        self.assertEqual(verify("Fast Row-wise Optimizer")[0]["quote"], quote)

    def test_follow_up_evidence_survives_the_list_limit(self):
        rows = [hit(i, text="A good default for this example.") for i in range(1, 13)]
        idx = index_with(list(rows))
        result = idx.retrieve.return_value
        result.update(mode="advice", domain="language models")
        idx.catalogue.return_value = [{"doc": k, "short": k, "title": k} for k in ("B", "C")]
        idx.scope.return_value = {"A", "B", "C", "D"}
        idx.refine.side_effect = [[hit(i, k) for i in range(1, 4)] for k in ("B", "C")] + [
            [hit(20), hit(21)],
            [hit(22, "D")],
        ]
        with patch.object(
            advisor, "choose_papers", return_value={"example_paper": 101, "contrast_paper": 102}
        ):
            pool = advisor.expand(idx, "Что выбрать?", result, None, rows, "comparison details")
        self.assertEqual(len(pool), 16)
        self.assertEqual({h["doc"] for h in pool}, {"A", "B", "C", "D"})
        self.assertIn(20, [h["n"] for h in pool])
        self.assertEqual(len({h["id"] for h in pool}), 16)
        self.assertTrue(all(result["sources"][h["id"] - 1] == h for h in pool))


class WorkflowTests(unittest.TestCase):
    def run_query(self, idx, outputs):
        messages = []
        with patch.object(models, "generate", side_effect=outputs) as model:
            r = answers.respond(
                "Какой размер батча?", selected={"A"}, progress=messages.append, index=idx
            )
        route = [x["state"] for x in r["flow"]]
        self.assertEqual([s["phase"] for s in messages], route)
        self.assertEqual(messages[-1]["path"], route)
        self.assertEqual(r["rounds"], route.count("search"))
        self.assertLessEqual(r["rounds"], 3)
        self.assertEqual(route[-1], "answer" if r["claims"] else "empty")
        return r, route, model

    def test_rerank_drives_prompt_and_preserves_quote_locator(self):
        idx = index_with([hit(1, text="Other task."), hit(2)])
        r, route, model = self.run_query(idx, [ranked([2]), draft(), {"supported": [1]}])
        self.assertEqual(route, ["plan", "search", "rank", "draft", "check", "answer"])
        self.assertEqual(r["reviewed"], [2, 1])
        self.assertEqual(r["claims"][0]["source"], 2)
        self.assertEqual(r["claims"][0]["quote"], hit(2)["text"])
        self.assertIn(
            "batch size",
            json.loads(model.call_args_list[1].args[1])["fragments"][0]["sentences"][0],
        )
        idx.refine.assert_not_called()

    def test_iterative_search_adds_new_passages_only_in_scope(self):
        idx = index_with([hit(1)])
        idx.refine.return_value = [hit(1), hit(2, "B"), hit(7), hit(7)]
        r, route, _ = self.run_query(
            idx,
            [ranked([1], "partial", "training details"), ranked([2]), draft(), {"supported": [1]}],
        )
        self.assertEqual(route[2:6], ["rank", "expand", "search", "rank"])
        self.assertEqual([x["n"] for x in r["sources"]], [1, 7])
        self.assertEqual(r["claims"][0]["source"], 2)
        self.assertEqual(idx.refine.call_args.args[0], "training details")
        self.assertEqual(idx.refine.call_args.args[1], {"A"})

    def test_does_not_repeat_a_query_used_by_the_planner(self):
        idx = index_with([hit(1)])
        idx.retrieve.return_value["queries"] = ["training details"]
        r, route, _ = self.run_query(
            idx, [ranked([1], "partial", "details training?"), draft(), {"supported": [1]}]
        )
        self.assertEqual(r["rounds"], 1)
        self.assertNotIn("expand", route)
        idx.refine.assert_not_called()

    def test_unrelated_passages_are_replaced_before_drafting(self):
        idx = index_with([hit(1, text="Unrelated passage.")])
        idx.refine.return_value = [hit(5)]
        r, route, _ = self.run_query(
            idx,
            [
                ranked([], "none"),
                {"query": "training batch sizes"},
                ranked([2]),
                draft(),
                {"supported": [1]},
            ],
        )
        self.assertEqual(route[2:6], ["rank", "correct", "search", "rank"])
        self.assertEqual(r["claims"][0]["source"], 2)
        self.assertEqual(route.count("draft"), 1)

    def test_contradiction_restarts_search_and_discards_failed_draft(self):
        idx = index_with([hit(1)])
        idx.refine.return_value = [hit(6)]
        r, route, model = self.run_query(
            idx,
            [
                ranked([1]),
                draft(),
                {"supported": []},
                {"query": "look for measured batches"},
                ranked([2]),
                draft(),
                {"supported": [1]},
            ],
        )
        self.assertEqual(route[4:8], ["check", "correct", "search", "rank"])
        self.assertEqual(r["flow"][4]["accepted"], 0)
        self.assertEqual([c["source"] for c in r["claims"]], [2])
        self.assertNotIn("Размер батча — 64.", model.call_args_list[3].args[1])

    def test_insufficient_evidence_stops_on_empty_second_pass(self):
        r, route, model = self.run_query(
            index_with([hit(1)]), [ranked([], "none"), {"query": "other method"}]
        )
        self.assertEqual(route, ["plan", "search", "rank", "correct", "search", "empty"])
        self.assertFalse(r["claims"])
        self.assertEqual(model.call_count, 2)

    def test_three_pass_budget_even_if_new_material_keeps_appearing(self):
        idx = index_with([hit(1)])
        idx.refine.side_effect = [[hit(2)], [hit(3)]]
        r, route, _ = self.run_query(
            idx,
            [
                ranked([1], "partial", "additional evidence"),
                ranked([], "none"),
                {"query": "resolve missing evidence"},
                ranked([], "none"),
            ],
        )
        self.assertEqual(r["rounds"], 3)
        self.assertEqual(route.count("correct"), 1)
        self.assertEqual(route.count("expand"), 1)
        self.assertEqual(idx.refine.call_count, 2)
        self.assertFalse(r["claims"])

    def test_evidence_from_wrong_span_never_reaches_judge(self):
        claim = {
            "source": 1,
            "start": 0,
            "end": len(hit(1)["text"]),
            "quote": "Forged text",
            "text": "Тезис",
        }
        record = {
            "mode": "fact",
            "claims": [claim],
            "sources": [hit(1)],
            "reviewed": [1],
            "named": [],
        }
        with patch.object(models, "generate") as judge:
            answers.check("Вопрос", record)
            judge.assert_not_called()
        self.assertEqual(record["claims"], [])
        self.assertEqual(record["reason"], "citation")

    def test_memory_limit_checks_the_value_and_discards_dense_tables(self):
        for text, gap in [
            ("This reduces the memory requirement to 24 GB.", "memory_limit"),
            ("Memory costs for a single GPU: 8 GB 5 GB 4 GB 3 GB 2 GB.", "memory_limit"),
            ("This reduces memory usage to 11 GB on a single GPU.", ""),
        ]:
            ranking = reranker.select(ranked([1]), [hit(1, text=text)], [], 12)
            self.assertEqual(workflow.gap("У меня 12 ГБ", {"mode": "advice"}, ranking), gap)

    def test_scope_and_low_similarity_stop_before_ranking(self):
        for flag, score in [(True, 0.7), (False, 0.01)]:
            idx = index_with([dict(hit(1), semantic=score)])
            idx.retrieve.return_value["outside"] = flag
            _, route, model = self.run_query(idx, [])
            self.assertEqual(route, ["plan", "search", "empty"])
            model.assert_not_called()


class StateGraphTests(unittest.TestCase):
    def test_illustration_matches_executable_graph(self):
        svg = ET.parse(ROOT / "web/states.svg")
        nodes = svg.findall(".//*[@data-node]")
        edges = svg.findall(".//*[@data-edge]")
        self.assertCountEqual([el.attrib["data-node"] for el in nodes], workflow.STATES)
        self.assertCountEqual(
            [el.attrib["data-edge"] for el in edges],
            [a + "-" + b for a, dest in workflow.EDGES.items() for b in dest],
        )
        self.assertTrue(all("data-narrow" in e.attrib for e in nodes + edges))

    def test_illegal_transition_cannot_be_reported(self):
        trace = workflow.Trace(lambda _: None)
        with self.assertRaises(RuntimeError):
            trace.enter("answer")

    def test_progress_does_not_expose_queries_and_is_removed_on_completion(self):
        app = create_app()

        def execute(q, **options):
            flow = workflow.Trace(options["progress"])
            flow.enter("search", query="PRIVATE")
            progress = app.test_client().get("/api/progress/abc").get_json()
            self.assertEqual(progress["path"], ["plan", "search"])
            self.assertNotIn("PRIVATE", json.dumps(progress))
            return {"ok": True}

        with patch.object(answers, "respond", side_effect=execute):
            client = app.test_client()
            res = client.post(
                "/api/ask",
                json={"question": "Вопрос", "ticket": "abc"},
                headers={"X-PaperLens": "1"},
            )
            self.assertEqual(res.status_code, 200)
            self.assertEqual(client.get("/api/progress/abc").get_json(), {"step": ""})
