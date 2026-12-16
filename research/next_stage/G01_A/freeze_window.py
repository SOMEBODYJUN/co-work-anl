"""Select and freeze a reproducible window of previously unassigned threads."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess

from coverage import HERE, ROOT, read_json, read_threads


def order_key(seed, source_id):
    return hashlib.sha256(f"{seed}:{source_id}".encode()).hexdigest()


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def select(coverage, threads, assigned, seed, size, max_chars, min_chars=0):
    entries = []
    used_text = set()
    used_authors = set()
    pack = 1
    pack_chars = 0
    pack_threads = 0
    for row in sorted(coverage, key=lambda row: order_key(seed, row["source_id"])):
        source_id = row["source_id"]
        if source_id in assigned or row["release_status"] != "pending":
            continue
        parts = threads[source_id]
        article = parts[0]
        chars = sum(len(part["title"] or "") + len(part["text"]) for part in parts)
        if (row["sha"] != article["sha"] or int(row["document_count"]) != len(parts)
                or int(row["chars_with_title"]) != chars):
            raise ValueError(f"coverage differs from source: {source_id}")
        if chars < min_chars or (max_chars is not None and chars > max_chars):
            continue
        meta = article["meta"]
        while isinstance(meta, str):
            meta = json.loads(meta)
        meta = meta if isinstance(meta, dict) else {}
        author_key = meta.get("author_key_hash")
        author = (meta.get("platform"), author_key) if author_key else None
        body = "".join(article["text"].split())
        if (author and author in used_authors) or (len(body) >= 20 and body in used_text):
            continue
        if author:
            used_authors.add(author)
        if len(body) >= 20:
            used_text.add(body)
        if pack_threads and (pack_threads == 8 or pack_chars + chars > 12_000):
            pack += 1
            pack_chars = 0
            pack_threads = 0
        entries.append({
            "source_id": source_id,
            "sha": article["sha"],
            "band": "short" if chars <= 1200 else "medium" if chars <= 3500 else "long",
            "chars_with_title": chars,
            "comment_count": len(parts) - 1,
            "parts": [part["source_id"] for part in parts],
            "pack": pack,
        })
        pack_chars += chars
        pack_threads += 1
        if len(entries) == size:
            break
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--size", type=int, default=32)
    parser.add_argument("--min-chars", type=int, default=0)
    parser.add_argument("--max-chars", type=int)
    args = parser.parse_args()
    if args.size < 1 or (args.max_chars is not None and args.max_chars < 1):
        parser.error("size and max-chars must be positive")
    if args.min_chars < 0 or (args.max_chars is not None and args.min_chars > args.max_chars):
        parser.error("min-chars must be nonnegative and at most max-chars")
    coverage_path = HERE / "coverage_release.csv"
    with coverage_path.open(encoding="utf-8", newline="") as stream:
        coverage = list(csv.DictReader(stream))
    prior_windows = sorted((HERE / "batch_reports").glob("*/window.json"))
    assigned = {entry["source_id"] for path in prior_windows for entry in read_json(path)["window"]}
    threads, _ = read_threads()
    if len(coverage) != len(threads) or {r["source_id"] for r in coverage} != threads.keys():
        raise ValueError("coverage does not map one-to-one to the source corpus")
    seed = f"G01-A:{args.destination.parent.name}"
    entries = select(coverage, threads, assigned, seed, args.size, args.max_chars, args.min_chars)
    if not entries:
        raise SystemExit("no unassigned sources meet this window's criteria")
    manifest = {
        "input_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "sources": {name: file_sha(ROOT / "data/sources" / name)
                    for name in ("articles.jsonl", "comments.jsonl")},
        "coverage_sha256": file_sha(coverage_path),
        "excluded_windows": {path.parent.name: file_sha(path) for path in prior_windows},
        "selection": "从待读集排除已分派窗口，同窗去同作者键及相同正文候选，按 SHA256(seed:source_id) 排序。"
                     "保留全部正文与采集评论。每包至多8串和12000字，超长单列。",
        "seed": seed,
        "requested_size": args.size,
        "max_chars": args.max_chars,
        **({"min_chars": args.min_chars} if args.min_chars else {}),
        "window": entries,
    }
    args.destination.parent.mkdir(parents=True, exist_ok=True)
    with args.destination.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    main()
