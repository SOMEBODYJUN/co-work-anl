"""Audit what the same assessment records support at different evidence levels."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "closure_20261215"
RESULT_FIRST = HERE.parent / "personal_assessment"
BASE = run_path(str(PREVIOUS / "run.py"))
ROOT = BASE["ROOT"]


def read_psv(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="|"))


def compare(panel, rows):
    for label, rank, cet, outcome in (
        ("asof_pass", "rank", {"1"}, "individual_gate_outcome"),
        ("asof_known_status", "rank", {"0", "1"}, "individual_gate_outcome"),
        ("season_report", "rank_report", {"0", "1"}, "individual_gate_outcome"),
        ("season_report_and_context_outcome", "rank_report", {"0", "1"}, "context_outcome"),
    ):
        cet_field = "cet_report" if rank == "rank_report" else "cet"
        for name, extra in (
            ("credentials", ()),
            ("assessed_own_action", ("work", "action", "target")),
            ("with_gate_outcome", ("work", "action", "target", outcome)),
            ("with_receipt", ("work", "action", "target", outcome, "receipt")),
        ):
            observed = []
            possible = []
            for row in rows:
                joint = [row[rank], *[row[field] for field in extra]]
                if row[cet_field] in cet and all(v == "1" for v in joint):
                    observed.append(row)
                if row[cet_field] in cet | {"?"} and all(v != "0" for v in joint):
                    possible.append(row)
            yield {
                "panel": panel, "evidence": label, "target": name, "gates": len(rows),
                "sources": len({row["source"] for row in rows}),
                "observed_gates": len(observed),
                "observed_sources": len({row["source"] for row in observed}),
                "possible_gates": len(possible),
                "possible_sources": len({row["source"] for row in possible}),
                "observed_ids": ";".join(row["id"] for row in observed),
                "possible_ids": ";".join(row["id"] for row in possible),
            }


def run(output):
    previous = read_psv(PREVIOUS / "cases.psv")
    later = read_psv(RESULT_FIRST / "cases.psv")
    # S03 replaces K04 for the same September interview. The coding difference is recorded upstream.
    original = [r for r in previous if r["id"] != "K04"] + later
    fields = ("id", "source", "scope", "gate", "rank", "cet",
              "receipt", "work", "action", "target", "individual_gate_outcome")
    rows = [{key: r[key] for key in fields} for r in original if r["scope"] == "admission"]
    assert len(rows) == 20
    for row in rows:
        row.update(rank_report=row["rank"], cet_report=row["cet"],
                   context_outcome=row["individual_gate_outcome"])
    original_panel = [row.copy() for row in rows]
    rows.append(dict(
        id="S15", source="ZH-0675D3439B", scope="admission",
        gate="中山大学人工智能夏营面试", rank="?", cet="?", receipt="?", work="1",
        action="?", target="1", individual_gate_outcome="?", rank_report="?",
        cet_report="?", context_outcome="?",
    ))
    indexed = {r["id"]: r for r in rows}
    assert len(indexed) == len({(r["source"], r["gate"]) for r in rows}) == 21
    documents = {doc["source_id"]: doc for doc in BASE["read_jsonl"](BASE["ARTICLES"])}
    comments = Counter(row["thread_id"] for row in BASE["read_jsonl"](BASE["COMMENTS"]))
    review = read_psv(HERE / "review.psv")
    evidence = []
    updates = {"rank_asof": "rank", "rank_season": "rank_report",
               "cet_season": "cet_report", "rank_context_outcome": "context_outcome",
               "own_work": "work"}
    for item in review:
        row = indexed[item["id"]]
        assert item["source"] == row["source"]
        doc = documents[row["source"]]
        quote = item["quote"]
        assert doc["text"].count(quote) == 1, item
        start = doc["text"].index(quote)
        evidence.append({**item, "sha": doc["sha"], "start": start,
                         "end": start + len(quote), "comments": comments[doc["thread_id"]]})
        if item["field"] in updates:
            row[updates[item["field"]]] = item["value"]

    counts = list(compare("panel_without_supplement", original_panel))
    counts.extend(compare("same_gates_after_review", rows[:-1]))
    counts.extend(compare("add_status_question", rows))
    counts.extend(compare("separate_team_project_path", [r for r in rows if r["id"] != "K02"]))

    need = []
    evidence_fields = ("rank", "cet", "work", "action", "target", "individual_gate_outcome")
    for row in rows:
        if any(row[key] == "0" for key in evidence_fields if key != "cet"):
            continue
        unknown = [key for key in evidence_fields if row[key] == "?"]
        need.append({"id": row["id"], "source": row["source"], "gate": row["gate"],
                     "open_fields": ";".join(unknown), "minimum_open_fields": len(unknown),
                     "also_needs_receipt": int(row["receipt"] == "?")})
    need.sort(key=lambda r: (r["minimum_open_fields"], r["source"], r["id"]))
    output.mkdir(parents=True)
    for name, values in (("matrix", rows), ("coverage", counts),
                         ("next_evidence", need), ("evidence", evidence)):
        BASE["write_csv"](output / f"{name}.csv", values)
    files = (BASE["ARTICLES"], BASE["COMMENTS"], PREVIOUS / "cases.psv",
             PREVIOUS / "run.py", RESULT_FIRST / "cases.psv", HERE / "review.psv", Path(__file__))
    provenance = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in files}
    (output / "inputs.json").write_text(json.dumps(provenance, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
