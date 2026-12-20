"""Strict evidence gate for the swarm application experiment.

This checker deliberately fails closed.  It does not infer motion, a public
host run, or paired seeds from a screenshot or from a hand-written summary.
Run it on the JSONL emitted by the three-arm experiment and its metadata.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


ARMS = {"host", "residual_only", "h_validator"}
SCENARIOS = {
    "nominal",
    "large_step",
    "boundary_80",
    "boundary_90",
    "boundary_99",
    "packet_loss_05",
    "packet_loss_10",
    "packet_loss_20",
    "noise_01cm",
    "noise_05cm",
    "obstacle_corridor",
    "edge_failure",
    "goal_change",
}
REQUIRED_METRICS = {
    "mission_success",
    "wrong_branch_acceptance",
    "disconnect_steps",
    "replans",
    "retries",
    "fallbacks",
    "formation_rms",
    "minimum_edge_margin",
    "obstacle_clearance",
    "cumulative_D_drift",
    "certified_step",
    "control_energy_proxy",
    "compute_ms",
    "communication_bytes",
    "validator_overhead_ms",
}


def read_rows(path: Path) -> list[dict[str, Any]]:
    if path.suffix == ".jsonl":
        return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    data = json.loads(path.read_text())
    if isinstance(data, dict) and isinstance(data.get("rows"), list):
        return data["rows"]
    if isinstance(data, list):
        return data
    raise ValueError("results must be a JSONL file, a list, or an object with rows")


def check(metadata: dict[str, Any], rows: list[dict[str, Any]]) -> dict[str, Any]:
    failures: list[str] = []

    if metadata.get("math_passed") is not True:
        failures.append("G0: metadata.math_passed is not true")

    counts = [int(r.get("n_agents", 0)) for r in rows]
    if not counts or max(counts) < 50:
        failures.append("G1: no executed run with at least 50 agents")
    movement = [
        float(r.get("path_length", 0.0))
        for r in rows
        if isinstance(r.get("path_length", 0.0), (int, float))
    ]
    displacement = [
        float(r.get("max_displacement", 0.0))
        for r in rows
        if isinstance(r.get("max_displacement", 0.0), (int, float))
    ]
    if max(movement or [0.0]) <= 1e-9 and max(displacement or [0.0]) <= 1e-9:
        failures.append("G1: results do not certify nonzero agent motion")

    if not metadata.get("host_executed") or not metadata.get("host_commit"):
        failures.append("G2: public host commit and executed=true are required")

    key_to_arms: dict[tuple[Any, ...], set[str]] = defaultdict(set)
    for row in rows:
        key = (row.get("scenario"), row.get("seed"), row.get("n_agents"))
        key_to_arms[key].add(str(row.get("arm", row.get("mode", ""))))
    if not key_to_arms or any(arms != ARMS for arms in key_to_arms.values()):
        failures.append("G3: every scenario/seed/agent tuple needs host, residual_only and h_validator")

    scenario_names = {str(r.get("scenario")) for r in rows}
    if len(scenario_names & SCENARIOS) < 7:
        failures.append("G4: fewer than seven required scenario families have results")
    seed_counts: dict[str, set[Any]] = defaultdict(set)
    for row in rows:
        seed_counts[str(row.get("scenario"))].add(row.get("seed"))
    if any(len(seeds) < 30 for seeds in seed_counts.values()):
        failures.append("G4: every reported scenario needs at least 30 paired seeds")
    missing_metrics = sorted(REQUIRED_METRICS - set(rows[0]) if rows else REQUIRED_METRICS)
    if missing_metrics:
        failures.append("G4: missing metrics " + ", ".join(missing_metrics))
    elif any(any(row.get(metric) is None for metric in REQUIRED_METRICS) for row in rows):
        failures.append("G4: required KPI fields must contain measured values, not null placeholders")

    if not metadata.get("paired_summary"):
        failures.append("G5: no paired benefit summary was supplied")
    if not metadata.get("benefit_at_equal_safety"):
        failures.append("G5: no measured benefit at equal mission safety")

    return {
        "all_passed": not failures,
        "rows": len(rows),
        "failures": failures,
        "gates": {f"G{i}": not any(f.startswith(f"G{i}:") for f in failures) for i in range(6)},
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("subject_gate.json"))
    args = parser.parse_args()
    result = check(json.loads(args.metadata.read_text()), read_rows(args.results))
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["all_passed"] else 2)


if __name__ == "__main__":
    main()
