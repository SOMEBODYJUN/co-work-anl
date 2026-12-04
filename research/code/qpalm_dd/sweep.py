import argparse
from itertools import product
import json
from math import sqrt
from pathlib import Path
import platform
from statistics import median
from subprocess import check_output


def invoke(binary, mode, args):
    source = check_output([str(binary), str(mode), *map(str, args)], text=True)
    data = dict(token.split("=", 1) for token in source.split() if "=" in token)
    integer_fields = ("status", "newton", "outer", "fallback", "early")
    return {
        **{field: int(data[field]) for field in integer_fields},
        "kkt": float(data["KKT"]),
        "elapsed": float(data["elapsed"]),
    }


def summarize(cases):
    baseline_steps = sum(case["baseline"]["newton"] for case in cases)
    dd_steps = sum(case["dd"]["newton"] for case in cases)
    deltas = [case["dd"]["newton"] - case["baseline"]["newton"] for case in cases]
    return {
        "cases": len(cases),
        "certified_dd_cases": sum(case["dd_delta"] > 0 for case in cases),
        "baseline_newton": baseline_steps,
        "dd_newton": dd_steps,
        "dd_wins_ties_losses": [sum(direction*value > 0 for value in deltas) if direction
                                else sum(value == 0 for value in deltas)
                                for direction in (-1, 0, 1)],
        "baseline_outer": sum(case["baseline"]["outer"] for case in cases),
        "dd_outer": sum(case["dd"]["outer"] for case in cases),
        "max_kkt_baseline": max(case["baseline"]["kkt"] for case in cases),
        "max_kkt_dd": max(case["dd"]["kkt"] for case in cases),
        "median_paired_solve_time_ratio": median(
            median(case["dd"]["solve_seconds"]) / median(case["baseline"]["solve_seconds"])
            for case in cases),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=Path("build-dd/probe"))
    parser.add_argument("--repeats", type=int, default=7)
    parser.add_argument("--output", type=Path, default=Path("build-dd/results.json"))
    settings = parser.parse_args()
    if settings.repeats < 1:
        parser.error("--repeats must be positive")
    cases = []
    for n, beta, amplitude, gamma, sigma, seed in product(
        (64, 256, 1024), (0.2, 1.0, 5.0), (0.75, 2.0, 5.0), (100,), (20, 100), (11, 31, 42)
    ):
        case_args = (n, beta, amplitude, gamma, sigma, seed)
        samples = [[], []]
        for replicate in range(settings.repeats):
            for mode in (0, 1) if replicate % 2 == 0 else (1, 0):
                samples[mode].append(invoke(settings.binary.resolve(), mode, case_args))
        max_eig = 1 + 4 * beta
        ell = sqrt(gamma**-2 + 2 * ((1 + max_eig)**2 / (gamma * sigma))
                   + (max_eig * (1 + max_eig) / sigma)**2)
        delta = sqrt(1 + ell**2) - ell / 0.9
        case = dict(zip(("n", "beta", "amplitude", "gamma", "sigma", "seed"), case_args))
        case.update({"error_bound": ell, "dd_delta": delta})
        for label, subset in zip(("baseline", "dd"), samples):
            votes = [{key: value for key, value in sample.items() if key != "elapsed"}
                     for sample in subset]
            assert all(vote == votes[0] for vote in votes), (case, label, votes)
            assert votes[0]["status"] == 1 and votes[0]["kkt"] < 1e-8, (case, label, votes)
            assert votes[0]["fallback"] == 0, (case, label, votes)
            case[label] = {**votes[0], "solve_seconds": [trial["elapsed"] for trial in subset]}
        cases.append(case)
    groups = [("all", cases), ("certified", [case for case in cases if case["dd_delta"] > 0])]
    groups += [(f"sigma={sigma}, beta={beta}", [case for case in cases
                if case["sigma"] == sigma and case["beta"] == beta])
               for sigma, beta in product((20, 100), (0.2, 1.0, 5.0))]
    summary = {label: summarize(subset) for label, subset in groups}
    payload = {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "compiler": check_output(["gcc", "--version"], text=True).splitlines()[0],
        "binary": settings.binary.name,
        "repeats": settings.repeats,
        "qpalm": "e373a44912b41c673f7c8b6597e6fae794e29406",
        "ladel": "ba37f56684ff916c3a70ac0df925c0a6e6d11150",
        "summary": summary,
        "cases": cases,
    }
    settings.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
