"""Relate gate, background and option records at the exact case level."""
import argparse
from hashlib import sha256
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
GATE = PARENT / "gate_contrast_next"
OPTION = PARENT / "options_joint_next"


def read(path, separator="|"):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=separator))


def indexed(rows, key):
    by_key = {row[key]: row for row in rows}
    if len(by_key) != len(rows):
        raise ValueError(f"Duplicate key {key}")
    return by_key


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main(output):
    links = HERE / "links.psv"
    paths = GATE / "paths.psv"
    sources = GATE / "sources.psv"
    actions = OPTION / "actions.psv"
    origin = PARENT / "interaction_next/origins.psv"
    gates = indexed(read(paths), "id")
    people = indexed(read(sources), "key")
    decisions = indexed(read(actions), "key")
    origins = indexed(read(origin), "sid")
    matrix = []
    for link in read(links):
        gate = gates[link["gate"]]
        gate_person = people[gate["id"][0]]
        decision = decisions[link["action"]]
        sid = decision["source_id"]
        if gate_person["source"] != sid:
            raise ValueError(f"Different source on linked path: {link}")
        allowed = {"same_examination", "subsequent_decision"}
        exact = link["link"] in allowed
        matrix.append(dict(**link, same_path=int(exact), source_id=sid, cycle=gate_person["year"],
            stated_background=gate_person["background"], decision_time=decision["when"],
            origin_group=origins[sid]["tag"], institution=gate["unit"], program=gate["program"],
            gate_stage=gate["stage"], degree=gate["track"], institutional_entry=gate["admit"],
            writing_test=gate["W"], advance_task=gate["P"], actual_coding=gate["coded"],
            performed_action=decision["observed"] if exact else "",
            fallback=decision["basis"] if exact else "", fallback_signal=decision["signal"] if exact else "",
            can_formally_accept_fallback=decision["ack"] if exact else "",
            two_positive_options=decision["overlap"] if exact else "",
            two_formally_acceptable=decision["formal_pair"] if exact else "",
            gate_source_anchor=gate["basis"], action_source_anchor=decision["anchors"] if exact else ""))
    exact = [row for row in matrix if row["same_path"] == 1]
    actual_evidence = [r for r in exact if r["fallback_signal"] in {"Y", "y"}]
    summary = dict(source_cases=len({row["source_id"] for row in exact}), exact_paths=len(exact),
        known_target_and_fallback=sum(r["program"] != "?" and r["fallback_signal"] in {"Y", "y"} for r in exact),
        candidate_pairs_rejected=len(matrix) - len(exact),
        exam_time=len([r for r in exact if r["link"] == "same_examination"]),
        established_signal_at_link=len(actual_evidence),
        two_formally_acceptable_not_established=sum(r["two_formally_acceptable"] != "Y" for r in exact),
        inputs={str(p.relative_to(PARENT)): sha256(p.read_bytes()).hexdigest()
                for p in (links, paths, sources, actions, origin)})
    output.mkdir(parents=True)
    write(output / "matrix.csv", matrix)
    (output / "run.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    main(cli.parse_args().output)
