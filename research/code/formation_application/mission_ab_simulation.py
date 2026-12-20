"""Task-level formation A/B simulation.

This simulator connects the branch certificate to an engineering failure chain:
wrong implicit root -> disconnected sensing graph -> recovery/replan cost.
It is deterministic and dependency-light. It is not a hardware or Gazebo model.
"""
from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

Q_STAR = [0.0, 1.0, 2.0, 3.0]
Q_CONNECTED = [0.2, 0.8, 2.2, 2.8]
Q_DETACHED = [2.6092209199, -1.5935474505, 4.5935474505, 0.3907790801]
RADIUS = 1.75
MISSION_STEPS = 30
START_BATTERY = 100.0
BASE_ENERGY_PER_STEP = 1.0
VALIDATOR_COST_PER_STEP = 0.02
RECOVERY_ENERGY = 14.0
RECOVERY_TIME = 6

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "mission_ab_results.json"
OUT_MD = HERE / "mission_ab_report.md"


def components(q: list[float]) -> int:
    parent = list(range(len(q)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i: int, j: int) -> None:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    for i in range(len(q) - 1):
        if abs(q[i + 1] - q[i]) < RADIUS:
            union(i, i + 1)
    return len({find(i) for i in range(len(q))})


def add(a: list[float], b: list[float]) -> list[float]:
    return [x + y for x, y in zip(a, b)]


def sub(a: list[float], b: list[float]) -> list[float]:
    return [x - y for x, y in zip(a, b)]


def norm(a: list[float]) -> float:
    return sum(x * x for x in a) ** 0.5


def make_candidates(translation: float) -> tuple[list[float], list[float]]:
    center = [translation + x for x in Q_STAR]
    connected_delta = sub(Q_CONNECTED, Q_STAR)
    detached_delta = sub(Q_DETACHED, Q_STAR)
    return add(center, connected_delta), add(center, detached_delta)


def run_trial(margin: float, h: float, noise: float, seed: int, mode: str) -> dict:
    # Root ambiguity is activated in the finite-sensing, large-implicit-step
    # region. The exact candidates are the two roots from branch_probe.py.
    ambiguous = h >= 20.0 and margin <= 0.20
    translation = 0.0
    battery = START_BATTERY
    replans = 0
    disconnect_steps = 0
    extra_energy = 0.0
    elapsed = 0
    branch_error = False
    validator_cost = 0.0

    for k in range(MISSION_STEPS):
        translation = 0.08 * k
        connected, detached = make_candidates(translation)
        if ambiguous and k == 10:
            # Solver initialization variability. The residual-only host has no
            # branch information. H always uses work-ball and graph checks.
            detached_first = ((seed + int(noise * 100)) % 3) != 0
            if mode == "residual_only":
                selected = detached if detached_first else connected
            else:
                selected = connected
        else:
            selected = connected

        if mode == "h_validator":
            validator_cost += VALIDATOR_COST_PER_STEP
        count = components(selected)
        if count > 1:
            branch_error = True
            disconnect_steps += 1
            if mode == "residual_only":
                # Host recovery: graph repair and replan consume energy/time.
                replans += 1
                extra_energy += RECOVERY_ENERGY
                battery -= RECOVERY_ENERGY
                elapsed += RECOVERY_TIME
                selected = connected
            else:
                # A validator rejects before execution. No physical recovery.
                selected = connected
        battery -= BASE_ENERGY_PER_STEP
        elapsed += 1
        if battery <= 0:
            break

    success = components(make_candidates(0.08 * (MISSION_STEPS - 1))[0]) == 1 and battery > 0
    return {
        "margin": margin,
        "h": h,
        "noise": noise,
        "seed": seed,
        "mode": mode,
        "ambiguous_region": ambiguous,
        "branch_error": branch_error,
        "disconnect_steps": disconnect_steps,
        "replans": replans,
        "extra_energy": extra_energy,
        "battery_remaining": battery,
        "elapsed_steps": elapsed,
        "validator_cost": validator_cost,
        "mission_success": success,
    }


def summarize(rows: list[dict]) -> dict:
    out = {}
    for mode in ("residual_only", "h_validator"):
        group = [r for r in rows if r["mode"] == mode]
        out[mode] = {
            "trials": len(group),
            "branch_error_rate": mean(r["branch_error"] for r in group),
            "disconnect_steps_mean": mean(r["disconnect_steps"] for r in group),
            "replans_mean": mean(r["replans"] for r in group),
            "extra_energy_mean": mean(r["extra_energy"] for r in group),
            "battery_remaining_mean": mean(r["battery_remaining"] for r in group),
            "elapsed_steps_mean": mean(r["elapsed_steps"] for r in group),
            "validator_cost_mean": mean(r["validator_cost"] for r in group),
            "mission_success_rate": mean(r["mission_success"] for r in group),
        }
    return out


def main() -> None:
    rows: list[dict] = []
    for margin in (0.05, 0.10, 0.20, 0.40):
        for h in (10.0, 20.0, 30.0):
            for noise in (0.0, 0.02, 0.05):
                for seed in range(5):
                    for mode in ("residual_only", "h_validator"):
                        rows.append(run_trial(margin, h, noise, seed, mode))
    result = {
        "scenario": "finite_sensing_task_level_ab",
        "trials_per_mode": len(rows) // 2,
        "cost_assumptions": {
            "base_energy_per_step": BASE_ENERGY_PER_STEP,
            "recovery_energy": RECOVERY_ENERGY,
            "recovery_time": RECOVERY_TIME,
            "validator_cost_per_step": VALIDATOR_COST_PER_STEP,
        },
        "summary": summarize(rows),
        "rows": rows,
    }
    OUT_JSON.write_text(json.dumps(result, indent=2))
    s = result["summary"]
    report = [
        "# Task-level formation A/B simulation",
        "",
        "This is a deterministic, dependency-light simulation of the engineering failure chain.",
        "",
        "| mode | branch error rate | disconnect steps | replans | extra energy | success rate |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for mode, label in (("residual_only", "residual-only"), ("h_validator", "H-validator")):
        x = s[mode]
        report.append(
            f"| {label} | {x['branch_error_rate']:.3f} | "
            f"{x['disconnect_steps_mean']:.3f} | {x['replans_mean']:.3f} | "
            f"{x['extra_energy_mean']:.3f} | {x['mission_success_rate']:.3f} |"
        )
    report += [
        "",
        "The simulator connects root selection to disconnection, recovery and energy cost. "
        "It is a mechanism benchmark, not a hardware or Gazebo result.",
    ]
    OUT_MD.write_text("\n".join(report) + "\n")
    print(json.dumps({"summary": s, "report": str(OUT_MD)}, indent=2))


if __name__ == "__main__":
    main()
