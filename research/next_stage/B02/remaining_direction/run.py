"""Apply the second pass to the rest of the original direction screen."""

import argparse
import csv
import hashlib
import json
import runpy
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
B02 = HERE.parent
REVIEW = B02 / "direction_comparison/comparisons/direction_review.csv"
MEASURE = B02.parent / "B01/projects/measure.py"
ARTICLES = ROOT / "data/sources/articles.jsonl"
COMMENTS = ROOT / "data/sources/comments.jsonl"
SCORES = B02.parent / "B00/derived_vnext/conditional/scores.csv"
REFIT = B02 / "project_refit/results/matrix.csv"
METHOD = runpy.run_path(str(MEASURE))


def read(path, delimiter=","):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def rating_margin(scores, row, model):
    return float(scores[row["L_id"]][model]) - float(scores[row["R_id"]][model])


def concordance(margin, direction):
    return .5 if abs(margin) < 1e-4 else int(margin * direction > 0)


def person_weighted(rows, key):
    seasons = defaultdict(list)
    for row in rows:
        seasons[row["person"], row["stage"]].append(row[key])
    people = defaultdict(list)
    for (person, _), values in seasons.items():
        people[person].append(mean(values))
    return mean(mean(values) for values in people.values()) if people else ""


def run(output):
    original = [r for r in read(REVIEW) if r["candidate"] == "1" and r["status"] == "development"]
    records = {r["application_id"]: r for r in original}
    supplement = read(HERE / "review.psv", "|")
    reviewed = {r["application_id"]: r for r in supplement}
    assert len(reviewed) == len(supplement) == 83
    assert reviewed.keys() == {k for k, r in records.items() if r["disposition"] == "not_reviewed"}
    documents = {r["source_id"]: r for r in map(json.loads, ARTICLES.open(encoding="utf-8"))}
    comments = Counter(r["thread_id"] for r in map(json.loads, COMMENTS.open(encoding="utf-8")))
    matrix = []
    for app, r in records.items():
        new = reviewed.get(app)
        doc = documents[r["doc"]]
        quote = new["quote"] if new else r["quote"]
        start = doc["text"].find(quote)
        if new:
            assert start >= 0, (app, quote)
        grade = new["grade"] if new else r["grade"]
        area = new["area"] if new else r["area"]
        scope = new["gate_scope"] if new else "entry"
        matrix.append({
            "application_id": app, "source": r["doc"], "person": r["person"],
            "group": r["group"], "stage": r["stage"], "split": r["split"],
            "y": int(r["y"]), "legacy": r["legacy"], "grade": grade, "area": area,
            "new_review": int(new is not None), "scope": scope,
            "host": r["school"], "unit": r["unit"], "legacy_program": r["program"],
            "degree": new["degree"] if new else r["degree"],
            "historical_evidence": r["evidence"], "quote": quote,
            "start": start if new else "", "end": start+len(quote) if new else "",
            "sha": doc["sha"], "comments": comments[doc["thread_id"]],
            "boundary": new["boundary"] if new else r["notes"],
            "old_explicit_core": r["explicit_core"],
        })

    variants = {
        "panel_12_legacy": lambda r: r["legacy"] if not r["new_review"] else "",
        "panel_19_legacy": lambda r: r["legacy"],
        "panel_12_named": lambda r: r["area"] if not r["new_review"] and r["grade"] in "PS" else "",
        "panel_19_named": lambda r: r["area"] if r["grade"] in "PS" and r["scope"] == "entry" else "",
        "panel_19_explicit": lambda r: r["area"] if r["grade"] == "P" and r["scope"] == "entry" else "",
        "panel_19_explicit_core": lambda r: (
            r["area"] if r["grade"] == "P" and r["scope"] == "entry"
            and (r["new_review"] or r["old_explicit_core"]) else ""),
    }
    pools = {name: METHOD["dual"]({
        r["application_id"]: {**r, "side": label(r)} for r in matrix
    }) for name, label in variants.items()}
    common = set(METHOD["groups"](pools["panel_12_named"])) & set(METHOD["groups"](pools["panel_19_named"]))
    pools["common_before"] = METHOD["extract"](pools["panel_12_named"], common)
    pools["common_after"] = METHOD["extract"](pools["panel_19_named"], common)
    strata, pairs = [], []
    summary = [METHOD["summarize"](name, pool, "C", strata, pairs) for name, pool in pools.items()]
    scores = {r["application_id"]: r for r in read(SCORES)}
    ranked = []
    for pair in pairs:
        if pair["dy"] == 0:
            continue
        a, b = scores[pair["L_id"]], scores[pair["R_id"]]
        for column in ("person_id", "stage", "validation_group", "split", "partition"):
            assert a[column] == b[column], (column, pair)
        assert pair["L_y"] == int(a["y"]) and pair["R_y"] == int(b["y"])
        gaps = {k: rating_margin(scores, pair, k) for k in ("prior_project", "conditional_track")}
        ranked.append({**pair, "split": a["split"], **gaps, **{
            model+"_hit": concordance(margin, pair["dy"]) for model, margin in gaps.items()
        }})
    score_summary = []
    for name in pools:
        chosen = [r for r in ranked if r["view"] == name]
        for model in ("prior_project", "conditional_track"):
            key = model+"_hit"
            score_summary.append({"view": name, "model": model, "pairs": len(chosen),
                                  "person_equal": person_weighted(chosen, key),
                                  "pair_equal": mean(r[key] for r in chosen) if chosen else ""})
    refit = defaultdict(dict)
    for row in read(REFIT):
        refit[row["scenario"]][row["application_id"]] = row
    refit_pairs = []
    for scenario in ("archive", "assessment", "joint", "normalized"):
        predictions = refit[scenario]
        for pair in ranked:
            if pair["view"] not in ("panel_12_named", "panel_19_named"):
                continue
            a, b = (predictions[k] for k in (pair["L_id"], pair["R_id"]))
            for field in ("person_id", "stage", "split", "validation_group"):
                assert a[field] == b[field], (field, scenario, pair)
            assert pair["L_y"] == int(a["y"]) and pair["R_y"] == int(b["y"])
            margins = {model: rating_margin(predictions, pair, model)
                       for model in ("prior_project", "conditional_track")}
            refit_pairs.append(dict(scenario=scenario, view=pair["view"],
                                    person=a["person_id"], stage=a["stage"], split=a["split"],
                                    L_id=pair["L_id"], R_id=pair["R_id"], dy=pair["dy"], **margins, **{
                                        model+"_hit": concordance(value, pair["dy"])
                                        for model, value in margins.items()
                                    }))
    refit_summary = []
    for scenario in ("archive", "assessment", "joint", "normalized"):
        for view in ("panel_12_named", "panel_19_named"):
            selected = [r for r in refit_pairs if r["scenario"] == scenario and r["view"] == view]
            for model in ("prior_project", "conditional_track"):
                key = model+"_hit"
                refit_summary.append({"scenario": scenario, "view": view, "model": model,
                                      "pairs": len(selected), "person_equal": person_weighted(selected, key),
                                      "pair_equal": mean(r[key] for r in selected)})
    output.mkdir(parents=True)
    for path, rows in (("directions", matrix), ("rates", summary), ("strata", strata),
                       ("different_outcome_pairs", ranked), ("fixed_score_diagnostic", score_summary),
                       ("refit_pairs", refit_pairs), ("refit_scores", refit_summary)):
        METHOD["write"](output / f"{path}.csv", rows)
    paths = (REVIEW, MEASURE, ARTICLES, COMMENTS, SCORES, REFIT, HERE/"review.psv", Path(__file__))
    digest = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (output/"inputs.json").write_text(json.dumps(digest, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
