"""Exact two-copy tests for the smooth full-query lower bound.

Run with Python 3.12 and SymPy 1.14.  Small rational C543 witnesses test
algebra and weighted inequalities.  The two copies do not model a Haar draw.
"""
import sys
from itertools import combinations
from pathlib import Path

from sympy import QQ, QQ_I, expand, symbols

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "joint_upper"))
from verify_gate import (act, conj, dot, norm2, one, polynomial_witness,
                         scale, sigma, sq, sub)


def gate_identity():
    # One coordinate, with the value of P(v) left as a free variable.
    h, v, p, e = symbols("h v p e")
    w = (1 - h) * e + h * p
    assert expand((w - e) * (v - w)
                  - h * (p - e) * (v - p) - h * (1 - h) * (p - e)**2) == 0


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def tensor(x, u):
    return tuple(scale(x, t) for t in u)


def check(m):
    if m == 0:
        delta, a, z, q, mass = QQ(1), (QQ_I(sigma),), (one,), (one,), QQ(0)
    else:
        delta, a, z, q, mass = polynomial_witness(m)
    assert mass < 24
    d = tuple(1 - sq(lam) for lam in a)
    az = act(a, z)
    c = dot(z, az)
    b = scale(act(tuple(map(conj, a)), z), 1 / c)
    assert dot(b, z) == dot(q, z) == 1
    assert c > QQ(1, 1100) and norm2(z) < QQ(101, 100)**2

    def weighted(x, weights):
        return sum(sq(t) * w for t, w in zip(x, weights, strict=True))

    dinv = tuple(1 / t for t in d)
    assert weighted(q, dinv) < 14**2 and weighted(b, dinv) < 4**2
    assert weighted(az, dinv) < QQ(1, 275)**2
    assert weighted(q, tuple(1 / sq(lam) for lam in a)) < 1100**2
    assert all(lam.x + (1 - delta) * sq(lam) >= 0 for lam in a)

    # S is a rational line with ||Pi_S e|| just below 1/1792.
    k = 3584
    s = (QQ(2 * k, k**2 + 1), QQ(k**2 - 1, k**2 + 1))
    e = (QQ(1), QQ(0))
    assert s[0]**2 + s[1]**2 == 1 and 0 < s[0] < QQ(1, 1792)
    root = tensor(z, e)
    assert 4 * dot(q, root[0])**2 > 1 + weighted(z, d) / 64
    power = z
    for _ in range(m):
        power = act(a, power)
        assert dot(q, power) == 0
    u = power if m else scale(z, 0)
    scales = [QQ(j) for j in (-10**120, -2, -1, 0, 1, 2, 10**120)]
    scales += [QQ(-1, 2), QQ(1, 2)]
    samples = []
    cases = 0
    for t in scales:
        # The first input is in R^p tensor S + E_m tensor e, with an
        # unrestricted component along the already explored moments.
        x = list(tensor(z, scale(s, t)))
        x[0] = add(x[0], scale(u, 1 - t))
        dot_q = dot(q, x[0])
        assert dot_q == s[0] * t
        denominator_sq = 1 + sum(weighted(col, d) for col in x) / 64
        assert 256 * dot_q**2 <= denominator_sq
        if abs(t) >= 10**120:
            assert abs(dot_q) > 10**116

        # The second input is in R^p tensor S.  Its b-projection equals t*s.
        y0 = add(scale(z, t), sub(u, scale(z, dot(b, u))))
        y = tensor(y0, s)
        v = tuple(dot(b, col) for col in y)
        assert v == scale(s, t)
        assert abs(t) <= 1 or abs(t) >= 2
        radial = t if abs(t) <= 1 else QQ(3, 2) * (1 if t > 0 else -1)
        p = scale(s, radial)
        scalar = sum((pj - ej) * (vj - pj) for ej, pj, vj in zip(e, p, v))
        assert scalar >= 0
        for h in (QQ(0), QQ(1, 2), QQ(1)):
            w = add(scale(e, 1 - h), scale(p, h))
            g = tuple(sub(act(a, col), scale(az, wj)) for col, wj in zip(y, w))
            anchor = sum(dot(gi, sub(yi, zi)) for gi, yi, zi in zip(g, y, root))
            penalty = c * sum((wj - ej) * (vj - wj) for wj, ej, vj in zip(w, e, v))
            internal = sum(dot(gi, sub(yi, scale(z, wj))) for gi, yi, wj in zip(g, y, w))
            assert anchor == internal + penalty and penalty >= 0
            assert anchor + (1 - delta) * sum(map(norm2, g)) >= 0
            cases += 1
            if h == 1:
                assert g == tensor(sub(act(a, y0), scale(az, radial)), s)
            if h != QQ(1, 2):
                # h=0 and h=1 are exact gate values for these predecessors.
                first = root if h == 0 else tuple(x)
                g1 = tuple(act(a, sub(xj, zj)) for xj, zj in zip(first, root))
                assert 256 * dot(q, y[0])**2 <= 1 + sum(weighted(col, d) for col in y) / 64
                assert sum(map(norm2, g1 + g)) >= QQ(1, 2300)**2
                samples.append((first + y, g1 + g))
    pairs = 0
    reserve = 1 - 2 * QQ(98, 275) - QQ(98, 275)**2
    for (x, f), (y, g) in combinations(samples, 2):
        dx = [sub(xj, yj) for xj, yj in zip(x, y)]
        df = [sub(fj, gj) for fj, gj in zip(f, g)]
        assert sum(map(norm2, df)) <= sum(map(norm2, dx)) - reserve * sum(
            weighted(col, d) for col in dx)
        pairs += 1
    print(f"{m:2} {len(scales):10} {cases:11} {len(samples):10} {pairs:11}")


if __name__ == "__main__":
    gate_identity()
    assert 15 * 2400**2 > 16 * 2323**2
    print("gate polynomial: zero")
    print(" m   T checks   WM checks   residual   Lip pairs")
    for degree in [0, 1, 2, 4, 8, 12, 16]:
        check(degree)
