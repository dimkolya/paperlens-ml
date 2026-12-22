"""Small reproducible diagnostic. No external judge or private documents."""

import argparse
import json
from pathlib import Path
from statistics import median

from paperlens import answers, library, models, qdrant, retrieval, vectors
from paperlens.settings import CATALOG, CHAT, DATA, EMBED, ROOT


def coverage(hits, expected):
    return all(
        any(hit["short"] == name and hit["page"] in allowed for hit in hits)
        for name, allowed in expected.items()
    )


def evidence_matches(result):
    for claim in result["claims"]:
        h = result["sources"][claim["source"] - 1]
        if h["text"][claim["start"] : claim["end"]] != claim["quote"] or not claim["quote"]:
            return False
    return True


def path_summary(result):
    return {
        "route": [x["state"] for x in result["flow"]],
        "rounds": result["rounds"],
        "usage": result["usage"],
    }


def evaluate():
    library.initialize()
    docs = [doc for doc in library.listing() if doc["builtin"]]
    if {d["key"] for d in docs} != {p["sha256"] for p in CATALOG}:
        raise SystemExit("Для теста нужна полная коллекция. Запустите Setup.cmd.")
    keys = {doc["key"] for doc in docs}
    cases = json.loads((ROOT / "tests/questions.json").read_text(encoding="utf-8"))
    index = retrieval.current_index(builtin_only=True)
    results = []
    for question, expected in cases:
        base = index.retrieve(question, keys, baseline=True)["sources"] if expected else []
        r = answers.respond(question, keys, index=index)
        pairs = [
            (r["sources"][c["source"] - 1]["short"], r["sources"][c["source"] - 1]["page"])
            for c in r["claims"]
        ]
        cited_hits = [r["sources"][c["source"] - 1] for c in r["claims"]]
        first = next((e["kept"] for e in r["flow"] if e["state"] == "rank"), [])
        reranked = [r["sources"][i - 1] for i in first[: retrieval.TOP_K]]
        record = {
            "question": question,
            "expected": expected,
            "vector": coverage(base, expected) if expected else None,
            "hybrid_top3": coverage(r["sources"][:3], expected) if expected else None,
            "reranked_top3": coverage(reranked[:3], expected) if expected else None,
            "hybrid": coverage(r["sources"][: retrieval.TOP_K], expected) if expected else None,
            "reranked": coverage(reranked, expected) if expected else None,
            **path_summary(r),
            "cited_expected": coverage(cited_hits, expected) if expected else None,
            "accepted": bool(r["claims"]),
            "reason": r["reason"],
            "notice": r["notice"],
            "anchors": evidence_matches(r),
            "cited": pairs,
            "answer": [c["text"] for c in r["claims"]],
            "total_ms": r["total_ms"],
        }
        print(
            question,
            record["vector"],
            record["hybrid"],
            r["reason"] or pairs,
            r["total_ms"],
            flush=True,
        )
        results.append(record)
    pos = [r for r in results if r["expected"]]
    neg = [r for r in results if not r["expected"]]
    summary = {
        "documents": len(keys),
        "pages": sum(d["pages"] for d in docs),
        "chunks": sum(d["pieces"] for d in docs),
        "embedding": EMBED,
        "vector_db": f"Qdrant {qdrant.VERSION}",
        "neighbors": vectors.NEIGHBORS,
        "hnsw_ef": vectors.HNSW_EF,
        "generator": CHAT,
        "reranker": CHAT,
        "k": retrieval.TOP_K,
        "positives": len(pos),
        "vector_hits": sum(r["vector"] for r in pos),
        "hybrid_top3": sum(r["hybrid_top3"] for r in pos),
        "reranked_top3": sum(r["reranked_top3"] for r in pos),
        "hybrid_hits": sum(r["hybrid"] for r in pos),
        "reranked_hits": sum(r["reranked"] for r in pos),
        "expanded": sum("expand" in r["route"] for r in results),
        "corrected": sum("correct" in r["route"] for r in results),
        "answers": sum(r["accepted"] for r in pos),
        "expected_citations": sum(r["cited_expected"] for r in pos),
        "negatives": len(neg),
        "abstentions": sum(not r["accepted"] for r in neg),
        "citations": sum(len(r["cited"]) for r in results),
        "all_locators_valid": all(r["anchors"] for r in results),
        "median_positive_ms": median(r["total_ms"] for r in pos),
    }
    return {"summary": summary, "cases": results}


def vector_recall():
    """Compare Qdrant's normal search with exact cosine search over the same built-in points."""
    library.initialize()
    docs = [d for d in library.listing() if d["builtin"]]
    if {d["key"] for d in docs} != {p["sha256"] for p in CATALOG}:
        raise SystemExit("Для теста нужна полная коллекция. Запустите Setup.cmd.")
    db = vectors.store()
    questions = json.loads((ROOT / "tests/questions.json").read_text(encoding="utf-8"))
    results = []
    k = retrieval.TOP_K
    limit = vectors.NEIGHBORS
    scope = vectors.BUILTIN_SCOPE
    for question, expected in questions:
        if not expected:
            continue
        vector = models.embed_query(question)
        normal = db.search([vector], scope, set())[0]
        exact = db.request(
            "POST",
            "/points/query",
            {
                "query": vector.tolist(),
                "filter": scope,
                "limit": limit,
                "params": {"exact": True},
                "with_payload": False,
                "with_vector": False,
            },
        )["points"]
        if len(normal) != limit or len(exact) != limit:
            raise RuntimeError("Неполная выдача Qdrant.")
        approximate = sorted(normal, key=normal.get, reverse=True)
        reference = [p["id"] for p in exact]
        results.append(
            {
                "question": question,
                "matches_at_k": len(set(approximate[:k]) & set(reference[:k])),
                "matches_at_limit": len(set(approximate) & set(reference)),
            }
        )
    return {
        "summary": {
            "vector_db": f"Qdrant {qdrant.VERSION}",
            "embedding": EMBED,
            "builtin_points": sum(d["pieces"] for d in docs),
            "questions": len(results),
            "k": k,
            "limit": limit,
            "hnsw_ef": vectors.HNSW_EF,
            "matches_at_k": sum(r["matches_at_k"] for r in results),
            "matches_at_limit": sum(r["matches_at_limit"] for r in results),
        },
        "cases": results,
    }


def scenarios(name="scenarios"):
    """Publish only explicit prompts, final answers and versioned links. No uploaded text."""
    library.initialize()
    keys = {d["key"] for d in library.listing() if d["builtin"]}
    if keys != {p["sha256"] for p in CATALOG}:
        raise SystemExit("Для теста нужна полная коллекция. Запустите Setup.cmd.")
    index = retrieval.current_index(builtin_only=True)
    examples = json.loads((ROOT / "tests" / f"{name}.json").read_text(encoding="utf-8"))
    results = []
    previous_works = {}
    for case in examples:
        previous = case.get("previous", "")
        names = previous_works.get(previous, [])
        r = answers.respond(
            case["question"], keys, index=index, previous=previous, hint="\n".join(names)[:540]
        )
        references = []
        for c in r["claims"]:
            h = r["sources"][c["source"] - 1]
            if not h["url"] or h["doc"] not in keys:
                raise RuntimeError("В ответ попала ссылка вне проверенного каталога.")
            references.append(
                {
                    "role": c["role"],
                    "text": c["text"],
                    "paper": h["short"],
                    "page": h["page"],
                    "arxiv": h["url"],
                }
            )
        record = {
            **case,
            "mode": r["mode"],
            **path_summary(r),
            "reason": r["reason"],
            "notice": r["notice"],
            "answer": references,
            "follow_up": r.get("follow_up", ""),
            "limitation": r.get("limitation", ""),
            "anchors": evidence_matches(r),
            "distinct_papers": len({c["arxiv"] for c in references}),
            "candidates": len(r["sources"]),
            "total_ms": r["total_ms"],
        }
        if names:
            record["previous_works"] = names
        if r["mode"] == "overview":
            previous_works[r["question"]] = list(dict.fromkeys(c["paper"] for c in references))
        results.append(record)
        print(r["question"], record["mode"], r["reason"] or record["distinct_papers"], flush=True)
    return {
        "documents": len(keys),
        "model": CHAT,
        "reranker": CHAT,
        "embedding": EMBED,
        "vector_db": f"Qdrant {qdrant.VERSION}",
        "neighbors": vectors.NEIGHBORS,
        "hnsw_ef": vectors.HNSW_EF,
        "all_locators_valid": all(r["anchors"] for r in results),
        "examples": results,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    reports = parser.add_mutually_exclusive_group()
    reports.add_argument(
        "--scenarios", action="store_true", help="Run the separate advice examples."
    )
    reports.add_argument(
        "--overviews", action="store_true", help="Run the separate multi-paper survey examples."
    )
    reports.add_argument(
        "--vectors", action="store_true", help="Compare Qdrant retrieval with exact search."
    )
    args = parser.parse_args()
    report, name = evaluate, "evaluation"
    if args.scenarios:
        report, name = scenarios, "scenarios"
    elif args.overviews:
        report, name = (lambda: scenarios("overviews")), "overviews"
    elif args.vectors:
        report, name = vector_recall, "vectors"
    output = args.out or DATA / f"{name}.json"
    data = report()
    print(
        json.dumps(
            data.get("summary", {"examples": len(data.get("examples", []))}),
            indent=2,
            ensure_ascii=False,
        )
    )
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
