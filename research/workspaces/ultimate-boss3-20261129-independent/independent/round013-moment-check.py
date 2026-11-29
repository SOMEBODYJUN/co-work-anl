"""Exact series checks for round013. Run with Python 3 and SymPy."""
from fractions import Fraction as Q
from math import comb, factorial

import sympy as sp


class Series:
    """Truncated rational power series, stored as coefficient lists."""

    def __init__(self, limit):
        self.limit = limit

    def make(self, coeff=()):
        ans = [Q(0)] * (self.limit + 1)
        for i, c in enumerate(coeff):
            if i > self.limit:
                break
            ans[i] = Q(c)
        return ans

    def add(self, x, y, scale=1):
        return [a + scale * b for a, b in zip(x, y)]

    def product(self, x, y):
        ans = self.make()
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y[: self.limit + 1 - i]):
                    if b:
                        ans[i + j] += a * b
        return ans

    def power(self, x, n):
        ans = self.make([1])
        for _ in range(n):
            ans = self.product(ans, x)
        return ans

    def inverse(self, x):
        ans = self.make([1 / x[0]])
        for j in range(1, self.limit + 1):
            ans[j] = -sum(x[i] * ans[j - i] for i in range(1, j + 1)) / x[0]
        return ans

    def derivative(self, x):
        return self.make(i * x[i] for i in range(1, self.limit + 1))

    def integral(self, x):
        return self.make([0] + [c / (i + 1) for i, c in enumerate(x)])

    def compose(self, x, y):
        assert y[0] == 0
        ans = self.make()
        for c in reversed(x):
            ans = self.product(ans, y)
            ans[0] += c
        return ans

    def moment(self, a, r, x):
        ans = self.make()
        for j in range(r + 1):
            primitive = self.integral(self.product(self.power(a, j), x))
            term = self.product(self.power(a, r - j), primitive)
            ans = self.add(ans, term, (-1) ** j * comb(r, j))
        return ans


def curved(k, qmax):
    degree = qmax * k
    # Intermediate derivatives of a product need up to qmax extra coefficients.
    s = Series(degree + qmax + 1)
    a, c = s.make([0, 2, 3, -1]), s.make([0, 3, -2, 1])
    h = s.make([0] * k + [5, 7, -11, 13])
    f, g = s.derivative(a), s.derivative(c)
    fi, gi = s.inverse(f), s.inverse(g)
    projected = s.add(a, s.product(h, gi), -1)
    param = s.make([0, 1])
    for j in range(2, degree + 1):
        param[j] = (a[j] - s.compose(projected, param)[j]) / projected[1]
    direct = s.product(f, s.add(s.compose(c, param), c, -1))
    total = s.make()
    for ell in range(1, qmax + 1):
        term = s.product(s.power(h, ell), s.product(s.power(gi, ell - 1), fi))
        for _ in range(ell - 1):
            term = s.product(fi, s.derivative(term))
        term = [x / factorial(ell) for x in s.product(f, term)]
        if ell >= 2:
            val = s.moment(a, ell - 2, s.add(direct, total, -1))[ell * k]
            expected = Q(factorial(ell - 2), factorial(ell)) * h[k] ** ell / (f[0] * g[0] ** (ell - 1))
            assert val == expected, (k, ell, val, expected)
        total = s.add(total, term)
    through = (qmax + 1) * (k - 1)
    assert direct[: through + 1] == total[: through + 1]
    print(f'curved k={k}, critical q=2..{qmax}, overlap through degree {through}: OK')


def stress():
    u, alpha, mu, gamma, constant = sp.symbols('u alpha mu gamma constant')
    b = alpha * u**2 + mu * u + gamma
    c = constant + 4 * mu * gamma / u + 2 * gamma**2 / u**2
    fourth = sp.expand(5 * (b**3 / u**4 - b * c / u**2))
    assert sp.expand(fourth.coeff(u, -1) - 5 * mu * (2 * alpha * gamma + mu**2 - constant)) == 0
    target = 2 * alpha * gamma + mu**2
    c = c.subs(constant, target)
    fourth = sp.expand(fourth.subs(constant, target))
    df = -sum(term for term in sp.Add.make_args(fourth) if term.as_powers_dict().get(u, 0) <= -2)
    fifth = sp.expand(-14 * b**4 / u**6 + 21 * b**2 * c / u**4 - 3 * c**2 / u**2 - 6 * b * df / u**2)
    expected = [-14 * alpha * mu**3, 4 * mu**2 * (3 * alpha * gamma + mu**2), -14 * mu**3 * gamma]
    assert all(sp.expand(fifth.coeff(u, -i) - x) == 0 for i, x in enumerate(expected, 1))
    print('square-square fifth, exponents -1,-2,-3:', [sp.factor(x) for x in expected])


def lower_moment_and_weights():
    qmax = 8
    series = Series(2 * qmax + qmax + 2)
    a = series.make([0, 2])
    h = series.make([0, 0, 5, 7, -11, 13])
    f, g = Q(2), Q(3)
    total = series.make()
    for ell in range(1, qmax + 1):
        term = series.power(h, ell)
        for _ in range(ell - 1):
            term = series.derivative(term)
        factor = 1 / (factorial(ell) * (f * g) ** (ell - 1))
        term = [factor * x for x in term]
        if ell >= 3:
            tail = series.add(previous, term)
            r = ell - 3
            value = series.moment(a, r, tail)[2 * ell - 1]
            expected = (Q(factorial(r), factorial(ell - 2)) * h[2] ** (ell - 2) * h[3] / (f * g ** (ell - 2))
                        + Q(2 * ell * factorial(r), factorial(ell)) * h[2] ** ell / (f**2 * g ** (ell - 1)))
            assert value == expected
        total = series.add(total, term)
        previous = term
    z, g, m, b0, c = sp.symbols('z g m b0 c')
    b = z * m + b0
    cf = 2 * b0**2 / (z * g) + c
    fourth = 5 * b**3 / (z**2 * g**2) - 5 * b * cf / (z * g)
    regular_g = z * m**3 / g**2 + 3 * m**2 * b0 / g**2 - m * c / g
    singular = (m * b0**2 / g**2 - b0 * c / g) / z - b0**3 / (z**2 * g**2)
    assert sp.simplify(fourth - 5 * (regular_g + singular)) == 0

    def size(weight, cutoff):
        return sum(cutoff - weight * i for i in range((cutoff - 1) // weight + 1))

    for d in range(6, 101):
        for s in range(1, d // 6 + 1):
            weight = d - 2 * s
            cutoff = 4 * d - 3 * s
            halves = [cutoff // 2, (cutoff + 1) // 2]
            bound = sum(size(weight, half) for half in halves)
            assert bound == 6 * d + 3 * s < 8 * d
            if 7 * s <= d:
                cutoff = 5 * d - 4 * s
                halves = [cutoff // 2, (cutoff + 1) // 2]
                bound = sum(size(weight, half) for half in halves)
                assert bound == 9 * d + max(0, 8 * s - d)
    print('quadratic lower moment q=3..8, quartic forced weight and integer bounds through d=100: OK')


if __name__ == '__main__':
    for k, q in [(2, 6), (3, 5), (4, 4)]:
        curved(k, q)
    stress()
    lower_moment_and_weights()
