"""Exact PolyakBundle replay, independent of the closed iterate formula in C9."""
from fractions import Fraction as Q
from itertools import accumulate

kappa, r, lam, s = Q(5, 3), Q(499, 1000), Q(1, 32), Q(1, 2**120)
q, b = kappa * (1-r*r)/(1+r*r), kappa * 2*r/(1+r*r)
assert q*q+b*b == kappa*kappa and q*q*(1-lam*lam) > 1


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def add(x, scale, y):
    return tuple(a + scale*b for a, b in zip(x, y, strict=True))


def square(x):
    return dot(x, x)


def check(d):
    eye = [tuple(Q(int(i == j)) for j in range(d)) for i in range(d)]
    z = [eye[0]]
    slopes = []
    for i in range(d-1):
        modulus = (kappa/q)**i
        assert square(z[i]) == modulus**2
        slopes.append(add(tuple(q*t for t in eye[i+1]), -b/modulus, z[i]))
        assert square(slopes[-1]) == kappa*kappa
        z.append(add(z[i], b*modulus/q, eye[i+1]))
    x = tuple(s*lam**j for j in range(d))
    fx = q*s+s*s
    M = sum(accumulate(kappa**j for j in range(d+1)))
    radius = (kappa-q)/4
    assert square(x) < (radius/4)**2 and (72*M)**2 * square(x) < 1
    y = x
    orth = []
    for i in range(d):
        qu = q*y[0]+y[0]**2
        values = [qu]+[dot(v, y) for v in slopes]
        assert values[i] > max([0]+values[:i]+values[i+1:])
        assert values[i]**2 > square(y)
        assert values[i]**2 > (s*s/(q+2*s))**2 * (kappa/q)**(2*d-2)
        grad = (tuple((q+2*y[0])*t for t in eye[0]) if i == 0 else slopes[i-1])
        w = grad
        for row in orth:
            w = add(w, -dot(w, row)/square(row), row)
        assert square(w) > 0
        orth.append(w)
        y = add(y, -values[i]/square(w), w)  # nearest point on the enlarged row system
        assert square(add(y, -1, x)) < fx**2
        expected = tuple((s*s/(q+2*s))*z[i][j] if j <= i else x[j] for j in range(d))
        assert y == expected
    assert square(y) > (q*y[0]+y[0]**2)**2
    assert all(dot(v, y) == 0 for v in slopes)
    exact_ratio_sq = square(y)/fx**4
    target = kappa**(d-1)/q**(d+2)
    assert (1-Q(1, 10**30))**2 * target**2 < exact_ratio_sq < target**2
    units = 10**10
    k = int(units*target)
    print(f"d={d} branches={d}  limit in [{k},{k+1})/10^10")


if __name__ == "__main__":
    print("q", q, "b", b)
    for dim in (2, 4, 8, 12):
        check(dim)
