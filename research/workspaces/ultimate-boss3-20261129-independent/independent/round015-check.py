"""Exact auxiliary inverse, comparison weights and projective row checks for I15."""
from fractions import Fraction as Q
from math import comb


def catalan(j):
    return comb(2 * j, j) // (j + 1)


def conv(a, b, n):
    return [sum(a[i] * b[k-i] for i in range(k+1)) for k in range(n+1)]


def dual_mul(a, b, n):
    left = conv(a[0], b[1], n)
    right = conv(a[1], b[0], n)
    return conv(a[0], b[0], n), [u+v for u, v in zip(left, right)]


def dual_comp(series, argument, n):
    zero = [Q(0)] * (n+1)
    unit = [Q(1)] + zero[1:]
    result = (zero[:], zero[:])
    power = (unit, zero[:])
    for j in range(n+1):
        aj, bj = series[0][j], series[1][j]
        for i in range(n+1):
            result[0][i] += aj * power[0][i]
            result[1][i] += aj * power[1][i] + bj * power[0][i]
        power = dual_mul(power, argument, n)
    return result


def chart_identities(n=19):
    # Start on the auxiliary source. Inverse-normalize x as a dual-valued
    # parameter by coefficient correction, independently of the stated formula.
    for z, g, h, m, kap in [(5, 7, 2, 3, 11), (3, 2, -1, 0, 7)]:
        z, g, h, m, kap = map(Q, (z, g, h, m, kap))
        zero = [Q(0)] * (n+1)
        x, y = (zero[:], zero[:]), (zero[:], zero[:])
        x[0][1], x[0][2] = z, -h
        y[0][1], y[0][2] = g, m
        for j in range(3, n+1):
            x[1][j] = kap / g * (-2*m/g)**(j-3)
        for chart, fixed, other, unit, factor in (
            ('f', x, y, z, h/z), ('g', y, x, g, -m/g)
        ):
            inv = ([Q(0), Q(1)]+zero[2:], zero[:])
            for j in range(2, n+1):
                value, derivative = dual_comp(fixed, inv, j)
                inv[0][j], inv[1][j] = -value[j]/unit, -derivative[j]/unit
            out = dual_comp(other, inv, n)
            signed = z if chart == 'f' else -g
            for j in range(2, n+1):
                assert signed*out[0][j] == (g*h+z*m)*catalan(j-1)*factor**(j-2)
                expected = -kap*comb(2*j-3, j-3)*factor**(j-3) if j >= 3 else 0
                assert signed*out[1][j] == expected
    print('dual-number chart identities verified in both normalizations through', n)


def hilbert(e, a):
    if a <= 0:
        return 0
    k = (a-1)//e+1
    return k*a - e*k*(k-1)//2


def data(q, d, s):
    assert d >= (q-1)*s
    long = d >= (2*q-3)*s
    e = max((d-s+1)//2, d-(q-1)*s)
    gap = max(0, d-(2*q-3)*s)
    r = 0 if long else 2*e+s-d
    assert r in (0, 1)
    T = (q-4)*e + (q-1)*s+r
    assert T+gap == (q-2)*e+q*s-d
    if long:
        u, p = e+s, d+e
        assert 2*e == p-u+gap and p-3*u+gap == -2*s
        assert (d-3*s+1)//2 == p-2*u + (gap+1)//2
    return e, T, r, (q-2)*s if long else 0, long


def rows():
    checked = 0
    for qi, q in enumerate(range(14, 18)):
        h = (6, 6, 7, 7)[qi]
        k1 = (4, 4, 5, 5)[qi]
        k2 = (2, 2, 2, 3)[qi]
        for d in range(q-1, 701):
            for s in range(1, d//(q-1)+1):
                e, T, r, R, long = data(q, d, s)
                a = T//2
                B = hilbert(e, a)+hilbert(e, T-a)
                ep = max(0, T-2*h*e)
                assert (h-1)*e <= a <= T-a <= (h+1)*e
                assert B == h*T-h*(h-1)*e+ep
                assert B+R <= (30, 36, 42, 49)[qi]*d
                P1 = B-k1*T+k1*(k1+1)*e+R
                P2 = B-k2*T+(k2*(k2-1)+4*k2)*e+R
                assert P1 == (10*e+26*s+2*r, 12*e+28*s+2*r,
                              12*e+30*s+2*r, 14*e+32*s+2*r)[qi]+R+ep
                assert P2 == (20*e+52*s+4*r, 24*e+56*s+4*r,
                              28*e+75*s+5*r, 28*e+64*s+4*r)[qi]+R+ep
                assert P2 <= (20, 24, 28, 28)[qi]*d-13
                if q <= 16:
                    assert P1 <= (11, 12, 12)[qi]*d-11
                else:
                    assert B-2*T+14*e+R <= 37*d
                    if d <= 177*s-11:
                        assert P1 <= 13*d-11
                    if not long or e < 16*s:
                        assert 14*d-P1-2*e > 8
                    else:
                        assert 14*d-P1 == 177*s
                if q == 14:
                    P_old = 14*e+28*s-2*d+max(0, 14*s-d)
                    if long:
                        assert 12*d-P_old == 154*s
                    else:
                        assert 12*d-P_old-2*e > 6
                checked += 1
    assert 2*hilbert(384, 2504)-2*hilbert(384, 1920)+15 == 7423 > 18*400
    assert min(mu for mu in range(100) if 2*mu >= 177-8) == 85
    assert all(8*comb(j, 2)-10*(j-1) > 0 for j in range(3, 300))
    assert all(2*a*j <= 2*a*a+2*comb(j, 2) for a in range(1, 25) for j in range(100))
    print('projective rows and exact double-center inequalities verified on', checked, 'triples')


def clusters():
    count = 0
    for d in range(2, 401):
        aD = max([d//2] + [((q-4)*d-(q-1)*(q-5)+q-1)//q for q in range(17, d+2)])
        assert aD <= d
        for q in range(17, d+2):
            for s in range(1, d//(q-1)+1):
                e, T, _, _, _ = data(q, d, s)
                assert q*min(aD, e) >= T and aD >= s
                if d <= 42 and q >= 18:
                    assert q*min(d//2, e) >= T
                count += 1
    e, T, _, _, _ = data(14, 35, 1)
    assert (e, T) == (22, 233) and T <= 238 < 243
    for m in range(1, 26):
        for h in range(1, 12):
            for n in (4, 18, 60):
                t = m*h
                assert 1+2*t+n*sum(j*j for j in range(1, t+1))//2 == 1+2*t+n*t*(t+1)*(2*t+1)//12
    print('shortened clusters verified on', count, 'triples; K3 Hilbert sum checked')


if __name__ == '__main__':
    chart_identities()
    rows()
    clusters()
