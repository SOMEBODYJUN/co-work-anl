"""Application-level experiment for the H branch certificate.

The application is a 100-agent hazardous-zone inspection mission. A fixed host
scheduler assigns sectors and a fixed formation controller produces the same
candidate commands for all arms. At selected corridor/obstacle events the host
can return two roots with the same local residual. The residual-only arm accepts
solver order. The H arm checks graph connectivity and work-ball drift before
publishing. The scheduler and low-level motion law are identical in all arms.

This is a deterministic application model, not a Webots or hardware result.
It is designed to answer the application question directly: does branch
certification reduce mission recovery cost while preserving normal missions?
"""
from __future__ import annotations

import csv
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

ROOT = Path(__file__).resolve().parent
OUT_JSON = ROOT / "application_advantage_results.json"
OUT_CSV = ROOT / "application_advantage_results.csv"
OUT_MD = ROOT / "application_advantage_report.md"

N = 100
WORLD = np.array([40.0, 40.0])
DT = 0.25
STEPS = 120
COMM_RADIUS = 3.2
MAX_SPEED = 1.2
RECOVERY_TIME = 14
RECOVERY_ENERGY = 21.0
VALIDATOR_COST = 0.08

# Four inspection sectors and two no-entry blocks. The scheduler chooses the
# next sector. The controller only tracks the scheduled moving centroid.
SECTORS = np.array([[5.0, 5.0], [34.0, 6.0], [34.0, 34.0], [6.0, 34.0]])
OBSTACLES = ((15.0, 8.0, 5.0, 19.0), (24.0, 23.0, 5.0, 13.0))


@dataclass(frozen=True)
class Scenario:
    name: str
    root_events: tuple[int, ...]
    packet_loss: float
    sensor_noise: float
    goal_change_step: int | None
    root_shift: float


SCENARIOS = (
    Scenario("open_field_unique_root", (), 0.00, 0.00, None, 0.0),
    Scenario("narrow_corridor_ambiguity", (45, 95), 0.00, 0.01, None, 5.1),
    Scenario("temporary_link_loss", (), 0.10, 0.01, None, 0.0),
    Scenario("goal_change_unique_root", (), 0.02, 0.02, 82, 0.0),
    Scenario("obstacle_detour_ambiguity", (60,), 0.05, 0.03, None, 5.8),
)
MODES = ("host_only", "host_residual", "host_H")


def grid(n: int) -> np.ndarray:
    side = int(math.sqrt(n))
    vals = np.linspace(-4.5, 4.5, side)
    return np.array([[x, y] for x in vals for y in vals], dtype=float)


def components(pos: np.ndarray, active: np.ndarray) -> int:
    idx = np.flatnonzero(active)
    if len(idx) == 0:
        return 0
    local = pos[idx]
    pairs = np.asarray(list(cKDTree(local).query_pairs(COMM_RADIUS)), dtype=int)
    if len(pairs) == 0:
        return len(idx)
    edges = np.concatenate([pairs, pairs[:, ::-1]], axis=0)
    graph = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])),
                       shape=(len(idx), len(idx)))
    count, _ = connected_components(graph, directed=False)
    return int(count)


def obstacle_force(pos: np.ndarray) -> np.ndarray:
    out = np.zeros_like(pos)
    for ox, oy, width, height in OBSTACLES:
        center = np.array([ox + width / 2, oy + height / 2])
        delta = pos - center
        dist = np.maximum(np.linalg.norm(delta, axis=1), 1e-3)
        mask = dist < 6.0
        out[mask] += 1.5 * delta[mask] / dist[mask, None] ** 2
    return out


def centroid_goal(step: int, scenario: Scenario) -> np.ndarray:
    phase = min(step // 40, len(SECTORS) - 1)
    alpha = (step % 40) / 40.0
    if phase >= len(SECTORS) - 1:
        goal = SECTORS[-1]
    else:
        goal = (1 - alpha) * SECTORS[phase] + alpha * SECTORS[phase + 1]
    if scenario.goal_change_step is not None and step >= scenario.goal_change_step:
        goal = SECTORS[0] + np.array([1.5, -1.0])
    return goal


def host_command(pos: np.ndarray, offsets: np.ndarray, step: int, scenario: Scenario,
                 rng: np.random.Generator) -> np.ndarray:
    desired = centroid_goal(step, scenario) + offsets
    cmd = 0.7 * (desired - pos) + obstacle_force(pos)
    cmd += rng.normal(0.0, scenario.sensor_noise, size=cmd.shape)
    norms = np.linalg.norm(cmd, axis=1)
    return cmd / np.maximum(norms[:, None], 1e-8) * np.minimum(norms, MAX_SPEED)[:, None]


def candidate_roots(pos: np.ndarray, command: np.ndarray, shift: float,
                    rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    connected = np.clip(pos + DT * command, 0.5, WORLD - 0.5)
    detached = connected.copy()
    direction = np.array([1.0, 0.25])
    direction /= np.linalg.norm(direction)
    half = len(pos) // 2
    detached[:half] -= shift * direction
    detached[half:] += shift * direction
    detached += rng.normal(0.0, 0.006, size=detached.shape)
    return connected, np.clip(detached, 0.5, WORLD - 0.5)


def run(seed: int, scenario: Scenario, mode: str) -> dict[str, object]:
    rng = np.random.default_rng(seed)
    offsets = grid(N)
    pos = np.array([6.0, 6.0]) + offsets
    active = np.ones(N, dtype=bool)
    covered = set()
    branch_errors = disconnect_steps = replans = 0
    recovery_energy = motion_energy = validator_cost = 0.0
    false_rejections = 0
    max_components = 1
    path_length = 0.0
    for step in range(STEPS):
        if scenario.packet_loss:
            active = rng.random(N) >= scenario.packet_loss
        command = host_command(pos, offsets, step, scenario, rng)
        connected, detached = candidate_roots(pos, command, scenario.root_shift, rng)
        selected = connected
        ambiguity = step in scenario.root_events
        if ambiguity:
            roots = (detached, connected) if (seed + step) % 2 else (connected, detached)
            if mode == "host_H":
                validator_cost += VALIDATOR_COST
                test = roots[0]
                invalid = components(test, np.ones(N, dtype=bool)) > 1
                drift = np.linalg.norm(test.mean(axis=0) - pos.mean(axis=0))
                if invalid or drift > 1.0:
                    selected = roots[1]
                else:
                    selected = test
            else:
                selected = roots[0]
            if components(selected, np.ones(N, dtype=bool)) > 1:
                branch_errors += 1
                disconnect_steps += RECOVERY_TIME
                if mode == "host_H":
                    false_rejections += 1
                else:
                    replans += 1
                    recovery_energy += RECOVERY_ENERGY
                    selected = connected
        else:
            if mode == "host_H":
                validator_cost += VALIDATOR_COST
                # Unique-root control. H observes and accepts the host command.
                if components(connected, np.ones(N, dtype=bool)) > 1:
                    false_rejections += 1
                    selected = pos + 0.5 * DT * command
            if components(selected, active) > 1:
                disconnect_steps += 1
        path_length += float(np.linalg.norm(selected - pos, axis=1).sum())
        motion_energy += float(np.sum(command * command) * DT * 0.02)
        pos = selected
        max_components = max(max_components, components(pos, active))
        cells = np.floor(np.clip(pos / WORLD * 12, 0, 11)).astype(int)
        covered.update(map(tuple, cells.tolist()))
    final_components = components(pos, np.ones(N, dtype=bool))
    coverage = len(covered) / 144.0
    success = coverage >= 0.30 and final_components == 1 and branch_errors == 0
    return {
        "seed": seed, "scenario": scenario.name, "mode": mode, "n_agents": N,
        "mission_success": bool(success), "coverage_fraction": coverage,
        "wrong_branch_acceptance": branch_errors > 0,
        "disconnect_steps": disconnect_steps, "replans": replans,
        "recovery_energy": recovery_energy, "motion_energy": motion_energy,
        "total_energy": motion_energy + recovery_energy,
        "validator_overhead": validator_cost, "false_rejections": false_rejections,
        "max_components": max_components, "final_components": final_components,
        "path_length": path_length,
    }


def main() -> None:
    rows = [run(seed, scenario, mode) for scenario in SCENARIOS for seed in range(30) for mode in MODES]
    OUT_JSON.write_text(json.dumps({"scenarios": [asdict(s) for s in SCENARIOS], "rows": rows}, indent=2))
    with OUT_CSV.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    report = [
        "# Application advantage experiment", "",
        "The task is a 100-agent hazardous-zone inspection mission. The scheduler, formation controller, obstacles, route and fault sequence are shared by all three arms.", "",
        "| scenario | arm | success | wrong root | disconnect steps | replans | recovery energy | total energy | H overhead | false rejects |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for scenario in SCENARIOS:
        for mode in MODES:
            group = [r for r in rows if r["scenario"] == scenario.name and r["mode"] == mode]
            avg = lambda key: float(np.mean([r[key] for r in group]))
            report.append(f"| {scenario.name} | {mode} | {avg('mission_success'):.3f} | {avg('wrong_branch_acceptance'):.3f} | {avg('disconnect_steps'):.2f} | {avg('replans'):.2f} | {avg('recovery_energy'):.2f} | {avg('total_energy'):.2f} | {avg('validator_overhead'):.2f} | {avg('false_rejections'):.2f} |")
    report += ["", "## Interpretation", "", "The open-field, link-loss and goal-change scenarios test harm-free behavior. H is useful in the corridor and detour scenarios only when the host exposes a locally plausible root that breaks the global sensing graph. The experiment reports validator overhead separately and does not claim universal improvement.", "", "## Scope", "", "This is a reproducible Python application model. It is not a CrazyChoir, Webots or hardware measurement.", ""]
    OUT_MD.write_text("\n".join(report))
    print(OUT_MD.read_text())


if __name__ == "__main__":
    main()
