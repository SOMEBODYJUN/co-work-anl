"""Freeze the prior phase-update target/dependency frame and retrieve new timing leads."""
from __future__ import annotations

import argparse
import csv
import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
OLD = ROOT / "research/B/v0.9_recovered/analysis/phase_update_predictions.csv"
EVENTS = ROOT / "research/B/v0.9_recovered/data/all_named_frozen.csv"
A_INPUTS = ROOT / "research/A/20261212_language_study/inputs"
DB = ROOT / "data/current/current_fusion.sqlite"
OVERLAP = re.compile(r"(?:夏令营.{0,12}预推免|预推免.{0,20}夏令营).{0,36}(?:重叠|同时|还没|已[经]?|先|之前)|(?:七|八|7|8)月.{0,20}(?:报[^。；\n]{0,8}预推免|预推免.{0,12}报)|(?:夏令营|夏营).{0,22}(?:九|9)月")
ORDERING = re.compile(r"(?:出结果|出名单|公布|收到|收到通知|未通知|没收到|已出|获邀).{0,32}(?:预推免|报了|报名|申请|截止)|(?:预推免.{0,15}报名|报名|申请|截止).{0,32}(?:出结果|出名单|公布|收到|未通知|没收到)")


def export(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    with OLD.open(encoding="utf-8-sig", newline="") as handle:
        targets = {row["event_id"] for row in csv.DictReader(handle)}
    with EVENTS.open(encoding="utf-8-sig", newline="") as handle:
        events = {row["event_id"]: row for row in csv.DictReader(handle)}
    with sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        db.row_factory = sqlite3.Row
        dependencies = [dict(row) for row in db.execute("""
            SELECT target_event_id, person_id, consumed_summer_event_id, consumed_I,
                   ordering_basis, notification_before_target_submission
            FROM phase_update_dependencies ORDER BY person_id, target_event_id, consumed_summer_event_id
        """)]
        assert {r["target_event_id"] for r in dependencies} == targets
        old_sources = set()
        for row in dependencies:
            target = events[row["target_event_id"]]
            earlier = events[row["consumed_summer_event_id"]]
            for prefix, event in (("target", target), ("earlier", earlier)):
                for field in ("doc_id", "school", "department", "program", "degree"):
                    row[prefix + "_" + field] = event[field]
                old_sources.add(event["doc_id"])
        docs = db.execute("SELECT source_id, thread_id, kind, title, text, sha FROM source_documents ORDER BY source_id").fetchall()

    work_a_sources = {file.stem for file in A_INPUTS.glob("*.json")}
    leads = []
    for row in docs:
        text = row["text"]
        for name, expression in (("phase_overlap", OVERLAP), ("order_marker", ORDERING)):
            for match in expression.finditer(text):
                leads.append(dict(source_id=row["source_id"], thread_id=row["thread_id"], kind=row["kind"],
                                  title=row["title"], channel=name, start=match.start(), end=match.end(),
                                  quote=match.group(), source_sha=row["sha"],
                                  old_phase_source=int(row["thread_id"] in old_sources),
                                  work_a_input=int(row["thread_id"] in work_a_sources)))
    export(output / "dependencies.csv", dependencies)
    export(output / "leads.csv", leads)
    summary = dict(
        corpus_articles=sum(row["kind"] == "article" for row in docs),
        corpus_comments=sum(row["kind"] == "comment" for row in docs),
        old_target_events=len(targets), old_reported_people=len({r["person_id"] for r in dependencies}),
        old_distinct_earlier_events=len({r["consumed_summer_event_id"] for r in dependencies}),
        old_links=len(dependencies), old_sources=len(old_sources),
        old_links_verified=sum(r["notification_before_target_submission"] == "verified" for r in dependencies),
        leads=len(leads), lead_threads=len({r["thread_id"] for r in leads}),
        work_a_lead_threads=len({r["thread_id"] for r in leads if r["work_a_input"]}),
    )
    (output / "frame.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
