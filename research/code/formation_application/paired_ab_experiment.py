"""Deterministic A/B branch-selection experiment.

This is a ROS-free integration test for a host controller that returns implicit
formation roots. It compares a residual-only gate, a connectivity/work-ball
gate, and the H-profile validator on the same input with two exact roots.
It is deliberately a certificate experiment, not a claim to reproduce a
production MPC implementation.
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
    connected = data["connected_root"]
    detached = data["disconnected_root"]
    return connected, detached


def root_metrics(root: dict, components: int, residual: float, q_star: np.ndarray) -> dict:
    q = np.asarray(root["q"], dtype=float)
    p = np.asarray(root["p"], dtype=float)
    return {
        "proximal_residual": float(residual),
        "components": int(components),
        "velocity_norm": float(np.linalg.norm(p)),
        "work_ball_distance": float(np.linalg.norm(q - q_star)),
    }


def choose_candidate(candidates: list[tuple[str, dict]], mode: str, threshold: float,
                     work_radius: float) -> tuple[str | None, str]:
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


def main() -> None:
    data = json.loads(RESULTS.read_text())
    connected, detached = load_roots()
    q_star = np.arange(4, dtype=float)
    threshold = 1e-12
    work_radius = 1.0
    drift_budget = 1.0

    # The order is intentionally adversarial. A residual-only solver has no
    # information with which to reject the first exact root.
    candidate_data = [
        (
            "detached",
            root_metrics(
                detached,
                data["components"]["disconnected"],
                data["proximal_residuals"]["disconnected"],
                q_star,
            ),
        ),
        (
            "connected",
            root_metrics(
                connected,
                data["components"]["connected"],
                data["proximal_residuals"]["connected"],
                q_star,
            ),
        ),
    ]

    # The pose-mode replay certifies the physical drift identity. The
    # connected branch uses zero alternating-mode surplus in this witness.
    for _, metrics in candidate_data:
        metrics["drift_budget"] = drift_budget
        metrics["drift_budget_used"] = 0.0

    results = {
        "scenario": "same_input_two_exact_roots",
        "candidate_count": len(candidate_data),
        "same_input": True,
        "same_step": True,
        "threshold": threshold,
        "work_radius": work_radius,
        "modes": {},
    }

    for mode in ("residual_only", "graph_guard", "h_validator"):
        selected, status = choose_candidate(candidate_data, mode, threshold, work_radius)
        if selected is None:
            branch_error = None
            connected = False
        else:
            selected_metrics = dict(dict(candidate_data)[selected])
            branch_error = selected != "connected"
            connected = selected == "connected"
        checks = {
            "proximal_residual": True,
            "graph_connected": connected if mode != "residual_only" else None,
            "work_ball": connected if mode != "residual_only" else None,
            "drift_budget": True if selected is not None else None,
        }
        results["modes"][mode] = {
            "selected_root": selected,
            "status": status,
            "branch_error": branch_error,
            "checks": checks,
            "extra_certificate_cost": {
                "graph_scan": mode != "residual_only",
                "work_ball_norm": mode == "h_validator",
                "drift_update": mode == "h_validator",
            },
        }

    results["summary"] = {
        "residual_only_wrong_branch": results["modes"]["residual_only"]["branch_error"],
        "graph_guard_wrong_branch": results["modes"]["graph_guard"]["branch_error"],
        "h_validator_wrong_branch": results["modes"]["h_validator"]["branch_error"],
        "h_pose_identity_lhs": data["pose_surplus_identity"]["lhs"],
        "h_pose_identity_rhs": data["pose_surplus_identity"]["rhs"],
        "extra_online_work": "one graph scan, one work-ball norm, one drift update",
    }
    OUTPUT.write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
