"""Exact finite checks for the normal quotient, ordinary traces and actual chart overlap."""

from fractions import Fraction
from math import comb, gcd


def product(left, right):
    result = {}
    for (a, b), u in left.items():
        for (c, d), v in right.items():
            key = (a + c, b + d)
            result[key] = result.get(key, 0) + u * v
    return {key: value for key, value in result.items() if value}


def check_actual_charts():
    rows = monomials = 0
    examples = []
    for m in range(2, 19):
        lam = {(-1, 1 - m): 1}
        inverse = [{}, {(0, 0): 1}]
        for order in range(2, m + 3):
            coeff = {}
            for i in range(1, order):
                for key, value in product(lam, product(inverse[i], inverse[order-i])).items():
                    coeff[key] = coeff.get(key, 0) - value
            inverse.append(coeff)
            j = order - 1
            cat = comb(2*j, j) // (j+1)
            assert coeff == {(-j, (1-m)*j): (-1)**j * cat}
            u1 = product({(m, 0): 1}, coeff)
            determinant = product({(0, m): 1}, u1)
            poles = {k: v for k, v in determinant.items() if max(k) < 0}
            if order <= m + 1:
                assert all(a >= 0 for a, _ in u1) and not poles
            else:
                exponent = m*m-m-1
                assert poles == {(-1, -exponent): (-1)**j * cat}
                for a in range(3):
                    for b in range(exponent+2):
                        assert (max(a-1, b-exponent) < 0) == (a == 0 and b < exponent)
                        monomials += 1
                if m in (4, 6, 10, 16):
                    examples.append((m, order, cat, exponent))
            rows += 1
        for j in range(1, 12*m+1):
            ord_i = j*(m-1)//m + j//m
            assert ord_i == j - (j % m != 0)
    return rows, monomials, examples


def check_satellite():
    # In the first y-chart x=y*u. The second chart has y=u*v.
    # At the last center u=v=0, both older exceptional divisors pass through it.
    ideal0 = [(2, 0), (0, 3)]
    r0 = min(a+b for a, b in ideal0)
    ideal1 = [(a, a+b-r0) for a, b in ideal0]  # variables u,y
    r1 = min(a+b for a, b in ideal1)
    ideal2 = [(a+b-r1, b) for a, b in ideal1]  # variables u,v
    r2 = min(a+b for a, b in ideal2)
    multiplicities = [r0, r1, r2]
    assert ideal1 == [(2, 0), (0, 1)]
    assert set(ideal2) == {(1, 0), (0, 1)}
    proximate = [[1, 2], [2], []]
    degrees = [r - sum(multiplicities[j] for j in children)
               for r, children in zip(multiplicities, proximate)]
    # The cusp x=t^3,y=t^2 has (u,y)=(t,t^2), then (u,v)=(t,t).
    curve_multiplicities = [min(3, 2), min(1, 2), min(1, 1)]
    contact = sum(a*b for a, b in zip(multiplicities, curve_multiplicities))
    assert sum(r*r for r in multiplicities) == 6
    assert contact == min(2*3, 3*2) == 6
    assert degrees == [0, 0, 1]
    return multiplicities, degrees, contact


def check_cusp_traces():
    rows = 0
    extreme = [False, False]
    for a, b in [(2, 3), (2, 5), (3, 4), (3, 7), (5, 8)]:
        assert gcd(a, b) == 1
        conductor = (a-1)*(b-1)
        for i, j in [(1, 1), (2, 3), (3, 2), (4, 1)]:
            e = min(i*a, j*b)
            for r in range(1, 13):
                bound = r*e + conductor
                semigroup = {a*s+b*t for s in range(bound//a+1)
                             for t in range((bound-a*s)//b+1)}
                delta = sum(k not in semigroup for k in range(conductor))
                assert 2*delta == conductor
                generators = [k*i*a + (r-k)*j*b for k in range(r+1)]
                power = {v+w for v in generators for w in semigroup if v+w < bound}
                trace = sum(k not in power for k in semigroup if k < bound)
                beta = sum(k not in power for k in range(r*e, bound))
                assert trace == r*e - delta + beta and 0 <= beta <= delta
                extreme[0] |= beta == 0
                extreme[1] |= beta == delta
                rows += 1
    assert all(extreme)
    return rows


def check_carrier_arithmetic():
    cases = possible = 0
    for r in range(1, 101):
        h, j = r//2, (r+1)//2
        raw = h*(h+1)//2 + j*(j+1)//2
        for d in range(r+2, 3*r+6):
            assert 4*raw < d*d
            for t in range(1, (d+1)//2+1):
                cost = t*(d-t)
                cases += 1
                if cost > raw:
                    continue
                assert t <= h+1
                b = t-1
                coeff = r-2*b
                assert coeff >= 0
                assert cost - b*(b+1) - coeff*t == (d-r-1)*t
                if coeff:
                    ratio = 1+Fraction(d-r-1, coeff)
                    assert r*ratio+1 >= d
                possible += 1
    return cases, possible


if __name__ == "__main__":
    rows, monomials, examples = check_actual_charts()
    multiplicities, degrees, contact = check_satellite()
    case_count, possible = check_carrier_arithmetic()
    print(f"actual reversion: {rows} rows; {monomials} polar annihilator monomials")
    print(f"(m, first failed order, Catalan magnitude, exact length): {examples}")
    print(f"satellite: base multiplicities {multiplicities}, exceptional degrees {degrees}, contact {contact}")
    print(f"cusp ordinary-power traces: {check_cusp_traces()}, including both index endpoints")
    print(f"carrier bounds: {case_count} degree and carrier records, {possible} below the raw budget")
    print("all exact checks passed")
