"""Exact finite geometry for the independent round 015 on the banana model."""

from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from runpy import run_path


def load_old():
    path = Path(__file__).with_name("shallow_flop_checks_008.py")
    digest = "cde14ec3a49df55eb224e2891ef4a15ff46de4bdcafebc694b6aab51b841fe4d"
    assert sha256(path.read_bytes()).hexdigest() == digest
    with redirect_stdout(StringIO()):
        return run_path(str(path))


def complete(old, a, b):
    slots = [None] * 3
    i, u = a
    j, v = b
    assert i != j
    slots[i], slots[j] = u, v
    k = 3 - i - j
    slots[k] = (old["add"](u, v) if k == 2
                else old["sub"](slots[2], slots[1 - k]))
    return k, slots[k]


def degree(old, m, n):
    k, s = complete(old, m, n)
    return old["plane_degree"](old["hh"][k], s)


def section_intersection(old, a, b):
    d = old["sub"](a, b)
    norm = old["dot"](d, d)
    assert norm % 8 == 0
    return norm // 8 - 1


def plane_overlaps(old, groups, levels):
    counts = Counter()
    for m, n in combinations(levels, 2):
        if m[0] == n[0]:
            continue
        k, s = complete(old, m, n)
        d = degree(old, m, n)
        if d < 2:
            continue
        counts[d] += 1
        planes = []
        for v in (m, n):
            ds = {t: degree(old, v, (k, t)) for t in groups[k]}
            assert Counter(ds.values()) == {0: 2, 1: 3, 2: 3, 3: 1}
            pivot = next(t for t in ds if ds[t] == 3)
            planes.append((pivot, {t for t in ds if ds[t] == 2}, ds))
        (a, triple_a, da), (b, triple_b, db) = planes
        mult = {t: section_intersection(old, s, t) for t in groups[k]}
        if d == 3:
            assert a == b and mult[a] == 2
            assert Counter(mult.values()) == {2: 1, 1: 6, 0: 2}
        else:
            assert d == 2 and a != b and triple_a == triple_b
            assert da[b] == db[a] == 1
            assert Counter(mult.values()) == {1: 5, 0: 4}
            assert {t for t in mult if mult[t] == 1} == {a, b} | triple_a
    assert counts == {2: 81, 3: 27}
    print("81 degree-two conics have exchanged distinguished basepoints and the same three other basepoints.")
    print("27 degree-three curves have the same double basepoint in the missing plane from either supporting surface.")


def opposite_intersections(old, levels):
    """Compute degrees on the known smooth neighborhoods of all 27 marks."""
    first = list(old["negative"])
    second = list(old["null"])

    def curve_degrees(section):
        return [section_intersection(old, t, section[i]) for i, t in levels]

    first_degrees = [curve_degrees(s) for s in first]
    second_degrees = [curve_degrees(s) for s in second]

    def old_cubic(i, j, k):
        marks = [levels[t] for t in (i, j, k)]
        if len({color for color, _ in marks}) == 3:
            slots = dict(marks)
            return section_intersection(old, old["add"](slots[0], slots[1]), slots[2])
        return -int(len(set(marks)) == 2 and len({color for color, _ in marks}) == 2)

    def opposite_triple(i, j, k):
        return (old_cubic(i, j, k)
                - sum(row[i] * row[j] * row[k] for row in first_degrees)
                - sum(row[i] * row[j] * row[k] for row in second_degrees))

    # -K_T=-T|_T. The marked cubic calculation involves only these smooth neighborhoods.
    multiplicity = [[-opposite_triple(i, i, j) if i != j else 0
                     for j in range(27)] for i in range(27)]
    assert all(set(row) == {0, 1} and sum(row) == 14 for row in multiplicity)
    assert all(multiplicity[i][j] == multiplicity[j][i]
               for i, j in combinations(range(27), 2))
    witnesses = Counter()
    for i, j in combinations_with_replacement(range(27), 2):
        good = [k for k in range(27) if multiplicity[k][i] == multiplicity[k][j] == 1
                and (i == j or opposite_triple(i, j, k) in (0, 1))]
        assert good
        witnesses[len(good)] += 1
    print("All 27 opposite marks meet 14 others in curves of anticanonical degree one.")
    print("Number of nonconjugate-witness supports per unordered pair, allowing repeats:", sorted(witnesses.items()))


def dimensions(k, t, n):
    if t < 0:
        return n if k == 4 and t == -1 else 0
    if t <= k:
        return 3*k**3 + 18*k*k*t + 9*k*t*t - 3*t**3 + 6*k + 3*t
    return 27*k*k*t + 9*k


def bundle_checks():
    for k in range(1, 5):
        for n in range(5) if k == 4 else (0,):
            h = lambda t: dimensions(k, t, n)
            mult = {d: h(-d) - 2*h(-d-1) + h(-d-2) for d in range(-k, 2)}
            assert min(mult.values()) >= 0 and sum(mult.values()) == 27*k*k
            for t in range(-5, 8):
                assert sum(v * max(t+d+1, 0) for d, v in mult.items()) == h(t)
            if k < 4:
                print("k =", k, "splitting multiplicities", {d: m for d, m in mult.items() if m})
            else:
                assert [mult[d] for d in (1, 0, -1, -2, -3, -4)] == [n,216-2*n,108+n,54,36,18]
    print("k = 4 multiplicities at degrees 1, 0, -1, -2, -3, -4 are n, 216-2n, 108+n, 54, 36, 18.")


def main():
    old = load_old()
    groups = list(map(sorted, old["tt"]))
    levels = [(i, t) for i, group in enumerate(groups) for t in group]
    plane_overlaps(old, groups, levels)
    opposite_intersections(old, levels)
    bundle_checks()


if __name__ == "__main__":
    main()
