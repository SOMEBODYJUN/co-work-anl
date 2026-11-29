"""Enumerate the conic-pair data and check the integral D3,D4 action.

Run with Python 3. The optional --catalog FILE writes every canonical
ordered representative in the surface coordinates defined below.
"""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from math import isqrt
from pathlib import Path


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(n, vector):
    return tuple(n * x for x in vector)


def minus(a, b):
    return add(a, scale(-1, b))


def meet(a, b):
    """Surface product in dH - sum a_i E_i coordinates."""
    return a[0] * b[0] - sum(x * y for x, y in zip(a[1:], b[1:]))


def residue(vector):
    return tuple(x % 2 for x in vector)


def surface_ball(cutoff=4):
    """All E8 vectors up to squared norm cutoff; the ninth coefficient is 0."""
    points = defaultdict(list)

    def extend(d, coefficients, total, budget):
        remaining = 8 - len(coefficients)
        if total * total > remaining * budget:
            return
        if not remaining:
            points[cutoff - budget].append((d,) + coefficients)
            return
        bound = isqrt(budget)
        for value in range(-bound, bound + 1):
            extend(d, coefficients + (value,), total - value, budget - value * value)

    for d in range(-isqrt(8 * cutoff), isqrt(8 * cutoff) + 1):
        extend(d, (), 3 * d, d * d + cutoff)
    return points


def binary_crosscheck():
    """Independent form q(x)=x²/2 mod 2 in the fixed simple-root basis."""
    edges = [(i, i + 1) for i in range(6)] + [(2, 7)]

    def q(word):
        bits = [(word >> i) & 1 for i in range(8)]
        return (sum(bits) + sum(bits[i] * bits[j] for i, j in edges)) % 2

    singular = [x for x in range(1, 256) if q(x) == 0]
    degrees = Counter(sum(q(a ^ b) for b in singular) for a in singular)
    return len(singular), degrees


def conic_catalog():
    ball = surface_ball()
    groups = defaultdict(list)
    for norm, points in ball.items():
        for v in points:
            groups[residue(v)].append((norm, v))
    census = Counter()
    for rows in groups.values():
        smallest = min(n for n, _ in rows)
        census[smallest, sum(n == smallest for n, _ in rows)] += 1
    assert census == {(0, 1): 1, (2, 2): 120, (4, 16): 135}
    assert len(groups) == 256
    pairs = {}
    occurrences = Counter()
    for a in ball[4]:
        for r in ball[2]:
            if meet(a, r) != -1:
                continue
            b = minus(a, r)
            assert meet(b, b) == -4 and meet(a, b) == -3
            key = (residue(a), residue(b))
            occurrences[key] += 1
            pair = (a, b)
            if key not in pairs or pair < pairs[key]:
                pairs[key] = pair
    degree_counts = Counter(Counter(key[0] for key in pairs).values())
    assert binary_crosscheck() == (135, degree_counts)
    assert degree_counts == {64: 135}
    assert set(occurrences.values()) == {16}
    catalog = [dict(a_mod_2=ra, b_mod_2=rb, a=pairs[ra, rb][0], b=pairs[ra, rb][1])
               for ra, rb in sorted(pairs)]
    canonical = (json.dumps(catalog, separators=(",", ":")) + "\n").encode()
    return {
        "squared_norm_counts": {str(n): len(ball[n]) for n in sorted(ball)},
        "coset_minimum_multiplicity_number": [[a, b, n] for (a, b), n in sorted(census.items())],
        "binary_neighbours_per_conic_residue": 64,
        "occurrences_per_ordered_pair_of_residues": 16,
        "normalised_ordered_vector_pairs": sum(occurrences.values()),
        "ordered_residue_pairs": len(catalog),
        "unordered_residue_pairs": len(catalog) // 2,
        "canonical_ordered_catalog_sha256": hashlib.sha256(canonical).hexdigest(),
    }, canonical


def integral_action():
    """The linear maps come from the two geometric involutions on the threefold."""
    zero = (0,) * 10
    plane = (1,) + (0,) * 9
    exceptional = {i: tuple(-int(j == i) for j in range(10)) for i in range(1, 10)}
    fibre = (3,) + (1,) * 9
    origin = exceptional[9]
    rulings = {i: minus(plane, exceptional[i]) for i in (3, 4)}

    def xf(l1=zero, l2=zero, diag=0):
        # Transfer the second ninth coefficient using p1*F = p2*F.
        t = l2[9]
        return add(l1, scale(t, fibre)) + minus(l2, scale(t, fibre)) + (diag,)

    def factors(x):
        return x[:10], x[10:20], x[20]

    delta = xf(diag=1)
    z = xf(fibre)
    a = xf(rulings[3])
    b = xf(l2=rulings[4])
    u = add(*(xf(ex) for i, ex in exceptional.items() if i != 3))
    v = add(*(xf(l2=ex) for i, ex in exceptional.items() if i != 4))
    two_special = add(xf(exceptional[4]), xf(l2=exceptional[3]))
    direction = add(scale(4, delta), scale(-1, z), scale(9, add(a, b)),
                    scale(-1, add(u, v)), scale(2, two_special))

    def tau(x):
        l1, l2, _ = factors(x)
        c = meet(rulings[3], l1) + meet(rulings[4], l2)
        return add(x, scale(c, direction))

    def iota(x):
        l1, l2, coef = factors(x)
        transform = add(scale(meet(rulings[4], l2), fibre),
                        scale(meet(fibre, l2), rulings[4]), scale(-1, l2))
        return xf(add(l1, scale(coef, rulings[4])),
                  add(transform, scale(coef, rulings[4])), -coef)

    def orbit(x, n):
        for _ in range(abs(n)):
            x = tau(iota(x)) if n > 0 else iota(tau(x))
        return x

    def matrix(x):
        l1, l2, coef = factors(x)
        return meet(fibre, l1) + coef, -coef, meet(fibre, l2) + coef

    def generic_degree(x):
        l1, l2, coef = factors(x)
        return 2 * meet(rulings[3], l1) + 2 * meet(rulings[4], l2) + coef

    def mw(l):
        d = meet(fibre, l)
        return add(l, scale(-d, origin), scale(-meet(origin, l) - d, fibre))

    basis = ([xf(plane)] + [xf(ex) for ex in exceptional.values()] +
             [xf(l2=plane)] + [xf(l2=exceptional[i]) for i in range(1, 9)] + [delta])
    test_count = 0
    for x in basis:
        assert tau(tau(x)) == iota(iota(x)) == x
        p, s, q = matrix(x)
        h = generic_degree(x)
        for n in range(-4, 5):
            d = 8 * (n * n * h - n * s)
            assert matrix(orbit(x, n)) == (p + d, s - 2 * n * h, q + d)
            test_count += 1
    aa, bb = mw(rulings[3]), mw(rulings[4])
    for n in range(-16, 17):
        x = orbit(z, n)
        expected = add(scale(1 - 2 * n, z), scale(8 * n, delta),
                       scale(16 * n * n + 2 * n, add(a, b)),
                       scale(-2 * n, add(u, v)), scale(4 * n, two_special))
        l1, l2, coef = factors(x)
        assert x == expected
        assert mw(l1) == add(scale(16 * n * n, aa), scale(-4 * n, bb))
        assert mw(l2) == add(scale(16 * n * n, bb), scale(-4 * n, aa))
        assert meet(origin, l1) + meet(origin, l2) - coef == 1 - 6 * n
    odd_checks = {"integral_basis_columns": len(basis), "matrix_power_checks": test_count,
                  "all_coordinate_fibre_checks": 33}

    line = minus(plane, exceptional[1])
    conic = minus(scale(2, plane), add(*(exceptional[i] for i in range(2, 6))))
    aa, bb = mw(line), mw(conic)
    a0, b0 = xf(line), xf(l2=conic)
    q0 = minus(delta, xf(exceptional[1]))
    correction = minus(add(*(xf(exceptional[i]) for i in range(2, 6))),
                       add(*(xf(l2=exceptional[i]) for i in range(6, 10))))
    direction = add(scale(2, q0), correction)

    def slice_product(x, y, first):
        lx, rx, dx = factors(x)
        ly, ry, dy = factors(y)
        ruling = line if first else conic
        if not first:
            lx, rx, ly, ry = rx, lx, ry, ly
        return (meet(ruling, lx) * (meet(fibre, ry) + dy) +
                meet(ruling, ly) * (meet(fibre, rx) + dx) + 2 * meet(rx, ry) +
                dy * meet(ruling, rx) + dx * meet(ruling, ry) - 2 * dx * dy)

    for first in (True, False):
        assert slice_product(q0, q0, first) == -4
        assert slice_product(direction, direction, first) == -8

    def h_even(x):
        l1, l2, coef = factors(x)
        return 2 * meet(line, l1) + 2 * meet(conic, l2) + 2 * coef

    def even_move(x, n):
        h = h_even(x)
        return add(x, scale(-n * h, direction),
                   scale(n * slice_product(x, direction, True) + 4 * n * n * h, b0),
                   scale(n * slice_product(x, direction, False) + 4 * n * n * h, a0))

    assert h_even(direction) == 0 and matrix(direction) == (4, -2, -2)
    u_components = [xf(exceptional[i]) for i in range(2, 10)]
    v_components = [xf(l2=exceptional[i]) for i in (1, 6, 7, 8, 9)]
    for i, j in ((2, 3), (2, 4), (2, 5)):
        v_components.append(xf(l2=minus(plane, add(exceptional[i], exceptional[j]))))
    for x in u_components + v_components + [a0, b0]:
        assert even_move(x, 1) == x
    total = 0
    for x in basis:
        p, s, q = matrix(x)
        h = h_even(x)
        assert even_move(even_move(x, 1), -1) == x
        for n in range(-4, 5):
            y = even_move(x, n)
            pp, ss, qq = matrix(y)
            assert h_even(y) == h
            assert pp + qq == p + q + 16 * (n * n * h + n * s)
            assert ss == s + 2 * n * h
            assert even_move(y, 1) == even_move(x, n + 1)
            total += 1
    for n in range(-16, 17):
        x = even_move(z, n)
        l1, l2, coef = factors(x)
        assert matrix(x) == (32 * n * n, 8 * n, 32 * n * n)
        assert mw(l1) == add(scale(16 * n * n, aa), scale(4 * n, bb))
        assert mw(l2) == add(scale(16 * n * n, bb), scale(4 * n, aa))
        assert meet(origin, l1) + meet(origin, l2) - coef == 1 + 4 * n
    return {"D3_D4_action": odd_checks,
            "index_two_action": {"slice_squares": [-8, -8], "fixed_component_classes": 16,
                                 "integral_basis_columns": 20, "matrix_power_checks": total,
                                 "all_coordinate_fibre_checks": 33}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path)
    args = parser.parse_args()
    summary, canonical = conic_catalog()
    if args.catalog:
        args.catalog.write_bytes(canonical)
    print(json.dumps({"conic_pairs": summary, **integral_action()},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
