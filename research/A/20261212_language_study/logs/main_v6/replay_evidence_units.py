"""Replay the B523 development case with a fixed ranking and six-thread budget."""
import argparse
import json
import sys
from pathlib import Path

STUDY = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "tools"))
import corpus
import thread_query

THREAD = "XH-B5239AE6BF"
COMMENT = THREAD + ":comment-0004"
BUDGET = 6


def compare(db):
    rows = []
    for object_term in ("换导师", "导师"):
        for outcome_term in ("成功", "招不了"):
            result = thread_query.search(db, [object_term, outcome_term], mask="future")
            for scope in ("thread_and", "document_and"):
                matching = [
                    hit for hit in result["hits"]
                    if scope == "thread_and" or hit["single_source_all_terms"]
                ]
                top = matching[:BUDGET]
                exact = next((i for i, hit in enumerate(matching, 1) if hit["thread_id"] == THREAD), None)
                case = matching[exact - 1] if exact else None
                comment = next((s for s in case["support"] if s["source_id"] == COMMENT), None) if case else None
                eligible = comment and (scope == "thread_and" or len(comment["terms"]) == 2)
                rows.append({
                    "terms": result["terms"], "scope": scope, "pool": len(matching),
                    "case_rank": exact, "case_in_budget": exact is not None and exact <= BUDGET,
                    "comment4_terms": comment["terms"] if comment else [],
                    "comment4_visible_in_budget": bool(eligible and exact <= BUDGET),
                    "comment4_covers_both_terms": bool(comment and len(comment["terms"]) == 2),
                    "case_support": case["support"] if case else [],
                    "first_page": [hit["thread_id"] for hit in top],
                })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    with corpus.open_cache(args.db) as db:
        observations = compare(db)
    result = {
        "scope": "Targeted retrospective replay on the previously read development case, not unseen retrieval.",
        "mask": "future", "budget_threads_per_query": BUDGET,
        "case": THREAD, "target_evidence": COMMENT,
        "ranking": "Reuse thread_query ranking, then filter document AND before pagination. This is not the default corpus.py search ranking.",
        "rows": observations,
    }
    if args.output:
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(result, output, ensure_ascii=False, indent=2)
            output.write("\n")
    print(json.dumps([{key: value for key, value in row.items() if key not in ("case_support", "first_page")}
                      for row in observations], ensure_ascii=False))


if __name__ == "__main__":
    main()
