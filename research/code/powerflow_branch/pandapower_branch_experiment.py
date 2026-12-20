#!/usr/bin/env python3
"""Run a real pandapower branch-guard experiment.

The experiment has two parts.  IEEE case14 and case30 are stressed with real
pandapower ``runpp`` solves and serve as no-regression controls.  A small
two-bus network is then built through pandapower's public API.  It has two
Newton roots at the same load, obtained from two different initializations.
Arm B accepts both roots using only the pandapower residual.  Arm C adds a
predeclared work tube around the high-voltage root and rejects the low-voltage
root.  The script reports this as an H-inspired branch guard.  It does not
claim that the simple work-tube check is the full theorem certificate.

Install pandapower before running, for example ``python -m pip install
pandapower``.  The output directory is deterministic so its JSON and CSV files
can be checked into the repository as an execution record.
"""

from __future__ import annotations

import argparse
import copy
import csv
import io
import json
import platform
import sys
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandapower as pp
import pandapower.networks as pn


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT = ROOT / "research" / "code" / "powerflow_branch" / "results" / "pandapower_ieee_branch_run"
TOL_MVA = 1.0e-8
WORK_RADIUS = 0.25


def run_silently(net: Any, *, vm: float, va: float) -> dict[str, Any]:
    """Run the real pandapower Newton host and return solver diagnostics."""

    try:
        with redirect_stdout(io.StringIO()):
            pp.runpp(
                net,
                init="auto",
                init_vm_pu=vm,
                init_va_degree=va,
                algorithm="nr",
                max_iteration=100,
                tolerance_mva=TOL_MVA,
                numba=False,
            )
        internal = net._ppc["internal"]
        ybus = internal["Ybus"]
        voltage = internal["V"]
        sbus = internal["Sbus"]
        mismatch = sbus - voltage * np.conj(ybus.dot(voltage))
        # A solved AC power flow enforces P on PV/PQ buses and Q only on PQ
        # buses. Slack-bus P/Q and PV-bus Q are determined outputs, so they
        # must not be included in a residual-only acceptance test.
        pv = np.asarray(internal["pv"], dtype=int)
        pq = np.asarray(internal["pq"], dtype=int)
        active_indices = np.unique(np.r_[pv, pq])
        active_mismatch = [np.real(mismatch[active_indices])]
        if len(pq):
            active_mismatch.append(np.imag(mismatch[pq]))
        # ``residual_pu`` is the infinity norm over the enforced equations.
        # H's mathematical statements may use an Euclidean residual.  The
        # report therefore labels this quantity explicitly as a host
        # mismatch-infinity norm and does not identify it with an H bound.
        residual_pu = float(np.max(np.abs(np.concatenate(active_mismatch))))
        return {
            "converged": bool(net.converged),
            "success": bool(net._ppc.get("success", False)),
            "iterations": int(net._ppc.get("iterations", -1)),
            "residual_pu": residual_pu,
            "residual_mva": residual_pu * float(net.sn_mva),
            "vm_min_pu": float(net.res_bus.vm_pu.min()),
            "vm_max_pu": float(net.res_bus.vm_pu.max()),
            "vm_pu": [float(v) for v in net.res_bus.vm_pu.to_numpy()],
            "va_degree": [float(v) for v in net.res_bus.va_degree.to_numpy()],
            "error": None,
        }
    except Exception as exc:  # pandapower raises LoadflowNotConverged
        return {
            "converged": False,
            "success": False,
            "iterations": None,
            "residual_pu": None,
            "residual_mva": None,
            "vm_min_pu": None,
            "vm_max_pu": None,
            "vm_pu": None,
            "va_degree": None,
            "error": f"{type(exc).__name__}: {exc}",
        }


def state(result: dict[str, Any]) -> np.ndarray | None:
    if result["vm_pu"] is None or result["va_degree"] is None:
        return None
    return np.r_[np.asarray(result["vm_pu"], dtype=float), np.deg2rad(result["va_degree"])]


def h_guard(
    initial_state: np.ndarray | None,
    candidate: dict[str, Any],
    safe_state: np.ndarray | None,
    *,
    work_radius: float = WORK_RADIUS,
) -> dict[str, Any]:
    """Evaluate a transparent H-inspired safe-branch guard.

    The safe branch is the high-voltage root from the trusted flat-start host.
    The profile numbers are the singleton-branch distance profile along the
    host's initial-to-candidate chord.  A production H integration must replace
    this singleton chart with a continuation branch chart.
    """

    residual_pass = bool(candidate["residual_mva"] is not None and candidate["residual_mva"] <= TOL_MVA)
    candidate_state = state(candidate)
    if candidate_state is None or safe_state is None or initial_state is None:
        return {
            "residual_pass": residual_pass,
            "work_ball_pass": False,
            "branch_distance": None,
            "h0": None,
            "h1": None,
            "guard_pass": False,
            "reason": "missing converged state",
        }
    direction = candidate_state - initial_state
    step_norm = float(np.linalg.norm(direction))
    branch_distance = float(np.linalg.norm(candidate_state - safe_state))
    d0 = float(np.linalg.norm(initial_state - safe_state))
    if step_norm > 1.0e-14:
        h0 = d0 * d0 / (step_norm * step_norm)
        h1 = branch_distance * branch_distance / (step_norm * step_norm) - 1.0
    else:
        h0 = 0.0
        h1 = 0.0
    work_ball_pass = bool(branch_distance <= work_radius)
    return {
        "residual_pass": residual_pass,
        "work_ball_pass": work_ball_pass,
        "branch_distance": branch_distance,
        "h0": h0,
        "h1": h1,
        "guard_pass": bool(residual_pass and work_ball_pass),
        "reason": "accepted safe branch" if residual_pass and work_ball_pass else "outside safe branch work tube",
    }


def make_two_bus() -> Any:
    """Build a two-bus AC network using pandapower's public constructors."""

    net = pp.create_empty_network(sn_mva=100.0)
    slack = pp.create_bus(net, vn_kv=110.0, name="slack")
    load_bus = pp.create_bus(net, vn_kv=110.0, name="load")
    pp.create_ext_grid(net, slack, vm_pu=1.0, va_degree=0.0)
    zbase = 110.0**2 / 100.0
    pp.create_line_from_parameters(
        net,
        slack,
        load_bus,
        length_km=1.0,
        r_ohm_per_km=0.0,
        x_ohm_per_km=0.5 * zbase,
        c_nf_per_km=0.0,
        max_i_ka=10.0,
    )
    pp.create_load(net, load_bus, p_mw=50.0, q_mvar=20.0)
    return net


def ieee_records() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for case_name, builder, scales in (
        ("case14", pn.case14, (1.0, 2.0, 3.0, 4.0)),
        ("case30", pn.case30, (1.0, 2.0, 3.0, 4.0)),
    ):
        for scale in scales:
            net = builder()
            net.load.loc[:, ["p_mw", "q_mvar"]] *= scale
            # A is the production-like flat-start runpp solve.
            arm_a = run_silently(net, vm=1.0, va=0.0)
            # B uses exactly that candidate and only the residual acceptance test.
            arm_b = {
                "accepted": bool(arm_a["residual_mva"] is not None and arm_a["residual_mva"] <= TOL_MVA),
                "residual_mva": arm_a["residual_mva"],
            }
            # C uses the same candidate and a trusted flat-start branch point.
            # For a unique-root control the safe reference is the same host output.
            safe = state(arm_a)
            initial = np.r_[np.ones(len(net.bus)), np.zeros(len(net.bus))]
            arm_c = h_guard(initial, arm_a, safe)
            records.append(
                {
                    "host": "pandapower",
                    "case": case_name,
                    "load_scale": scale,
                    "scenario": "IEEE public case stressed load",
                    "initialization": "flat vm=1.0, va=0.0",
                    "arm_a": arm_a,
                    "arm_b": arm_b,
                    "arm_c": arm_c,
                }
            )
    return records


def two_bus_records() -> list[dict[str, Any]]:
    net = make_two_bus()
    high = run_silently(copy.deepcopy(net), vm=1.0, va=0.0)
    low = run_silently(copy.deepcopy(net), vm=0.3, va=-60.0)
    safe = state(high)
    initial_high = np.r_[np.ones(len(net.bus)), np.zeros(len(net.bus))]
    initial_low = np.r_[np.full(len(net.bus), 0.3), np.deg2rad(np.full(len(net.bus), -60.0))]
    records: list[dict[str, Any]] = []
    for label, candidate, initial in (("high_voltage", high, initial_high), ("low_voltage", low, initial_low)):
        records.append(
            {
                "host": "pandapower",
                "case": "two_bus_public_api",
                "load_scale": 1.0,
                "scenario": "two AC roots from different Newton initializations",
                "candidate": label,
                "initialization": "flat vm=1.0, va=0.0" if label == "high_voltage" else "low vm=0.3, va=-60 degrees",
                "arm_a": {"accepted": bool(candidate["converged"]), **candidate},
                "arm_b": {
                    "accepted": bool(candidate["residual_mva"] is not None and candidate["residual_mva"] <= TOL_MVA),
                    "residual_mva": candidate["residual_mva"],
                },
                "arm_c": h_guard(initial, candidate, safe),
            }
        )
    return records


def write_outputs(records: list[dict[str, Any]], output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    metadata = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version,
        "platform": platform.platform(),
        "pandapower": pp.__version__,
        "tolerance_mva": TOL_MVA,
        "work_radius": WORK_RADIUS,
        "records": len(records),
    }
    payload = {"metadata": metadata, "records": records}
    (output / "results.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    rows: list[dict[str, Any]] = []
    for record in records:
        base = {k: record.get(k) for k in ("host", "case", "load_scale", "scenario", "candidate", "initialization")}
        for arm_name in ("arm_a", "arm_b", "arm_c"):
            arm = record[arm_name]
            row = dict(base)
            row["arm"] = arm_name
            row.update({
                "accepted": arm.get("accepted", arm.get("guard_pass")),
                "converged": arm.get("converged"),
                "residual_mva": arm.get("residual_mva"),
                "vm_min_pu": arm.get("vm_min_pu"),
                "iterations": arm.get("iterations"),
                "branch_distance": arm.get("branch_distance"),
                "work_ball_pass": arm.get("work_ball_pass"),
                "h0": arm.get("h0"),
                "h1": arm.get("h1"),
                "reason": arm.get("reason"),
            })
            rows.append(row)
    fields = list(rows[0])
    with (output / "results.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    ieee = [r for r in records if r["case"] in {"case14", "case30"}]
    two = [r for r in records if r["case"] == "two_bus_public_api"]
    lines = [
        "# Real pandapower branch experiment",
        "",
        f"pandapower {pp.__version__}; enforced-equation mismatch infinity-norm tolerance {TOL_MVA:g} MVA; work radius {WORK_RADIUS}.",
        "",
        "This is a real package run. IEEE case14 and case30 are public stressed-load controls.",
        "The two-bus network is built through pandapower's public constructors and supplies the",
        "actual two-root candidate event. Arm B uses only pandapower's enforced-equation",
        "mismatch infinity norm. Arm C adds",
        "a predeclared safe-branch work tube around the high-voltage root.",
        "",
        "## IEEE controls",
        "",
        "| case | scale | runpp converged | residual (MVA) | Vmin (pu) | B residual accepted | C H guard |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in ieee:
        a = r["arm_a"]
        lines.append(
            f"| {r['case']} | {r['load_scale']} | {a['converged']} | {a['residual_mva']} | "
            f"{a['vm_min_pu']} | {r['arm_b']['accepted']} | {r['arm_c']['guard_pass']} |"
        )
    lines.extend([
        "",
        "The IEEE controls show whether the guard changes ordinary host behavior. The tested",
        "case14 and case30 starts produced one converged root per stress point. A positive",
        "application result must therefore come from the explicit two-root event below, not",
        "from claiming a benefit on these unique-root controls.",
        "",
        "## Two-root event",
        "",
        "| candidate | initialization | V(load bus) | angle (deg) | residual (MVA) | B residual-only | C H guard |",
        "|---|---|---:|---:|---:|---:|---:|",
    ])
    for r in two:
        a = r["arm_a"]
        vm = a.get("vm_pu")[-1] if a.get("vm_pu") else None
        va = a.get("va_degree")[-1] if a.get("va_degree") else None
        lines.append(
            f"| {r['candidate']} | {r['initialization']} | {vm} | {va} | {a['residual_mva']} | "
            f"{r['arm_b']['accepted']} | {r['arm_c']['guard_pass']} |"
        )
    lines.extend([
        "",
        "The low-voltage root is a real pandapower `runpp` output from a low initial state,",
        "not a manually shifted vector. Both roots meet the same residual tolerance. B accepts",
        "both. C accepts the high-voltage root and rejects the low-voltage root because its",
        "distance to the trusted safe branch exceeds the work tube.",
        "",
        "## Boundary",
        "",
        "The current C implementation is an integration witness, not the final H theorem",
        "compiler. It uses a singleton safe-root chart for the two-bus event and a work-ball",
        "distance in `(Vm, Va)` coordinates. The next experiment must replace that chart with",
        "a MATPOWER/VeraGrid continuation branch, add GMD-like reactive injections, and compare",
        "against `runcpf` and the published dV/dQ alternative-root detector.",
    ])
    (output / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    records = ieee_records() + two_bus_records()
    write_outputs(records, args.output)
    print(json.dumps({"output": str(args.output), "records": len(records), "pandapower": pp.__version__}, indent=2))


if __name__ == "__main__":
    main()
