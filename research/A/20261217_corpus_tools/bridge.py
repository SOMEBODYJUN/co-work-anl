"""Export whole threads for DocETL and bind candidate evidence to the source."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "next_stage/G01_A"))
from coverage import read_json, read_threads
from review_window import check_anchors


PART_FIELDS = ("source_id", "kind", "title", "text", "sha")
JUDGMENT_FIELDS = (
    "statement", "speech_act", "subject", "stage",
    "strongest_judgment", "decision_implication", "boundary",
)


def export_threads(threads, selected):
    return [
        {
            "source_id": sid,
            "parts": [{key: row[key] for key in PART_FIELDS} for row in threads[sid]],
        }
        for sid in selected
    ]


def by_source(rows):
    if not isinstance(rows, list):
        raise ValueError("expected an array of source rows")
    indexed = {row["source_id"]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError("duplicate source_id")
    return indexed


def bind_anchor(ref, documents):
    sid, field, quote = ref["source_id"], ref["field"], ref["quote"]
    if field not in ("title", "text") or not quote.strip():
        raise ValueError(f"{sid}: expected a nonempty exact title or text quote")
    original = documents[sid]
    text = original[field] or ""
    start = text.find(quote)
    if start < 0 or text.find(quote, start + 1) != -1:
        raise ValueError(f"{sid}: quote absent or ambiguous in {field}")
    anchor = {
        "source_id": sid, "sha": original["sha"], "field": field,
        "start": start, "end": start + len(quote), "quote": quote,
    }
    check_anchors([anchor], documents, documents)
    return anchor


def bind_outputs(threads, input_rows, output_rows):
    expected = by_source(input_rows)
    observed = by_source(output_rows)
    if expected.keys() != observed.keys():
        raise ValueError(
            f"wrong output coverage, missing={sorted(expected.keys() - observed.keys())}, "
            f"unexpected={sorted(observed.keys() - expected.keys())}"
        )
    if list(expected.values()) != export_threads(threads, expected):
        raise ValueError("input parts differ from the current frozen sources")

    bound = []
    for sid, input_row in expected.items():
        row = observed[sid]
        if row["parts"] != input_row["parts"]:
            raise ValueError(f"{sid}: output changed original parts")
        if not row["process"].strip():
            raise ValueError(f"{sid}: missing process reconstruction")
        if not isinstance(row["findings"], list) or not isinstance(row["evidence"], list):
            raise ValueError(f"{sid}: findings and evidence must be arrays")
        documents = by_source(input_row["parts"])
        evidence = defaultdict(list)
        for ref in row["evidence"]:
            anchors = evidence[ref["finding_id"]]
            anchor = bind_anchor(ref, documents)
            if anchor in anchors:
                raise ValueError(f"{sid}: duplicate anchor for {ref['finding_id']!r}")
            anchors.append(anchor)
        findings = []
        seen = set()
        for finding in row["findings"]:
            fid = finding["finding_id"]
            fields = {key: finding[key] for key in JUDGMENT_FIELDS}
            if not fid.strip() or fid in seen or fid not in evidence:
                raise ValueError(f"{sid}: duplicate, empty, or unanchored finding ID {fid!r}")
            if not all(value.strip() for value in fields.values()):
                raise ValueError(f"{sid}: incomplete finding")
            seen.add(fid)
            findings.append({"finding_id": fid, **fields, "evidence": evidence[fid]})
        if evidence.keys() != seen:
            raise ValueError(f"{sid}: evidence references an unknown finding")
        bound.append({"source_id": sid, "process": row["process"], "findings": findings})
    return bound


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    export = commands.add_parser("export")
    export.add_argument("source_ids", nargs="*")
    export.add_argument("--all", action="store_true")
    bind = commands.add_parser("bind")
    bind.add_argument("inputs", type=Path)
    bind.add_argument("outputs", type=Path)
    args = parser.parse_args()
    threads, _ = read_threads()
    try:
        if args.command == "export":
            if args.all == bool(args.source_ids):
                parser.error("supply explicit article IDs or --all")
            if len(args.source_ids) != len(set(args.source_ids)):
                parser.error("article IDs must be unique")
            result = export_threads(threads, sorted(threads) if args.all else args.source_ids)
        else:
            result = bind_outputs(threads, read_json(args.inputs), read_json(args.outputs))
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
