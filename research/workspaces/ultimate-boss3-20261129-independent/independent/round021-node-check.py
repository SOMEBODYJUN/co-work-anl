"""Free-basis certificates for the colength-five higher-order puncture.

The normal parameter and derivative weights are kept symbolic. The two
localizations are at f=XY and g=X^2-Y^3; neither is replaced by an axis.
"""
from collections import defaultdict
from functools import lru_cache
from math import factorial

import sympy as sp


X, Y, f, g = sp.symbols('X Y f g')
r, A = sp.symbols('r A')
BASIS = (1, X, Y, Y**2, X**2)
EXPONENTS = ((0, 0), (1, 0), (0, 1), (0, 2), (2, 0))


@lru_cache(None)
def reduce_xy(i, j):
    if (i, j) in EXPONENTS:
        return ((EXPONENTS.index((i, j)), 0, 0, 1),)
    if i and j:
        h = min(i, j)
        return tuple((e, a+h, b, n) for e, a, b, n in reduce_xy(i-h, j-h))
    if i > 2:
        return (tuple((e, a, b+1, n) for e, a, b, n in reduce_xy(i-2, 0))
                + reduce_xy(i-2, 3))
    return (reduce_xy(2, j-3)
            + tuple((e, a, b+1, -n) for e, a, b, n in reduce_xy(0, j-3)))


def tidy(terms):
    out = defaultdict(int)
    for key, value in terms:
        out[key] += value
    return {key: value for key, raw in out.items() if (value := sp.factor(raw)) != 0}


def product(left, right):
    return tidy(((e, a+c+aa, b+d+bb), n*v*w)
                for (i, a, b), v in left.items()
                for (j, c, d), w in right.items()
                for e, aa, bb, n in reduce_xy(EXPONENTS[i][0]+EXPONENTS[j][0],
                                             EXPONENTS[i][1]+EXPONENTS[j][1]))


def tensor_series(left, right, cap):
    return [tidy(term for j in range(i+1)
                 for term in product(left[j], right[i-j]).items())
            for i in range(cap+1)]


def unit(i=0, a=0, b=0, c=1):
    return {(i, a, b): c}


def moving_center():
    F, G, B = X*Y, X**2-Y**3, Y**3
    for axis, expected in ((X, {(4, -2, -1): -sp.Rational(1, 6)}), (Y, {})):
        phi = (-sp.diff(B/(F*G)*sp.diff(F*Y/G, axis), axis)/2
               + sp.diff(sp.diff(B**3/(G**2*F), axis)/F, axis)/6)
        numerator = sp.Poly(sp.cancel(phi*F**4*G**4), X, Y)
        terms = tidy(((h, a-4, b-4), n*c)
                     for (i, j), c in numerator.terms()
                     for h, a, b, n in reduce_xy(i, j))
        assert {key: v for key, v in terms.items() if key[1] < 0 and key[2] < 0} == expected
        print('moving', axis, 'complete:', sorted(terms.items()))


def balanced(cap):
    # U=mu*t^r. F=f+A*U, G=g. The list entries give coefficients of U^i.
    derivative = [unit(a=1), unit(c=A)] + [{} for _ in range(cap-1)]
    reciprocal = [unit(a=-i-1, c=(-A)**i) for i in range(cap+1)]
    h = [{} for _ in range(cap+1)]
    h[1] = {(4, 0, 0): 1, (0, 0, 1): -1}  # b=Y^3=X^2-g
    rows = {}
    for j in range(2, cap+1):
        power = h[:j+1]
        nonlinear = []
        for ell in range(2, j+1):
            power = tensor_series(power, h, j)
            term = tensor_series(power, reciprocal, j)
            for p in range(ell, 1, -1):
                term = [{key: (p+r*i)*v for key, v in val.items()}
                        for i, val in enumerate(term)]
                term = tensor_series(term, reciprocal, j)
            at_j = tensor_series(term, derivative, j)[j]
            nonlinear.extend(((e, a, b+1-ell), v/factorial(ell))
                             for (e, a, b), v in at_j.items())
        difference = tidy(nonlinear)
        rows[j] = {key: value for key, value in difference.items()
                   if key[1] < 0 and key[2] < 0}
        # Put all pure g-poles on the reverse chart with the required sign.
        h[j] = {key: -v for key, v in difference.items()
                if key[1] >= 0 and key[2] < 0}
        print('balanced', j, 'mixed:', sorted(rows[j].items()))
        print('balanced', j, 'reverse:', sorted(h[j].items()))
    return rows


def direct_cubic(cap):
    # Independent inversion without Lagrange's formula. Put v=t*V, U=t^2.
    # Solve f(V-1) + A*U*(V^3-1)/3 = sum(h_j*U^j*V^(2j+1))/g.
    def power_coefficient(series, exponent, degree):
        product_series = [unit()] + [{} for _ in range(degree)]
        for _ in range(exponent):
            product_series = tensor_series(product_series, series, degree)
        return product_series[degree]

    V = [unit()] + [{} for _ in range(cap)]
    h = [{} for _ in range(cap+1)]
    h[1] = {(4, 0, 0): 1, (0, 0, 1): -1}
    result = {}
    for j in range(1, cap+1):
        terms = []
        for i in range(1, j+1):
            for (e, a, b), value in product(h[i], power_coefficient(V, 2*i+1, j-i)).items():
                terms.append(((e, a-1, b-1), value))
        if j > 1:
            terms.extend(((e, a-1, b), -A*v/3)
                         for (e, a, b), v in power_coefficient(V, 3, j-1).items())
        V[j] = tidy(terms)
        forward = tidy([((e, a+1, b+1), v) for (e, a, b), v in V[j].items()]
                       + ([((e, a, b+1), A*v) for (e, a, b), v in V[j-1].items()]
                          if j > 1 else []))
        result[j] = {key: v for key, v in forward.items() if key[1] < 0 and key[2] < 0}
        if j > 1:
            h[j] = {key: -v for key, v in forward.items() if key[1] >= 0 and key[2] < 0}
            V[j] = tidy(list(V[j].items()) +
                        [((e, a-1, b-1), v) for (e, a, b), v in h[j].items()])
    return result


if __name__ == '__main__':
    moving_center()
    rows = balanced(5)
    assert not rows[2] and not rows[3]
    assert sp.factor(rows[4][2, -1, -1] - A*(3*A-r)*(2*r+1)/3) == 0
    poly = (12*(r+1)*A**2 + (76*r**2 + 104*r + 36)*A
            + 25*r**3 + 60*r**2 + 47*r + 12)
    assert sp.factor(rows[5][1, -1, -2] + (5*r+2)*poly/24) == 0
    cubic = direct_cubic(5)
    for j in range(2, 6):
        assert cubic[j].keys() == rows[j].keys()
        assert all(sp.factor(v-rows[j][key].subs(r, 2)) == 0 for key, v in cubic[j].items())
    print('direct implicit-equation cubic replay agrees in every mixed component through order 11')
    print('cubic fifth-step x coefficient at A=0, 2/3:',
          [cubic[5][1, -1, -2].subs(A, val) for val in (0, sp.Rational(2, 3))])
