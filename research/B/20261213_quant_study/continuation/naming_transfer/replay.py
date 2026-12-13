"""Replay table reconstruction and conditional selection by held-out source family."""
import argparse
import csv
import itertools
import json
from collections import Counter
from math import comb, log
from pathlib import Path
from statistics import mean

import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import logsumexp
from scipy.stats import nchypergeom_fisher

from screen import HERE, ROOT, read_inputs, write

MODELS = {
    "uniform": (),
    "entry": ("entry",),
    "assessment": ("start",),
    "entry_and_assessment": ("entry", "start"),
}
EXCLUSIONS = {
    "single_event": {"early", "grouped", "lab_only", "own_phase", "wrong_track"},
    "with_author_rows": {"early", "wrong_track"},
}
RIDGE = 0.5


def psv(filename):
    with (HERE / filename).open(encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter="|"))


def load_rows():
    docs, ids, hashes, prior = read_inputs(ROOT)
    slices = {row["slice"]: row for row in psv("slices.psv")}
    with (HERE / "locked/review_queue.csv").open(encoding="utf-8") as file:
        locked = {row["source_id"] for row in csv.DictReader(file)}
    matrix = []
    for row in psv("items.psv"):
        scope = slices[row["slice"]]
        sid = scope["source_id"]
        assert sid in locked, sid
        body = docs[sid]["text"]
        start = body.index(scope["table_start"])
        end = body.index(scope["table_end"], start)
        table = body[start:end]
        assert table.count(row["table_anchor"]) == 1, row
        index = start + table.index(row["table_anchor"])
        detail = body.index(row["detail_anchor"], end) if row["detail_anchor"] else None
        extra = body.index(row["extra_anchor"]) if row["extra_anchor"] else None
        flags = row["table_entry"], row["entry"], row["start"]
        assert set(flags) <= {"0", "1", "?"} and flags[1:] != ("0", "1"), row
        matrix.append(dict(
            **row, source_id=sid, family=ids[sid]["family"], phase=scope["phase"],
            source_sha=docs[sid]["sha"], prior="|".join(sorted(prior.get(ids[sid]["family"], []))),
            table_start=index, table_end=index + len(row["table_anchor"]),
            detail_start=detail, detail_end=None if detail is None else detail + len(row["detail_anchor"]),
            extra_start=extra, extra_end=None if extra is None else extra + len(row["extra_anchor"]),
            expanded=int(detail is not None),
        ))
    assert len({(r["slice"], r["target"]) for r in matrix}) == len(matrix)
    return matrix, hashes


def strata(matrix, exclusion):
    selected = [row for row in matrix if row["scope"] not in exclusion
                and "?" not in (row["entry"], row["start"])]
    return [
        list(rows) for _, rows in itertools.groupby(selected, key=lambda row: row["slice"])
    ]


def encode(rows, columns):
    """Conditional subset likelihood given the exact number of expanded rows."""
    counts = Counter(tuple(int(row[column]) for column in columns) for row in rows)
    choices = list(counts)
    capacities = list(counts.values())
    observed = sum(row["expanded"] for row in rows)
    possible, coefficient = [], []
    for picked in itertools.product(*(range(min(n, observed) + 1) for n in capacities)):
        if sum(picked) == observed:
            possible.append([sum(number * features[j] for number, features in zip(picked, choices))
                             for j in range(len(columns))])
            coefficient.append(sum(log(comb(n, k)) for n, k in zip(capacities, picked)))
    features = np.asarray(possible)
    log_coefficient = np.asarray(coefficient)
    target = np.asarray([sum(int(row[column]) * row["expanded"] for row in rows)
                         for column in columns])
    return features, log_coefficient, target


def loss_gradient(terms, coefficients):
    features, log_multiplicity, observed = terms
    log_weights = log_multiplicity + features @ coefficients
    log_normalizer = logsumexp(log_weights)
    expectation = np.exp(log_weights - log_normalizer) @ features
    return float(log_normalizer - observed @ coefficients), expectation - observed


def fit_encoded(groups, columns):
    if not columns:
        return np.empty(0)
    encoded = [encode(rows, columns) for rows in groups]

    def objective(coefficients):
        parts = [loss_gradient(terms, coefficients) for terms in encoded]
        result = sum(x[0] for x in parts) + 0.5 * RIDGE * float(coefficients @ coefficients)
        gradient = sum(x[1] for x in parts) + RIDGE * coefficients
        return result, gradient

    fit = minimize(objective, np.zeros(len(columns)), jac=True, method="BFGS",
                   options={"gtol": 1e-8})
    if np.linalg.norm(fit.jac) > 1e-6 or not np.isfinite(fit.x).all():
        raise RuntimeError(f"Conditional fit did not converge: {fit}")
    return fit.x


def score(matrix, variant):
    groups = strata(matrix, EXCLUSIONS[variant])
    families = {rows[0]["family"] for rows in groups}
    summaries, losses = [], []
    for rows in groups:
        positive = [row for row in rows if row["entry"] == "1"]
        assessments = [row for row in rows if row["start"] == "1"]
        m = sum(row["expanded"] for row in rows)
        x = sum(row["expanded"] for row in positive)
        a = sum(row["expanded"] for row in assessments)
        summaries.append(dict(
            variant=variant, slice=rows[0]["slice"], family=rows[0]["family"],
            n=len(rows), entry=len(positive), assessment=len(assessments), expanded=m,
            entry_expanded=x, assessment_expanded=a, entry_rate=len(positive) / len(rows),
            expanded_entry_rate=x / m if m else "",
        ))
    for held in sorted(families):
        train = [rows for rows in groups if rows[0]["family"] != held]
        test = [rows for rows in groups if rows[0]["family"] == held]
        for name, columns in MODELS.items():
            coefficients = fit_encoded(train, columns)
            for rows in test:
                loss, _ = loss_gradient(encode(rows, columns), coefficients)
                if len(columns) == 1:
                    n, m = len(rows), sum(row["expanded"] for row in rows)
                    k = sum(int(row[columns[0]]) for row in rows)
                    x = sum(int(row[columns[0]]) * row["expanded"] for row in rows)
                    logpmf = nchypergeom_fisher.logpmf(x, n, k, m, np.exp(coefficients[0]))
                    log_multiplicity = log(comb(k, x)) + log(comb(n-k, m-x))
                    np.testing.assert_allclose(loss, log_multiplicity - logpmf, atol=1e-10)
                losses.append(dict(
                    variant=variant, slice=rows[0]["slice"], family=held,
                    model=name, log_loss=loss, per_row_loss=loss / len(rows),
                    coefficients=json.dumps({term: round(float(b), 12)
                                             for term, b in zip(columns, coefficients)}),
                ))
    return summaries, losses


def main(output):
    matrix, hashes = load_rows()
    summaries, losses, means = [], [], []
    for variant in EXCLUSIONS:
        rows, scores = score(matrix, variant)
        summaries.extend(rows)
        losses.extend(scores)
        for model in MODELS:
            selected = [row for row in scores if row["model"] == model]
            by_family = [mean(row["per_row_loss"] for row in rr)
                         for _, rr in itertools.groupby(selected, key=lambda row: row["family"])]
            means.append(dict(variant=variant, model=model, families=len(by_family),
                              scopes=len(selected), family_loss=mean(by_family)))
    output.mkdir(parents=True, exist_ok=False)
    for name, rows in (("matrix", matrix), ("strata", summaries), ("losses", losses), ("summary", means)):
        write(output / f"{name}.csv", rows)
    metadata = dict(hashes=hashes, scipy=scipy.__version__, numpy=np.__version__,
                    ridge=RIDGE, groups=len({row["family"] for row in matrix}), rows=len(matrix))
    (output / "run.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
