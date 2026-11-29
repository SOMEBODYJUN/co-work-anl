"""Exact section incidence and arithmetic for the second shallow small model."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import combinations
import sys

sys.dont_write_bytecode = True
with redirect_stdout(StringIO()):
    from shallow_flop_checks_008 import add, dot, hh, negative, null, plane_degree, sub, tt


def complete(known):
    slot = next(i for i, v in enumerate(known) if v is None)
    if slot == 2:
        return add(known[0], known[1])
    return sub(known[2], known[1-slot])


def level_degree(label, projected_section):
    delta = sub(label, projected_section)
    return Fraction(dot(delta, delta), 8) - 1


def main():
    labels = [(i,t) for i, near in enumerate(tt) for t in sorted(near)]
    for s, t in combinations(sorted(negative | null), 2):
        assert any(level_degree(a,b) == 0 for a,b in zip(s,t))
    counts = {}
    coefficients = []
    for i, t in labels:
        j, k = [m for m in range(3) if m != i]
        first = [level_degree(t,s[i]) for s in negative]
        second = [level_degree(t,s[i]) for s in null]
        assert Counter(first) == {-1:2, 0:16}
        assert Counter(second) == {-1:6, 0:69, 1:6}
        crossing = [s for s in null if level_degree(t,s[i]) == 1]
        incidence = []
        stars = {}
        for u,v in ((j,k),(k,j)):
            mult = {}
            for b in tt[u]:
                slots = [None]*3
                slots[i], slots[u] = t,b
                mult[b] = plane_degree(hh[v],complete(slots))
            assert sorted(mult.values()) == [0,0,1,1,1,2,2,2,3]
            attached = Counter(s[u] for s in crossing)
            for b, weight in mult.items():
                assert attached[b] == {0:0,1:0,2:1,3:3}[weight]
            stars[u] = mult
        incidence = Counter((stars[j][s[j]],stars[k][s[k]]) for s in crossing)
        assert incidence == {(3,2):3,(2,3):3}
        counts[i,t] = (sum(first), sum(second))
        old = sum(1 for m,_ in labels if m != i)
        val = old + 3*sum(first) + 4*sum(second)
        coefficients.append(val)
    for ss, degree_square in ((negative,3),(null,4)):
        assert all(sum(level_degree(t,s[i])**2 for i,t in labels) == degree_square for s in ss)
    assert len(negative) == 18 and len(null) == 81
    assert coefficients == [12]*27
    fiber = len(negative)*3 + len(null)*4
    assert fiber == 378 and Fraction(12,fiber) == Fraction(2,63)
    print('18 first and 81 second section curves are mutually disjoint.')
    print('Every support contains 2 first and 6 second curves, and meets 6 further second curves transversely once.')
    print('Across those six crossings the two plane multiplicities are (3,2) at three points and (2,3) at three points.')
    print('The 27 averaged-test coefficients are all 12, and the old fiber coefficient is 378.')
    print('Normalized facet correction per unit row weight:',Fraction(12,fiber))
    m,q=11,6
    residual = 81*m**3-162*q*m*m+27*q*q*m-Fraction(3,2)*q**3
    assert residual == 567
    print('Cubic lower bound for sections of q(11P-6F), in units of q cubed:',residual)

    # The adjunction/Cauchy bound gives a,b <= 2, since
    # (b-a/2)^2 + 3a^2/4 <= 3, and likewise with a and b exchanged.
    null_types = {(a,b) for a in range(3) for b in range(3)
                  if 0 < a*a - a*b + b*b <= 3}
    assert null_types == {(1,0), (0,1), (1,1), (1,2), (2,1)}
    assert 7*4 - 4*7 == 0 and 2*7**2 - 6*4**2 == 2
    generic_value = 4*coefficients[0] - 18//3
    generic_fiber = 4*fiber - 324//3
    assert (generic_value, generic_fiber) == (42, 1404)
    generic_correction=Fraction(generic_value,generic_fiber)
    assert generic_correction == Fraction(7,234)
    assert 27*generic_correction == Fraction(21,26)
    assert Fraction(3*4, 2*4+7) == Fraction(4,5)
    print('Null bidegrees before the distinct-ruling test:', sorted(null_types))
    print('Very-general normalized correction', generic_correction,
          'and exact individual surface slope',27*generic_correction)


if __name__=='__main__':
    main()
