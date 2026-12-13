"""Replay old phase updates against target-specific evidence of information availability."""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import sqlite3
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import expit, logsumexp

from frame import DB, OLD, export


HERE = Path(__file__).resolve().parent


def read(path, delimiter=","):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


def review_orders(frame):
    links = {(row["target_event_id"], row["consumed_summer_event_id"]): row for row in frame}
    judgment = {}
    evidence = []
    with sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        for file in ("orders.psv", "extensions.psv"):
            for number, row in enumerate(read(HERE / file, "|"), 1):
                doc = db.execute("SELECT text, sha FROM source_documents WHERE source_id=?", (row["source_id"],)).fetchone()
                for role in ("earlier", "target"):
                    anchor = row[role + "_anchor"]
                    assert anchor and doc[0].count(anchor) == 1, (row["source_id"], anchor, doc[0].count(anchor))
                    start = doc[0].index(anchor)
                    evidence.append(dict(file=file, row=number, role=role, source_id=row["source_id"],
                                         source_sha=doc[1], start=start, end=start + len(anchor), quote=anchor))
                if file == "orders.psv" and row["target_event_ids"]:
                    for key in itertools.product(row["target_event_ids"].split(","), row["earlier_event_ids"].split(",")):
                        record = links[key]
                        assert row["source_id"] == record["earlier_doc_id"] == record["target_doc_id"]
                        assert key not in judgment
                        judgment[key] = row["status"]
    return judgment, evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    frame = read(HERE / "inputs/dependencies.csv")
    statuses, evidence = review_orders(frame)
    export(output / "evidence.csv", evidence)

    links = defaultdict(list)
    coverage = Counter()
    for row in frame:
        event = row["consumed_summer_event_id"]
        target = row["target_event_id"]
        status = statuses.get((target, event), "unresolved")
        coverage[status] += 1
        links[target].append((event, status, float(row["consumed_I"])))

    probabilities = {(r["seed"], r["fold"], r["model"], r["event_id"]): float(r["p"])
                     for r in read(OLD.with_name("hierarchical_oof_predictions.csv"))}
    sigma = {(r["seed"], r["fold"], r["model"]): float(r["sigma_person"])
             for r in read(OLD.with_name("hierarchical_fit_diagnostics.csv"))}
    nodes, weights = np.polynomial.hermite.hermgauss(21)
    nodes = nodes * np.sqrt(2.0)
    prior = np.log(weights) - np.log(np.pi) / 2

    @lru_cache(maxsize=None)
    def conditional(group, event):
        offsets = sigma[group] * nodes
        probability = probabilities[(*group, event)]
        # Invert the stored marginal using the same quadrature and random
        # intercept scale. There is a unique conditional logit at each offset.
        intercept = brentq(lambda x: expit(x + offsets) @ np.exp(prior) - probability, -60, 60)
        return intercept + offsets

    results = []
    largest_replay_error = 0.0
    for row in read(OLD):
        group = (row["seed"], row["fold"], row["model"])
        target = row["event_id"]
        base_p = float(row["p"])
        y = float(row["y"])
        target_given_intercept = expit(conditional(group, target))
        earlier = links[target]
        assert len(earlier) == int(row["earlier_named_n"])
        assert sum(label for _, _, label in earlier) == float(row["earlier_named_yes"])
        ll = np.array([label * conditional(group, event) - np.logaddexp(0, conditional(group, event))
                       for event, _, label in earlier])

        def predict(log_likelihood):
            log_posterior = prior + log_likelihood
            weights = np.exp(log_posterior - logsumexp(log_posterior, axis=-1, keepdims=True))
            return weights @ target_given_intercept

        stage_only_p = float(predict(ll.sum(axis=0)))
        largest_replay_error = max(largest_replay_error, abs(stage_only_p - float(row["p_updated"])))
        strict = [i for i, (_, status, _) in enumerate(earlier) if status == "before"]
        contextual = [i for i, (_, status, _) in enumerate(earlier) if status == "context"]
        uncertain = [i for i, (_, status, _) in enumerate(earlier) if status not in {"before", "after"}]
        strict_ll = ll[strict].sum(axis=0)
        strict_p = float(predict(strict_ll))
        contextual_p = float(predict(ll[strict + contextual].sum(axis=0)))

        # Enumerate all notification subsets admissible from event-level
        # evidence. Repeated target decisions can share notification dates,
        # so sums of target extrema give a conservative outer bound.
        masks = (np.arange(2 ** len(uncertain))[:, None] >> np.arange(len(uncertain))) & 1
        bounds = predict(strict_ll + masks @ ll[uncertain])
        low, high = float(bounds.min()), float(bounds.max())
        results.append(dict(seed=group[0], fold=group[1], model=group[2], person=row["person_id"],
                            target=target, y=int(y), old_early=len(earlier), certified=len(strict),
                            contextual=len(contextual), base=base_p, old=stage_only_p, strict=strict_p,
                            include_contextual=contextual_p, min_probability=low, max_probability=high))
    assert largest_replay_error < 1e-10
    export(output / "predictions.csv", results)

    def gain(y, p, base):
        return float(np.log(p / base) if y else np.log((1 - p) / (1 - base)))

    people = defaultdict(list)
    for row in results:
        y, base = row["y"], row["base"]
        options = {key: gain(y, row[key], base) for key in ("old", "strict", "include_contextual")}
        endpoints = [gain(y, row[key], base) for key in ("min_probability", "max_probability")]
        people[(row["seed"], row["model"], row["person"])].append(
            dict(options, outer_min=min(endpoints), outer_max=max(endpoints))
        )
    by_model_person = [dict(seed=seed, model=model, person=person,
                            **{k: float(np.mean([r[k] for r in group])) for k in group[0]})
                       for (seed, model, person), group in sorted(people.items())]
    export(output / "person_gains.csv", by_model_person)
    metrics = []
    for seed, model in sorted({(x["seed"], x["model"]) for x in by_model_person}):
        rows = [x for x in by_model_person if (x["seed"], x["model"]) == (seed, model)]
        metrics.append(dict(seed=seed, model=model, people=len(rows),
                            **{k: float(np.mean([r[k] for r in rows])) for k in
                               ("old", "strict", "include_contextual", "outer_min", "outer_max")}))
    export(output / "mean_logloss_gains.csv", metrics)
    summary = dict(predictions=len(results), largest_replay_error=largest_replay_error,
                   timing_link_status=dict(sorted(coverage.items())),
                   timing_context_target_events=len({r["target"] for r in results if r["contextual"]}),
                   old_target_events=len(links), extension_units=len(read(HERE / "extensions.psv", "|")),
                   evidence_anchors=len(evidence), numpy=np.__version__,
                   notes="Outer interval bounds allow different feasible subsets at different targets. "
                   "Fixed-score replay on recovered retrospective data. Unknown timing is not evidence of leakage.")
    (output / "replay.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
