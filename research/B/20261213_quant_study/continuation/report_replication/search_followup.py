"""Use Work A's source index to look for the fourth panel's decisive timing evidence."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "research/A/20261212_language_study/tools"))
import corpus
import thread_query


def run(cache, output):
    corpus.build(cache)
    with corpus.open_cache(cache) as db:
        indexed = {}
        for sid in ("ZH-DA4AFAA711", "ZH-F000228C4B", "ZH-FCEC5165F4"):
            hits, basis = corpus.structural(db, sid)
            thread = corpus.thread(db, sid)
            indexed[sid] = dict(author_key=basis.get("author_key"),
                                author_candidates=[row["source_id"] for row in hits],
                                collected_comments=[item["source_id"] for item in thread["documents"]
                                                    if item["kind"] == "comment"])
        queries = {}
        for terms in (("厦门大学", "基础数学", "时间冲突"),
                      ("中山大学计算机学院", "计算数学"),
                      ("厦门大学", "基础数学", "笔试")):
            result = thread_query.search(db, terms, mask="none")
            queries[" / ".join(terms)] = dict(threads=result["total_threads"],
                candidates=[dict(thread_id=r["thread_id"], support=r["support"]) for r in result["hits"][:8]])
    output.write_text(json.dumps(dict(input_hashes=corpus.INPUTS, sources=indexed, queries=queries),
                                 ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("cache", type=Path)
    cli.add_argument("output", type=Path)
    run(**vars(cli.parse_args()))
