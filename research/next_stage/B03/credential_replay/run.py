"""Compare dated versus end-of-cycle credentials on sourced observations."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "asof_evidence"))
from run import ARTICLES, COMMENTS, ROOT, load_jsonl, locate, read, save


CUTS = (425, 480, 500)


def threshold(lower, upper, cutoff):
    if lower and int(lower) >= cutoff:
        return "1"
    if upper and int(upper) < cutoff:
        return "0"
    return "?"


def run(output):
    documents = {d["source_id"]: d for d in load_jsonl(ARTICLES)}
    comments = load_jsonl(COMMENTS)
    observations = read("../credential_replay/observations.psv")
    by_id = {r["id"]: r for r in observations}
    assert len(by_id) == len(observations)
    anchors = []
    for item in read("../credential_replay/anchors.psv"):
        ids = item["ids"].split()
        assert all(by_id[i]["source"] == item["source"] for i in ids)
        anchors.append({
            "ids": item["ids"], "role": item["role"],
            **locate(documents[item["source"]], item["quote"]),
        })
    assert {i for a in anchors for i in a["ids"].split()} == set(by_id)

    matrix = []
    for row in observations:
        for moment in ("cycle", "gate"):
            lower, upper = (row[f"cet_{moment}_{bound}"] for bound in ("low", "high"))
            assert not (lower and upper) or int(lower) <= int(upper), row
        for cutoff in CUTS:
            record = {"cutoff": cutoff, **row}
            for moment in ("cycle", "gate"):
                record[f"cet_{moment}"] = threshold(
                    row[f"cet_{moment}_low"], row[f"cet_{moment}_high"], cutoff)
            record["compare_cet"] = (
                "unknown" if "?" in (record["cet_cycle"], record["cet_gate"])
                else "same" if record["cet_cycle"] == record["cet_gate"] else "changed")
            matrix.append(record)

    comparisons = []
    for cutoff in CUTS:
        batch = [r for r in matrix if r["cutoff"] == cutoff]
        for scope in ("all", "admission", "mentor", "internship", "outreach", "activity",
                      "certificate", "screen", "composite"):
            group = batch if scope == "all" else [r for r in batch if r["scope"] == scope]
            work = [r for r in group if r["identity"] == "explicit"
                    and r["actual_action"] == r["asked"] == "1"]
            joint = [r for r in work if "?" not in (r["cet_gate"], r["rank_at_gate"])]
            measures = {
                "observations": group,
                "changed_cet": [r for r in group if r["compare_cet"] == "changed"],
                "unresolved_cet": [r for r in group if r["compare_cet"] == "unknown"],
                "linked_action_and_assessment": work,
                "above_plus_timed_credential": joint,
                "above_plus_individual_gate_result": [r for r in joint if r["result_scope"] == "gate"],
                "above_timed_plus_rank_document": [r for r in joint if r["rank_proof"] == "明示可用"],
            }
            for measure, rows in measures.items():
                comparisons.append({
                    "cutoff": cutoff, "scope": scope, "measure": measure, "rows": len(rows),
                    "source_authors": len({r["source"] for r in rows}),
                    "ids": " ".join(r["id"] for r in rows),
                })

    sources = []
    for sid in sorted({r["source"] for r in observations}):
        doc = documents[sid]
        sources.append({
            "source": sid, "length": len(doc["text"]), "comments":
            sum(c["thread_id"] == doc["thread_id"] for c in comments), "sha256": doc["sha"]
        })
    output.mkdir()
    for name, rows in (("sources.csv", sources), ("evidence.csv", anchors),
                       ("matrix.csv", matrix), ("comparisons.csv", comparisons)):
        save(output, name, rows)
    paths = (ARTICLES, COMMENTS, Path(__file__), HERE.parent / "asof_evidence" / "run.py",
             HERE / "observations.psv", HERE / "anchors.psv")
    hashes = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (output / "inputs.json").write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new output directory")
    run(parser.parse_args().output)
