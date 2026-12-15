"""Replay two reading queues for the first reader's locked school-choice question."""
from argparse import ArgumentParser
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
STAGE = HERE.parents[1]
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "research/A/20261212_language_study/tools"))
sys.path.insert(0, str(REPO / "plans/next_work_20261214/package/evidence/experiments/retrieval"))
import corpus
from replay import check, rrf

QUERIES = STAGE / "A00/a_trials/batch1/reader/search_runs"
SEED = "XH-0E02B185D3"
BUDGET_CHARS = 2500
BUDGET_THREADS = 2


def compare(db):
    captures = [json.loads((QUERIES / f"2{letter}.json").read_text()) for letter in "abcd"]
    lists = [[row["thread_id"] for row in capture["hits"]] for capture in captures]
    ranked, scores = rrf(lists, 60)
    check(lists, 60, ranked, scores)
    results = {}
    for name, ranking in {"first_query": lists[0], "initial_queries_rrf": ranked}.items():
        used = 0
        results[name] = []
        for position, thread_id in enumerate(ranking, 1):
            if thread_id == SEED:
                continue
            documents = corpus.thread(db, thread_id)["documents"]
            chars = sum(len(row["text"]) + len(row["title"]) for row in documents)
            if used + chars > BUDGET_CHARS:
                continue
            results[name].append({"thread_id": thread_id, "rank_in_original_queue": position,
                                  "chars": chars, "documents": len(documents),
                                  "article_sha": documents[0]["sha"]})
            used += chars
            if len(results[name]) == BUDGET_THREADS:
                break
    return {"question": "B1.2.Q", "query_names": ["2a", "2b", "2c", "2d"],
            "budgets": {"threads": BUDGET_THREADS, "title_and_text_chars": BUDGET_CHARS},
            "seed": SEED, "fusion_rank": ranked, "queues": results}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    args = parser.parse_args()
    with corpus.open_cache(args.cache) as db:
        print(json.dumps(compare(db), ensure_ascii=False, indent=2))
