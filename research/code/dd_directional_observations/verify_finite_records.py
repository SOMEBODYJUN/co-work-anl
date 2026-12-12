"""Finite exact audits for finite_records.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from random import Random


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def scale(t, a):
    return tuple(t * x for x in a)


def sub(a, b):
    return add(a, scale(-1, b))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), F())


def sq(a):
    return dot(a, a)


def le_radical(margin, radicand):
    """Return 2 sqrt(radicand) <= margin by exact rational arithmetic."""
    assert radicand >= 0
    return margin >= 0 and margin**2 >= 4 * radicand


def cap_gate(s, v, R2, A2, T2):
    """Equation (4), avoiding cancellation and square roots in exact arithmetic."""
    e = sub(s, v)
    S2, E2, k = sq(s), sq(e), dot(s, e)
    h = (R2 - A2 - S2) / 2
    assert h < 0
    if not S2 or not E2 or k >= 0 or k**2 * A2 <= h**2 * E2:
        return le_radical(T2 - A2 - E2, A2 * E2), "free"
    center = A2 + E2 + 2 * h * k / S2
    rem = (A2 - h**2 / S2) * (E2 - k**2 / S2)
    return le_radical(T2 - center, rem), "active"


def scaled_gate(s, v, R2, A2, T2):
    """Equation (5). Intersect a half-interval with a quadratic superlevel."""
    alpha = A2 + sq(s) - R2
    beta = sq(v) + R2 - T2 - 2 * dot(s, v)
    assert alpha > 0
    if alpha + beta > 0:
        return False
    lo, hi = -alpha / beta, F(1)
    assert 0 <= lo <= hi
    f2 = beta**2 - 4 * A2 * sq(v)
    f1 = 2 * alpha * beta + 8 * A2 * dot(s, v)
    f0 = alpha**2 - 4 * A2 * sq(s)
    candidates = [lo, hi]
    if f2 < 0:
        t = -f1 / (2 * f2)
        if lo < t < hi:
            candidates.append(t)
    return max(f0 + t * (f1 + t * f2) for t in candidates) >= 0


def check_equivalence():
    gen = Random(20261212)
    counts = {"free": 0, "active": 0, "accept": 0, "cap_only": 0, "reject": 0}
    for k in range(3600):
        n = 2 + (k % 5)
        v = tuple(F(gen.randint(-4, 4), 3) for _ in range(n))
        if not sq(v):
            v = (F(1),) + v[1:]
        s = add(scale(F(gen.randint(0, 16), 12), v),
                tuple(F(gen.randint(-3, 3), 10**(1 + k % 3)) for _ in v))
        if k % 31 == 0:
            s = v
        if k % 29 == 0:
            s = scale(0, v)
        R2 = sq(v) * F(gen.randint(1, 40), 12)**2
        q = F(gen.randint(56, 99), 100)
        A2 = R2 / q**2
        B = 1 + F(gen.choice([0, 0, 1, 10, 100, 400]), 100)
        sigma = B * (B - 1)
        T2 = max((sq(v) + R2) / (1 + 2 * sigma), sq(v) / B**2)
        result, branch = cap_gate(s, v, R2, A2, T2)
        assert result == scaled_gate(s, v, R2, A2, T2)
        counts[branch] += 1
        counts["accept" if result else "reject"] += 1
        E2 = sq(sub(s, v))
        norm_test = le_radical(T2 - A2 - E2, A2 * E2)
        assert not norm_test or result
        counts["cap_only"] += int(result and not norm_test)
    assert min(counts.values()) > 0
    # Exact endpoint: V=1, R=3/4, s=1, q=3/5. Perturb q on either side.
    v = (F(1), F(0))
    for j in [-1, 0, 1]:
        q = F(3, 5) + F(j, 10**12)
        R2, T2 = F(9, 16), F(25, 16)
        assert cap_gate(v, v, R2, R2 / q**2, T2)[0] == (j >= 0)
        assert scaled_gate(v, v, R2, R2 / q**2, T2) == (j >= 0)
    print("cap vs scalar dual", counts, "endpoint checks", 3)


def check_witnesses():
    zero, v = (F(0), F(0)), (F(1), F(0))
    x = (F(2), F(0))
    roots = [(F(0), F(1)), (F(5, 2), F(0))]
    dist2 = lambda a: min(sq(sub(a, p)) for p in roots)
    assert dist2(zero) == 1 and dist2(v) == 2 and dist2(x) == F(1, 4)
    assert dot(v, roots[0]) == 0 and not cap_gate(x, v, F(1), F(25, 16), F(2))[0]
    # A nonmonotone gauge psi(1/2)=4, psi(1)=psi(0)=0 needs an extra preimage.
    # At a=4,V=1,D(t)=10t^2, tau(a)<1 but the triangle requires t>=3.
    roots = [(F(i), F(0)) for i in [-4, 4, 5]]
    aux = (F(0), F(-1, 2))
    assert dist2(zero) == 16 and dist2(v) == 9
    assert F(17, 21) < 1 and dot(v, roots[1]) <= 10 * dist2(v)
    assert sq(aux) == F(1, 4) and all(dot(aux, p) <= 0 for p in roots)
    print("explicit witnesses", 2)


def solve_gram(rows, p):
    """Projection via rational Gram elimination, no square roots."""
    augmented = [[dot(a, b) for b in rows] + [dot(a, p)] for a in rows]
    for j in range(len(rows)):
        pivot = augmented[j][j]
        assert pivot > 0
        augmented[j] = [a / pivot for a in augmented[j]]
        for i, a in enumerate(augmented):
            if i != j:
                augmented[i] = list(sub(a, scale(a[j], augmented[j])))
    u = scale(0, p)
    for row, coeff in zip(rows, augmented, strict=True):
        u = add(u, scale(coeff[-1], row))
    return u


def check_two_samples(M):
    eta, q = F(1, 2 * M), F(7, 8)
    zero = (F(0),) * 6
    y = [(F(1), F(0), F(sign, M), F(0), F(0), F(0)) for sign in (1, -1)]

    def operator(point):
        a, b, d, f = point[:4]
        t = -M * f + 2 * d + max(F(0), d), M * d + 2 * f
        return (-b, a) + t + scale(eta, t)

    def nearest(point):
        return zero[:4] + point[4:]

    v = list(map(operator, y))
    z = list(map(add, y, v))
    x = scale(F(1, 2), add(*z))
    assert x == (1, 1, eta, 0, eta**2, 0)
    assert operator(scale(F(1, 2), add(*y))) != scale(F(1, 2), add(*v))
    K = (sq(v[0]) + sq(v[1])) / 2 - sq(sub(*z)) / 4
    assert K == 1 - F(23, 4 * M**2) + F(1, 16 * M**4)
    assert K - F(3, M) > (1 / q**2 - 1) * F(9, 4)
    for yi, vi, zi in zip(y, v, z, strict=True):
        R2 = sq(vi)
        assert R2 <= F(9, 4) and sq(sub(yi, nearest(yi))) <= R2
        assert dot(vi, sub(nearest(zi), yi)) <= 0
        assert not cap_gate(sub(x, yi), vi, R2, R2 / q**2, 2 * R2)[0]
        assert not scaled_gate(sub(x, yi), vi, R2, R2 / q**2, 2 * R2)
        assert sq(sub(x, yi)) <= 4 * K
        assert sq(sub(yi, nearest(yi))) < q**2 * sq(sub(x, nearest(x)))
    # Check every center/root pairing after projection to the affine span.
    centers = [x, *y, *z]
    origin = y[0]
    centers0 = [sub(a, origin) for a in centers]
    rows = [sub(y[1], origin), *v]
    assert all(solve_gram(rows, a) == a for a in centers0)
    for b in centers:
        p = sub(nearest(b), origin)
        u, h = solve_gram(rows, p), sq(p)
        assert h >= sq(u)
        for a, a0 in zip(centers, centers0, strict=True):
            lifted_d2 = sq(a0) + h - 2 * dot(u, a0)
            assert lifted_d2 == sq(sub(a, nearest(b)))
            assert lifted_d2 >= sq(sub(a, nearest(a)))
            if a == b:
                assert lifted_d2 == sq(sub(b, nearest(b)))
    return K


if __name__ == "__main__":
    check_equivalence()
    check_witnesses()
    parameters = list(range(16, 49)) + [100, 1000, 10**6, 10**12]
    Kvals = [check_two_samples(M) for M in parameters]
    print("rational saddle family", len(parameters), "K_min", min(Kvals))
    print("all checks passed")
