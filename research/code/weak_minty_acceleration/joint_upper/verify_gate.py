"""Exact finite checks for the gated block lower bound in the constructor report.

Python 3.12, SymPy 1.14. QQ_I uses Gaussian rationals throughout. The finite
Lagrange witnesses below replace existence by separation for selected sizes
only. No numerical root finder, finite-data extension, randomization or SDP.
"""
from itertools import combinations, product
from math import isqrt, prod

from sympy import QQ, QQ_I


sigma = QQ(1, 1024)
alpha = QQ(3, 4)
one = QQ_I(1)
zero = QQ_I(0)


def conj(z):
    return QQ_I(z.x, -z.y)


def sq(z):
    return z.x ** 2 + z.y ** 2


def norm2(x):
    return sum(map(sq, x), QQ(0))


def dot(x, y):
    return sum(((conj(u) * v).x for u, v in zip(x, y, strict=True)), QQ(0))


def scale(x, t):
    return tuple(t * a for a in x)


def sub(x, y):
    return tuple(u - v for u, v in zip(x, y, strict=True))


def act(a, x):
    return tuple(u * v for u, v in zip(a, x, strict=True))


def upper_sqrt(t):
    """The least nonnegative multiple of 2^-24 whose square dominates t."""
    size = 2 ** 24
    return QQ(isqrt((t.numerator * size**2 - 1) // t.denominator) + 1, size)


def polynomial_witness(m):
    """Lagrange weights for the derivative difference, with rational nodes."""
    delta = QQ(1, 64 * m)
    nodes = tuple(one / QQ_I(alpha, QQ(2 * j - m, m)) - one for j in range(m + 1))
    z, q = [one], [one]
    total_l1 = QQ(0)
    for j, lam in enumerate(nodes):
        assert QQ(1, 9) <= sq(lam) < 1
        assert 1 - sq(lam) == sq(one + lam) / 2
        assert lam.x + (1 - delta) * sq(lam) >= 0

        def lagrange(t):
            return prod((t - nu) / (lam - nu) for k, nu in enumerate(nodes) if k != j)

        weight = (lagrange(zero) - lagrange(QQ_I(sigma))) / (sigma * (one + lam) ** 2)
        mass = abs(weight.x) + abs(weight.y)
        total_l1 += mass
        # Rational split instead of equal moduli. Check both weighted norms below.
        factor = upper_sqrt(mass) if mass else QQ(1)
        z.append(factor * (one + lam) / 2048)
        q.append(2 * conj(weight * (one + lam)) / factor)
    assert total_l1 <= 80
    return delta, (QQ_I(sigma), *nodes), tuple(z), tuple(q), total_l1


def check_block(m):
    delta, a, z, q, mass = polynomial_witness(m)
    d = tuple(1 - sq(lam) for lam in a)

    def weighted(x):
        return sum(sq(v) / s for v, s in zip(x, d, strict=True))

    az = act(a, z)
    c = dot(az, z)
    b = scale(act(tuple(map(conj, a)), z), 1 / c)
    assert dot(q, z) == dot(b, z) == 1
    assert c > QQ(1, 1100) and norm2(z) <= QQ(11, 10) ** 2
    assert weighted(b) < 8**2 and weighted(q) < 26**2
    assert weighted(az) < QQ(1, 150) ** 2
    assert sum(sq(v) / sq(lam) for v, lam in zip(q, a, strict=True)) < 1100**2
    assert 2 * QQ(60, 150) + QQ(60, 150) ** 2 == QQ(24, 25)

    power = z
    for _ in range(m):
        power = act(a, power)
        assert dot(q, power) == 0
    visible = act(a, power)
    assert dot(q, visible) != 0

    def gate(x):
        s, f, h = [], [], QQ(0)
        for xi in x:
            y = sub(xi, z)
            t = dot(b, y)
            si = min(h, max(-h, t))
            u = sub(y, scale(z, si))
            g = act(a, u)
            assert dot(g, y) == dot(g, u) + c * si * (t - si)
            assert dot(g, y) + (1 - delta) * norm2(g) >= 0
            f.append(g)
            s.append(si)
            h = min(QQ(1), max(QQ(0), 1 - 2 * dot(q, xi)))
        return tuple(f), tuple(s)

    empty = scale(z, 0)
    assert gate((z, z))[0] == (empty, empty)
    assert gate((empty, empty))[0] == (scale(az, -1), empty)
    assert gate((power, empty))[0][1] == empty
    assert gate((scale(visible, 1 / dot(q, visible)), empty))[0][1] == scale(az, -1)
    states = [scale(z, t) for t in (-1, 0, QQ(1, 4), QQ(1, 2), 1, 2)]
    states.append(az)
    sample = []
    for x in product(states, repeat=2):
        f, s = gate(x)
        for i in range(len(x)):
            if dot(q, x[i]) < QQ(1, 2):
                assert s[i] == 0 and norm2(f[i]) >= QQ(1, 2200) ** 2
                break
        sample.append((x, f, s))
    pairs = 0
    for (x, f, s), (y, g, t) in combinations(sample, 2):
        pairs += 1
        dx = tuple(sub(u, v) for u, v in zip(x, y, strict=True))
        gap = sum(sum(sq(u) * di for u, di in zip(vec, d, strict=True)) for vec in dx)
        assert sum((v - w) ** 2 for v, w in zip(s, t, strict=True)) <= 60**2 * gap
        assert sum(norm2(sub(u, v)) for u, v in zip(f, g, strict=True)) <= (
            sum(map(norm2, dx)) - gap / 25
        )
    print(f"{m:2}   1/{64*m:<4}     {len(a)-1:2}           {int(mass)+1:2}        {pairs:4}")


if __name__ == "__main__":
    print(" m   delta    nodes  strict mass bound   pairs")
    for degree in [1, 2, 4, 8, 12, 16, 20, 24]:
        check_block(degree)
