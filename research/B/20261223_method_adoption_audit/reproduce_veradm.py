#!/usr/bin/env python3
"""Replay the pinned upstream Bike study and its compiler counterexamples.

This runs the author's fixed proposals, not a live LLM or College Analysis data.
No upstream implementation or dataset is redistributed by this script.
"""
import argparse
import csv
import hashlib
import importlib.metadata
import json
from pathlib import Path
import subprocess
import sys

PIN = "b7308755b9888cbe9231868575daf10648d2323d"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.upstream.resolve()
    output = args.output.resolve()
    revision = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    if revision != PIN:
        parser.error(f"expected upstream {PIN}, got {revision}")
    dirty_source = subprocess.check_output(
        ["git", "diff", "HEAD", "--", "src", "experiments", "data"], cwd=root
    )
    if dirty_source:
        parser.error("upstream source/data differs from pinned commit")
    if not (root / "data/real/bike_sharing_hour.csv").is_file():
        parser.error("the pinned cached Bike dataset must exist; no fetch fallback")
    command = [sys.executable, "experiments/run_bike_sharing_case.py"]
    run = subprocess.run(command, cwd=root, text=True, capture_output=True, check=True)
    output.mkdir(parents=True, exist_ok=True)
    files = []
    for name in ["bike_sharing_case_summary.csv", "bike_sharing_evidence_cards.csv"]:
        relative = f"results/{name}"
        actual = (root / relative).read_bytes()
        expected = subprocess.check_output(["git", "show", f"{PIN}:{relative}"], cwd=root)
        (output / name).write_bytes(actual)
        files.append({"file": name, "sha256": hashlib.sha256(actual).hexdigest(),
                      "matches_upstream_saved_bytes": actual == expected})
    sys.path.insert(0, str(root / "src"))
    from verifiable_discovery import compile_hypothesis, render_query

    counterexamples = []
    names = ("feature0", "feature1")
    for text in ["IF x0 != 1 THEN y = 1 increases",
                 "IF x0 = 1 OR x1 = 1 THEN y = 1 increases",
                 "IF x0 = 1 THEN y = 0 increases"]:
        counterexamples.append({"input": text, "compiled": render_query(
            compile_hypothesis(text, names), names)})
    with (output / "bike_sharing_case_summary.csv").open() as stream:
        summary = list(csv.DictReader(stream))
    receipt = {
        "date": "2026-12-23", "upstream": "https://github.com/LeoTTTPhat/VeraDM",
        "commit": revision, "python": sys.version.split()[0],
        "packages": {p: importlib.metadata.version(p) for p in ["numpy", "pandas"]},
        "command": command, "stdout": run.stdout, "stderr": run.stderr,
        "exit_code": run.returncode, "summary": summary, "files": files,
        "compiler_counterexamples": counterexamples,
        "live_model_called": False, "production_data_used": False,
        "interpretation": "Original fixed-proposal real-data replay; not full LLM-study reproduction or College Analysis adoption."
    }
    (output / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(run.stdout.strip())
    print("Saved output equality:", all(f["matches_upstream_saved_bytes"] for f in files))
    print("receipt:", output / "receipt.json")


if __name__ == "__main__":
    main()
