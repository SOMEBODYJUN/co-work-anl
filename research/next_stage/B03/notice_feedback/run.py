"""Consume A's gate evidence while keeping the original scored cohort replayable."""
import argparse
import csv
import importlib.util
import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "final_joint"
ROOT = HERE.parents[3]
REPLY = ROOT / "research/next_stage/A02/same_work_continuation/B03_reply.json"


def load_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def run(output):
    spec = importlib.util.spec_from_file_location("final_joint", ORIGINAL / "run.py")
    original = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(original)

    reply = json.loads(REPLY.read_text(encoding="utf-8"))
    delta = reply["single_gate_delta"]
    prior_files = ORIGINAL / "results"
    old_matrix = load_csv(prior_files / "matrix.csv")
    evidence = load_csv(prior_files / "evidence.csv")
    old_row, = (r for r in old_matrix if r["row"] == delta["row"].split()[-1])
    assert old_row["source_id"] == delta["source_id"]
    assert old_row["question"] == delta["before"]
    assert old_row["known_topic"] == delta["notice_known_topic"]
    assert old_row["complete"] == delta["complete"]

    start, end = delta["overview_text"]
    with sqlite3.connect(original.DB.as_uri() + "?mode=ro&immutable=1", uri=True) as con:
        body, source_sha = con.execute(
            "SELECT text, sha FROM source_documents WHERE source_id=?", (old_row["source_id"],)
        ).fetchone()
        quote = body[start:end]
        assert quote == "先用一分钟介绍一下前面提到的这个Agent"
        assert body.count(quote) == 1

    evidence.append(dict(row=old_row["row"], role="overview", quote=quote,
                         source_id=old_row["source_id"], source_sha=source_sha, start=start, end=end))
    new_row = dict(old_row, question=delta["recommended_if_including_overview"], question_linked="1",
                   notes="明确要求一分钟介绍指定作品。随后抽到的项目题与作答仍未知。候补属综合考核。")
    matrix = [new_row if r["row"] == new_row["row"] else r for r in old_matrix]
    outputs = []
    comparisons = []
    support = []

    for scope, rows in (("original_j21_without_overview", old_matrix), ("revised_j21_with_overview", matrix)):
        for mode in ("exact", "context"):
            scored = []
            for row in rows:
                metrics = original.compare(row, context=mode == "context")
                if metrics is not None:
                    scored.append(dict(scope=scope, mode=mode, row=row["row"], source_id=row["source_id"],
                                       gate=row["gate"], old_gate_measurement=row["old_gate_measurement"],
                                       **metrics))
            outputs.extend(scored)
            for population in ("all", "new_to_gate"):
                selected = [r for r in scored if population == "all" or r["old_gate_measurement"] == "0"]
                for omit in ("-", *sorted({r["source_id"] for r in selected})):
                    kept = [r for r in selected if r["source_id"] != omit]
                    gates, profiles = original.group_score(kept)
                    comparisons.append(dict(
                        scope=scope, mode=mode, population=population, omit=omit,
                        rows=len(kept), gates=len(gates), sources=len(profiles),
                        **{key: sum(r[key] for r in profiles.values()) / len(profiles)
                           for key in next(iter(profiles.values()))},
                    ))
                used = {r["row"] for r in selected}
                joint = [r for r in rows if r["row"] in used and r["rank_reported"] == "1"
                         and r["cet_reported"] == "1" and r["result"] != "?"]
                for measurement, subset in (
                    ("rank_cet_and_reported_path_result", joint),
                    ("also_action_or_documented_prerequisite", [r for r in joint if r["action"] != "?"]),
                    ("dated_profile_and_reported_path_result", [r for r in joint if r["profile_time"] == "asof"]),
                ):
                    support.append(dict(
                        scope=scope, mode=mode, population=population, measurement=measurement,
                        rows=len(subset), gates=len({(r["source_id"], r["gate"]) for r in subset}),
                        sources=len({r["source_id"] for r in subset}),
                        included_rows=" ".join(r["row"] for r in subset),
                    ))

    output.mkdir(parents=True, exist_ok=False)
    for name, data in (("matrix", matrix), ("evidence", evidence), ("row_scores", outputs),
                       ("comparisons", comparisons), ("joint_support", support)):
        original.save(output, name + ".csv", data)
    files = [REPLY, original.DB, ORIGINAL / "run.py",
             prior_files / "matrix.csv", prior_files / "evidence.csv", HERE / "run.py"]
    (output / "inputs.json").write_text(json.dumps(
        {p.relative_to(ROOT).as_posix(): original.sha(p) for p in files}, indent=2
    ) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
