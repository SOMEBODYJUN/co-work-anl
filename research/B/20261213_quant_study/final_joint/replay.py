"""Resolve review anchors and compute how gate-specific timing changes the evidence."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import sqlite3

from screen import HERE, ROOT, A, corpus, write

INPUT = HERE / "actions.psv"
DB = ROOT / "data/current/current_fusion.sqlite"
A_INPUT = A / "outputs/holdout_connections_v9/current.json"


def read_rows(path: Path, delimiter: str = ","):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


def verify_a(docs):
    origin = json.loads(A_INPUT.read_text())
    anchors = []
    for topic, topic_result in origin["conclusions"].items():
        for item in topic_result.get("evidence", []):
            doc = docs[item["id"]]
            assert doc["sha"] == item["sha"]
            assert doc["text"][item["start"]:item["end"]] == item["quote"]
            anchors.append(dict(topic=topic, source_id=item["id"], source_sha=item["sha"],
                                start=item["start"], end=item["end"], quote=item["quote"]))
    return anchors


def assemble():
    docs, ids, _, _ = corpus()
    candidates = {r["source_id"]: dict(r, panel="primary")
                  for r in read_rows(HERE / "locked/candidates.csv")}
    candidates.update({r["source_id"]: dict(r, panel="followup", from_A="0")
                       for r in read_rows(HERE / "follow_locked/candidates.csv")})
    records, evidence = [], []
    with sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        for row in read_rows(INPUT, "|"):
            key, sid = row["key"], row["source_id"]
            assert None not in row and sid in candidates
            doc = docs[sid]
            assert doc["kind"] == "article", key
            assert candidates[sid]["sha"] == doc["sha"], key
            assert row["timing"] in {"before", "after", "none", "unknown"}, key
            assert row["basis"] in {"direct", "context"}, key
            assert all(row[k] in {"0", "1", "?"}
                       for k in ("eligibility", "did_prepare", "opened", "advanced")), key
            assert row["timing"] not in {"before", "after"} or row["did_prepare"] == "1", key
            assert (row["timing"] == "none") == (row["did_prepare"] == "0"), key
            assert row["advanced"] != "1" or row["opened"] == "1", key
            if row["notice_days_min"]:
                assert 0 <= int(row["notice_days_min"]) <= int(row["notice_days_max"]), key
                assert row["days_basis"], key
            for needle in row.pop("anchors").split("~"):
                start = doc["text"].find(needle)
                if not needle or start == -1 or doc["text"].count(needle) != 1:
                    raise ValueError(f"{key}: nonunique or missing anchor {needle!r}")
                evidence.append(dict(key=key, source_id=sid, source_sha=doc["sha"],
                                     start=start, end=start + len(needle), quote=needle))
            result = dict(row, panel=candidates[sid]["panel"], family=ids[sid]["family"], source_sha=doc["sha"],
                          prior=candidates[sid]["prior"], from_a=candidates[sid]["from_A"])
            if app_id := row["application_id"]:
                match = db.execute(
                    """SELECT source_docs, person_id, school, program, phase,
                              activity_entry_value, attendance_value
                         FROM application_analysis_wide WHERE application_id=?""", (app_id,)
                ).fetchone()
                assert match is not None and sid in json.loads(match[0]), (key, app_id)
                assert match[4] in {row["phase"], "other_or_unknown"} or row["phase"] == "unknown", (key, match)
                values = match[1:]
            else:
                values = [""] * 6
            result.update(zip(("wide_person_id", "wide_school", "wide_program", "wide_phase",
                               "wide_entry", "wide_attendance"), values, strict=True))
            records.append(result)
    assert len({r["key"] for r in records}) == len(records)
    assert len({(r["family"], r["project"], r["phase"], r["gate"]) for r in records}) == len(records)
    return records, evidence, verify_a(docs)


def score(records):
    by_gate = {gate: [r for r in records if r["gate"] == gate]
               for gate in sorted({r["gate"] for r in records})}
    by_gate = {"all": records, "new_to_prior_index": [r for r in records if not r["prior"]],
               "with_wide_link": [r for r in records if r["application_id"]],
               "received_signal": [r for r in records if r["eligibility"] == "1"],
               "primary": [r for r in records if r["panel"] == "primary"],
               "followup": [r for r in records if r["panel"] == "followup"], **by_gate}
    summaries = []
    for name, rows in by_gate.items():
        known_prep = [r for r in rows if r["did_prepare"] == "1"]
        for scope in ("direct", "context"):
            counts = Counter(
                r["timing"] if scope == "context" or r["basis"] == "direct" else "unknown"
                for r in known_prep
            )
            # The naive input moves every reported realized action to before the indicated gate.
            # Each unknown action can be before or after, irrespective of eligibility elsewhere.
            summaries.append(dict(panel=name, evidence=scope, paths=len(rows),
                                  families=len({r["family"] for r in rows}),
                                  known_entry_and_started=sum(
                                      r["eligibility"] != "?" and r["opened"] != "?" for r in rows),
                                  known_entry_started_and_preparation=sum(
                                      r["eligibility"] != "?" and r["opened"] != "?"
                                      and r["did_prepare"] != "?" for r in rows),
                                  confirmed_prepared=len(known_prep),
                                  designated_before=counts["before"],
                                  designated_after=counts["after"],
                                  timing_unknown=counts["unknown"],
                                  invalid_pre_signal_min=counts["after"],
                                  invalid_pre_signal_max=counts["after"] + counts["unknown"],
                                  explicitly_unprepared=sum(r["did_prepare"] == "0" for r in rows),
                                  concrete_after_started=sum(
                                      r["opened"] == "1" and r["timing"] == "after"
                                      and (scope == "context" or r["basis"] == "direct") for r in rows)))
    return summaries


def windows(records):
    include = [r for r in records if r["notice_days_min"]]
    results = []
    groups = {
        "all": include,
        "signal_or_task": [r for r in include if r["days_kind"] in {"signal", "task"}],
        "last_order": [r for r in include if r["days_kind"] == "order"],
        "at_venue": [r for r in include if r["days_kind"] == "at_venue"],
    }
    # Calendar margins summarize available time. Workload thresholds are scenarios.
    for name, rows in groups.items():
        for days in (1, 2, 3, 5, 7, 10, 14):
            fewer = []
            uncertain = []
            for row in rows:
                if int(row["notice_days_max"]) < days:
                    fewer.append(row["key"])
                elif int(row["notice_days_min"]) < days:
                    uncertain.append(row["key"])
            results.append(dict(panel=name, days=days, n=len(rows), too_short_lo=len(fewer),
                                too_short_hi=len(fewer) + len(uncertain),
                                keys_too_short="|".join(fewer), keys_uncertain="|".join(uncertain)))
    return results


def run(output):
    records, evidence, a_anchors = assemble()
    output.mkdir()
    write(output / "matrix.csv", records)
    write(output / "evidence.csv", evidence)
    write(output / "a_evidence.csv", a_anchors)
    write(output / "timing.csv", score(records))
    write(output / "windows.csv", windows(records))
    info = {
        "inputs": {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest()
                   for p in (INPUT, DB, A_INPUT, HERE / "locked/candidates.csv",
                             HERE / "follow_locked/candidates.csv", Path(__file__))},
        "paths": len(records),
        "sources": len({r["source_id"] for r in records}),
        "families": len({r["family"] for r in records}),
        "unique_applications_with_wide_link": len({r["application_id"] for r in records if r["application_id"]}),
        "days_kind": "descriptive calendar margins; the row days_basis states the actual trigger",
        "assumptions": "localized narrated action, contextual orders separated; row bounds allow free completion",
    }
    (output / "run.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
