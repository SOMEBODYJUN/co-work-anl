"""Rebuild the A corpus coverage inventory from actual reading artifacts."""

from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
A = ROOT / "research/A"


def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return list(map(json.loads, stream))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def relative(path):
    return path.relative_to(ROOT).as_posix()


def compare_materials(saved, originals):
    compare = lambda row: (row["source_id"], row["title"] or "", row["text"])
    return sorted(map(compare, saved)) == sorted(map(compare, originals))


def historical_readings(threads):
    history = defaultdict(list)
    experiment = A / "20261212_language_study/outputs"
    for path in sorted((experiment / "m2").glob("*.json")):
        fused = read_json(path)
        sid = fused["source_id"]
        thread = threads[sid]
        expected = sorted(row["source_id"] for row in thread)
        arms = [fused] + [
            read_json(experiment / arm / f"{sid}.first.json") for arm in ("primary", "independent")
        ]
        if all(
            row.get("source_sha") == thread[0]["sha"] and sorted(row.get("read_sources", [])) == expected
            for row in arms
        ):
            history[sid].append(relative(path))
    for directory, packet_subdirectory in [
        ("round01", "improved"), ("round02", "improved"), ("round03", "improved"), ("v5_p2", "packets")
    ]:
        base = A / directory
        for path in sorted((base / packet_subdirectory).glob("*.json")):
            paper = read_json(path)
            sid = paper.get("thread_id")
            if sid not in threads or not paper.get("records"):
                continue
            material = base / "materials" / f"{sid}.jsonl"
            if material.is_file() and compare_materials(read_jsonl(material), threads[sid]):
                history[sid].append(relative(path))
    return history


def read_threads():
    sources = ROOT / "data/sources"
    threads = {}
    for row in read_jsonl(sources / "articles.jsonl"):
        if row["source_id"] in threads or row["source_id"] != row["thread_id"]:
            raise ValueError(f"invalid article key: {row['source_id']}")
        threads[row["source_id"]] = [row]
    documents = set(threads)
    for row in read_jsonl(sources / "comments.jsonl"):
        if row["source_id"] in documents:
            raise ValueError(f"duplicate document: {row['source_id']}")
        documents.add(row["source_id"])
        threads[row["thread_id"]].append(row)
    return threads, documents


def main():
    threads, documents = read_threads()
    history = historical_readings(threads)
    manifest = HERE.parent / "A01/reading_manifest.csv"
    with manifest.open(encoding="utf-8", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row["status"] == "complete_thread"]
    current = {row["source_id"]: row for row in rows}
    if len(rows) != len(current):
        raise ValueError("duplicate complete reading")
    for sid, row in current.items():
        parts = threads[sid]
        if row["source_sha"] != parts[0]["sha"] or int(row["document_count"]) != len(parts):
            raise ValueError(f"reading coverage mismatch: {sid}")
        for field in ("first_evidence", "verification"):
            if not row[field] or not (ROOT / row[field]).exists():
                raise ValueError(f"missing {field} for {sid}")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "source_id", "sha", "document_count", "chars_with_title", "article_text_present",
        "release_status", "current_receipt", "legacy_outputs",
    ])
    counts = Counter()
    for sid, parts in sorted(threads.items()):
        row = current.get(sid)
        old = history.get(sid, [])
        state = "current_disposition" if row else "legacy_needs_current_comparison" if old else "pending"
        counts[state] += 1
        writer.writerow([
            sid, parts[0]["sha"], len(parts), sum(len(r["title"] or "") + len(r["text"]) for r in parts),
            bool(parts[0]["text"].strip()), state, row["first_evidence"] if row else "", " | ".join(old),
        ])
    print(json.dumps({
        "threads": len(threads), "comments": len(documents) - len(threads),
        "legacy_with_current": len(current.keys() & history.keys()), "status": dict(counts),
    }, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
