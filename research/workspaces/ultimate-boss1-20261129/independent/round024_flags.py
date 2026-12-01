"""Exact arithmetic for independent round 024. Run with Python 3 and SymPy.

The plane sample tests whole global vector spaces. The general exclusions and
the Milnor bound use the integer inequalities proved in round024.md.
"""

from math import comb
from sympy import Matrix, Poly, expand, symbols

X, Y = symbols("X Y")
FRAMES = ((1, 0), (2, 0), (0, 1), (1, 2))


def powers(degree):
    return [(a, b) for a in range(degree + 1) for b in range(degree + 1 - a)]


def evaluate_row(monomials, point, i, j):
    x, y = point
    return [comb(a, i) * comb(b, j) * x ** (a-i) * y ** (b-j)
            if a >= i and b >= j else 0 for a, b in monomials]


def fixed_rows(monomials, points, order):
    return [evaluate_row(monomials, p, i, j) for p in points
            for i, j in powers(order-1)]


def plane_section_weights(k, p_weight, q_weight):
    # Local parameters in the original affine plane are X and Y-X. Rewrite
    # the four frame points in them, then take the full degree-3k polynomial
    # space with k-fold vanishing at those four points.
    monomials = powers(3*k)
    frame = tuple((x, y-x) for x, y in FRAMES)
    constraints = Matrix(fixed_rows(monomials, frame, k))
    basis = Matrix.hstack(*constraints.nullspace())
    indices = sorted(range(len(monomials)),
                     key=lambda j: p_weight*monomials[j][0]+q_weight*monomials[j][1])
    pivots = basis[indices, :].T.rref()[1]
    return [p_weight*monomials[indices[j]][0]+q_weight*monomials[indices[j]][1]
            for j in pivots]


def tangent_conic(points):
    monomials = powers(2)
    rows = fixed_rows(monomials, points + ((0, 0),), 1)
    rows.append([x+y for x, y in zip(evaluate_row(monomials, (0, 0), 1, 0),
                                      evaluate_row(monomials, (0, 0), 0, 1))])
    ker = Matrix(rows).nullspace()
    assert len(ker) == 1
    f = sum(c*X**a*Y**b for c, (a,b) in zip(ker[0], monomials))
    _, primitive = Poly(f, X, Y).clear_denoms()
    return primitive.primitive()[1].as_expr()


def sextic_example():
    a,b,c,d = FRAMES
    polys = [Y-X, tangent_conic((a,c,d)), tangent_conic((b,c,d))]
    tangential = []
    for f in polys:
        lin = expand(f).coeff(Y, 1).subs(X, 0)
        assert lin != 0 and f.diff(X).subs({X:0, Y:0}) == -lin
        tangential.append(-expand(f.subs(Y,X)).coeff(X, 2)/lin)
    assert len(set(tangential)) == 3
    sextic = Y*polys[0]*polys[1]*polys[2]
    assert Poly(sextic, X, Y).total_degree() == 6
    for point in FRAMES:
        sub = {X:point[0], Y:point[1]}
        assert all(f.subs(sub) == 0 for f in [sextic, sextic.diff(X), sextic.diff(Y)])
    assert min(i+j for i,j in Poly(sextic,X,Y).monoms()) == 4
    adapted = Poly(sextic.subs(Y, Y+X), X, Y)
    assert min(i+2*j for i,j in adapted.monoms()) == 7
    return polys, tangential


def weighted_cap(p, q, on_line):
    # Each list gives the largest possible powers of the high-weight variable
    # at each ordinary degree in an adapted basis of the ordinary graded space.
    off_h = [[], [0,1], [0,1,2]]
    off_quad = [[], [0,1], [0,1,2], [0,1,2,3], [0,1,2,3,4], [1]]
    line_h = [[], [0,1], [0,1], [1]]
    line_quad = [[], [0,1], [0,1,2], [0,1,2], [0,1,2,3], [2,3], [2]]
    def add(rows):
        return sum(p*j+(q-p)*i for j, row in enumerate(rows) for i in row)
    return (add(line_h), add(line_quad)) if on_line else (add(off_h), add(off_quad))


def lower_levels(p, q, normal, cut):
    assert cut <= normal
    # The only obstruction to solving t-corrections through cut is the
    # preceding surface jet. These monomials are spanned in the strata used.
    corrections = {(i,j) for i,j in powers(cut) if p*i+q*j < cut-1}
    assert corrections <= {(0,0),(1,0),(0,1),(2,0)}
    result = []
    for level in range(1,cut+1):
        n = sum(p*i+q*j < level for i,j in powers(level))
        result.append(max(0,7-n))
    return result


def full_coefficient_map(sections, p, q, normal, cut, quadratic=0):
    """Constant-field ranks for arbitrary prescribed even/odd global Taylor lifts.

    A section is a pair of finite dictionaries (t-power, x-power, y-power): c
    after the stated regular offsets. Terms with t-power+x-power+y-power >= cut
    may be dropped. Nonzero quadratic substitutes y=c*t^(q-1)*A^2+t^q*W.
    The two row sectors remain independent by nonsquareness.
    """
    columns = []
    for pair in sections:
        coeffs = {}
        for odd, part in enumerate(pair):
            for (i,j,k), coeff in part.items():
                choices = range(k+1) if quadratic else (k,)
                for w in choices:
                    order = i+p*j+(q-1)*(k-w)+q*w+normal*odd
                    key = (order,j+2*(k-w),w,odd)
                    c = coeff*comb(k,w)*(quadratic ** (k-w))
                    if order < cut:
                        coeffs[key] = coeffs.get(key,0)+c
        columns.append(coeffs)
    ranks = [0]
    for level in range(1,cut+1):
        shifted = [{(d+r,j,w,o): c for (d,j,w,o),c in col.items() if d+r < level}
                   for r in range(level) for col in columns]
        rows = sorted({key for col in shifted for key in col})
        ranks.append(Matrix([[col.get(key,0) for col in shifted] for key in rows]).rank()
                     if rows else 0)
    dims = [len(sections)+a-b for a,b in zip(ranks,ranks[1:])]
    return ranks[1:], dims


def mixed_lift_test():
    # Three reductions with explicitly given lifts test t-dependent cancellation
    # and the odd sector. They are a unit test, not data on an original model.
    sections = [({(0,2,0):1},{}),({(0,0,1):1},{}),({},{(0,1,0):1})]
    _, ordinary = full_coefficient_map(sections,2,4,7,10)
    _, mixed = full_coefficient_map(sections,2,4,7,10,quadratic=3)
    def elementary(dims):
        return [sum(n>i for n in dims) for i in range(len(sections)-1,-1,-1)]
    assert elementary(ordinary) == [4,4,9]
    assert elementary(mixed) == [3,5,9]
    return elementary(ordinary), elementary(mixed)


def leading_keys(k, cut):
    # The mixed key K has value 2k+1, residue proportional to W. Distinct
    # columns of any one weight have distinct (A-power, W-power).
    keys = set()
    for i in range(cut+1):
        for j in range(cut//(k+1)+1):
            for m in range(cut//(2*k+1)+1):
                for e in (0,1):
                    w = i+(k+1)*j+(2*k+1)*m+k*e
                    if w <= cut:
                        key = (w,2*j+e,m)
                        assert key not in keys
                        keys.add(key)
                        assert w <= (k+1)*(i+j+2*m+e)
    return len(keys)


def flags(log_discrepancy):
    rows = []
    for k in range(1,log_discrepancy):
        l = log_discrepancy-1-2*k
        if not 1 <= l <= k+1:
            continue
        q = k+1-l
        r = (4,)*q + (3,)*(k+l-q)
        assert sum(r) == 2*log_discrepancy-1
        for j in range(1,len(r)):
            ancestor = 1+2*min(k,j)+max(0,j-k)
            assert sum(r[:j]) <= 2*ancestor-2
        rows.append((k,l,r))
    return rows


def milnor_bound(k,l):
    q = k+1-l
    d0 = 2*k+q
    d = 3*k+l+1
    one = sum(d-j*k for j in range((d+k-1)//k))
    mixed = sum(j*(d0-j*k) for j in range(1,(d0+k-1)//k))
    assert one+mixed >= 10*k+l+7
    if q == 0:
        # All triple flags have regular parameters of weights 1,k,2k+1.
        stronger = sum(max(0,d-j*k-m*(2*k+1)) for j in range(d//k+1)
                       for m in range(d//(2*k+1)+1))
        if k >= 2:
            assert stronger == 13*k+13
        return max(one+mixed,stronger)
    return one+mixed


def main():
    from sympy import __version__
    print("SymPy",__version__)
    print("sextic components through the common tangent, curvatures:",sextic_example())
    print("coefficient-map test, affine and genuinely quadratic:",mixed_lift_test())
    print("distinct mixed-key coefficient rows through weight 25:",
          [leading_keys(k,25) for k in (2,3)])
    for a in range(7,11):
        print("possible flags",a,flags(a))
    cases = ((2,4,7,7),(2,5,8,7),(3,4,8,8),(3,5,9,9))
    expected = ((29,239,198,204),(31,239,229,233),
                (36,283,232,245),(40,283,263,274))
    for (p,q,a,cut), target in zip(cases,expected):
        levels = lower_levels(p,q,a,cut)
        minimum = 44*(1+(sum(levels)+6)//7)-25
        caps = [sum(weighted_cap(p,q,l))+6*a for l in (False,True)]
        print("weights",p,q,"linear levels",levels,"required quadratic",minimum,
              "caps off/on one line",caps)
        assert (sum(levels),minimum,*caps) == target
    allowed = []
    # The proof gives 10k+l+7 <= 205 already, hence k<=19.
    for k in range(1,20):
        for l in range(1,k+2):
            ceiling = 201 if l == k+1 else 196
            if milnor_bound(k,l) <= ceiling:
                allowed.append((1+2*k+l,k,l))
    print("largest discrepancy permitted by Milnor counts:",max(allowed))
    assert max(a for a,k,l in allowed) == 52
    assert max(k for a,k,l in allowed) == 18
    for p,q in [(2,4),(3,4),(3,5)]:
        sample = [plane_section_weights(k,p,q) for k in (1,2)]
        limits = weighted_cap(p,q,True)
        print("full plane section exponents at the sample",p,q,sample)
        assert all(sum(w) <= cap for w,cap in zip(sample,limits))
        assert [len(w) for w in sample] == [6,16]


if __name__ == "__main__":
    main()
