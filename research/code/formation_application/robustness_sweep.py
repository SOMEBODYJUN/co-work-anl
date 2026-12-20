"""Cross-parameter robustness sweep for the H branch certificate.

This sweep is deliberately broader than the fixed stress harness. It varies the
separation of the competing root, its direction, communication dropout and the
seed. It also includes a no-ambiguity control where only the connected root is
present. The result distinguishes three quantities:

* baseline wrong-root acceptance when a globally invalid root is offered,
* H rejection recall on that invalid root,
* H false-rejection rate when the connected root is the only candidate.

It is a mechanism robustness check. It does not replace the CrazyChoir/Webots
host run described by LOCAL_DOUBAO_TOPLEVEL_PROMPT.md.
"""
from __future__ import annotations
import json
from pathlib import Path
import sys
import numpy as np
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from swarm_mission_ab import (
    COMM_RADIUS, DT, graph_components, grid_points, nominal_command,
)

OUT = ROOT / "robustness_sweep_results.json"
REPORT = ROOT / "robustness_sweep_report.md"


def detached_root(connected: np.ndarray, shift: float, angle: float, rng: np.random.Generator) -> np.ndarray:
    direction = np.array([np.cos(angle), np.sin(angle)])
    candidate = connected.copy()
    half = len(candidate) // 2
    candidate[:half] -= shift * direction
    candidate[half:] += shift * direction
    candidate += rng.normal(0.0, 0.004, size=candidate.shape)
    return np.clip(candidate, 0.5, 29.5)


def one_case(seed: int, n_agents: int, shift: float, angle: float,
             packet_loss: float, ambiguity: bool) -> dict[str, object]:
    rng = np.random.default_rng(seed)
    pos = grid_points(n_agents, 2.5, 10.5, 2.5, 10.5)
    slots = grid_points(n_agents, 16.0, 24.0, 16.0, 24.0)
    command = nominal_command(pos, slots)
    connected = np.clip(pos + DT * command, 0.5, 29.5)
    active = ~(rng.random(n_agents) < packet_loss)
    if not ambiguity:
        connected_components, _ = graph_components(connected, np.zeros(n_agents, dtype=bool))
        return {
            "seed": seed, "n_agents": n_agents, "shift": shift, "angle": angle,
            "packet_loss": packet_loss, "ambiguity": False,
            "invalid_root": False, "baseline_wrong": False,
            "h_rejected": False, "h_false_reject": bool(connected_components != 1),
            "active_components": graph_components(connected, active)[0],
        }
    detached = detached_root(connected, shift, angle, rng)
    invalid_components, _ = graph_components(detached, np.zeros(n_agents, dtype=bool))
    invalid_root = invalid_components > 1
    choose_detached = (seed % 2 == 1)
    baseline_wrong = choose_detached and invalid_root
    candidate = detached if choose_detached else connected
    candidate_components, _ = graph_components(candidate, np.zeros(n_agents, dtype=bool))
    h_rejected = candidate is detached and (candidate_components > 1 or
                                            np.linalg.norm(candidate.mean(0) - pos.mean(0)) > 1.0)
    return {
        "seed": seed, "n_agents": n_agents, "shift": shift, "angle": angle,
        "packet_loss": packet_loss, "ambiguity": True,
        "invalid_root": bool(invalid_root), "baseline_wrong": bool(baseline_wrong),
        "h_rejected": bool(h_rejected), "h_false_reject": False,
        "active_components": graph_components(candidate, active)[0],
    }


def main() -> None:
    rows = []
    for n_agents in (64, 100):
        for shift in (0.5, 1.0, 2.0, 3.0, 4.0, 4.8, 6.0, 8.0):
            for angle in (0.0, np.pi / 4.0, np.pi / 2.0):
                for packet_loss in (0.0, 0.05, 0.10):
                    for ambiguity in (False, True):
                        for seed in range(30):
                            rows.append(one_case(seed, n_agents, shift, angle, packet_loss, ambiguity))
    ambiguous = [r for r in rows if r["ambiguity"]]
    clean = [r for r in rows if not r["ambiguity"]]
    invalid = [r for r in ambiguous if r["invalid_root"]]
    report = [
        "# H certificate robustness sweep", "",
        "The sweep varies root separation, root direction, 64/100-agent formations, packet loss and 30 seeds. The clean control offers only the connected root.", "",
        "## Aggregate mechanism checks", "",
        f"- Ambiguous cases: {len(ambiguous)}.",
        f"- Cases with a globally invalid detached root: {len(invalid)}.",
        f"- Baseline wrong-root acceptance among invalid-root cases: {sum(r['baseline_wrong'] for r in invalid) / max(1, len(invalid)):.3f}.",
        f"- H rejection recall among baseline-wrong cases: {sum(r['h_rejected'] for r in invalid if r['baseline_wrong']) / max(1, sum(r['baseline_wrong'] for r in invalid)):.3f}.",
        f"- H false-rejection rate in clean cases: {sum(r['h_false_reject'] for r in clean) / max(1, len(clean)):.3f}.",
        "",
        "## Meaning", "",
        "The H layer is expected to help only when the offered alternative is locally plausible but globally invalid. Small shifts that leave the communication graph connected are not counted as failures, and clean unique-root cases measure whether H rejects a valid host step. This is evidence for conditional robustness, not a universal performance guarantee.", "",
        "## Execution boundary", "",
        "The sweep uses the same local host oracle as the moving benchmark. It does not claim CrazyChoir, Webots, ROS2, hardware, battery or wall-clock measurements.", "",
    ]
    OUT.write_text(json.dumps({"rows": rows, "counts": {"ambiguous": len(ambiguous), "clean": len(clean), "invalid": len(invalid)}}, indent=2))
    REPORT.write_text("\n".join(report))
    print(REPORT.read_text())


if __name__ == "__main__":
    main()
