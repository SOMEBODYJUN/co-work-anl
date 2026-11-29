"""Exact surface and incidence data for the two shallow / triangle certificates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import sys

sys.dont_write_bytecode = True
from shallow_slice_checks_009 import nearest


def sub(a, b):
    return tuple(i-j for i, j in zip(a, b))


def add(a, b):
    return tuple(i+j for i, j in zip(a, b))


def norm(v):
    return sum(i*i for i in v)


def centers(second):
    first = (-8,)+(1,)*8
    return first, second, add(first, second)


def six_curve():
    x = centers((-7, -1, -1, -1, 2, 2, 2, 2, 2))
    data = [nearest(z) for z in x]
    lengths = [r for r, _ in data]
    levels = [t for _, t in data]
    assert lengths == [F(8,9), F(8,9), F(2,3)]
    block = [i for i, t in enumerate(x[1]) if t % 9 == 2]
    assert len(block) == 6
    u = (-9,)+(0,)*7+(9,)
    v = (-9,0,0,9,0,0,0,0,0)
    w = (-15,-6)+(3,)*7
    rows = [(0,1,u,u,4), (0,1,v,u,1), (1,0,u,u,3), (2,1,w,u,1)]
    total = [F(0)]*5
    for i, j, t, b, weight in rows:
        assert t in levels[i] and b in levels[j]
        k = 3-i-j
        error = [None]*3
        error[i] = sub(t, x[i])
        error[j] = tuple(F(-a,2) for a in sub(b, x[j]))
        error[k] = add(error[0], error[1]) if k == 2 else sub(error[2], error[1-k])
        quadratic = [(F(norm(a),81)+r-(2 if slot == i else 1))/2
                     for slot, (a,r) in enumerate(zip(error, lengths))]
        first_moments = [sum(error[s][n] for n in block) for s in (0,1)]
        certificate = quadratic + first_moments
        total = [a+F(weight,9)*b for a,b in zip(total, certificate)]
        print('six-curve term', i+1, j+1, 'weight', F(weight,9), 'errors', *(str(z) for z in certificate))
    assert not any(total)
    print('six-curve certificate: three quadratic and two invariant first-moment errors all zero')


def nine_curve():
    x = centers((-4,-4,-1,-1,-1,2,2,2,5))
    data = [nearest(z) for z in x]
    lengths = [r for r, _ in data]
    levels = [t for _, t in data]
    assert lengths == [F(8,9), F(8,9), F(2,3)]
    assert tuple(sum(t[n] for t in levels[2]) for n in range(9)) == tuple(3*s for s in x[2])

    def degree(i,t):
        return F(3,2)*(F(norm(sub(t,x[i])),81)-lengths[i])

    sections = set()
    for i,j in combinations(range(3),2):
        for a,b in product(levels[i],levels[j]):
            z = [None]*3
            z[i],z[j] = a,b
            k = 3-i-j
            z[k] = add(z[0],z[1]) if k == 2 else sub(z[2],z[1-k])
            d = 3*degree(0,z[0])+3*degree(1,z[1])+2*degree(2,z[2])-4
            if d < 0:
                sections.add((tuple(z),int(d)))
    assert Counter(d for _,d in sections) == {-4:9,-2:27,-1:18}
    print('nine-curve case: 9 triple sections of degree -4, 27 of degree -2, 18 of degree -1')
    # Two section pairs may meet only when all three projected sections meet
    # or coincide. A distinct pair of labels of squared lattice distance two
    # gives disjoint sections, as does a retained common-slot plane calculation.
    for (s,_),(t,_) in combinations(sections,2):
        assert any(norm(sub(a,b)) == 162 for a,b in zip(s,t))
    for i in (0,1):
        j = 1-i
        for a in levels[i]:
            mult = {b: degree(2, add(a,b)) for b in levels[j]}
            assert sorted(mult.values()) == [0,1,1,1,2,2,2,3,3]
            inside = [(z,d) for z,d in sections if z[i] == a]
            assert Counter(d for _,d in inside) == {-4:1,-2:3,-1:1}
            crossing = [(z,d) for z,d in sections if z[i] != a and norm(sub(a,z[i])) != 162]
            assert len(crossing) == 2
            assert all(d == -1 and norm(sub(a,z[i])) == 324 for z,d in crossing)
            assert {z[j] for z,d in crossing} == {b for b,m in mult.items() if m == 3}
    for c in levels[2]:
        mult = [degree(1, sub(c,a)) for a in levels[0]]
        assert sorted(mult) == [0,0,0,1,1,1,2,2,2]
        assert Counter(d for z,d in sections if z[2] == c) == {-4:3,-1:6}
        assert all(norm(sub(c,z[2])) == 162 for z,d in sections if z[2] != c)
    print('All 54 centers are pairwise disjoint. Each of 18 plane levels contains 5 and meets 2 others transversely, one above each triple basepoint. The 3 triangle levels contain 9 and miss all others.')
    fiber_degree = 2*(15*15-6*6) - sum(d*d for _,d in sections)
    assert fiber_degree == 108
    print('G squared has old fiber degree',fiber_degree)


if __name__ == '__main__':
    six_curve()
    nine_curve()
