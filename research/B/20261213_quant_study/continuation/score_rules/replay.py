"""Calculate rule feasibility, supported by source anchors and a fixed SciPy solver."""
import argparse
import csv
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

from scan import corpus, find

HERE = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_psv(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="|"))


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def evidence_anchors(sources, evidence):
    by_id = {source["source_id"]: source for source in sources}
    rows = []
    for item in evidence:
        source = by_id[item["source_id"]]
        body = source["text"]
        snippet = item["snippet"]
        if body.count(snippet) != 1:
            raise ValueError(f"Expected one exact anchor for {item['id']}")
        start = body.index(snippet)
        rows.append({
            "id": item["id"],
            "source_id": item["source_id"],
            "thread_id": source["thread_id"],
            "source_sha": source["sha"],
            "text_sha256": sha(body.encode()),
            "start": start,
            "end": start + len(snippet),
        })
    return rows


def solve(objective, weights, bounds, target):
    result = linprog(objective, A_ub=[-weights], b_ub=[-target],
                     bounds=bounds, method="highs")
    if result.status == 2:
        return None
    if not result.success:
        raise RuntimeError(result.message)
    return result


def weighted_profiles(models, profiles):
    rows = []
    for profile in profiles:
        model = models[profile["model"]]
        parts = list(model["weights"])
        weights = np.asarray(list(model["weights"].values()), dtype=float)
        weights /= weights.sum()
        fixed = profile["fixed"]
        target = max(profile["target"], model.get("minimum_total", 0))
        floors = model.get("floors", {})
        if not fixed.keys() <= model["weights"].keys() or any(not 0 <= v <= 100 for v in fixed.values()):
            raise ValueError(f"Invalid score profile {profile['id']}")
        for name, active_floors in (("total_only", {}), ("known_floors", floors)):
            bounds = [(fixed[part], fixed[part]) if part in fixed else (0, 100) for part in parts]
            eligible_bounds = [(max(lo, active_floors.get(part, 0)), hi)
                               for part, (lo, hi) in zip(parts, bounds)]
            max_without_floors = round(float(weights @ np.array([hi for _, hi in bounds])), 8)
            conflicts = any(lo > hi for lo, hi in eligible_bounds)
            base = None if conflicts else solve(np.zeros(len(parts)), weights, eligible_bounds, target)
            # The positive-weight model with only box bounds has a direct feasibility check.
            if (base is not None) != (not conflicts and max_without_floors >= target):
                raise RuntimeError(f"Solver disagrees with score ceiling for {profile['id']}")
            for index, part in enumerate(parts):
                if part in fixed and len(fixed) != len(parts):
                    continue
                objective = np.eye(len(parts))[index]
                low = solve(objective, weights, eligible_bounds, target) if base is not None else None
                high = solve(-objective, weights, eligible_bounds, target) if base is not None else None
                rows.append({
                    "profile": profile["id"],
                    "model": model["id"],
                    "policy": name,
                    "target": target,
                    "score_component": part,
                    "min_feasible": "" if low is None else round(float(low.x[index]), 8),
                    "max_feasible": "" if high is None else round(float(high.x[index]), 8),
                    "maximum_total_under_fixed_scores": max_without_floors,
                    "status": "fixed_below_gate" if conflicts else "feasible" if base is not None else "target_unreachable",
                })
    return rows


def floor_limits(models):
    rows = []
    for model in models.values():
        weights = model["weights"]
        for part, gate in model.get("floors", {}).items():
            # Equality qualifies. Therefore the failing totals are strictly below this supremum.
            share = Fraction(weights[part], sum(weights.values()))
            sup = 100 - (100 - gate) * share
            rows.append({
                "model": model["id"],
                "component": part,
                "floor_pct": gate,
                "maximum_total_if_fail_gate_is_strictly_below": float(sup),
                "exact_ceiling": str(sup),
            })
    return rows


def integer_scores():
    rows = []
    triples = list(product(range(51), range(41), range(11)))
    for target in (60, 70, 75, 79, 80, 83, 84, 85):
        by_gate = {"math_only": 0, "subject_only": 0, "both": 0, "all_met": 0}
        for math, subject, english in triples:
            if math + subject + english < target:
                continue
            key = "both" if math < 30 and subject < 24 else "math_only" if math < 30 else "subject_only" if subject < 24 else "all_met"
            by_gate[key] += 1
        rows.append({"model": "fudan_math_2022", "target": target, "eligible_by_total_only": sum(by_gate.values()), **by_gate})
    return rows


def compare_credentials(rules):
    rows = []
    for rule in rules:
        maximum = rule["score_max"]
        for credential in (299, 300, 450):
            for before in range(maximum + 1):
                qualifies = credential >= rule["csp_threshold"]
                after = min(maximum, before + rule["max_gain"]) if qualifies else before
                rows.append({
                    "model": rule["id"],
                    "csp": credential,
                    "component_max": maximum,
                    "raw_if_sit": before,
                    "credited_score": after,
                    "gain": after - before,
                    "eligible_for_exam_exemption": int(qualifies and rule["exemption"]),
                })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    if scipy.__version__ != "1.17.0" or np.__version__ != "2.3.5":
        raise RuntimeError("Install the versions in requirements.txt")
    sources = list(corpus(args.root))
    measurements = json.loads((HERE / "models.json").read_text(encoding="utf-8"))
    models = {row["id"]: row for row in measurements["weighted"]}
    evidence = read_psv("evidence.psv")
    policies = read_psv("policies.psv")
    ids = {item["id"] for item in evidence + policies}
    for model in measurements["weighted"] + measurements["credential"]:
        if not set(model["evidence"]) <= ids:
            raise ValueError(f"Unresolved evidence ID for {model['id']}")
    results = {
        "anchors": evidence_anchors(sources, evidence),
        "candidates": [{k: v for k, v in row.items() if k != "contexts"} for row in find(args.root)],
        "profiles": weighted_profiles(models, measurements["profiles"]),
        "floor_limits": floor_limits(models),
        "fudan_integer": integer_scores(),
        "credentials": compare_credentials(measurements["credential"]),
    }
    args.out.mkdir(parents=True, exist_ok=True)
    for name, rows in results.items():
        write_csv(args.out / (name + ".csv"), rows)
    files = [HERE / name for name in ("models.json", "evidence.psv", "policies.psv", "scan.py", "replay.py", "requirements.txt")]
    files += [args.root / "data" / "sources" / name for name in ("articles.jsonl", "comments.jsonl")]
    manifest = {
        "inputs_sha256": {path.name: sha(path.read_bytes()) for path in files},
        "scipy": scipy.__version__,
        "numpy": np.__version__,
        "corpus_articles": sum(s["kind"] == "article" for s in sources),
        "corpus_comments": sum(s["kind"] == "comment" for s in sources),
        "distinct_read_threads": len({row["thread_id"] for row in results["anchors"]}),
        "output_rows": {name: len(rows) for name, rows in results.items()},
    }
    (args.out / "inputs.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
