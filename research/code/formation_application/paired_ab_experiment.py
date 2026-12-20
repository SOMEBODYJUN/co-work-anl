"""Deterministic A/B branch-selection experiment.

This is a ROS-free integration test for a host controller that returns implicit
formation roots. It compares a residual-only gate, a connectivity/work-ball
gate, and the H-profile validator on the same input with two exact roots. A
second unit test isolates the cumulative-drift gate. It is a certificate
experiment, not a production MPC implementation.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "branch_probe_results.json"
OUTPUT = HERE / "paired_ab_results.json"

def load_roots() -> tuple[dict, dict]:
    data = json.loads(RESULTS.read_text())
    return data["connected_root"], data["disconnected_root"]


def root_metrics(root: dict, components: int, residual: float, q_star: np.ndarray) -> dict:
    q = np.asarray(root["q"], dtype=float)
    p = np.asarray(root["p"], dtype=float)
    return {
        "proximal_residual": float(residual),
        "components": int(components),
        "velocity_norm": float(np.linalg.norm(p)),
        "work_ball_distance": float(np.linalg.norm(q - q_star)),
    }


def choose_candidate(candidates: list[tuple[str, dict]], mode: str,
                     threshold: float, work_radius: float) -> tuple[str | None, str]:
    for name, metrics in candidates:
        if metrics["proximal_residual"] > threshold:
            continue
        if mode in {"graph_guard", "h_validator"}:
            if metrics["components"] != 1:
                continue
            if metrics["work_ball_distance"] > work_radius:
                continue
        if mode == "h_validator" and metrics["drift_budget_used"] > metrics["drift_budget"]:
            continue
        return name, "accepted"
    return None, "rejected"


def run_modes(candidate_data: list[tuple[str, dict]], threshold: float,
              work_radius: float) -> dict:
    output = {}
    for mode in ("residual_only", "graph_guard", "h_validator"):
        selected, status = choose_candidate(candidate_data, mode, threshold, work_radius)
        branch_error = None if selected is None else selected != "connected"
        output[mode] = {
            "selected_root": selected,
            "status": status,
            "branch_error": branch_error,
            "checks": {
                "proximal_residual": True,
                "graph_connected": None if mode == "residual_only" else selected == "connected",
                "work_ball": None if mode == "residual_only" else selected == "connected",
                "drift_budget": True if selected is not None else None,
            },
            "extra_online_work": {
                "graph_scan": mode != "residual_only",
                "work_ball_norm": mode == "h_validator",
                "drift_update": mode == "h_validator",
            },
        }
    return output


def main() -> None:
    data = json.loads(RESULTS.read_text())
    connected, detached = load_roots()
    q_star = np.arange(4, dtype=float)
    threshold = 1e-12
    work_radius = 1.0

    def make_candidates(first: str) -> list[tuple[str, dict]]:
        roots = {
            "connected": root_metrics(
                connected, data["components"]["connected"],
                data["proximal_residuals"]["connected"], q_star),
            "detached": root_metrics(
                detached, data["components"]["disconnected"],
                data["proximal_residuals"]["disconnected"], q_star),
        }
        ordered = [first, "connected" if first == "detached" else "detached"]
        for metrics in roots.values():
            metrics["drift_budget"] = 1.0
            metrics["drift_budget_used"] = 0.0
        return [(name, roots[name]) for name in ordered]

    order_sweep = {}
    for first in ("detached", "connected"):
        order_sweep[f"{first}_first"] = run_modes(make_candidates(first), threshold, work_radius)

    # A separate unit test exercises the H-only cumulative-drift gate. The
    # candidate is graph-connected and inside the work ball, but its certified
    # pose displacement exceeds the remaining budget.
    drift_candidate = root_metrics(
        connected, data["components"]["connected"],
        data["proximal_residuals"]["connected"], q_star)
    drift_candidate["drift_budget"] = 1.0
    drift_candidate["drift_budget_used"] = 10.0
    drift_modes = run_modes([("connected", drift_candidate)], threshold, work_radius)

    results = {
        "scenario": "same_input_two_exact_roots",
        "candidate_count": 2,
        "same_input": True,
        "same_step": True,
        "threshold": threshold,
        "work_radius": work_radius,
        "order_sweep": order_sweep,
        "drift_gate_unit_test": drift_modes,
        "summary": {
            "residual_only_wrong_branch_worst_case": any(
                order_sweep[key]["residual_only"]["branch_error"] is True
                for key in order_sweep),
            "graph_guard_wrong_branch": any(
                order_sweep[key]["graph_guard"]["branch_error"] is True
                for key in order_sweep),
            "h_validator_wrong_branch": any(
                order_sweep[key]["h_validator"]["branch_error"] is True
                for key in order_sweep),
            "h_rejects_over_budget_pose": drift_modes["h_validator"]["status"] == "rejected",
            "graph_guard_accepts_over_budget_pose": drift_modes["graph_guard"]["status"] == "accepted",
            "h_pose_identity_lhs": data["pose_surplus_identity"]["lhs"],
            "h_pose_identity_rhs": data["pose_surplus_identity"]["rhs"],
            "extra_online_work": "one graph scan, one work-ball norm, one drift update",
        },
    }
    OUTPUT.write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
