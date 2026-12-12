"""Compare deployed retrieval with raw reads and a physically incremental build."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import resource
import sqlite3
import tempfile
import time

import corpus
import corpus_extra as extra

SEED = "ZH-52B17682D8"
ARRIVAL = "ZH-E74C77DB19"
TITLE = "数学专业夏令营资料分享"


def now():
    return datetime.now(timezone.utc).isoformat()


def require(test, detail):
    if not test:
        raise ValueError(detail)


def literal_check(db, raw):
    results = []
    for terms, scope, kind, any_term in [
        (["哈"], "both", "both", False),
        (["入营"], "text", "comment", False),
        (["数学专业夏令营经历"], "title", "both", False),
        (["夏令营", "211"], "both", "article", False),
        (["哈工威", "拒"], "text", "both", False),
        (["哈工威", "威海"], "both", "both", True),
        (["211", "985"], "both", "both", True),
        (['a"b', ' OR '], "both", "both", True),
        (["\u2028"], "text", "both", False),
        (["不存在的工程负控#34ED7"], "both", "both", False),
    ]:
        hits, options = corpus.literal(db, terms, scope, kind, any_term)
        fields = ["text", "title"] if scope == "both" else [scope]
        combine = any if any_term else all
        expected = {sid for sid, r in raw.items() if kind in ("both", r["kind"])
                    and combine(any(t in r[f] for f in fields) for t in terms)}
        require(expected == {h["source_id"] for h in hits}, "literal vs reference")
        for item in hits:
            r = raw[item["source_id"]]
            for e in item["evidence"]:
                require(r[e["field"]][e["start"]:e["end"]] == e["match"], "bad literal span")
        results.append({**options, "terms": terms, "matches": len(hits)})
    return results


def control(db, path):
    raw = {}
    for n in corpus.INPUTS:
        with (corpus.SOURCES / (n + ".jsonl")).open(encoding="utf-8") as stream:
            for line in stream:
                row = json.loads(line)
                raw[row["source_id"]] = row
    status = Counter()
    authors = set()
    seen = set()
    for article in raw.values():
        if article["kind"] != "article":
            continue
        sid = article["source_id"]
        for row in corpus.thread(db, sid)["documents"]:
            require(row["source_id"] not in seen and row["thread_id"] == sid, "thread overlap")
            seen.add(row["source_id"])
            require(all(raw[row["source_id"]][k] == value for k, value in row.items()), "source mismatch")
            require(set(row) == {"source_id", "thread_id", "title", "text", "year", "kind", "sha"},
                    "nonpublic field")
        matches, info = corpus.structural(db, sid)
        status[info["author_key"]] += 1
        authors.update(tuple(sorted((sid, m["source_id"]))) for m in matches)
    require(seen == set(raw), "thread partition")
    dest, config = extra.manifest(db, path)
    expected = json.loads((dest / "pairs.json").read_text())
    require(authors == {tuple(p) for p in expected["author_block"]}, "author SQL vs blocking")
    size = Counter()
    for r in raw.values():
        if r["kind"] == "article":
            m = json.loads(r["meta"])
            if m["author_key_hash"]:
                size[(m["platform"], m["author_key_hash"])] += 1
    all_author = sum(x*(x-1)//2 for x in size.values())
    masks = {}
    for policy in ("holdout", "future"):
        hidden = corpus.masked_threads(db, policy)
        masks[policy] = dict(Counter(r["kind"] for r in raw.values() if r["thread_id"] in hidden))
    return {
        "thread_sources_verified": len(seen), "author_status_by_article": status,
        "author_sql_equals_installed_block": True, "author_full_pairs": all_author,
        "author_retained_pairs": len(authors), "author_suppressed_pairs": all_author - len(authors),
        "masked_sources": masks, "literal_vs_direct_scan": literal_check(db, raw),
        "full_signature": config["signature"],
    }


def comparison(db, path):
    """Pre-exposed teaching positive controls, not semantic accuracy targets."""
    records = []
    for channel in ["author", "blocking", "sorted", "union", "literal", "near"]:
        start = time.perf_counter()
        if channel == "author":
            hits, _ = corpus.structural(db, SEED)
        elif channel == "literal":
            hits, _ = corpus.literal(db, ["数学专业夏令营经历"], "title", "article", False)
        elif channel == "near":
            hits, _ = extra.near(db, path, ["数学专业夏令营经历"], "title", "article")
            for h in hits:
                e = h["evidence"][0]
                require(h["title"][e["start"]:e["end"]] == e["match"] and len(e["match"]) >= 2,
                        "bad near span")
        else:
            hits, _ = extra.candidates(db, path, SEED, channel)
        ids = [r["source_id"] for r in hits if r["source_id"] != SEED]
        records.append({"channel": channel, "n_excluding_seed": len(ids),
                        "ranks": {sid: ids.index(sid)+1 if sid in ids else None
                                  for sid in ("ZH-2C413BFE30", ARRIVAL, "ZH-746B4ED9A9")},
                        "seconds": time.perf_counter() - start})
    return {"seed": SEED, "text_query": "数学专业夏令营经历", "scope": "article title",
            "mask": "none", "records": records}


def demonstration(db, path):
    result = {}
    for channel in ["literal", "near", "union"]:
        if channel == "literal":
            hits, _ = corpus.literal(db, [TITLE], "title", "article", False)
        elif channel == "near":
            hits, _ = extra.near(db, path, [TITLE], "title", "article")
        else:
            hits, _ = extra.candidates(db, path, SEED, "union")
        ids = [hit["source_id"] for hit in hits]
        result[channel] = {"candidates": len(ids), "target_rank": ids.index(ARRIVAL)+1 if ARRIVAL in ids else None}
    return result


def delta(full_db, full_path, work):
    # Split only by IDs, never by text content, including all comments of each selected article.
    docs = list(corpus.documents())
    new = {r["source_id"] for r in docs if r["kind"] == "article"
           and hashlib.sha256(("arrival-1:" + r["source_id"]).encode()).hexdigest().startswith("0")}
    new.difference_update({SEED, "ZH-2C413BFE30", "ZH-746B4ED9A9"})
    new.add(ARRIVAL)
    base = [r for r in docs if r["thread_id"] not in new]
    arriving = [r for r in docs if r["thread_id"] in new]
    path = work / "delta.sqlite"
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    t = time.perf_counter()
    corpus.initialize(db)
    with db:
        corpus.append(db, base)
    dest = extra.directory(path)
    dest.mkdir()
    old = extra.index(extra.frame(db))
    first = extra.shard(db, dest)
    meta0 = extra.publish(db, dest, old, [first])
    old_time = time.perf_counter() - t
    before = demonstration(db, path)
    digest0 = hashlib.sha256((dest / first["file"]).read_bytes()).hexdigest()
    nrow = db.execute("SELECT max(rowid) FROM docs").fetchone()[0]
    old_counts = corpus.inventory(db)

    t = time.perf_counter()
    with db:
        corpus.append(db, arriving)
    t1 = time.perf_counter()
    updated = extra.index(extra.frame(db), new, old)
    t2 = time.perf_counter()
    second = extra.shard(db, dest, nrow)
    meta1 = extra.publish(db, dest, updated, [first, second])
    t3 = time.perf_counter()
    require(digest0 == hashlib.sha256((dest / first["file"]).read_bytes()).hexdigest(), "old shard changed")
    db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
    after = demonstration(db, path)
    require(before["union"]["target_rank"] is None and after["union"]["target_rank"], "arrival not linked")
    require(after == demonstration(full_db, full_path), "seed query differs from full build")
    full_dest, _ = extra.manifest(full_db, full_path)
    full = json.loads((full_dest / "pairs.json").read_text())
    for name, edges in updated.items():
        require(edges == {tuple(p) for p in full[name]}, "full vs incremental edges: " + name)
    # Compare actual source-level results, not just candidate counts. No raw query hits are printed.
    crosschecks = []
    for q in ("数学专业夏令营经历", "哈工威", "导师名额", "入营"):
        for method in ("literal", "near"):
            def scores(cache, location):
                if method == "literal":
                    rows, _ = corpus.literal(cache, [q], "both", "both", False)
                else:
                    rows, _ = extra.near(cache, location, [q], "both", "both")
                return {r["source_id"]: (r.get("cosine"), r.get("bm25"), r["evidence"]) for r in rows}
            actual = scores(db, path)
            require(actual == scores(full_db, full_path), method + " query discrepancy")
            crosschecks.append({"query": q, "method": method, "verified_sources": len(actual)})
    removed = {ch: len(old[ch] - updated[ch]) for ch in old}
    inserted = {ch: len(updated[ch] - old[ch]) for ch in old}
    db.close()
    return {
        "split": "sha256('arrival-1:'+article_id) startswith 0, plus disclosed teaching overrides",
        "old_counts": old_counts, "arriving_counts": dict(Counter(d["kind"] for d in arriving)),
        "old_seconds": old_time, "delta_seconds": {"sqlite_append": t1-t, "structure": t2-t1,
        "sparse_and_publish": t3-t2, "total": t3-t}, "old": meta0, "updated": meta1,
        "new_pairs": inserted, "retired_pairs": removed, "old_matrix_unchanged": True,
        "verified_equal_all_4_pair_sets": True, "fts_integrity": "ok", "verified_queries": crosschecks,
        "teaching_probe": {"seed": SEED, "query": TITLE, "forced_arrival": ARRIVAL,
                           "before": before, "after": after},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("db", type=Path)
    args = parser.parse_args()
    start = time.perf_counter()
    result = {"start": now()}
    db = corpus.open_cache(args.db)
    result["control"] = control(db, args.db)
    result["teaching_titles"] = comparison(db, args.db)
    with tempfile.TemporaryDirectory(dir=args.db.resolve().parent) as tempdir:
        result["incremental"] = delta(db, args.db, Path(tempdir))
    db.close()
    result.update(end=now(), seconds=time.perf_counter()-start,
                  linux_peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
