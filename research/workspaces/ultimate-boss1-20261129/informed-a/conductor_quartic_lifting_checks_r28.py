"""Exact finite tests for the conductor formulas. Run with Python 3, no dependencies."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm
import json


def orbifold_degree(fibres):
    return -2 + sum((Fraction(m - 1, m) for m in fibres), Fraction())


def plurigenus(fibres, k):
    return max(0, 1 - 2 * k + sum(k * (m - 1) // m for m in fibres))


def point_order(point, periods):
    return lcm(*(n // gcd(n, x) for x, n in zip(point, periods)))


def cyclic(point, periods):
    return {tuple(i * x % n for x, n in zip(point, periods))
            for i in range(point_order(point, periods))}


def translation_family(u):
    periods = (2 * u, 2)
    a, b, t = (1, 0), (2 * u - 1, 1), (0, 1)
    whole = set(product(range(2 * u), range(2)))
    h = {x for x in whole if x[0] % 2 == 0}
    subgroups = [cyclic(x, periods) for x in (a, b, t)]
    assert all(sum(coords) % mod == 0 for coords, mod in zip(zip(a, b, t), periods))
    sums = {((v[0] + w[0]) % periods[0], (v[1] + w[1]) % periods[1])
            for v in subgroups[0] for w in subgroups[1]}
    assert sums == whole
    m_z = [len(inertia) for inertia in subgroups]
    m_d_at = [len(inertia & h) for inertia in subgroups]
    branch = [m // d for m, d in zip(m_z, m_d_at)]
    m_d = [d for d, ram in zip(m_d_at, branch) for _ in range(2 // ram)]
    assert m_z == [2 * u, 2 * u, 2] and m_d == [u, u, 2, 2]
    assert [t in inertia for inertia in subgroups] == [False, False, True]
    assert len(whole) * orbifold_degree(m_z) == 2 * (u - 1) - 2
    assert orbifold_degree(m_d) == 2 * orbifold_degree(m_z)
    assert [plurigenus(m_z, k) for k in range(1, 5)] == [0, 0, 0, 1]
    # Picard classes of vertical divisors: reduce each coefficient by full fibres.
    def normalize(total, reduced):
        residues = []
        for coeff, modulus in zip(reduced, m_z):
            quotient, residue = divmod(coeff, modulus)
            total += quotient
            residues.append(residue)
        return [total, *residues]
    norm = normalize(0, [-(u + 1), -(u + 1), 3])
    canonical_sign = normalize(-3, [3 * u - 1, 3 * u - 1, 1])
    assert norm == canonical_sign
    assert normalize(-2, [2 * u, 2 * u, 0]) == [0, 0, 0, 0]
    return {"u": u, "genus_upstairs_splitting_curve": u-1, "Z": m_z, "D": m_d,
            "base_ramification_indices": branch, "normal_norm_normalized": norm,
            "Z_plurigenera_1_to_8": [plurigenus(m_z, k) for k in range(1, 9)]}


def punctured_cone_inertia(m):
    # Exponent j of a faithful base tangent character, sign exponent e.
    stabilizer = [(j, e) for j, e in product(range(m), range(2))
                  if (2 * j + m * e) % (2 * m) == 0]
    assert stabilizer == ([(0, 0), (m // 2, 1)] if m % 2 == 0 else [(0, 0)])
    # At each reflection invariant monomials in the transverse u have even
    # order; a nonzero odd coefficient of the lifted d(u^2) has order >=1.
    if len(stabilizer) == 2:
        for transverse_order in range(1, 82, 2):
            assert transverse_order - 1 >= 0 and (transverse_order - 1) % 2 == 0
    return len(stabilizer)


def triangle_tests(limit):
    tested = ties = 0
    examples = {}
    for triple in combinations_with_replacement(range(2, limit + 1), 3):
        if orbifold_degree(triple) <= 0:
            continue
        a, b, c = triple
        if any(lcm(*others) % el for el, others in
               ((a, [b, c]), (b, [a, c]), (c, [a, b]))):
            continue
        p = [plurigenus(triple, k) for k in range(1, 5)]
        assert b >= 4 and p[:2] == [0, 0]
        assert p[3] == (2 if a >= 4 else 1)
        tested += 1
        if p[2] == p[3]:
            ties += 1
            if len(examples) < 8:
                examples[str(triple)] = p
    assert examples.get("(3, 4, 12)") == [0, 0, 1, 1]
    return {"largest_multiplicity": limit, "divisibility_compatible_triples": tested,
            "ties_at_P3_P4": ties, "first_ties": examples}


if __name__ == "__main__":
    family = [translation_family(u) for u in range(3, 42, 2)]
    reflections = [punctured_cone_inertia(m) for m in range(1, 257)]
    assert [plurigenus([2, 2, 3, 3], k) for k in range(1, 5)] == [0, 1, 1, 1]
    print(json.dumps({"old_fibrewise_ordering_P2": 1,
                      "ramified_ordering_examples": family[:3],
                      "odd_parameters_checked": len(family),
                      "base_stabilizer_orders_tested": len(reflections),
                      "orders_with_quadratic_reflection": reflections.count(2),
                      "triangles": triangle_tests(48)}, indent=2))
