"""Independent finite controls for the two B30 reports. Run with Python and SymPy."""

from functools import lru_cache
from math import comb

import sympy as sp


x, y = sp.symbols("x y")


@lru_cache(maxsize=None)
def local_length(curve, x_power, generators):
    """Count standard monomials of a finite complete intersection quotient."""
    if x_power == 0:
        return 0
    basis = sp.groebner((curve, x**x_power, *generators), y, x, domain=sp.QQ)
    leading = [p.LM(order=basis.order).exponents for p in basis.polys]
    degree = sp.degree(curve, y)
    return sum(
        not any(j >= v and i >= u for v, u in leading)
        for j in range(degree)
        for i in range(x_power)
    )


def confluence_on_modules():
    """Measure the sum of directions AND their overlap on the same Frobenius algebra."""
    count = strict = overlap = 0
    examples = ((y**2 - x**3, 2, y**2 + x*y),
                (y*(y-x**2), 1, y),
                ((y**2-x**3)**2, 2, y**2 + x*y),
                ((y*(y-x**2))**2, 1, y))
    for c, a, f in examples:
        g = x**a
        degree = int(sp.degree(c, y))
        e = a*degree
        for k in (3, 4):
            for s in range(k+1):
                cut = tuple(g**(s-j)*f**j for j in range(s+1))
                special = tuple(g**(k-j)*f**j for j in range(s+1))
                budget = (k-s)*e + local_length(c, a*s, cut)
                assert local_length(c, a*k, special) == budget
                for scalar in (1, 3):
                    directions = tuple((g+scalar*j*f)**k for j in range(s+1))
                    trace = local_length(c, a*k, directions)
                    assert trace <= budget
                    strict += trace < budget
                    for cap in (4, 11):
                        whole = cap*degree  # M = B/(x^cap)
                        ranks = [
                            whole - local_length(c, cap, (d,)) for d in directions
                        ]
                        common_quotient = local_length(c, cap, directions)
                        assert common_quotient <= trace
                        assert whole-common_quotient <= sum(ranks)
                        assert whole <= budget + sum(ranks)
                        overlap += whole-common_quotient < sum(ranks)
                        count += 1
    assert strict and overlap
    print(f"Full cyclic Cartier modules: {count} cuts, "
          f"{strict} strict trace savings, {overlap} overlapping directional sums.")


def ordinary_trace_on_tangent_branches():
    """Compare a Groebner colength with the actual rank across the two glued branches."""
    counts = [0, 0, 0]
    for delta in (1, 2, 3, 4):
        c = y*(y-x**delta)
        for a, b in ((1, 1), (2, 1), (3, 1), (2, 2), (5, 1)):
            e = a + min(a, b*delta)
            for r in range(1, 7):
                gens = tuple(x**(a*(r-j))*y**(b*j) for j in range(r+1))
                original = local_length(c, r*a, gens)
                # In (Q[t]/t^cutoff)^2, x=(t,t), y=(0,t^delta).
                # B consists of tuples agreeing below order delta.
                cutoff = r*max(a, b*delta)+delta+1
                second = min([a*r+delta] + [
                    a*(r-j)+b*j*delta for j in range(1, r+1)
                ])
                # At each degree the available vectors (1,1) and (0,1)
                # are linearly independent, even if both occur.
                image_rank = sum(
                    int(i >= a*r) + int(i >= second) for i in range(cutoff)
                )
                beta = 2*cutoff-r*e-image_rank
                assert 0 <= beta <= delta and original == r*e-delta+beta
                counts[0 if beta == 0 else 2 if beta == delta else 1] += 1
    assert all(counts)
    print(f"Two-branch ordinary traces by independent indices: "
          f"{sum(counts)} cases; beta=0, interior, delta counts {tuple(counts)}.")


def last_chart_corrections():
    """Invert the normalized chart with independent arbitrary last coefficients."""
    lam, eta = sp.symbols("lam eta")
    residual_tests = 0
    for m in range(2, 13):
        j = m+2
        # Lagrange's formula applied directly to t(1+lam*t+eta*t^(j-1)).
        actual = 0
        for k in range(j):
            for ell in range(k+1):
                if k-ell+(j-1)*ell == j-1:
                    actual += ((-1)**k * comb(j+k-1, k) * comb(k, ell)
                               * lam**(k-ell) * eta**ell)
        actual = sp.expand(actual/j)
        cat = comb(2*(j-1), j-1)//j
        assert actual == (-1)**(j-1)*cat*lam**(j-1) - eta
        pole = m*m-m-1
        baseline = {(-1, -pole): (-1)**(j-1)*cat}
        projected = dict(baseline)
        # Contributions x^m A_x and y^m B_y have genuine one-sided poles.
        for (i, h), v in {(-m-2, 0): 3, (-m-1, 1): 5}.items():
            projected[i+m, h] = v
        for (i, h), v in {(0, -pole-m-2): 7, (1, -pole-m-1): 11}.items():
            projected[i, h+m] = v
        assert {key: v for key, v in projected.items() if max(key)<0} == baseline
        for h in range(pole+2):
            assert projected.get((-1, -1-h), 0) == (
                (-1)**(j-1)*cat if h == pole-1 else 0
            )
            residual_tests += 1
    print(f"Last graph coefficient under independent side corrections: 11 orders, "
          f"{residual_tests} two-variable residue tests.")


if __name__ == "__main__":
    confluence_on_modules()
    ordinary_trace_on_tangent_branches()
    last_chart_corrections()
