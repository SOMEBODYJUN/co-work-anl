"""Optional AND across a collected article/comment thread, never a fact merge.

Uses the existing FTS5+literal verifier per term. Candidate membership means
only that every term occurs somewhere in the thread. Speakers, events and
compatibility still require full reading. Does not modify corpus.py or caches.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import time

import corpus


def search(db, terms, *, mask="future", scope="both", kind="both"):
    terms = list(dict.fromkeys(terms))
    if not terms or any(not term.strip() for term in terms):
        raise ValueError("supply nonempty literal terms")
    hidden = corpus.masked_threads(db, mask)
    groups = defaultdict(dict)
    engines = []
    for term in terms:
        hits, info = corpus.literal(db, [term], scope, kind, False)
        engines.append({"term": term, "engine": info["engine"]})
        for hit in hits:
            if hit["thread_id"] in hidden:
                continue
            sources = groups[hit["thread_id"]]
            entry = sources.setdefault(hit["source_id"], {
                **{key: hit[key] for key in corpus.PUBLIC.split(",")},
                "terms": [], "evidence": [],
            })
            entry["terms"].append(term)
            entry["evidence"].extend({**span, "term": term} for span in hit["evidence"])
    wanted = set(terms)
    candidates = []
    for thread_id, sources in groups.items():
        if set().union(*(set(s["terms"]) for s in sources.values())) != wanted:
            continue
        support = sorted(sources.values(), key=lambda s: (-len(s["terms"]), s["source_id"]))
        best = len(support[0]["terms"])
        candidates.append({
            "thread_id": thread_id,
            "single_source_all_terms": best == len(terms),
            "best_source_term_count": best,
            "support_source_count": len(support),
            "support": support,
        })
    candidates.sort(key=lambda c: (-c["best_source_term_count"],
                                   c["support_source_count"], c["thread_id"]))
    return {
        "engine": "existing_fts5_literal_then_thread_intersection",
        "meaning": "Terms occur within one collected thread; no speaker, event, identity or agreement inference.",
        "ranking": "best_source_term_count desc, support_source_count asc, thread_id asc; exploratory, no semantic relevance guarantee",
        "terms": terms, "mask": mask, "scope": scope, "kind": kind,
        "per_term_engines": engines,
        "total_threads": len(candidates),
        "single_source_threads": sum(c["single_source_all_terms"] for c in candidates),
        "cross_source_only_threads": sum(not c["single_source_all_terms"] for c in candidates),
        "hits": candidates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--mask", choices=("future", "holdout", "none"), default="future")
    parser.add_argument("--scope", choices=("title", "text", "both"), default="both")
    parser.add_argument("--kind", choices=("article", "comment", "both"), default="both")
    parser.add_argument("--cross-source-only", action="store_true")
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--origin", required=True)
    parser.add_argument("--parent")
    args = parser.parse_args()
    if args.limit < 0 or args.offset < 0:
        parser.error("negative limit/offset")
    start = time.perf_counter()
    try:
        with corpus.open_cache(args.db) as db:
            result = search(db, args.terms, mask=args.mask, scope=args.scope, kind=args.kind)
        hits = result.pop("hits")
        if args.cross_source_only:
            hits = [h for h in hits if not h["single_source_all_terms"]]
        result.update(cross_source_only=args.cross_source_only, origin=args.origin,
                      parent_query=args.parent, limit=args.limit, offset=args.offset,
                      selected_pool_threads=len(hits), hits=hits[args.offset:args.offset+args.limit],
                      seconds=round(time.perf_counter()-start, 6))
    except (ValueError, OSError, corpus.sqlite3.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
