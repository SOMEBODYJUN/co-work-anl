"""Read-only workload probe. Counts Unicode code points, never model tokens."""
from pathlib import Path
from collections import Counter
import argparse, hashlib, json, math, time

def quantile(values, p):
    values = sorted(values)
    x = (len(values) - 1) * p
    lo, hi = math.floor(x), math.ceil(x)
    return values[lo] + (values[hi] - values[lo]) * (x - lo)

def summary(values):
    return {"n": len(values), "sum": sum(values),
            "quantiles": {str(p): quantile(values, p) for p in (0, .25, .5, .75, .9, .95, .99, 1)},
            "over_12000": sum(v > 12000 for v in values),
            "over_24000": sum(v > 24000 for v in values)}

def pack_cost(items, char_limit, item_limit):
    # Deterministic ID order, entire threads; oversized threads get their own packet.
    packs, cur, size = [], [], 0
    for sid, n in sorted(items):
        if cur and (size + n > char_limit or len(cur) >= item_limit):
            packs.append((cur, size)); cur, size = [], 0
        cur.append(sid); size += n
    if cur: packs.append((cur, size))
    return {"char_limit": char_limit, "max_threads": item_limit, "packets": len(packs),
            "oversized_packets": sum(s > char_limit for _, s in packs),
            "max_chars": max(s for _, s in packs),
            "median_chars": quantile([s for _, s in packs], .5),
            "note": "Packing simulation only, not an LLM speed, accuracy, token or money estimate."}

def run(repo):
    started = time.perf_counter()
    paths = [repo / "data/sources" / name for name in ("articles.jsonl", "comments.jsonl")]
    docs = []
    for path in paths:
        with path.open(encoding="utf-8") as stream:
            docs.append([json.loads(line) for line in stream if line.strip()])
    articles, comments = docs
    threads = Counter({a["thread_id"]: len(a.get("title") or "") + len(a["text"]) for a in articles})
    article_ids = set(threads)
    orphans = []
    for c in comments:
        threads[c["thread_id"]] += len(c["text"])
        if c["thread_id"] not in article_ids: orphans.append(c["source_id"])
    return {"input_sha256": {str(p.relative_to(repo)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
            "article_count": len(articles), "comment_count": len(comments),
            "article_characters_including_titles": summary([len(a.get("title") or "") + len(a["text"]) for a in articles]),
            "whole_thread_characters_including_title_and_comments": summary(list(threads.values())),
            "platform_counts": dict(Counter(json.loads(a["meta"]).get("platform") for a in articles)),
            "orphan_comments": orphans, "largest_threads": threads.most_common(18),
            "packing_scenarios": [pack_cost(threads.items(), c, n) for c, n in ((12000, 8), (16000, 12), (24000, 16))],
            "elapsed_seconds": time.perf_counter() - started,
            "scope": "Complete frozen corpus file scan. Characters are not tokens. Packing is not a quality comparison. Author-key groups are not assumed to be people."}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = run(args.repo)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("article_count", "comment_count", "whole_thread_characters_including_title_and_comments", "packing_scenarios", "elapsed_seconds")}, ensure_ascii=False))
