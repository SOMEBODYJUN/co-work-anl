"""Append adjudicated measurements to the previous G01_B release."""
import argparse
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "adjudicated_gate_expansion_20261217" / "new_inputs"


def read(directory, table):
    with (directory / f"{table}.psv").open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter="|")
        return reader.fieldnames, list(reader)


def build(output, scope):
    tables = ("observations", "profiles", "evidence")
    fields, rows = {}, {}
    for table in tables:
        fields[table], previous_rows = read(PREVIOUS, table)
        rows[table] = [] if scope == "new" else previous_rows

    decisions = json.loads((HERE / "decisions.json").read_text(encoding="utf-8"))
    for decision in decisions:
        if decision["scope"] == "known" and scope != "include_known":
            continue
        keys = {"source_id": decision["source_id"], "work": decision["work"]}
        profile = dict.fromkeys(fields["profiles"], "?")
        profile.update(keys, notes=decision["notes"], **decision["profile"])
        rows["profiles"].append(profile)

        observation = {name: decision.get(name, "?") for name in fields["observations"]}
        observation.update(route_known="0", task_complete="0")
        rows["observations"].append(observation)
        for role, anchor in decision["evidence"].items():
            source, quote = (decision["source_id"], anchor) if isinstance(anchor, str) else anchor
            rows["evidence"].append(
                {"gate": decision["gate"], "source_id": source, "role": role, "quote": quote}
            )

    output.mkdir(parents=True, exist_ok=False)
    for table in tables:
        with (output / f"{table}.psv").open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fields[table], delimiter="|", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows[table])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--scope", choices=("combined", "new", "include_known"), default="combined")
    args = parser.parse_args()
    build(args.output, args.scope)
