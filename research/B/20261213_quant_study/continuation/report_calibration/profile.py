"""Separate the direction of the reporting association from its transferable strength."""
import argparse
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean
import sys

from scipy.optimize import brentq, minimize_scalar

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "started_within_entry"
sys.path.insert(0, str(PREVIOUS))
import replay as source

EXTENSION = PREVIOUS / "extension/measured/formal.csv"
FIXED_ODDS = (1, 1.25, 1.5, 2, 3, 5, 10)


def slope(n, m, k, x):
    """Derivative at beta=0 of per-entry advantage over a uniform subset."""
    return Fraction(n * x - m * k, n * n) if n else Fraction(0)


@lru_cache(maxsize=None)
def evaluate_margin(margin, beta):
    return source.gain(*margin, beta)


def scope_margins(rows, scope_key, entry_key, start_key, family_key):
    output = {}
    for scope, group in sorted(source.grouped(rows, scope_key).items()):
        families = {row[family_key] for row in group}
        if len(families) != 1:
            raise ValueError(f"{scope} belongs to multiple source groups")
        output[scope] = (families.pop(), sorted(source.feasible_counts(group, entry_key, start_key)))
    return output


def aggregate(scopes, score):
    by_family = {}
    for family, margins in scopes.values():
        values = [score(margin) for margin in margins]
        by_family.setdefault(family, []).append((min(values), max(values)))
    family_intervals = [tuple(map(mean, zip(*rows))) for rows in by_family.values()]
    return tuple(map(mean, zip(*family_intervals)))


def intervals(scopes, beta):
    return aggregate(scopes, lambda margin: evaluate_margin(margin, beta))


def profile(scopes, beta):
    slope_low, slope_high = aggregate(scopes, lambda margin: slope(*margin))
    # The worst-case gain is concave: a pointwise minimum of concave gains,
    # followed by averaging across fixed report scopes and source groups.
    best, upper = 0.0, 0.0
    if slope_low > 0:
        lower_bound = lambda value: intervals(scopes, value)[0]
        left, right = 1e-5, max(1.0, beta)
        if lower_bound(left) <= 0:
            raise ArithmeticError("Positive exact slope and numerical gain disagree")
        while lower_bound(right) > 0 and right < 12:
            right = min(2 * right, 12.0)
        upper = brentq(lower_bound, left, right) if lower_bound(right) <= 0 else None
        fitted = minimize_scalar(lambda value: -lower_bound(value), bounds=(0, right), method="bounded")
        if not fitted.success:
            raise ArithmeticError(fitted.message)
        best = fitted.x
    return dict(slope_low=float(slope_low), slope_high=float(slope_high),
                slope_low_exact=str(slope_low), slope_high_exact=str(slope_high),
                odds_upper_for_uniform_improvement=math.exp(upper) if upper is not None else None,
                optimum_odds_with_log_odds_cap_12=math.exp(best), optimum_lower=intervals(scopes, best)[0])


def main(output, fresh=None):
    train = [row for row in source.read(source.PRIOR)
             if row["scope"] not in source.TRAIN_EXCLUSIONS and "?" not in (row["entry"], row["start"])]
    later = [row for row in source.read(source.TRANSFER) if row["use"] == "formal"]
    extension = source.read(EXTENSION)
    panel = {
        "development": scope_margins(train, "slice", "entry", "start", "family"),
        "later_strict": scope_margins(later, "scope", "strict_e", "strict_a", "family"),
        "later_context": scope_margins(later, "scope", "context_e", "context_a", "family"),
        "extension_strict": scope_margins(extension, "scope", "strict_e", "strict_a", "family"),
        "extension_linked": scope_margins(extension, "scope", "strict_e", "strict_a", "dependence_group"),
    }
    if ({family for family, _ in panel["later_strict"].values()} &
            {family for family, _ in panel["extension_strict"].values()}):
        raise ValueError("A source group occurs in both transfer panels")
    if set(panel["later_strict"]) & set(panel["extension_linked"]):
        raise ValueError("Scope identifiers collide across transfer panels")
    panel["combined_linked"] = {**panel["later_strict"], **panel["extension_linked"]}
    inputs = [source.PRIOR, source.TRANSFER, EXTENSION]
    if fresh:
        panel["new_sources"] = scope_margins(source.read(fresh), "scope", "strict_e", "strict_a", "family")
        known_families = {row["family"] for row in train + later + extension}
        if known_families & {family for family, _ in panel["new_sources"].values()}:
            raise ValueError("New source group already occurred in a prior panel")
        inputs.append(fresh)
    fitted = source.fit([margins[0] for _, margins in panel["development"].values()])
    profiles, detail, gains = [], [], []
    for name, scopes in panel.items():
        profiles.append(dict(panel=name, scopes=len(scopes), groups=len({g for g, _ in scopes.values()}),
                             **profile(scopes, fitted)))
        for scope, (family, margins) in scopes.items():
            scores = [slope(*margin) for margin in margins]
            detail.append(dict(panel=name, scope=scope, family=family,
                               slope_low=float(min(scores)), slope_high=float(max(scores))))
        for odds in (*FIXED_ODDS, math.exp(fitted)):
            low, high = intervals(scopes, math.log(odds))
            gains.append(dict(panel=name, odds=odds, gain_low=low, gain_high=high))
    output.mkdir(parents=True)
    for name, table in (("profiles", profiles), ("gains", gains), ("scopes", detail)):
        source.write(output / f"{name}.csv", table)
    record = dict(scipy=source.scipy_version, trained_beta=fitted,
                  inputs={path.name if path == fresh else str(path.relative_to(HERE.parent)):
                          sha256(path.read_bytes()).hexdigest() for path in inputs})
    (output / "run.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fresh", type=Path)
    args = parser.parse_args()
    main(args.output, args.fresh)
