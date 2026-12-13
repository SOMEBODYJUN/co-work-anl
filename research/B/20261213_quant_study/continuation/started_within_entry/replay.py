"""Transfer a conditional reporting model over feasible admitted risk sets."""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import comb, exp, fsum, log
from pathlib import Path
from statistics import mean

from scipy import __version__ as scipy_version
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.stats import nchypergeom_fisher

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "naming_transfer/results/matrix.csv"
TRANSFER = HERE.parent / "report_layers/results/matrix.csv"
STATES = [(0, 0), (1, 0), (1, 1)]
TRAIN_EXCLUSIONS = {"early", "grouped", "lab_only", "own_phase", "wrong_track"}


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def grouped(rows, key):
    groups = defaultdict(list)
    for row in rows:
        groups[row[key]].append(row)
    return groups


def feasible_counts(rows, entry, started):
    """Reachable 2x2 margins (entries, expanded entries, starts, expanded starts)."""
    reachable = {(0, 0, 0, 0)}
    for row in rows:
        expanded = int(row["expanded"])
        options = [
            (e, expanded * e, a, expanded * a)
            for e, a in STATES
            if row[entry] in ("?", str(e)) and row[started] in ("?", str(a))
        ]
        if not options:
            raise ValueError(f"Inconsistent entry/start evidence: {row}")
        reachable = {
            tuple(a + b for a, b in zip(current, option))
            for current, option in product(reachable, options)
        }
    return reachable


def support(n, m, k):
    return range(max(0, m + k - n), min(k, m) + 1)


def log_terms(n, m, k, coefficient):
    return [
        (i, log(comb(k, i) * comb(n - k, m - i)) + coefficient * i)
        for i in support(n, m, k)
    ]


def fit(margins):
    def gradient(beta):
        residuals = []
        for n, m, k, x in margins:
            terms = log_terms(n, m, k, beta)
            norm = logsumexp([term for _, term in terms])
            residuals.append(fsum(i * exp(term - norm) for i, term in terms) - x)
        return fsum(residuals) + 0.5 * beta

    # Ridge 0.5 as in the source experiment. Gradient has a root in this bracket.
    limit = 2 * sum(n for n, _, _, _ in margins) + 1
    return brentq(gradient, -limit, limit)


def gain(n, m, k, x, beta):
    """Per-entry advantage of the start-only model over uniformly picking m titles."""
    if len(support(n, m, k)) == 1:
        return 0.0
    terms = log_terms(n, m, k, beta)
    loss = float(logsumexp([term for _, term in terms])) - beta * x
    log_multiplicity = log(comb(k, x) * comb(n - k, m - x))
    check = log_multiplicity - nchypergeom_fisher.logpmf(x, n, k, m, exp(beta))
    if abs(loss - check) > 1e-10:
        raise AssertionError((n, m, k, x, loss, check))
    return (log(comb(n, m)) - loss) / n


def evaluate(matrix, cohort, keys, beta):
    summaries, counts = [], []
    scope_key, entry_key, start_key = keys
    for scope, rows in sorted(grouped(matrix, scope_key).items()):
        family = rows[0]["family"]
        if {row["family"] for row in rows} != {family}:
            raise ValueError(f"Report scope spans multiple families: {scope}")
        feasible = feasible_counts(rows, entry_key, start_key)
        scores = []
        for n, m, k, x in sorted(feasible):
            score = gain(n, m, k, x, beta)
            scores.append(score)
            counts.append(dict(cohort=cohort, scope=scope, family=family, entry=n,
                               expanded_entries=m, started=k, expanded_started=x,
                               informative=int(len(support(n, m, k)) > 1), gain=score))
        summaries.append(dict(cohort=cohort, scope=scope, family=family, listed=len(rows),
                              distinct_margins=len(feasible),
                              entry_low=min(n for n, m, k, x in feasible),
                              entry_high=max(n for n, m, k, x in feasible),
                              informative_in_all=int(all(len(support(n, m, k)) > 1 for n, m, k, x in feasible)),
                              informative_in_some=int(any(len(support(n, m, k)) > 1 for n, m, k, x in feasible)),
                              gain_low=min(scores), gain_high=max(scores)))
    return summaries, counts


def family_summary(rows):
    result = []
    for family, scopes in sorted(grouped(rows, "family").items()):
        result.append(dict(cohort=scopes[0]["cohort"], family=family, scopes=len(scopes),
                           gain_low=mean(row["gain_low"] for row in scopes),
                           gain_high=mean(row["gain_high"] for row in scopes)))
    return result


def summarize(scopes, families):
    return dict(listed=sum(row["listed"] for row in scopes), scopes=len(scopes),
                families=len(families), informative_scopes_always=sum(row["informative_in_all"] for row in scopes),
                informative_scopes_possible=sum(row["informative_in_some"] for row in scopes),
                family_equal_gain_low=mean(row["gain_low"] for row in families),
                family_equal_gain_high=mean(row["gain_high"] for row in families),
                families_strict_improvement=sum(row["gain_low"] > 0 for row in families),
                families_strict_deterioration=sum(row["gain_high"] < 0 for row in families))


def main(output, extension=None):
    prior = [row for row in read(PRIOR)
             if row["scope"] not in TRAIN_EXCLUSIONS and "?" not in (row["entry"], row["start"])]
    test = [row for row in read(TRANSFER) if row["use"] == "formal"]
    candidates = [("later_strict", test, ("scope", "strict_e", "strict_a")),
                  ("later_context", test, ("scope", "context_e", "context_a"))]
    inputs = {"training": PRIOR, "later": TRANSFER}
    if extension:
        inputs["extension"] = extension
        candidates.append(("extension_strict", read(extension), ("scope", "strict_e", "strict_a")))
    training = {
        scope: next(iter(feasible_counts(rows, "entry", "start")))
        for scope, rows in sorted(grouped(prior, "slice").items())
    }
    beta = fit(training.values())
    train_families = {row["family"] for row in prior}
    scopes, counts, families = [], [], []
    overview = {}
    for cohort, rows, keys in candidates:
        if train_families & {row["family"] for row in rows}:
            raise ValueError(f"Training family appears in {cohort}")
        scope_table, margins = evaluate(rows, cohort, keys, beta)
        family_table = family_summary(scope_table)
        scopes.extend(scope_table)
        counts.extend(margins)
        families.extend(family_table)
        overview[cohort] = summarize(scope_table, family_table)
    output.mkdir(parents=True)
    for name, table in (("scopes", scopes), ("feasible_margins", counts), ("families", families)):
        write(output / f"{name}.csv", table)
    record = dict(scipy=scipy_version,
                  inputs={name: sha256(path.read_bytes()).hexdigest() for name, path in inputs.items()},
                  trained_log_odds=beta, trained_odds_ratio=exp(beta),
                  training_admitted=sum(n for n, _, _, _ in training.values()),
                  training_scopes=len(training), training_families=len(train_families),
                  training_informative_scopes=sum(len(support(n, m, k)) > 1 for n, m, k, _ in training.values()),
                  transfer=overview)
    (output / "run.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--extension", type=Path)
    args = parser.parse_args()
    main(args.output, args.extension)
