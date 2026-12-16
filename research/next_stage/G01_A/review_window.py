"""Verify a locked two-reader window and replay the fixed A03 review rule."""

import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path
import sys

from coverage import ROOT, read_json, read_jsonl


def check_anchors(anchors, part_ids, documents):
    for ref in anchors:
        original = documents[ref["source_id"]]
        if (ref["source_id"] not in part_ids or ref["sha"] != original["sha"]
            or ref["field"] not in ("title", "text")
            or not 0 <= ref["start"] < ref["end"] <= len(original[ref["field"]])
            or original[ref["field"]][ref["start"]:ref["end"]] != ref["quote"]):
            raise ValueError(f"unmatched anchor: {ref}")


def load_role(path, packs, documents):
    rows = {}
    for number, expected in packs.items():
        batch = path / f"pack{number}.jsonl"
        sha = hashlib.sha256(batch.read_bytes()).hexdigest()
        if (path / f"pack{number}.sha256").read_text().split()[0] != sha:
            raise ValueError(f"unmatched first-research lock: {batch}")
        actual = read_jsonl(batch)
        if sorted(row["source_id"] for row in actual) != sorted(expected):
            raise ValueError(f"first reads differ from the frozen pack: {batch}")
        for row in actual:
            sid = row["source_id"]
            if row["read_parts"] != expected[sid]:
                if sorted(row["read_parts"]) != sorted(expected[sid]):
                    raise ValueError(f"missing or additional parts: {sid}")
            check_anchors(row["anchors"], expected[sid], documents)
            rows[sid] = row
    return rows


def review_routes(readings):
    triggered = {sid for sid, row in readings.items() if row["material_change"] or row["uncertainty"]}
    untriggered = sorted(readings.keys() - triggered, key=lambda sid: hashlib.sha256(
        f"A03-20261215-reviewed:{sid}".encode()
    ).hexdigest())
    sample = {sid: "hash_sample" for sid in untriggered[:8]}
    for field in ("zero_increment", "novel_type"):
        for sid in untriggered:
            if readings[sid][field] and sid not in sample:
                sample[sid] = field
                break
    return {sid: "triggered" if sid in triggered else sample.get(sid, "not_selected") for sid in readings}


def check_comparison(window, entries, routes, documents):
    decisions = read_jsonl(window / "audit_first/comparison.jsonl")
    expected = {entry["source_id"]: entry for entry in entries}
    if len(decisions) != len(expected) or {row["source_id"] for row in decisions} != expected.keys():
        raise ValueError("comparison does not cover the frozen window once")
    locks = {}
    for role in ("first", "audit_first"):
        for number in sorted({entry["pack"] for entry in entries}):
            path = window / role / f"pack{number}.jsonl"
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            locks[role, number] = (
                path.relative_to(window).as_posix(), digest,
                [row["source_id"] for row in read_jsonl(path)],
            )
    for row in decisions:
        sid = row["source_id"]
        entry = expected[sid]
        if row["selected_by"] != routes[sid] or not row["observation"] or not row["recommended_action"]:
            raise ValueError(f"incomplete comparison: {sid}")
        for role in ("first", "audit_first"):
            ref = row[role]
            path, sha, members = locks[role, entry["pack"]]
            if (ref["path"] != path or ref["sha256"] != sha or not 1 <= ref["line"] <= len(members)
                or members[ref["line"] - 1] != sid):
                raise ValueError(f"comparison does not reference its locked {role} reading: {sid}")
        check_anchors(row["anchors"], entry["parts"], documents)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("window", type=Path)
    parser.add_argument("--check-comparison", action="store_true")
    args = parser.parse_args()
    frozen = read_json(args.window / "window.json")
    documents = {}
    for name, sha in frozen["sources"].items():
        source = ROOT / "data/sources" / name
        if hashlib.sha256(source.read_bytes()).hexdigest() != sha:
            raise ValueError(f"source version changed: {source}")
        documents.update((row["source_id"], row) for row in read_jsonl(source))
    packs = defaultdict(dict)
    for row in frozen["window"]:
        sid = row["source_id"]
        if sid in packs[row["pack"]]:
            raise ValueError(f"duplicate source in pack: {sid}")
        packs[row["pack"]][sid] = row["parts"]
        parts = [documents[part] for part in row["parts"]]
        if (parts[0]["source_id"] != sid or parts[0]["sha"] != row["sha"]
            or len(parts) != row["comment_count"] + 1
            or sum(len(part["title"] or "") + len(part["text"]) for part in parts) != row["chars_with_title"]):
            raise ValueError(f"window mismatch: {sid}")
    first = load_role(args.window / "first", packs, documents)
    second = load_role(args.window / "audit_first", packs, documents)
    routes = review_routes(first)
    if args.check_comparison:
        check_comparison(args.window, frozen["window"], routes, documents)
    signals = ("material_change", "uncertainty", "zero_increment", "novel_type")
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["source_id", "chars_with_title", *signals, "selected_by"])
    for row in frozen["window"]:
        sid = row["source_id"]
        out.writerow([sid, row["chars_with_title"], *(first[sid][field] for field in signals), routes[sid]])
    print(f"{len(first)} strings, {sum(len(row['anchors']) for row in first.values())} first anchors, "
          f"{sum(len(row['anchors']) for row in second.values())} independent anchors", file=sys.stderr)


if __name__ == "__main__":
    main()
