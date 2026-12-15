"""Freeze two source-family-disjoint batches without reading for outcomes."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import sys

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "research/A/20261212_language_study/tools"))
import corpus

PATTERN = re.compile(r"(?:ZH|XH|TI)-[A-F0-9]{10}")
STRATA = ("long", "short_comment_rich", "multiple_voices", "other_genre")
EXPOSURE_SCOPES = (
    ("research/A", {".md", ".csv", ".json", ".jsonl"}),
    ("research/next_stage", {".md"}),
    ("research/knowledge_transfer", {".md"}),
    ("verification", {".md"}),
    ("plans/next_work_20261214/package/teaching", {".md", ".jsonl"}),
    ("plans/next_work_20261214/package/evidence/experiments/reading", {".md", ".json", ".jsonl"}),
)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def strata(article, comments):
    source = article["text"]
    return {
        "long": len(source) >= 2800,
        "short_comment_rich": len(source) <= 1100 and len(comments) >= 4,
        "multiple_voices": any(word in source for word in ("同学", "朋友", "老师说", "有人")) and len(source) >= 850,
        "other_genre": any(word in article["title"] for word in ("就业", "工作", "培养", "导师", "考研", "实习", "疑问"))
                       and len(source) >= 120,
    }


def freeze():
    articles = list(corpus.read_source("articles"))
    comments = list(corpus.read_source("comments"))
    by_thread = defaultdict(list)
    for comment in comments:
        by_thread[comment["thread_id"]].append(comment)
    parents = {article["source_id"]: article["source_id"] for article in articles}

    def family(source_id):
        while parents[source_id] != source_id:
            parents[source_id] = parents[parents[source_id]]
            source_id = parents[source_id]
        return source_id

    seen = {}
    for article in articles:
        article_id = article["source_id"]
        meta = article["meta"]
        keys = []
        if article["text"].strip():
            keys.append(("text", digest(re.sub(r"\s+", "", article["text"]))))
        if meta.get("platform") and meta.get("author_key_hash"):
            keys.append(("author", meta["platform"], meta["author_key_hash"]))
        for key in keys:
            prior = seen.setdefault(key, article_id)
            left, right = sorted((family(prior), family(article_id)))
            parents[right] = left

    exposed_ids = set()
    for directory, extensions in EXPOSURE_SCOPES:
        for path in (REPO / directory).rglob("*"):
            if path.is_file() and path.suffix in extensions and "A00" not in path.parts:
                exposed_ids.update(PATTERN.findall(path.name))
                exposed_ids.update(PATTERN.findall(path.read_text(errors="replace")))
    comment_roots = {comment["source_id"]: comment["thread_id"] for comment in comments}
    exposed_ids = {comment_roots.get(sid, sid) for sid in exposed_ids}
    excluded = {family(sid) for sid in exposed_ids if sid in parents}
    pool = sorted(articles, key=lambda article: digest("A00-20261215-v1:" + article["source_id"]))
    groups = defaultdict(list)
    for sid in parents:
        groups[family(sid)].append(sid)
    selected = []
    for batch in (1, 2):
        for stratum in STRATA:
            for article in pool:
                sid = article["source_id"]
                replies = by_thread[sid]
                chars = len(article["text"]) + sum(len(comment["text"]) for comment in replies)
                group = family(sid)
                if group in excluded or not 180 <= chars <= 4900 or not strata(article, replies)[stratum]:
                    continue
                selected.append({
                    "batch": batch, "selection_stratum": stratum, "thread_id": sid, "family": group,
                    "family_members": sorted(groups[group]), "text_and_comment_chars": chars,
                    "comments": len(replies), "evidence": {row["source_id"]: row["sha"]
                    for row in (article, *replies)},
                })
                excluded.add(group)
                break
            else:
                raise ValueError(f"No unused seed for {batch=} {stratum=}")
    return {"source_files": corpus.INPUTS, "source_counts": [len(articles), len(comments)],
            "exposure_scope": {directory: sorted(suffixes) for directory, suffixes in EXPOSURE_SCOPES},
            "documented_exposed_families": len(excluded) - len(selected),
            "bounds": "180–4900正文加评论字符，一串完整；哈希排序，无按结果择材。范围只限已查记录，不能证明历史未读。作者键/正文精确副本为隔离近似。",
            "selection_salt": "A00-20261215-v1:", "seeds": selected}


def build_batch1_cache(path, manifest):
    hidden = {source for seed in manifest["seeds"] if seed["batch"] == 2
              for source in seed["family_members"]}
    path.touch(exist_ok=False, mode=0o600)
    try:
        with sqlite3.connect(path) as db:
            corpus.initialize(db)
            corpus.append(db, (row for row in corpus.documents() if row["thread_id"] not in hidden))
            db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
            print(json.dumps({"batch": 1, "excluded_threads": len(hidden),
                              "indexed": corpus.inventory(db)}, ensure_ascii=False))
    except Exception:
        path.unlink()
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("batch1_cache", type=Path)
    args = parser.parse_args()
    frozen = freeze()
    with args.manifest.open("x") as handle:
        json.dump(frozen, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    build_batch1_cache(args.batch1_cache, frozen)
