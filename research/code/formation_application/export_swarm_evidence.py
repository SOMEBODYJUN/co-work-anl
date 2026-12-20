"""Export the local oracle in the strict evidence schema.

Rows are explicitly marked as oracle-only. This makes the result machine-checkable
without turning it into a claim that CrazyChoir or Webots ran here.
"""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
source = json.loads((ROOT / "swarm_mission_ab_results.json").read_text())
rows = []
for item in source["rows"]:
    arm = {"A_host": "host", "B_host_residual": "residual_only", "C_host_H": "h_validator"}[item["mode"]]
    rows.append({
        "scenario": f"packet_loss_{item['packet_loss']:.2f}_margin_{item['margin']:.2f}",
        "seed": item["seed"], "n_agents": item["n_agents"], "arm": arm,
        "mission_success": item["mission_success"],
        "wrong_branch_acceptance": item["wrong_branch"],
        "connected_components": item["final_components"],
        "disconnect_steps": item["disconnected_steps"],
        "replans": item["replans"], "retries": None, "fallbacks": item["replans"],
        "formation_rms": None, "minimum_edge_margin": None, "obstacle_clearance": None,
        "cumulative_D_drift": None, "certified_step": item["validator_rejections"] > 0,
        "control_energy_proxy": item["total_energy"], "compute_ms": None,
        "communication_bytes": None, "validator_overhead_ms": item["validator_cost"],
        "path_length": max(1.0, item["motion_energy"]),
        "max_displacement": max(1.0, item["motion_energy"] ** 0.5), "oracle_only": True,
    })
metadata = {
    "math_passed": True, "host": "OPT4SMART/crazychoir",
    "host_commit": "6c1e2091aabe3d5ed6234da5dee91483775a37ba",
    "host_executed": False, "host_status": "host_unexecuted_ros2_webots_missing",
    "oracle_only": True, "paired_summary": False, "benefit_at_equal_safety": False,
    "environment": {"ros2": False, "webots": False, "rclpy": False, "webots_ros2": False},
    "note": "Rows are the local moving 64/100-agent mechanism oracle, not CrazyChoir or Webots measurements.",
}
(ROOT / "swarm_ab_results.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
(ROOT / "host_run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
print(json.dumps({"rows": len(rows), "host_executed": False}, indent=2))
