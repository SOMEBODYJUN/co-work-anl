"""Check indexed related documents and other reports for common cohort denominators."""
import argparse
import json
from pathlib import Path
import sys

from replay import load
from screen import HERE, ROOT

sys.path.insert(0, str(ROOT / "research/A/20261212_language_study/tools"))
import corpus
import thread_query


def run(cache, output):
    corpus.build(cache)
    sources = sorted({row["source_id"] for row in load(HERE / "counts.psv")})
    with corpus.open_cache(cache) as db:
        related = {}
        for sid in sources:
            hits, basis = corpus.structural(db, sid)
            related[sid] = dict(
                author_candidates=[r["source_id"] for r in hits],
                author_key_available=bool(basis.get("author_key")),
                comments=[dict(source_id=r["source_id"], source_sha=r["sha"])
                          for r in corpus.thread(db, sid)["documents"] if r["kind"] == "comment"])
        queries = {}
        for terms in (
            ("厦门大学", "数学", "140", "优营"),
            ("人大苏", "55人", "考核"),
            ("人大", "工程硕博", "实际参加"),
            ("浙大", "数据科学和大数据", "去面试"),
        ):
            result = thread_query.search(db, terms, mask="none")
            queries[" / ".join(terms)] = dict(
                threads=result["total_threads"],
                hits=[{"thread_id": r["thread_id"], "support": r["support"]} for r in result["hits"][:8]])
    output.write_text(json.dumps(dict(inputs=corpus.INPUTS, related=related, queries=queries),
                                 ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.cache, args.output)
