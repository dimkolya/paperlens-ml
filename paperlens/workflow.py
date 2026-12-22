"""Bounded local retrieval, with observable state transitions and stable citation IDs."""

import time

from . import advisor, evidence, overview, reranker

MAX_ROUNDS = 3
STATES = {
    "plan": "Разбираю вопрос",
    "search": "Ищу фрагменты",
    "rank": "Сопоставляю фрагменты с вопросом",
    "expand": "Уточняю поиск по статьям",
    "correct": "Переформулирую запрос",
    "draft": "Готовлю ответ по источникам",
    "check": "Проверяю выводы по цитатам",
    "answer": "Ответ готов",
    "empty": "Недостаточно данных",
}
EDGES = {
    "plan": {"search"},
    "search": {"rank", "empty"},
    "rank": {"expand", "correct", "draft", "empty"},
    "expand": {"search"},
    "correct": {"search"},
    "draft": {"check"},
    "check": {"answer", "empty", "correct"},
    "answer": set(),
    "empty": set(),
}


class Trace:
    def __init__(self, progress):
        self.events = []
        self.progress = progress
        self.round = 0
        self.started = self.since = time.perf_counter()
        self.enter("plan")

    @property
    def state(self):
        return self.events[-1]["state"]

    def record(self, **fields):
        self.events[-1].update(fields)

    def enter(self, state, **fields):
        now = time.perf_counter()
        if self.events:
            if state not in EDGES[self.state]:
                raise RuntimeError(f"Недопустимый переход {self.state} → {state}")
            self.record(ms=round((now - self.since) * 1000))
        if state == "search":
            self.round += 1
        self.since = now
        self.events.append({"state": state, "round": self.round, "ms": 0, **fields})
        self.progress(
            {
                "step": STATES[state] + "…",
                "phase": state,
                "round": self.round,
                "path": [event["state"] for event in self.events],
            }
        )

    def searched(self, proposal):
        self.record(mode=proposal.intent, translation=proposal.english)
        self.enter("search")

    def finish(self, result):
        self.enter(
            "answer" if result["claims"] else "empty",
            citations=len(result["claims"]),
            reason=result["reason"],
        )
        result.update(
            flow=self.events,
            rounds=self.round,
            total_ms=round((time.perf_counter() - self.started) * 1000),
        )
        return result


def additional(index, result, selected, ranked, query):
    """Search unseen passages within the original scope. Retain the best prior evidence."""
    hits = result["sources"]
    seen = {(h["doc"], h["n"]) for h in hits}
    names = result["named"]
    priority = list(dict.fromkeys(h["doc"] for h in hits if h["short"] in names))
    scope = priority if priority and result["mode"] not in ("advice", "overview") else selected
    more = index.refine(query, scope, priority, seen, size=7, domain=result.get("domain", ""))
    fresh = []
    for h in more:
        key = (h["doc"], h["n"])
        if key in seen or (scope is not None and h["doc"] not in scope):
            continue
        seen.add(key)
        new = {**h, "id": len(hits) + 1}
        hits.append(new)
        fresh.append(new)
    result["found_papers"] = len({h["doc"] for h in hits})
    return ranked[: 16 - len(fresh)] + fresh


def next_query(question, result, ranking, previous, cause):
    """Use a missing facet for exploration, a fresh formulation for a failed check."""
    variants = []
    if cause:
        variants.append(reranker.rewrite(question, result, previous, cause))
    variants.append(ranking.query)
    english = result.get("english") or question
    if result["mode"] == "overview":
        variants.append(english + " representative approaches and defining mechanisms")
    variants.append(english + " experimental setup measurements and limitations")
    variants.append(english + " method definition implementation details")
    return next((q for q in variants if reranker.distinct(q, previous)), "")


def gap(question, result, ranking):
    if ranking.verdict == "none":
        return "missing_evidence"
    if (
        result["mode"] == "advice"
        and evidence.MEMORY.search(question)
        and not evidence.budget_evidence(question, ranking.hits)
    ):
        return "memory_limit"
    return ""


def research(index, question, result, selected, trace, draft, check, unsupported, unverified):
    """Each pass reranks its actual input. Failed drafts never become search evidence."""
    pool = list(result["sources"])
    previous = [question, result.get("english", ""), *result.get("queries", [])]
    advice = result["mode"] == "advice"
    survey = result["mode"] == "overview"
    attempted_correction = False
    while True:
        trace.enter("rank", candidates=[h["id"] for h in pool])
        ranking = reranker.rank(question, result, pool)
        chosen = ranking.hits
        result["reviewed"] = [h["id"] for h in chosen]
        cause = gap(question, result, ranking)
        trace.record(
            order=ranking.order, kept=result["reviewed"], verdict=ranking.verdict, gap=cause
        )
        can_retry = trace.round < MAX_ROUNDS
        # For a practical choice, look for a concrete example and a counterexample
        # even if a single source seems sufficient. A factual query can finish now.
        explore = (
            can_retry
            and not cause
            and (
                ((advice or survey) and trace.round == 1)
                or (ranking.verdict == "partial" and reranker.distinct(ranking.query, previous))
            )
        )
        if cause:
            result.update(reason="not_in_sources", notice=unsupported)
        elif not explore:
            trace.enter("draft", evidence=result["reviewed"])
            result.update(claims=[], reason=None, notice="", follow_up="", limitation="")
            draft(question, result, chosen)
            trace.enter("check", proposed=len(result["claims"]))
            check(question, result)
            trace.record(accepted=len(result["claims"]), reason=result["reason"])
            if result["claims"]:
                break
            cause = result.get("reason") or "citation"
            if cause == "citation":
                result.update(reason=cause, notice=unverified)
        if not can_retry or (cause and attempted_correction):
            break
        if cause:
            trace.enter("correct", reason=cause)
            attempted_correction = True
        else:
            trace.enter(
                "expand", reason="comparison" if advice else ("overview" if survey else "partial")
            )
        query = next_query(question, result, ranking, previous, cause)
        previous.append(query)
        before = len(result["sources"])
        trace.record(query="" if survey and trace.round == 1 and not cause else query)
        trace.enter("search", query=query)
        if advice and trace.round == 2:
            pool = advisor.expand(index, question, result, selected, chosen, query)
        elif survey and trace.round == 2:
            pool = overview.expand(index, question, result, selected, chosen)
            if pool:
                trace.record(query="", searches=len(result["queries"]))
                previous.extend(result["queries"])
            else:
                pool = additional(index, result, selected, chosen, query)
        else:
            pool = additional(index, result, selected, chosen, query)
        count = len(result["sources"]) - before
        trace.record(added=count, total=len(result["sources"]))
        if not pool or (not count and cause):
            break
    if not result["claims"]:
        result.update(
            reason=result["reason"] or "not_in_sources", notice=result["notice"] or unsupported
        )
