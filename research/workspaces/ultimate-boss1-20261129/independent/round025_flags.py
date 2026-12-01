"""Exact computations for independent round 025. Run with Python 3 and SymPy.

Coefficient maps take the two Taylor sectors of every global basis vector.
Rational samples check the maps. The uniform inequalities use whole
surface systems and the local arguments proved in round025.md.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb

from sympy import Matrix, __version__ as sympy_version


def central_weight(k, l, mixed, a, b):
    if mixed:
        return k*a + a//2 + (k+l-1)*b
    return k*a + (k+l)*b


def transformed_column(pair, k, l, centre_coefficient, cut):
    """All actual even/odd Taylor entries before taking positive-t shifts."""
    d = 1+2*k+l
    column = defaultdict(Fraction)
    for odd, series in enumerate(pair):
        for (f, a, b), coefficient in series.items():
            choices = range(b+1) if centre_coefficient else [b]
            for j in choices:
                weight = f+k*a+(k+l-1)*(b-j)+(k+l)*j+d*odd
                key = (weight, a+2*(b-j), j, odd)
                if weight < cut:
                    column[key] += (Fraction(coefficient)*comb(b,j)
                                    * centre_coefficient**(b-j))
    return {key:value for key,value in column.items() if value}


def coefficient_map(sections, k, l, centre_coefficient, cut):
    """Ranks of all truncated maps and all central lifting dimensions.

    At level i exactly the global columns with constant scalars times t^r,
    0 <= r < i, occur. Row reduction in increasing t-weight computes every
    truncated rank in a single elimination. No exceptional-rational scalars.
    """
    echelon = {}
    for pair in sections:
        initial = transformed_column(pair, k, l, centre_coefficient, cut)
        for shift in range(cut):
            column = {(e+shift, a,b,o):v for (e,a,b,o),v in initial.items()
                      if e+shift < cut}
            while column:
                pivot = min(column)
                value = column[pivot]
                if pivot not in echelon:
                    echelon[pivot] = {key:z/value for key,z in column.items()}
                    break
                for key,z in echelon[pivot].items():
                    new_value = column.get(key,0) - value*z
                    if new_value:
                        column[key] = new_value
                    else:
                        column.pop(key,None)
    counts = Counter(key[0] for key in echelon)
    ranks = [0]
    for level in range(cut):
        ranks.append(ranks[-1]+counts[level])
    dimensions = [len(sections)-b+a for a,b in zip(ranks,ranks[1:])]
    assert all(a >= b for a,b in zip(dimensions,dimensions[1:]))
    return ranks[1:], dimensions


def elementary(dimensions, dimension):
    return [sum(d > j for d in dimensions) for j in reversed(range(dimension))]


def powers(degree):
    return [(a,b) for a in range(degree+1) for b in range(degree+1-a)]


def plane_system(m, frame):
    """Full degree 3m plane system with m-fold vanishing at all four frames."""
    def area(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    assert all(area(*triple) for triple in combinations(frame,3))
    monomials = powers(3*m)
    rows = []
    for x,y in frame:
        for i,j in powers(m-1):
            rows.append([comb(a,i)*comb(b,j)*x**(a-i)*y**(b-j)
                         if a >= i and b >= j else 0 for a,b in monomials])
    vectors = Matrix(rows).nullspace()
    assert len(vectors) == {1:6,2:16}[m]
    return [{(0,a,b):Fraction(c) for (a,b),c in zip(monomials,v) if c}
            for v in vectors]


def split_sample(k, l, centre_coefficient, frame):
    """All 7 and 22 inputs with the specified surface data, zero higher lifts.

    This is an algebra test on entire bases, not an original equation/model.
    """
    linear, quadratic = (plane_system(m,frame) for m in (1,2))
    inputs = [[(g,{}) for g in linear]+[({},{(0,0,0):1})],
              [(g,{}) for g in quadratic]+[({},h) for h in linear]]
    totals = []
    exponents = []
    for m,sections in enumerate(inputs,1):
        d, q = 1+2*k+l, k+l
        cut = max(3*m*q,d+3*(m-1)*q)+1
        _,dims = coefficient_map(sections,k,l,centre_coefficient,cut)
        assert dims[-1] == 0
        exponents.append(elementary(dims,len(sections)))
        totals.append(sum(dims))
    return tuple(totals), exponents


def ordinary_layers(one_line):
    # Allowed largest orders in the tangent direction T in each nonconstant
    # ordinary layer for T transverse to the line, or for a point off all lines.
    if one_line:
        return ([[],[0,1],[0,1],[1]],
                [[],[0,1],[0,1,2],[0,1,2],[0,1,2,3],[2,3],[2]])
    return ([[],[0,1],[0,1,2]],
            [[],[0,1],[0,1,2],[0,1,2,3],[0,1,2,3,4],[1]])


def length_bounds(k,l,mixed,cut=None):
    d = 1+2*k+l
    cut = d if cut is None else cut
    weight = lambda a,b:central_weight(k,l,mixed,a,b)
    lower = [7-sum(weight(a,b)<i for a,b in powers(i)) for i in range(1,cut+1)]
    caps = []
    for one_line in (False,True):
        t1,t2 = [sum(weight(j-v,v) for j,orders in enumerate(system) for v in orders)
                 for system in ordinary_layers(one_line)]
        caps.append((t1,t2,6*d+t1+t2))
    positive_jets = [(a,b) for a,b in powers(cut) if weight(a,b)<cut-1]
    minimum_n = 1+(sum(lower)+6)//7
    return lower,positive_jets,44*minimum_n-25,caps


def milnor(r,p,q):
    return Fraction((r-1)*(r-p)*(r-q),p*q)


def surviving_modes():
    survivors = []
    for k in range(1,6):                # 9(4k-1)>205 from k=6
        for l in range(1,k+2):
            d = 1+2*k+l
            if d < 10:
                continue
            r = 2*d-1
            budget = 201 if l == k+1 else 196
            ancestor = milnor(r-3,k,k+l-1)
            assert ancestor >= 9*(4*k-1)
            if ancestor > budget:
                continue
            if milnor(r,k,k+l) <= budget:
                survivors.append((d,k,l,'regular'))
            if 2 <= l <= k and r <= 4*(k+l-1):
                survivors.append((d,k,l,'mixed'))
    return sorted(survivors)


def key_test(k,l,cut=34):
    d, n, b_weight = 1+2*k+l,k+1-l,k+l-1
    c = Fraction(3)
    assert n > 0 and l >= 2
    pair = ({(0,2,0):1,(n,0,1):-1/c},{})
    assert transformed_column(pair,k,l,c,cut) == {(2*k+1,0,1,0):-1/c}
    distinct = set()
    for i in range(cut):
        for j in range(cut//b_weight+1):
            for m in range(cut//(2*k+1)+1):
                for e in (0,1):
                    w = i+b_weight*j+(2*k+1)*m+k*e
                    if w < cut:
                        row = w,2*j+e,m
                        assert row not in distinct
                        assert w <= b_weight*(i+j+2*m+e)
                        distinct.add(row)
    # At ordinary degree four the only permissible standard monomial survives
    # at t=0 and is exactly y^4 in the two mixed exceptions.
    if l == 3:
        top = [(i,j,m,e) for i in range(5) for j in range(5) for m in range(3)
               for e in (0,1) if i+j+2*m+e == 4
               and i+b_weight*j+(2*k+1)*m+k*e >= 2*d-1]
        assert top == [(0,4,0,0)]
    # Positive-t global correction creates K.
    test = [({(0,2,0):1},{}),({(0,0,1):1},{}),({},{(0,1,0):1})]
    _,dims = coefficient_map(test,k,l,c,d+k+2)
    assert elementary(dims,3) == sorted([b_weight,2*k+1,d+k])
    # Two pure columns with equal weight d remain independent in the two
    # residue sectors. A t-dependent change of global basis preserves length.
    pair = [({(d,0,0):1},{}),({},{(0,0,0):1})]
    _,equal = coefficient_map(pair,k,l,c,d+2)
    assert elementary(equal,2) == [d,d]
    altered = [({(0,2,0):1,(1,0,1):2},{}),test[1],test[2]]
    assert coefficient_map(altered,k,l,c,d+k+2)[1] == dims
    return len(distinct)


def main():
    print("SymPy",sympy_version)
    cases = ((3,3,False,10),(3,3,True,10),(4,1,False,10),
             (3,4,False,10),(4,2,False,11),(4,3,True,12))
    expected = [(43,327,294,303),(43,327,279,293),(46,327,297,315),
                (45,327,325,332),(50,371,328,344),(53,371,344,363)]
    for (k,l,mixed,cut),wanted in zip(cases,expected):
        levels,jets,required,caps = length_bounds(k,l,mixed,cut)
        assert (sum(levels),required,caps[0][-1],caps[1][-1]) == wanted
        print("lattice",k,l,"mixed" if mixed else "regular",levels,
              "correction jets",jets,"required",required,"whole-system caps",caps)
    assert surviving_modes() == [(10,3,3,'mixed'),(10,4,1,'regular'),(12,4,3,'mixed')]
    print("after the uniform Milnor and mixed ordinary tests",surviving_modes())
    for k,l in [(3,3),(4,3),(4,4),(5,2),(5,3),(6,1)]:
        r = 1+4*k+2*l
        print("Milnor tests",k,l,"last",milnor(r,k,k+l),
              "penultimate",milnor(r-3,k,k+l-1))
    print("independent leading key rows",key_test(3,3),key_test(4,3))
    frame = ((1,0),(2,0),(0,1),(1,2))
    transverse = tuple((x,y-x) for x,y in frame)
    off_lines = ((1,0),(0,1),(2,3),(-1,3))
    assert all(x1*y2 != x2*y1 for (x1,y1),(x2,y2) in combinations(off_lines,2))
    for sample in [(3,3,0,transverse),(3,3,3,off_lines),(4,1,0,transverse),
                   (4,3,3,off_lines),(1,2,0,frame)]:
        values, elementary_values = split_sample(*sample)
        print("split 7/22-column check",sample[:3],values,elementary_values)
        if sample == (1,2,0,frame):
            assert values == (24,152)
    print("nonreduced first target: linear between",6+5+5,"and",19+5,
          "quadratic at most",19+103+6*5)


if __name__ == "__main__":
    main()
