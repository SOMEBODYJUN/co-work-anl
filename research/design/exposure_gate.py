"""Report known A/B source exposure before reserving a new validation cohort.

This is an exclusion check, not a certificate of unseen families: author,
repost and continuation links still require a separate documented review.
Candidate lists, search hits and A's pending state are never treated as reads.
"""

import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def jsonl(path):
    with (ROOT / path).open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def build():
    coverage_path = "research/next_stage/G01_A/coverage_release.csv"
    coverage = rows(coverage_path)
    hashes = {row["source_id"]: row["sha"] for row in coverage}
    universe = set(hashes)
    if len(universe) != len(coverage):
        raise ValueError("duplicate A coverage source ID")
    exposed = defaultdict(set)

    def record(sid, provenance):
        # Some B evidence targets a comment, whose independent unit here is
        # the parent thread. A malformed ID must not silently become eligible.
        thread = sid.split(":comment-")[0]
        if thread not in universe:
            raise ValueError(f"unknown article/comment source ID: {sid}")
        exposed[thread].add(provenance)

    for row in coverage:
        if row["release_status"] != "pending":
            record(row["source_id"], f"A:{row['release_status']}:{coverage_path}")

    window = "research/next_stage/G01_A/batch_reports/w07/window.json"
    frozen = json.loads((ROOT / window).read_text(encoding="utf-8"))["window"]
    for channel in ("first", "audit_first"):
        base = f"research/next_stage/G01_A/batch_reports/w07/{channel}"
        seen = []
        for pack in range(1, 17):
            path = f"{base}/pack{pack}.jsonl"
            seen.extend(row["source_id"] for row in jsonl(path))
        expected = {row["source_id"] for row in frozen}
        if len(seen) != len(expected) or set(seen) != expected:
            raise ValueError(f"{base}: locked read set does not match frozen window")
        for sid in seen:
            record(sid, f"A:w07_{channel}:{window}")

    claims = "research/next_stage/A01/claims.jsonl"
    for claim in jsonl(claims):
        for evidence in claim["evidence"]:
            record(evidence["source_id"], f"A:claim_evidence:{claims}")

    b_primary = "research/next_stage/G01_B/batch_reports/corpus_question_expansion/primary_source_read.json"
    for row in json.loads((ROOT / b_primary).read_text(encoding="utf-8"))["reads"]:
        record(row["source"], f"B:primary_read:{b_primary}")

    b_main = "research/next_stage/G01_B/batch_reports/middle_rank_gate_window_20261217/main_read.jsonl"
    for row in jsonl(b_main):
        record(row["source"], f"B:main_read:{b_main}")

    # The B coverage receipt says these windows were actually disposed/read;
    # other frozen *candidate* lists have no such guarantee and are omitted.
    b_windows = (
        ("first_gate_window/candidates.csv", "source"),
        ("own_work_window/candidates.csv", "source"),
        ("third_gate_window_20261217/selected.csv", "source"),
        ("fourth_gate_window_20261217/selected.csv", "source"),
        ("fifth_semantic_window_20261217/selected.csv", "source"),
        ("a02_neighbors_20261217/read.csv", "thread_id"),
    )
    for suffix, key in b_windows:
        path = f"research/next_stage/G01_B/batch_reports/{suffix}"
        for row in rows(path):
            record(row[key], f"B:disposed_or_read:{path}")

    # Existing B audit contains positive evidence of earlier use, but is not
    # an exhaustive registry. Keep this weaker provenance distinct from reads.
    b_history = "research/next_stage/G01_B/batch_reports/a02_neighbors_20261217/source_history.csv"
    for row in rows(b_history):
        if row["prior_table_hits"] and int(row["prior_table_hits"]) > 0:
            record(row["source_id"], f"B:prior_table_hit:{b_history}")
    return hashes, exposed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_ids", nargs="*", help="article IDs (or comment IDs)")
    parser.add_argument("--ids-file", type=Path, help="one article or comment ID per line")
    parser.add_argument("--reject-known", action="store_true", help="exit 1 if any known exposure")
    args = parser.parse_args()
    ids = args.source_ids + (args.ids_file.read_text(encoding="utf-8").splitlines() if args.ids_file else [])
    if not ids or any(not sid.strip() for sid in ids):
        parser.error("supply nonempty IDs; an empty cohort has no validation meaning")
    try:
        hashes, exposed = build()
        result = []
        for sid in ids:
            thread = sid.strip().split(":comment-")[0]
            if thread not in hashes:
                raise ValueError(f"unknown article/comment source ID: {sid}")
            result.append({"requested_id": sid.strip(), "thread_id": thread,
                           "article_sha": hashes[thread],
                           "known_exposed": thread in exposed,
                           "provenance": sorted(exposed[thread]),
                           "family_review_required": True})
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))
    print(json.dumps({"results": result,
                      "interpretation": "no known exposure is not proof of a new author/repost/continuation family or an exhaustive B history"}, ensure_ascii=False, indent=2))
    if args.reject_known and any(row["known_exposed"] for row in result):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
