"""Run actual equality-bundle solves, no third-party libraries. Emit deterministic JSON."""
from fractions import Fraction
import json
import platform
from decimal import Decimal as D, getcontext

getcontext().prec = 130
ZERO, ONE, TWO = D(0), D(1), D(2)
PI = D("3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647093844610")


def dot(u, v):
    return sum((a * b for a, b in zip(u, v, strict=True)), 0)


def norm(v):
    q = dot(v, v)
    if isinstance(q, Fraction):
        q = D(q.numerator) / q.denominator
    return q.sqrt()


def sub(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def scale(a, v):
    return [a * x for x in v]


def solve(a, b):
    """Gaussian elimination, partial pivoting, for the small full-rank examples."""
    rows = [row + [value] for row, value in zip(a, b, strict=True)]
    for i in range(len(b)):
        j = max(range(i, len(b)), key=lambda h: abs(rows[h][i]))
        rows[i], rows[j] = rows[j], rows[i]
        assert abs(rows[i][i]) > D("1e-100"), "singular test case"
        rows[i] = scale(1 / rows[i][i], rows[i])
        for j in range(len(b)):
            if i != j:
                rows[j] = sub(rows[j], scale(rows[j][i], rows[i]))
    return [row[-1] for row in rows]


def bundle(x, oracle, tau, r):
    """Algorithm 2 prefix from the oracle, without using the predicted active rows."""
    y, rows, rhs, trace = x, [], [], []
    for i in range(r + 1):
        f, name, v = oracle(y)
        trace.append((y, f, name, norm(sub(y, x))))
        if i == r:
            break
        rows.append(v)
        rhs.append(f + dot(v, sub(x, y)))
        gram = [[dot(u, w) for w in rows] for u in rows]
        dual = solve(gram, rhs)
        correction = [dot(col, dual) for col in zip(*rows)]
        y = sub(x, correction)
        assert max(abs(dot(row, correction) - val) for row, val in zip(rows, rhs)) < D("1e-100")
    accepted = [i for i, row in enumerate(trace) if row[3] <= tau * trace[0][1]]
    winner = min(accepted, key=lambda i: trace[i][1])
    return trace, accepted, winner


def fmt(z):
    return f"{z:.20E}"


def upper(r, d, mu, lipschitz, cb, tau, f0):
    """Eta=1. Sufficient radius checked with the observable upper bound t<=f/mu."""
    k = lipschitz / mu
    s, q = ZERO, ZERO
    for _ in range(r + 1):
        s = ONE + k * s
        q += s
    m = q if r == d else TWO * q
    cap = min(ONE / TWO, mu * tau - ONE) * mu / (36 * cb * m)
    assert f0 / mu <= cap
    return {"M": fmt(m), "radius": fmt(cap), "f0_over_mu": fmt(f0 / mu),
            "quadratic_coefficient": fmt(36 * m * cb / mu**2)}


def triangular(d, power):
    k, q, lam, tau = D("2.5"), D("1.05"), D(".2"), D("1.1")
    b = (k*k-q*q).sqrt()
    assert ONE / (ONE - lam * lam).sqrt() < q
    z = [ONE] + [ZERO] * (d - 1)
    facets = []
    for i in range(1, d):
        vec = scale(-b / norm(z), z)
        vec[i] = q
        facets.append(vec)
        z[i] = b * norm(z) / q

    def oracle(u):
        a = norm(u)
        branches = [(a, "norm", scale(ONE/a, u) if a else [ZERO] * d),
                    (q*u[0] + u[0]**2, "quadratic", [q + TWO*u[0]] + [ZERO] * (d-1))]
        branches.extend((dot(v, u), "row" + str(i), v) for i, v in enumerate(facets, 1))
        by_value = sorted(branches, key=lambda row: row[0], reverse=True)
        assert by_value[0][0] > by_value[1][0]
        return by_value[0]

    s = ONE.scaleb(-power)
    x = [s * lam**i for i in range(d)]
    trace, accepted, winner = bundle(x, oracle, tau, d)
    assert winner == d and len(accepted) == d+1
    names = [t[2] for t in trace]
    assert names == ["quadratic"] + [f"row{i}" for i in range(1,d)] + ["norm"]
    f0 = trace[0][1]
    ratio = trace[-1][1] / f0**2
    limit = k**(d-1) / q**(d+2)
    assert abs(ratio/limit - ONE) < 5*s
    assert norm(sub(trace[-1][0], scale(s*s/(q + TWO*s), z))) < D("1e-100")
    return {"d": d, "s": str(s), "active": names, "winner": winner, "ratio": fmt(ratio),
            "limit": fmt(limit), "relative_error": fmt(abs(ratio/limit - ONE)),
            "previous_gap_over_s": fmt(trace[-2][1] / s),
            "static": upper(d, d, ONE, k, ONE, tau, f0)}


def curved(power):
    def oracle(y):
        s, z, w = y
        return max(((sign * (z-s*s), "parabola", [sign * (-2*s), sign, ZERO])
                    for sign in (ONE, -ONE)), key=lambda t:t[0]) if abs(z-s*s) >= abs(w-s**3) else (
            max(((sign * (w-s**3), "cubic", [sign * (-3*s*s), ZERO, sign])
                 for sign in (ONE, -ONE)), key=lambda t:t[0]))

    e, tau = ONE.scaleb(-power), D("1.5")
    x = [ONE/4, ONE/16 + e, ONE/64 + e/2]
    trace, accepted, winner = bundle(x, oracle, tau, 2)
    assert [row[2] for row in trace[:2]] == ["parabola", "cubic"]
    assert winner == 2 and len(accepted) == 3
    delta = (trace[2][0][0] - x[0])/e
    norm_ratio = trace[2][1] / trace[0][1]**2
    limit = (D(152)/329)**2
    assert abs(delta - D(152)/329) < 2*e
    assert abs(norm_ratio - limit) < 2*e
    return {"epsilon": str(e), "f1_over_f0": fmt(trace[1][1]/trace[0][1]),
            "winning_point": [fmt(u) for u in trace[2][0]], "ratio": fmt(norm_ratio),
            "limit": fmt(limit), "static": upper(2, 3, ONE/TWO.sqrt(), TWO, D("1.5"), tau, trace[0][1])}


def sin_cos(angle):
    angle = angle.remainder_near(TWO*PI)
    sine, cosine = ZERO, ZERO
    s, c = angle, ONE
    for j in range(1, 101):
        sine += s
        cosine += c
        s *= -angle*angle / ((2*j)*(2*j+1))
        c *= -angle*angle / ((2*j)*(2*j-1))
    return sine, cosine


def critical(k):
    def oracle(y):
        if y[0] == 0:
            return ZERO, "zero", [ZERO]
        t = abs(y[0])
        a, b = sin_cos(4*t.ln())
        sign = ONE if y[0] > 0 else -ONE
        return (t + t*t*(ONE + a), "oscillating", [sign*(ONE + 2*t*(ONE + a) + 4*t*b)])

    x = [((1-2*k) * PI / 4).exp()]
    trace, accepted, winner = bundle(x, oracle, ONE, 1)
    assert accepted == [0] and winner == 0
    assert trace[1][1] < trace[0][1]
    ratio = trace[1][3] / trace[0][1]
    assert abs(ratio - ONE/(ONE - 2*x[0])) < D("1e-100")
    return {"k": k, "x": fmt(x[0]), "accepted": accepted, "excess_step_over_gap": fmt(ratio - ONE)}


def corner():
    # Preserve exact zero at the nonsmooth query on the vertical axis.
    def oracle(y):
        s, n = y
        base = abs(n - abs(s))
        if s > 0 and min(n-s, n+s) > s/10 and 3*s/10 > base:
            return 3*s/10, "spike", [Fraction(3, 10), Fraction(0)]
        assert s == 0 and n >= 0
        return n, "vertical", [Fraction(0), Fraction(1)]

    t = Fraction(1, 10**8)
    trace, accepted, winner = bundle([t, 6*t/5], oracle, 4, 2)
    assert accepted == [0, 1] and winner == 0
    assert trace[2][1] == 0 and trace[1][1] == 4*trace[0][1]
    return {"t": str(t), "accepted": accepted, "values_over_t": [str(row[1]/t) for row in trace],
            "winner": winner}


if __name__ == "__main__":
    print(json.dumps({
        "python": platform.python_version(), "decimal_precision": getcontext().prec,
        "C9_params": {"kappa": "2.5", "q": "1.05", "lambda": ".2", "tau": "1.1"},
        "C9": [triangular(d, m) for d in [2, 4, 7] for m in [18, 30]],
        "C10": [curved(m) for m in [6, 12, 24]],
        "critical": [critical(k) for k in [5, 12, 23]],
        "corner": corner(),
    }, indent=2))
