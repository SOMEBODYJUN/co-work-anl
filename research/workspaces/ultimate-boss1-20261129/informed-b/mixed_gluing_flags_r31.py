"""Exact finite diagnostics for the single diagonal quotient; the manuscript proves all ranks."""

from collections import Counter
from itertools import product
from math import gcd
import json


def apply(columns, vector):
    value = 0
    for i, column in enumerate(columns):
        if vector >> i & 1:
            value ^= column
    return value


def span(columns):
    result = {0}
    for column in columns:
        result |= {x ^ column for x in result}
    return frozenset(result)


def group(n):
    return [p for p in product(range(1, 1 << n), repeat=n)
            if len(span(p)) == 1 << n]


def subspaces(n):
    found = {frozenset({0})}
    for x in range(1, 1 << n):
        found |= {v | frozenset(t ^ x for t in v) for v in found}
    return sorted(found, key=lambda v: (len(v), sorted(v)))


def finite_flags(maximum=3):
    cases = flags = restriction_witnesses = 0
    type_count = Counter()
    for n in range(1, maximum + 1):
        full = group(n)
        for d in range(n + 1):
            mask = (1 << d) - 1
            identity_on_quotient = [
                p for p in full
                if all((v >> d) == ((1 << i) >> d) for i, v in enumerate(p))
            ]
            small = group(d)
            spaces = subspaces(d)
            for t in product(range(1 << n), repeat=2):
                if not any(t):
                    continue
                kernel = [w for w in range(4) if not (apply(t, w) >> d)]
                fixed = {apply(t, w) for w in kernel}
                eligible = [p for p in identity_on_quotient
                            if all(apply(p, v) == v for v in t)]
                restrictions = {p[:d] for p in eligible}
                predicted = {p for p in small if all(apply(p, v) == v for v in fixed)}
                assert restrictions == predicted
                restriction_witnesses += len(restrictions)
                by_quotient_label = {}
                for v in spaces:
                    orbit = frozenset(frozenset(apply(p, x) for x in v) for p in restrictions)
                    label = (len(v), tuple(w for w in range(4) if apply(t, w) in v))
                    assert all((len(other), tuple(w for w in range(4) if apply(t, w) in other))
                               == label for other in orbit)
                    if label in by_quotient_label:
                        assert orbit == by_quotient_label[label]
                    by_quotient_label[label] = orbit
                    flags += 1
                k = len(fixed).bit_length() - 1
                expected = (d - k + 1) * (1, 2, 5)[k]
                assert len(by_quotient_label) == expected
                type_count[f"d={d},k={k},types={expected}"] += 1
                cases += 1
    return {"all_nonzero_tensors_and_standard_kernel_dimensions": cases,
            "flag_cases": flags, "distinct_restriction_witnesses_summed": restriction_witnesses,
            "instances_by_type": dict(sorted(type_count.items()))}


def quotient_checks():
    by_killed = Counter()
    # Model 2-torsion in each E^r by a pair of binary period columns.
    for r1 in range(3):
        for r2 in range(2):
            dims = (2 * r1, 2 * r2)
            for v in product(range(1 << dims[0]), range(1 << dims[1])):
                z = v[0] | v[1] << dims[0]
                def q(x):
                    return min(x, x ^ z)
                b1 = {q(x) for x in range(1 << dims[0])}
                b2 = {q(x << dims[0]) for x in range(1 << dims[1])}
                assert len(b1 & b2) == (2 if all(v) else 1)
                if all(v):
                    assert b1 & b2 == {0, q(v[0])}
                by_killed["".join("1" if x else "0" for x in v)] += 1
    period_tests = 0
    for n in range(1, 5):
        for z in range(1, 1 << (2 * n)):
            for c in range(1, 1 << n):
                assert not {c, c << n} <= {0, z}
                period_tests += 1
    return {"intersection_orders_by_nonzero_pattern": dict(sorted(by_killed.items())),
            "independent_period_obstructions": period_tests}


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def scale(a, x):
    return (a * x[0], a * x[1])


def sign(x):
    a, b = x
    if a == 0:
        return (b > 0) - (b < 0)
    if a < 0:
        return -sign((-a, -b))
    if b >= 0:
        return 1
    return 1 if a*a > 2*b*b else -1


def within(q, fixed):
    a, b, c = q
    lower = b if fixed else a
    return all(sign(x) >= 0 for x in (b, add(a, scale(-2, b)), add(c, scale(-1, lower))))


def congruence(q, p):
    a, b, c = q
    def value(x, y):
        return add(add(scale(x[0]*y[0], a), scale(x[0]*y[1] + x[1]*y[0], b)),
                   scale(x[1]*y[1], c))
    u, v = p
    return value(u, u), value(u, v), value(v, v)


def binary_checks():
    outputs = {}
    for fixed in (False, True):
        matrices = [((x, y), (z, w)) for x, y, z, w in product(range(-6, 7), repeat=4)
                    if abs(x*w-y*z) == 1 and (not fixed or (x % 2, y % 2) == (1, 0))]
        q = ((4, 1), (1, 0), (3 if fixed else 7, 1))
        assert within(q, fixed)
        hit = [p for p in matrices if within(congruence(q, p), fixed)]
        assert set(hit) == {((1, 0), (0, 1)), ((-1, 0), (0, -1))}
        cusps = 0
        for x, y in product(range(-5, 6), repeat=2):
            if gcd(x, y) != 1:
                continue
            # All rank-one entries are this positive irrational times an integral square form.
            ray = tuple(scale(k, (1, 1)) for k in (x*x, x*y, y*y))
            assert any(within(congruence(ray, p), fixed) for p in matrices)
            cusps += 1
        outputs["point_stabilizer" if fixed else "full_group"] = {
            "bounded_unimodular_matrices": len(matrices), "interior_hits": len(hit),
            "signed_primitive_rational_kernel_examples": cusps}
    return outputs



def sevenfold_tables():
    def labels(n, tensor, above):
        return {(n-(len(space).bit_length()-1),
                 tuple(w for w in range(4) if apply(tensor, w) in space))
                for space in subspaces(n) if space <= above}

    block1, block2 = subspaces(2), subspaces(1)
    rows = [[set() for _ in range(2)] for _ in range(3)]
    for l1, l2 in product(block1, block2):
        a = labels(2, (1, 0), l1)
        b = labels(1, (1, 0), l2)
        pair_types = set(product(a, b))
        rows[len(l1).bit_length()-1][len(l2).bit_length()-1].add(len(pair_types))
    assert all(len(values)==1 for row in rows for values in row)
    table = [[next(iter(values)) for values in row] for row in rows]
    assert table == [[1, 2], [2, 4], [4, 8]]
    pure = labels(2, (1, 0), block1[-1])
    mixed = labels(2, (1, 2), block1[-1])
    second = labels(1, (1, 0), block2[-1])
    assert (len(pure), len(mixed), len(second)) == (4, 5, 2)
    return {"sevenfold_abelian_types_per_F": [len(pure), len(second)],
            "sevenfold_regular": 4*len(set(product(pure, second))),
            "two_direction_first_block_regular": 4*len(set(product(mixed, second))),
            "sevenfold_regular_per_F_by_kernel_ranks": table}


def main():
    result = {"binary_flags": finite_flags(), "cyclic_gluing_and_lattice": quotient_checks(),
              "binary_domains_over_Q_sqrt2": binary_checks(), **sevenfold_tables()}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
