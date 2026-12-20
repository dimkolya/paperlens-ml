"""Small reproducible diagnostic. No external judge or private documents."""
import argparse
import json
from pathlib import Path
from statistics import median

from paperlens import answers, library, retrieval
from paperlens.settings import ROOT, CHAT, EMBED, DATA, CATALOG


def coverage(hits, expected):
    return all(any(hit["short"] == name and hit["page"] in allowed
                   for hit in hits) for name, allowed in expected.items())


def evidence_matches(result):
    for claim in result["claims"]:
        h = result["sources"][claim["source"]-1]
        if h["text"][claim["start"]:claim["end"]] != claim["quote"] or not claim["quote"]:
            return False
    return True


def evaluate():
    library.initialize()
    docs = [doc for doc in library.listing() if doc["builtin"]]
    if len(docs) != len(CATALOG):
        raise SystemExit("Для теста нужна полная коллекция. Запустите Setup.cmd.")
    keys = {doc["key"] for doc in docs}
    cases = json.loads((ROOT / "tests/questions.json").read_text(encoding="utf-8"))
    index = retrieval.current_index()
    results = []
    for question, expected in cases:
        base = index.retrieve(question, keys, baseline=True)["sources"] if expected else []
        r = answers.respond(question, keys)
        pairs = [(r["sources"][c["source"]-1]["short"], r["sources"][c["source"]-1]["page"])
                 for c in r["claims"]]
        record = {"question": question, "expected": expected,
                  "vector": coverage(base, expected) if expected else None,
                  "hybrid": coverage(r["sources"], expected) if expected else None,
                  "accepted": bool(r["claims"]), "reason": r["reason"],
                  "anchors": evidence_matches(r), "cited": pairs,
                  "answer": [c["text"] for c in r["claims"]],
                  "total_ms": r["total_ms"]}
        print(question, record["vector"], record["hybrid"], r["reason"] or pairs,
              r["total_ms"], flush=True)
        results.append(record)
    pos = [r for r in results if r["expected"]]
    neg = [r for r in results if not r["expected"]]
    summary = {"documents": len(keys), "pages": sum(d["pages"] for d in docs),
               "chunks": sum(d["pieces"] for d in docs), "embedding": EMBED,
               "generator": CHAT, "k": retrieval.TOP_K, "positives": len(pos),
               "vector_hits": sum(r["vector"] for r in pos),
               "hybrid_hits": sum(r["hybrid"] for r in pos),
               "answers": sum(r["accepted"] for r in pos),
               "negatives": len(neg), "abstentions": sum(not r["accepted"] for r in neg),
               "citations": sum(len(r["cited"]) for r in results),
               "all_locators_valid": all(r["anchors"] for r in results),
               "median_positive_ms": median(r["total_ms"] for r in pos)}
    return {"summary": summary, "cases": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=DATA / "evaluation.json")
    output = parser.parse_args().out
    data = evaluate()
    print(json.dumps(data["summary"], indent=2, ensure_ascii=False))
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
