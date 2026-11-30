#!/usr/bin/env python3
"""Exact finite checks supporting round 024. The uniform proofs are in round024.md."""

from fractions import Fraction
from math import comb


def power_generators(a, d, j):
    return [(a * i, d * (j - i)) for i in range(j + 1)]


def in_ideal(x, y, generators):
    return any(x >= i and y >= j for i, j in generators)


def monomial_tests():
    tested = minimal = strict = 0
    for a in range(1, 13):
        for d in range(1, 15):
            for x in range(a):
                for y in range(d):
                    tau = (a - x) * (d - y)
                    for s in range(2, 11):
                        power = (s * x, s * y)
                        generators = power_generators(a, d, s - 1)
                        if not in_ideal(*power, generators):
                            break
                        tested += 1
                        if power in generators:
                            minimal += 1
                            assert s * tau == a * d
                        if s * tau <= a * d:
                            continue
                        strict += 1
                        assert power not in generators
                        new_x, new_y = (s + 1) * x, (s + 1) * y
                        # Coefficients of the degree-(s-1) initial form over R/I.
                        # Generate their entire monomial ideal in the quotient.
                        coefficient_generators = [
                            (new_x - i, new_y - j) for i, j in generators
                            if 0 <= new_x - i < a and 0 <= new_y - j < d
                        ]
                        top = sum(
                            in_ideal(i, j, coefficient_generators)
                            for i in range(a) for j in range(d)
                        )
                        assert top <= tau - 1
    return tested, minimal, strict


def primitive_bounds():
    first, improved = [], []
    for n in range(4, 101, 2):
        for alpha in range(9):
            for beta in range(9):
                for missing in range(9):
                    delta = 1 + n // 2 - missing
                    if alpha + beta == 0 or delta < 0:
                        continue
                    normalized_degree = n - alpha + delta - beta
                    if normalized_degree < 0:
                        continue
                    tau_max = min(n // 2, alpha + beta + normalized_degree // 8)
                    lower = n // 2 - 5 + 7 * alpha + 5 * beta + 5 * missing
                    if 2 * tau_max >= lower:
                        first.append((n, alpha, beta, missing, tau_max))
                    top_max = tau_max - (8 * tau_max > n)
                    if 2 * top_max >= lower:
                        improved.append((n, alpha, beta, missing, tau_max))
    assert first == [(n, 0, 1, 0, t) for n, t in [(4, 1), (6, 2), (8, 2), (12, 3), (16, 4)]]
    assert not improved
    # Coefficient subtraction in the proof, before and after the strict top loss.
    # Tuple order is constant, n, alpha, beta, genus missing.
    low = (-5, Fraction(1, 2), 7, 5, 5)
    raw = (Fraction(1, 4), Fraction(3, 8), Fraction(7, 4), Fraction(7, 4), Fraction(-1, 4))
    gap = tuple(Fraction(a) - b for a, b in zip(low, raw))
    assert gap == (Fraction(-21, 4), Fraction(1, 8), Fraction(21, 4), Fraction(13, 4), Fraction(21, 4))
    assert gap[0] + 2 == Fraction(-13, 4)
    return first


def rectangular_family():
    indices = [(j // 2) + (3 * j // 7) for j in range(1, 10)]
    assert indices == [0, 1, 2, 3, 4, 5, 6, 7, 7]
    cases = 0
    for a in range(1, 7):
        for d in range(1, 7):
            for j, index in enumerate(indices, 1):
                power = (j * a, 3 * j * d)
                assert in_ideal(*power, power_generators(2 * a, 7 * d, index))
                assert not in_ideal(*power, power_generators(2 * a, 7 * d, index + 1))
            cases += 1
    return indices, cases


def curve_traces():
    # The basis on a node is 1 plus positive pure powers on the two branches.
    node_length = sum(1 for x in range(7) for y in range(7) if x + y < 7 and x * y == 0)
    length = 3 * node_length + 7
    sections = comb(13, 2) - comb(9, 2)  # degree-11 forms modulo the plane quartic
    assert (node_length, length, sections, length - sections) == (13, 46, 42, 4)
    n, delta, beta, tau, top = 64, 33, 1, 8, 7
    assert tau <= beta + (n + delta - beta) // 9
    primitive = 8 * n + 6 * (delta - beta) + 2 * top
    raw = 20 * n + 5 * top
    assert primitive >= 11 * n and raw >= 20 * n
    return node_length, length, sections, primitive, raw


if __name__ == "__main__":
    tested, minimal, strict = monomial_tests()
    print(f"monomial prior-power cases={tested}, minimal-power cases={minimal}, strict-top checks={strict}")
    print("coarse degree-11 obstruction records (n,alpha,beta,missing,tau_max):", primitive_bounds())
    print("with strict top: no records for even 4<=n<=100 and 0<=alpha,beta,missing<=8")
    print("symbolic gap coefficients verified; the manuscript handles all integers")
    indices, cases = rectangular_family()
    print(f"rectangle ideal orders j=1..9: {indices}, parameter pairs checked={cases}")
    node, length, sections, primitive, raw = curve_traces()
    print(f"quartic trace: node={node}, total={length}, curve sections={sections}, deficit>={length-sections}")
    print(f"degree-12 numerical stress only: n=64, primitive upper={primitive} vs 704, raw={raw} vs 1280")
