"""Check saved predictions and factor geometry without importing the fitting engine."""
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean

import numpy as np

HERE = Path(__file__).resolve().parent
B05 = HERE.parent / "closure_20261215/results"
FOLDS = HERE.parents[1] / "B00/portfolio_consumption/results/locked_folds.csv"
INDICATORS = ("manuscript", "accepted", "prize", "activity", "operation_report", "role_report")


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check():
    group_folds = {r["group"]: r["fold"] for r in read(FOLDS)}
    probabilities = read(B05 / "predictions.csv")
    person_phase = ("case", "ctrl", "person", "phase")
    baseline = {tuple(r[field] for field in person_phase): float(r["loss"])
                for r in probabilities if r["name"] == "profile"}
    person_losses = defaultdict(list)
    project_losses = defaultdict(list)
    max_loss_error = 0.0
    for r in probabilities:
        p = float(r["p"])
        positives, total = int(r["k"]), int(r["n"])
        loss = -(positives * math.log(p) + (total - positives) * math.log1p(-p)) / total
        max_loss_error = max(max_loss_error, abs(loss - float(r["loss"])))
        gain = baseline[tuple(r[field] for field in person_phase)] - loss
        panel = r["panel"] if r["panel"] in ("development", "lists") else "remaining"
        key = (r["case"], r["ctrl"], r["name"], panel)
        assert r["fold"] == (group_folds[r["group"]] if panel == "development" else "transfer")
        assert panel == "development" or r["group"] not in group_folds
        person_losses[key + (r["person"],)].append(gain)
        project_losses[key].append((gain, total))

    averages = defaultdict(list)
    for group, gains in person_losses.items():
        averages[group[:-1]].append(mean(gains))
    max_gain_error = 0.0
    for r in read(B05 / "scores.csv"):
        key = tuple(r[field] for field in ("case", "ctrl", "name", "panel"))
        gains = averages[key]
        weighted = project_losses[key]
        assert len(gains) == int(r["people"])
        assert sum(n for _, n in weighted) == int(r["events"])
        assert len(weighted) == int(r["rows"])
        alternatives = [mean(gains[:i] + gains[i+1:]) for i in range(len(gains))]
        values = {
            "gain_person": mean(gains),
            "gain_event": sum(g * n for g, n in weighted) / sum(n for _, n in weighted),
            "drop_one_min": min(alternatives),
            "drop_one_max": max(alternatives),
        }
        for field, value in values.items():
            max_gain_error = max(max_gain_error, abs(value - float(r[field])))

    loadings = defaultdict(dict)
    for r in read(B05 / "loadings.csv"):
        key = (r["case"], r["dimension"], r["fold"])
        loadings[key][int(r["axis"]), r["indicator"]] = float(r["loading"])
    angles = read(B05 / "angles.csv")
    max_angle_error = 0.0
    for r in angles:
        key = (r["case"], r["dimension"])
        bases = []
        for fold in (r["fold_a"], r["fold_b"]):
            columns = loadings[key + (fold,)]
            mat = np.array([[columns[axis, indicator]
                             for axis in range(1, int(r["dimension"]) + 1)] for indicator in INDICATORS])
            bases.append(np.linalg.qr(mat, mode="reduced")[0])
        canonical = np.linalg.svd(bases[0].T @ bases[1], compute_uv=False)
        degrees = math.degrees(math.acos(float(np.clip(min(canonical), -1, 1))))
        max_angle_error = max(max_angle_error, abs(degrees - float(r["max_angle_deg"])))

    attribution = read(B05 / "scope_attribution.csv")
    max_attribution_error = 0.0
    for r in attribution:
        fixed = float(r["fixed_loss_profile"]) - float(r["fixed_loss_actions"])
        refit = float(r["refit_loss_profile"]) - float(r["refit_loss_actions"])
        max_attribution_error = max(
            max_attribution_error, abs(refit - fixed - float(r["training_change"]))
        )

    for error in (max_loss_error, max_gain_error, max_angle_error, max_attribution_error):
        assert error < 1e-8, error
    return dict(predictions=len(probabilities), score_cells=len(averages),
                fold_count=len(set(group_folds.values())), training_groups=len(group_folds),
                angle_pairs=len(angles), attribution_rows=len(attribution),
                max_loss_error=max_loss_error, max_gain_error=max_gain_error,
                max_angle_error_degrees=max_angle_error, max_attribution_error=max_attribution_error)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
