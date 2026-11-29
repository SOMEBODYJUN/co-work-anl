"""Exact checks for the actual overlap and the integer bounds in round 014."""
from fractions import Fraction
from math import factorial

import sympy as sp


def overlap():
    z, g, h = sp.symbols("z g h", nonzero=True)
    M, c, d, K = sp.symbols("M c d K")
    M0, M1, c0, c1, d0 = sp.symbols("M0 M1 c0 c1 d0")
    b = z * M + g * h
    C = 2 * g * h**2 / z + c
    D = 5 * g * h**3 / z**2 - 5 * K / z + d
    p = z * g
    # Revert t + u*t^2 + v*t^3 + x*t^4 up to degree five, directly.
    t, u, v, x = sp.symbols("t u v x")
    inverse = t
    for j in range(2, 6):
        coefficient = sum(a * sp.expand(inverse**i).coeff(t, j)
                          for i, a in [(2, u), (3, v), (4, x)])
        inverse -= sp.expand(coefficient) * t**j
    replacements = {u: b / p, v: C / p, x: D / p}
    fifth = sp.expand(-p * inverse.coeff(t, 5).subs(replacements))
    assert sp.expand(fifth - (-14*b**4/p**3 + 21*b**2*C/p**2
                               - 3*C**2/p - 6*b*D/p)) == 0
    fourth = 5*b**3/p**2 - 5*b*C/p
    fourth_split = 5*((z*M**3 + 3*M**2*g*h)/g**2 - M*c/g
                      + (M*h**2 - c*h)/z - g*h**3/z**2)
    assert sp.cancel(fourth - fourth_split) == 0
    fifth = sp.expand(fifth.subs({M: M0 + z*M1, c: c0 + z*c1,
                                  d: d0, K: h*(M0*h-c0)}))
    targets = {
        -3: -14*g*h**4,
        -2: 7*h**2*(4*M0*h - 3*c0),
        -1: -2*h**3*M1 + 9*h**2*c1 - 6*h*d0 - 3*(2*M0*h - c0)**2/g,
    }
    for power, expression in targets.items():
        assert sp.cancel(fifth.coeff(z, power) - expression) == 0
    print("Actual fourth and all three fifth principal parts: OK")


def moments():
    for i in range(3, 80):
        first = Fraction(factorial(2*i-1), factorial(i+1)*factorial(i-2))
        second = Fraction(factorial(2*i), factorial(i+1)*factorial(i))
        assert 4 - i*second/first == Fraction(2*(i-2), i-1)
        if i >= 4:
            assert Fraction(2*(i-2), i-1)-Fraction(2*(i-3), i-2) == Fraction(2, (i-1)*(i-2))
    assert factorial(16)//(factorial(8)*factorial(9)) == 1430
    print("Actual cubic projection constants i=3..79 and ninth top multiplier: OK")


def count(e, c):
    return sum(max(0, c-j*e) for j in range(0, 1 + max(0, c)//e))


def table():
    for q in range(8, 15):
        for D in range(q-1, 241):
            for s in range(1, D//(q-1) + 1):
                e = D-4*s
                L = (q-3)*e+(q-4)*s
                H = count(e, L//2) + count(e, (L+1)//2)
                if q % 2:
                    y = (q-3)//2
                    expected = (y+1)*L-y*(y+1)*e
                else:
                    y = (q-2)//2
                    expected = y*L-y*(y-1)*e+max(0, L-2*y*e)
                assert H == expected
                if q == 8:
                    assert H == 9*D-24*s+max(0, 8*s-D) < 9*D
                if q >= 9:
                    K, upper = {9: (2, 6*D-14*s),
                                10: (2, 8*D-20*s+max(0,10*s-D)),
                                11: (3, 8*D-18*s),
                                12: (3, 10*D-24*s+max(0,12*s-D)),
                                13: (4, 10*D-22*s),
                                14: (4, 12*D-28*s+max(0,14*s-D))}[q]
                    assert H-K*L+K*(K+1)*e == upper
                if q >= 12:
                    K, upper = {12: (1, 20*D-48*s+max(0,12*s-D)),
                                13: (2, 20*D-44*s),
                                14: (2, 24*D-56*s+max(0,14*s-D))}[q]
                    assert H-K*L+(K*(K-1)+4*K)*e == upper
    print("Balanced weighted bounds and both curve tables, D up to 240: OK")


def shortened_length(D):
    """Minimum prescribed by the sufficient bound, before testing nefness."""
    candidates = [D//2]
    for q in range(14, D+2):
        numerator = (q-3)*D-(q*q-4*q+2)
        candidates.append((numerator+q-1)//q)
    return max(candidates)


def shortening():
    for D in range(2, 241):
        a = shortened_length(D)
        for q in range(14, D+2):
            for s in range(1, D//(q-1)+1):
                e = max((D-s+1)//2, D-(q-1)*s)
                bound = (q-2)*e+q*s-D
                assert q*min(e, a) >= bound
        if D <= 34:
            assert a == D//2
        for q in range(3, 2*D+8):
            r = min(q//2-1, D)
            if D%2 and q == 2*D+2:
                assert (D//2)*q == D*D-1
                assert (D//2)*(q-1)+D >= D*D
            else:
                assert (D//2)*q >= D*r
    assert shortened_length(35) == 18
    assert shortened_length(36) == 19
    print("Shortened clusters, D up to 240; odd uncharged endpoint and length 34: OK")


def fifteenth():
    for D in range(13, 400):
        for s in range(1, D//13 + 1):
            e = max((D-s+1)//2, D-13*s)
            L = 12*e+14*s-D
            B = count(e,L//2) + count(e,(L+1)//2)
            assert B == 6*L-30*e+max(0,14*s-D)
            P = B-4*L+20*e
            assert P == 14*e+28*s-2*D+max(0,14*s-D)
            if D <= 154*s-9:
                assert P <= 11*D-9
    for q in range(15, 200):
        for D in range(2, 37):
            assert (q-6)*D+q*(D%2) <= 2*(q*q-4*q+2)
    print("Fifteenth primitive curve bound D up to 399 and half-length cutoff 36: OK")


if __name__ == "__main__":
    overlap()
    moments()
    table()
    shortening()
    fifteenth()
