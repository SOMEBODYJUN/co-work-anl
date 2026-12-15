"""Keep saved predictions fixed and vary only the scoring target for a known report."""
import argparse
import csv
import hashlib
import json
import math
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
STUDY = ROOT / "research/B/20261213_quant_study"
SCOPES = STUDY / "continuation/naming_selection/results/scoped_totals.csv"
NAMES = STUDY / "continuation/naming_selection/results/naming_by_scope.csv"
PRED = ROOT / "research/B/20261214_restarted/research_actions/fitted/predictions.csv"
DB = ROOT / "data/current/current_fusion.sqlite"
SID = "ZH-8A724643FF"


def rows(file):
    with file.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def loss(p, rate):
    return -rate * math.log(p) - (1 - rate) * math.log1p(-p)


def save_csv(path, data):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)


def replay(out):
    scope = {r["bag"]: r for r in rows(SCOPES) if r["source_id"] == SID}
    named = next(r for r in rows(NAMES) if r["bag"] == "B" and r["source_id"] == SID)
    assert scope["B"]["unit"] == scope["C"]["unit"] == "school"
    assert scope["B"]["tier"] == scope["C"]["tier"] == "exact"
    assert scope["B"]["phase"] == "summer" and scope["C"]["phase"] == "pre"

    predictions = {}
    for r in rows(PRED):
        if (r["sid"], r["phase"], r["C"], r["ctrl"]) == (SID, "summer", "1", "usual"):
            predictions[r["name"]] = r
    base, action_baseline = predictions["base"], predictions["profile"]
    assert action_baseline["fold"] == base["fold"]
    assert (int(base["n"]), int(base["k"])) == (9, 9)
    assert int(scope["B"]["K_lo"]) == int(named["named_yes"]) == 10

    targets = [
        ("legacy_modeled_projects", int(base["k"]), int(base["n"]), "project"),
        ("named_activity_schools", int(named["named_yes"]),
         int(named["named_yes"]) + int(named["named_no"]), "school"),
        ("all_reported_activity_schools", int(scope["B"]["K_lo"]), int(scope["B"]["N_lo"]), "school"),
    ]
    scores, thresholds = [], []
    for lhs, rhs in [("base", "paper"), ("paper", "profile"), ("profile", "actions"),
                     ("actions", "paper_action"), ("base", "actions")]:
        a, b = (float(predictions[name]["p"]) for name in (lhs, rhs))
        at0, at1 = (loss(a, rate) - loss(b, rate) for rate in (0, 1))
        cut = -at0 / (at1 - at0)
        thresholds.append(dict(baseline=lhs, added=rhs, p_base=a, p_added=b, equal_loss_rate=cut,
                               added_better_above_threshold=b > a,
                               first_total_where_added_gain_negative_with_10_known_successes=next(
                                   (n for n in range(10, int(scope["B"]["N_lo"]) + 1)
                                    if loss(a, 10/n) - loss(b, 10/n) < 0), "",
                               )))
        for name, k, n, unit in targets:
            rate = k / n
            scores.append(dict(baseline=lhs, added=rhs, scenario=name, unit=unit, k=k, n=n,
                               rate=rate, gain=loss(a, rate) - loss(b, rate)))
    save_csv(out / "fixed_scores.csv", scores)
    save_csv(out / "thresholds.csv", thresholds)

    with sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        source, sha = db.execute("SELECT text,sha FROM source_documents WHERE source_id=?", (SID,)).fetchone()
    anchors = []
    for q in (scope["B"]["anchor"], scope["C"]["anchor"], "上海大学（仅听报告优营，仍要参加预推免）",
              "西南交通大学（时间冲突，没有参加）", "【无科研、无实践、无实习】"):
        assert source.count(q) == 1
        i = source.index(q)
        anchors.append(dict(source_id=SID, source_sha=sha, start=i, end=i+len(q), quote=q))
    paths = (SCOPES, NAMES, PRED, DB, Path(__file__).resolve())
    (out / "inputs_and_anchors.json").write_text(json.dumps(dict(
        sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        held_out_fold=base["fold"], anchors=anchors, pre_only=dict(
            activity_entry=int(scope["C"]["K_lo"]), schools=int(scope["C"]["N_lo"]),
            scored=False,
        ),
    ), ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=False)
    replay(out)
