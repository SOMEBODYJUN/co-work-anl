"""Exact conditional subset calculation, Python stdlib only. No panel implementation imports."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
from itertools import combinations, product
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "report_calibration/fresh/measured/formal.csv"
ODDS = (F(1), F(2), F("23.2465"))
BOUND = ("A", "B", "C")
UNKNOWN = {
    ("AI26S", "北大人工智能研究院"): "A",
    ("AI26P", "中科院自动化所"): "B",
    ("AI26P", "浙大AI"): "C",
}


def complete(row, fixed):
    """Coherent states: outside, inside without start, inside with start."""
    key = UNKNOWN.get((row["scope"], row["target"]))
    detail = int(row["expanded"])
    for e, a in ((0, 0), (1, 0), (1, 1)):
        if row["strict_e"] not in ("?", str(e)):
            continue
        if row["strict_a"] not in ("?", str(a)):
            continue
        if key in fixed and fixed[key] != a:
            continue
        yield e, e * detail, a, a * detail


def count_completions(rows, fixed):
    """Count actual row assignments for every distinct sufficient margin."""
    states = Counter({(0, 0, 0, 0): 1})
    for row in rows:
        possible = list(complete(row, fixed))
        assert possible
        future = Counter()
        for old, count in states.items():
            for increment in possible:
                future[tuple(i + j for i, j in zip(old, increment))] += count
        states = future
    return states


@lru_cache(None)
def score(n, m, k, x, odds):
    """Enumerate all detailed sets. At fixed counts, start labels can be permuted."""
    starts = set(range(k))
    histogram = Counter(len(starts.intersection(idx)) for idx in combinations(range(n), m))
    assert x in histogram and sum(histogram.values()) == math.comb(n, m)
    z = sum(odds ** t * number for t, number in histogram.items())
    observed = odds ** x / z
    m0 = F(1, sum(histogram.values()))
    expected = sum(number * t for t, number in histogram.items()) * m0
    grad = (x - expected) / n
    assert grad == F(n * x - m * k, n * n)
    return grad, math.log(observed) / n, math.log(observed / m0) / n


def mean(seq):
    vals = list(seq)
    return sum(vals) / len(vals)


def bounds(scopes, fixed, margins=None):
    result = {}
    for key, rows in scopes.items():
        states = count_completions(rows, fixed)
        by_odds = {}
        for odds in ODDS:
            scores = []
            for state, count in sorted(states.items()):
                grad, value, gain = score(*state, odds)
                if margins is not None:
                    margins.append([*key, *state, count, float(odds), grad, value, gain])
                scores.append((grad, value, gain))
            by_odds[odds] = tuple(fn(axis) for axis in zip(*scores) for fn in (min, max))
        result[key] = by_odds
    return result


def aggregate(scored, odds, restrict=None):
    """Give equal weight to families, and equal weight to scopes inside each family."""
    by_family = defaultdict(list)
    for (family, _), all_scores in scored.items():
        if restrict and restrict != family:
            continue
        by_family[family].append(all_scores[odds])
    ave = [tuple(map(mean, zip(*items))) for items in by_family.values()]
    return tuple(map(mean, zip(*ave)))


def write(outdir, name, header, rows):
    with (outdir / (name + ".csv")).open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def main(outdir):
    outdir.mkdir(exist_ok=True, parents=True)
    print(INPUT.name, hashlib.sha256(INPUT.read_bytes()).hexdigest())
    with INPUT.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    scopes = defaultdict(list)
    for row in rows:
        assert row["expanded"] == str(int(row["detail"] != "0"))
        scopes[row["family"], row["scope"]].append(row)
    families = sorted({f for f, _ in scopes})
    assert (len(rows), len(scopes), len(families)) == (78, 7, 4)
    margins, output = [], []
    base = bounds(scopes, {}, margins)
    for family in [*families, "panel"]:
        for odds in ODDS:
            values = aggregate(base, odds, None if family == "panel" else family)
            output.append([family, "???", float(odds), *values])
            if family == "panel":
                print("panel", float(odds), *values)
    for abc in product(range(2), repeat=3):
        assigned = bounds(scopes, dict(zip(BOUND, abc)))
        for odds in ODDS:
            values = aggregate(assigned, odds)
            assert values[::2] == values[1::2]
            output.append(["panel", "".join(str(i) for i in abc), float(odds), *values])
    write(outdir, "margins", "family scope n m k x assignments odds derivative log_per_entry gain_per_entry", margins)
    write(outdir, "independent", "unit ABC odds slope_min slope_max log_min log_max gain_min gain_max", output)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
