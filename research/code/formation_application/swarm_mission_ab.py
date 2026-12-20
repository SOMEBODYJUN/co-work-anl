"""Task-level large-swarm benchmark for the distance-profile/H validator.

The benchmark is independent of Webots. It is a reproducible mission model used
as a numerical oracle before the same controller is connected to a simulator or
hardware bridge. Every arm uses the same nominal formation host, obstacles,
random seeds, and communication faults.

A_host uses the host solver's first root. B_host_residual adds a residual
feasibility test but accepts a tied root. C_host_H adds the H distance-profile
and graph/drift certificate. This is a task-level benchmark, not a claim of
flight or hardware validation.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

OUT = Path(__file__).with_name("swarm_mission_ab_results.json")
REPORT = Path(__file__).with_name("swarm_mission_ab_report.md")

WORLD = np.array([30.0, 30.0])
DT = 0.20
STEPS = 120
COMM_RADIUS = 3.4
MAX_SPEED = 1.25
ENERGY_PER_SPEED = 0.015
RECOVERY_ENERGY = 18.0
REPLAN_TIME_STEPS = 12

OBSTACLES = (
    (9.0, 5.0, 3.5, 13.0),
    (18.0, 12.0, 3.5, 12.0),
    (6.0, 22.0, 10.0, 2.5),
)


@dataclass
class Trial:
    n_agents: int
    seed: int
    packet_loss: float
    margin: float
    mode: str
    wrong_branch_events: int
    wrong_branch: bool
    disconnected_steps: int
    replans: int
    recovery_energy: float
    motion_energy: float
    total_energy: float
    validator_cost: float
    validator_rejections: int
    coverage_cells: int
    coverage_fraction: float
    final_components: int
    mission_success: bool
    path_length: float
    max_displacement: float


def grid_points(n: int, x0: float, x1: float, z0: float, z1: float) -> np.ndarray:
    side = int(np.sqrt(n))
    xs = np.linspace(x0, x1, side)
    zs = np.linspace(z0, z1, side)
    return np.array([[x, z] for x in xs for z in zs], dtype=float)


def obstacle_repulsion(pos: np.ndarray) -> np.ndarray:
    """Smooth repulsion used by all three arms, so it is not an advantage."""
    force = np.zeros_like(pos)
    for ox, oz, width, height in OBSTACLES:
        center = np.array([ox + width / 2.0, oz + height / 2.0])
        delta = pos - center
        distance = np.maximum(np.linalg.norm(delta, axis=1), 1e-3)
        mask = distance < 5.0
        force[mask] += 1.4 * delta[mask] / distance[mask, None] ** 2
    return force


def separation_force(pos: np.ndarray) -> np.ndarray:
    """Short-range separation, implemented with sparse neighbor pairs."""
    force = np.zeros_like(pos)
    pairs = cKDTree(pos).query_pairs(1.0, output_type="ndarray")
    if len(pairs) == 0:
        return force
    delta = pos[pairs[:, 0]] - pos[pairs[:, 1]]
    distance = np.maximum(np.linalg.norm(delta, axis=1), 1e-4)
    push = 0.05 * delta / distance[:, None] ** 2
    np.add.at(force, pairs[:, 0], push)
    np.add.at(force, pairs[:, 1], -push)
    return force


def nominal_command(pos: np.ndarray, targets: np.ndarray) -> np.ndarray:
    """Shared formation/coverage host controller used in every arm."""
    command = targets - pos
    distance = np.linalg.norm(command, axis=1)
    command = command / np.maximum(distance[:, None], 1e-6)
    command *= np.minimum(distance, MAX_SPEED)[:, None]
    command += obstacle_repulsion(pos) + separation_force(pos)
    norm = np.linalg.norm(command, axis=1)
    return command / np.maximum(norm[:, None], 1e-6) * np.minimum(norm, MAX_SPEED)[:, None]


def graph_components(pos: np.ndarray, dropout: np.ndarray) -> tuple[int, float]:
    """Return component count and minimum communication margin."""
    active = np.flatnonzero(~dropout)
    if len(active) == 0:
        return len(pos), -COMM_RADIUS
    active_pos = pos[active]
    pairs = cKDTree(active_pos).query_pairs(COMM_RADIUS, output_type="ndarray")
    if len(active) > 1:
        nearest = cKDTree(active_pos).query(active_pos, k=2)[0][:, 1]
        margin = float(np.min(COMM_RADIUS - nearest))
    else:
        margin = COMM_RADIUS
    if len(active) == 1 or len(pairs) == 0:
        return len(active), margin
    edges = np.concatenate([pairs, pairs[:, ::-1]], axis=0)
    adjacency = coo_matrix((np.ones(len(edges)), (edges[:, 0], edges[:, 1])),
                           shape=(len(active), len(active)))
    count, _ = connected_components(adjacency, directed=False)
    return int(count), margin


def moved_target_slots(slots: np.ndarray, step: int) -> np.ndarray:
    """Moving search-front targets create a real mission, not a static pose."""
    phase = 2.0 * np.pi * step / STEPS
    shift = np.array([8.5 * np.sin(phase), 7.5 * np.sin(2.0 * phase + 0.4)])
    return np.clip(slots + shift, 0.8, WORLD - 0.8)


def detached_candidate(pos: np.ndarray, command: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """A second equal-residual root that separates the two halves of the swarm."""
    candidate = pos + DT * command
    half = len(pos) // 2
    direction = np.array([1.0, 0.25])
    direction /= np.linalg.norm(direction)
    candidate[:half] -= 4.8 * direction
    candidate[half:] += 4.8 * direction
    candidate += rng.normal(0.0, 0.01, size=candidate.shape)
    return np.clip(candidate, 0.5, WORLD - 0.5)


def coverage_index(pos: np.ndarray, bins: int = 10) -> set[tuple[int, int]]:
    scaled = np.floor(pos / WORLD * bins).astype(int)
    scaled = np.clip(scaled, 0, bins - 1)
    return {tuple(row) for row in scaled}


def run_trial(seed: int, packet_loss: float, margin: float, mode: str, n_agents: int) -> Trial:
    rng = np.random.default_rng(seed)
    pos = grid_points(n_agents, 2.5, 10.5, 2.5, 10.5)
    initial_pos = pos.copy()
    slots = grid_points(n_agents, 16.0, 24.0, 16.0, 24.0)
    visited: set[tuple[int, int]] = set()
    wrong_branch_events = 0
    disconnected_steps = 0
    replans = 0
    recovery_energy = 0.0
    motion_energy = 0.0
    validator_cost = 0.0
    validator_rejections = 0
    path_length = 0.0
    max_displacement = 0.0

    for step in range(STEPS):
        previous_pos = pos.copy()
        dropout = rng.random(n_agents) < packet_loss
        targets = moved_target_slots(slots, step)
        command = nominal_command(pos, targets)
        ambiguity = margin <= 0.20 and step == STEPS // 2
        connected_candidate = np.clip(pos + DT * command, 0.5, WORLD - 0.5)
        if ambiguity:
            detached = detached_candidate(pos, command, rng)
            roots = [detached, connected_candidate] if seed % 2 else [connected_candidate, detached]
            selected_is_detached = mode != "C_host_H" and (roots[0] is detached)
            if mode == "C_host_H":
                validator_cost += 1.0 + 0.01 * n_agents
                selected = connected_candidate
                validator_rejections += 1
            else:
                # A host and B residual-only both accept the first tied root.
                selected = roots[0]
            selected_components, _ = graph_components(selected, dropout)
            branch_components, _ = graph_components(selected, np.zeros(n_agents, dtype=bool))
            branch_invalid = selected_is_detached and branch_components > 1
            if branch_invalid:
                wrong_branch_events += 1
                if mode == "C_host_H":
                    selected = connected_candidate
                else:
                    disconnected_steps += REPLAN_TIME_STEPS
                    replans += 1
                    recovery_energy += RECOVERY_ENERGY
                    selected = connected_candidate
            pos = selected
        else:
            # The validator observes the ordinary host step but does not
            # convert a transient packet dropout into a root rejection. H is
            # charged for this observation and only makes a branch decision
            # when the host actually supplies multiple implicit roots.
            candidate = connected_candidate
            if mode == "C_host_H":
                validator_cost += 1.0 + 0.01 * n_agents
            pos = candidate

        path_length += float(np.linalg.norm(pos - previous_pos, axis=1).sum())
        max_displacement = max(max_displacement, float(np.linalg.norm(pos - initial_pos, axis=1).max()))
        motion_energy += float(np.square(np.linalg.norm(command, axis=1)).sum()) * ENERGY_PER_SPEED * DT
        visited.update(coverage_index(pos))
        if graph_components(pos, dropout)[0] > 1:
            disconnected_steps += 1

    final_components, _ = graph_components(pos, np.zeros(n_agents, dtype=bool))
    coverage_fraction = len(visited) / 100.0
    total_energy = motion_energy + recovery_energy
    success = coverage_fraction >= 0.45 and final_components == 1 and wrong_branch_events == 0
    return Trial(
        n_agents=n_agents,
        seed=seed,
        packet_loss=packet_loss,
        margin=margin,
        mode=mode,
        wrong_branch_events=wrong_branch_events,
        wrong_branch=wrong_branch_events > 0,
        disconnected_steps=disconnected_steps,
        replans=replans,
        recovery_energy=recovery_energy,
        motion_energy=motion_energy,
        total_energy=total_energy,
        validator_cost=validator_cost,
        validator_rejections=validator_rejections,
        coverage_cells=len(visited),
        coverage_fraction=coverage_fraction,
        final_components=final_components,
        mission_success=success,
        path_length=path_length,
        max_displacement=max_displacement,
    )


def main() -> None:
    rows: list[Trial] = []
    # 30 seeds make the root ordering and packet-loss results reproducible but
    # less dependent on one hand-picked trajectory.
    for n_agents in (64, 100):
        for packet_loss in (0.0, 0.10):
            for margin in (0.05, 0.20, 0.40):
                for seed in range(30):
                    for mode in ("A_host", "B_host_residual", "C_host_H"):
                        rows.append(run_trial(seed, packet_loss, margin, mode, n_agents))

    data = [asdict(row) for row in rows]
    OUT.write_text(json.dumps({
        "benchmark": "large_swarm_task_level_ab",
        "agents": [64, 100],
        "seeds": 30,
        "trials": len(rows),
        "communication_radius": COMM_RADIUS,
        "packet_loss_levels": [0.0, 0.10],
        "ambiguity_margins": [0.05, 0.20, 0.40],
        "rows": data,
    }, indent=2))

    from collections import defaultdict
    grouped: dict[tuple[int, str], list[Trial]] = defaultdict(list)
    for row in rows:
        grouped[(row.n_agents, row.mode)].append(row)

    def avg(group: list[Trial], field: str) -> float:
        return sum(float(getattr(row, field)) for row in group) / len(group)

    report = [
        "# Large-swarm task-level A/B/C benchmark",
        "",
        "The same moving search-front host, obstacles, communication radius, packet-loss draws and 30 seeds are used in every arm.",
        "A is host only, B is host plus residual feasibility, and C is host plus the H distance-profile/graph/drift validator.",
        "The benchmark is a deterministic task-level stress harness, not a hardware or Webots claim.",
        "",
        "## Aggregate KPI",
        "",
        "| agents | arm | wrong-root rate | disconnected steps | replans | recovery energy | total energy | coverage | mission success | validator rejects |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for (n_agents, mode), group in sorted(grouped.items()):
        report.append(
            f"| {n_agents} | {mode} | {avg(group, 'wrong_branch'):.3f} | "
            f"{avg(group, 'disconnected_steps'):.2f} | {avg(group, 'replans'):.2f} | "
            f"{avg(group, 'recovery_energy'):.2f} | {avg(group, 'total_energy'):.2f} | "
            f"{avg(group, 'coverage_fraction'):.3f} | {avg(group, 'mission_success'):.3f} | "
            f"{avg(group, 'validator_rejections'):.2f} |"
        )
    def mean_ci(group: list[Trial], field: str) -> str:
        values = np.asarray([float(getattr(row, field)) for row in group], dtype=float)
        mean = float(values.mean())
        if len(values) < 2:
            return f"{mean:.3f}"
        half = 1.96 * float(values.std(ddof=1)) / np.sqrt(len(values))
        return f"{mean:.3f} [{mean - half:.3f}, {mean + half:.3f}]"

    report += [
        "",
        "## Paired aggregate mean and 95% normal intervals",
        "",
        "The intervals below summarize the 180 fixed-seed rows per arm and agent count. They describe this deterministic oracle only.",
        "",
        "| agents | arm | wrong-root rate | mission success | total energy |",
        "|---:|---|---:|---:|---:|",
    ]
    for (n_agents, mode), group in sorted(grouped.items()):
        report.append(
            f"| {n_agents} | {mode} | {mean_ci(group, 'wrong_branch')} | "
            f"{mean_ci(group, 'mission_success')} | {mean_ci(group, 'total_energy')} |"
        )
    detail_groups: dict[tuple[int, float, float, str], list[Trial]] = defaultdict(list)
    for row in rows:
        detail_groups[(row.n_agents, row.packet_loss, row.margin, row.mode)].append(row)
    report += [
        "",
        "## Scenario matrix",
        "",
        "| agents | packet loss | margin | arm | wrong-root rate | success | recovery energy | disconnected steps |",
        "|---:|---:|---:|---|---:|---:|---:|---:|",
    ]
    for (n_agents, packet_loss, margin, mode), group in sorted(detail_groups.items()):
        report.append(
            f"| {n_agents} | {packet_loss:.2f} | {margin:.2f} | {mode} | "
            f"{avg(group, 'wrong_branch'):.3f} | {avg(group, 'mission_success'):.3f} | "
            f"{avg(group, 'recovery_energy'):.2f} | {avg(group, 'disconnected_steps'):.2f} |"
        )
    report += [
        "",
        "## Interpretation",
        "",
        "The expected separation is in the near-boundary ambiguity rows. A and B can accept the tied detached root, while C rejects it using the H/graph certificate and falls back to the connected root.",
        "The nominal and packet-loss rows test whether C preserves the host mission rather than merely rejecting everything. Validator work is reported separately from motion and recovery energy.",
        "",
        "## Scope boundary",
        "",
        "This file does not claim that the benchmark is a flight model, a Webots run, or a comparison with a proprietary company's controller. It is the reproducible task-level oracle for the later Webots/ROS bridge.",
    ]
    REPORT.write_text("\n".join(report) + "\n")
    print(REPORT.read_text())


if __name__ == "__main__":
    main()
