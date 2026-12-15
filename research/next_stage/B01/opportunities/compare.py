"""Replay eligibility displacement and quantify when a vacant application slot matters."""
import argparse
import csv
import hashlib
import json
import sqlite3
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OLD_B = ROOT / "research/B/20261213_quant_study"
RANKS = OLD_B / "final_conditions/inputs/rank_inputs.csv"
CLOCK = OLD_B / "continuation/options_joint_next/results/clock.csv"
CORPUS = ROOT / "data/current/current_fusion.sqlite"
HERE = Path(__file__).resolve().parent


def read_rows(path, delimiter=","):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def write_rows(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def selected_positions(sequence, excluded):
    eligible = [i for i, label in enumerate(sequence, 1) if label not in excluded]
    return set(eligible[:sequence.count("R")])


def eligibility(out):
    groups = []
    for row in read_rows(RANKS):
        if row["omitted"]:
            continue
        seq = row["sequence"]
        assert len(seq) >= int(row["listed"]) == seq.count("R")
        before = selected_positions(seq, "CAH")
        after = selected_positions(seq, "ECAH")
        lost, added = before - after, after - before
        assert len(lost) == len(added) and all(seq[i - 1] == "E" for i in lost)
        groups.append(dict(
            cohort=row["key"], first=row["first"], art=row["art"], seats=len(after),
            cet4_gaps=seq.count("E"), at_cutoff=len(lost),
            restored_listed=sum(seq[i - 1] == "R" for i in added),
            displaced_positions=" ".join(map(str, sorted(lost))),
            entrant_positions=" ".join(map(str, sorted(added))),
            entrant_labels=" ".join(seq[i - 1] for i in sorted(added)),
        ))
    write_rows(out / "rank_positions.csv", groups)
    by_cohort = defaultdict(list)
    for row in groups:
        by_cohort[row["cohort"], "all"].append(row)
        by_cohort[row["cohort"], "art" if row["art"] == "1" else "rest"].append(row)
    summary = []
    for (cohort, scope), rows in sorted(by_cohort.items()):
        summary.append(dict(
            cohort=cohort, scope=scope, groups=len(rows),
            affected_groups=sum(r["at_cutoff"] > 0 for r in rows),
            **{k: sum(r[k] for r in rows)
               for k in ("seats", "cet4_gaps", "at_cutoff", "restored_listed")},
        ))
    write_rows(out / "rank_position_summary.csv", summary)


def minute(time):
    hour, minute = map(int, time.split(":"))
    return hour * 60 + minute


def timing(out):
    cases = [r for r in read_rows(CLOCK) if r["source_id"] == "ZH-5D6B4709C1"]
    delta = {r["event_kind"]: minute(r["end"]) - minute(r["start"]) for r in cases}
    rows = []
    for event, difference in delta.items():
        for buffer in (0, 10):
            for interval in (0, 15):
                rows.append(dict(event=event, reported_gap_min=difference, buffer_min=buffer,
                                 relative_time_error_min=interval,
                                 possible_extension_min=max(0, difference+buffer+1-interval),
                                 guaranteed_extension_min=max(0, difference+buffer+1+interval)))
    write_rows(out / "deadline_extensions.csv", rows)


def slots(out):
    rows = []
    # Ages are sensitivity inputs in hours, rather than reported timestamps.
    for label, ages in (
        ("one_vacant", []),
        ("all_recent", [(0, 0)] * 3),
        ("earliest_slot_32h_old", [(32, 32), (20, 20), (10, 10)]),
        ("earliest_notice_10h_old", [(10, 10), (8, 8), (4, 4)]),
        ("submission_ages_unconfirmed", [(0, 48)] * 3),
    ):
        lower = min((48 - high for _, high in ages), default=0)
        upper = min((48 - low for low, _ in ages), default=0)
        for deadline in (12, 24, 48):
            buffer = 1
            for early_release in (None, 4):
                release_low, release_high = lower, upper
                if ages and early_release is not None:
                    release_low = min(lower, early_release)
                    release_high = min(upper, early_release)
                rows.append(dict(
                    scenario=label, deadline_h=deadline, processing_h=buffer,
                    guaranteed_release_by_h=early_release if early_release is not None else "",
                    earliest_release_h=release_low, latest_release_h=release_high,
                    possible=int(release_low + buffer <= deadline),
                    guaranteed=int(release_high + buffer <= deadline),
                ))
    write_rows(out / "slot_windows.csv", rows)


def source_spans(out):
    rows = []
    uri = CORPUS.as_uri() + "?mode=ro&immutable=1"
    with sqlite3.connect(uri, uri=True) as db:
        for row in read_rows(HERE / "source_anchors.psv", "|"):
            source_text, sha = db.execute(
                "SELECT text,sha FROM source_documents WHERE source_id=?", (row["source_id"],),
            ).fetchone()
            first = source_text.index(row["quote"])
            assert source_text.count(row["quote"]) == 1
            rows.append(dict(**row, sha=sha, start=first, end=first + len(row["quote"])))
    # JSON preserves literal source characters without CSV line diff ambiguity.
    (out / "source_spans.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=False)
    eligibility(out)
    timing(out)
    slots(out)
    source_spans(out)
    inputs = (RANKS, CLOCK, CORPUS, HERE / "source_anchors.psv", Path(__file__).resolve())
    (out / "inputs.json").write_text(json.dumps({
        str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs
    }, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
