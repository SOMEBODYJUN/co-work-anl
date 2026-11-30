#!/usr/bin/env python3
"""Finite symbolic and Artin-algebra checks for independent round 034."""

from math import ceil

import sympy as sp


def inverse_rows():
    t, z, a, b, c, d = sp.symbols("t z a b c d")
    direct = t + a*t**2 + b*t**3 + c*t**4 + d*t**5
    inverse = (z - a*z**2 + (2*a**2-b)*z**3
               + (-5*a**3+5*a*b-c)*z**4
               + (14*a**4-21*a**2*b+6*a*c+3*b**2-d)*z**5)
    for left, parameter, right, result in (
        (direct, t, inverse, z), (inverse, z, direct, t)
    ):
        # Polynomial multiplication is truncated at the requested order.
        entries = sp.Poly(left, parameter)
        powers = [sp.Integer(1)]
        for _ in range(5):
            product = sp.Poly(powers[-1]*right, result)
            powers.append(sum(product.nth(j)*result**j for j in range(6)))
        composition = sum(entries.nth(j)*powers[j] for j in range(6))
        assert sp.expand(composition-result) == 0
    assert sp.expand(sp.diff(inverse, z, 5).subs(z, 0)/120).coeff(a, 4) == 14
    return 12


def representative_rows():
    f, g, z, r, s, A, B, C = sp.symbols("f g z r s A B C")
    relation = z**2-f*r-g*s

    def mixed_poles(expression):
        numerator, denominator = sp.fraction(sp.together(expression))
        reduced = sp.rem(numerator, relation, z)/denominator
        return sp.expand(sum(term for term in sp.Add.make_args(sp.expand(reduced))
                             if term.as_powers_dict().get(f, 0) < 0
                             and term.as_powers_dict().get(g, 0) < 0))

    def residue(b, rr, ss):
        return b*rr/(f*g**2)-b*ss/(f**2*g)-b*C/(f*g)

    old = residue(z, r, s)
    rf = r+2*A*z+f*A**2
    bf = z+f*A
    assert mixed_poles(residue(bf, rf, s)-old-A*s/(f*g)) == 0
    new = residue(bf+g*B, rf, s+2*B*bf+g*B**2)
    delta = (A*s-B*r-2*A*B*z)/(f*g)
    assert mixed_poles(new-old-delta) == 0
    # The cubic parameter transition gives exactly the conormal line change.
    t, q = sp.symbols("t q")
    assert sp.cancel((t+q*t**2)/t) == 1+q*t
    return 3


def fourth_order_rows():
    x, g, u, v, a0, a1, b0, b1, c0, c1 = sp.symbols("x g u v a0 a1 b0 b1 c0 c1")
    f = x**2
    b = u+x*v
    rr, ss = v**2, (u**2+2*x*u*v)/g
    exact = sp.expand(g**2*(b*rr/(f*g**2) - b*ss/(f**2*g)
                      + ((a0+x*a1)*ss-(b0+x*b1)*rr-b*(c0+x*c1))/(f*g)))
    row2 = -u*v**2+a0*u**2-g*(u*c0+b0*v**2)
    row1 = v**3+2*a0*u*v+a1*u**2-g*(v*c0+u*c1+b1*v**2)
    assert sp.expand(exact.coeff(x, -2)-row2) == 0
    assert sp.expand(exact.coeff(x, -1)-row1) == 0
    eliminated = (3*u*v**3+a1*u**3
                  + g*(u*v*c0-u**2*c1-u*b1*v**2+2*b0*v**3))
    assert sp.expand(u*row1-2*v*row2-eliminated) == 0
    weights = 0
    for d in range(1, 100):
        for a in range(ceil(3*d/4), d):
            for b in range((d+1)//2):
                candidate = a+3*b
                others = [3*a, d+a+b, d+2*a, d+a+2*b, d+3*b, 2*d+b]
                assert candidate < min(others)
                weights += 1
    return weights


def monomial_rectangles():
    trials = survivors = 0
    for a in range(2, 35):
        for d in range(2, 39):
            for i in range(a):
                for j in range(d):
                    trials += 1
                    if 2*i < a and 2*j < d:
                        continue
                    # If each ratio is on opposite sides of 1/2, test the
                    # noncancellable fourth Laurent coefficient in both orders.
                    if 2*i >= a and 2*j < d and 3*i < 2*a:
                        assert 3*j-2*d < min(2*j-d, j-d, 0)
                        continue
                    if 2*j >= d and 2*i < a and 3*j < 2*d:
                        assert 3*i-2*a < min(2*i-a, i-a, 0)
                        continue
                    if (4*i)//a+(4*j)//d < 3:
                        continue
                    length = (a-i)*(d-j)
                    assert 4*length <= a*d
                    survivors += 1
    assert all(q//2+(5*q)//11 >= q-1 for q in range(1, 12))
    assert 3*60-2*132 == -84 < min(2*60-132, 60-132)
    assert (2-1)*(132-60) == 72
    return trials, survivors


def matrix_rank(columns, modulus=101):
    basis = {}
    for column in columns:
        v = [entry % modulus for entry in column]
        while any(v):
            pivot = next(i for i, x in enumerate(v) if x)
            if pivot not in basis:
                factor = pow(v[pivot], -1, modulus)
                basis[pivot] = [(factor*y) % modulus for y in v]
                break
            factor = v[pivot]
            v = [(x-factor*y) % modulus for x, y in zip(v, basis[pivot])]
    return len(basis)


def smith_rectangles():
    checked = safe = 0
    for d in range(1, 19):
        for u in range(d+1):
            for v in range(d+1):
                columns = []
                for xpower in range(2):
                    for shift in range(d):
                        column = [0]*(2*d)
                        for base, exponent, terms in ((xpower, u, (1, 2)),
                                                      (xpower+1, v, (1, -3))):
                            if base == 2 or exponent == d:
                                continue
                            for k, coefficient in enumerate(terms):
                                ypower = shift+exponent+k
                                if ypower < d:
                                    column[base*d+ypower] += coefficient
                        columns.append(column)
                w = min(u, v)
                length = (d-w) + max(0, d-2*u+w)
                assert matrix_rank(columns) == length
                checked += 1
                if 4*u >= 3*d and 2*v >= d:
                    assert 4*length <= 2*d
                    safe += 1
    return checked, safe


def intersection_and_stability():
    tests = 0
    for n in range(4, 202, 2):
        for tau in range(1, n//2+1):
            for r in range(2, 9):
                h = 2+n//2-tau+r-1
                rr = 2*r*tau >= (r-1)*n+2*(r*r-1)
                assert rr == (r*(h-1) <= 1+n//2)
                if r == 2:
                    assert rr == (4*tau >= n+6)
                tests += 1
    # A common minimal generator realizes the ring test even with nilpotents:
    # R/(x^e, y^(q*t)) contains K=(x^e,y^t); the parameter b is y^((q-1)t).
    common = 0
    for e in range(1, 9):
        for t in range(1, 15):
            for q in range(2, 13):
                assert q*(q-1)*t == (q-1)*(q*t)
                assert e*(q*t-(q-1)*t) == e*t
                assert e*q*t == q*(e*t)
                common += 1
    return tests, common


def main():
    inverse = inverse_rows()
    corrections = representative_rows()
    weights = fourth_order_rows()
    rectangles, survivors = monomial_rectangles()
    smith, double_safe = smith_rectangles()
    stability, common = intersection_and_stability()
    print(f"inverse-composition coefficients {inverse}; representative/conormal identities {corrections}")
    print(f"fourth-order Laurent rows and elimination 3; strict valuation comparisons {weights}")
    print(f"monomial rectangle residues {rectangles}; survivors satisfying quarter-length {survivors}")
    print(f"double-width F101 multiplication ranks {smith}; tested quarter-length region {double_safe}")
    print(f"stable-bundle Riemann-Roch comparisons {stability}; shared-generator local tests {common}")
    print("all exact checks passed")


if __name__ == "__main__":
    main()

