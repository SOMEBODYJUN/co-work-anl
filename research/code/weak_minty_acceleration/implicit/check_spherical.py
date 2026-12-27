"""Check finite bounded-step spherical-chain examples from translator.md III.

The analytic proof covers all inputs and dimensions.  This program tests the
piecewise-linear angle version, in the standard basis, using float64 arithmetic.
Run from the repository root with Python 3 and NumPy.  No files are written.
"""

from __future__ import annotations

import math
import platform

import numpy as np

L, R, CAP = 1.7, 1.25, 1.6
SEED, SAMPLES = 20261226, 512
ATOL = 2.0e-13
FD_ATOL = 1.0e-8


class Chain:
    """N calls at lambda=CAP, with h in {0,1} extra output coordinates."""

    def __init__(self, n: int, h: int):
        self.m = n + h
        c = math.pi / (2 * L)
        self.budget = n * CAP**2
        self.delta = R / math.sqrt((math.sqrt(self.budget) + c * math.sqrt(n)) ** 2 + h * c**2)
        self.a = self.delta * np.r_[np.full(n, CAP), np.zeros(h)]
        self.width = c * self.delta
        self.b = self.a + self.width

    def angle(self, j: int, r: float) -> tuple[float, float, float]:
        """Return sine, cosine, and slope. At knots only the values are used."""
        if r <= self.a[j]:
            return 0.0, 1.0, 0.0
        if r >= self.b[j]:
            return 1.0, 0.0, 0.0
        theta = (r - self.a[j]) * L / self.delta
        return math.sin(theta), math.cos(theta), L / self.delta

    def field(self, x: np.ndarray) -> np.ndarray:
        # Evaluate the entire field without relying on any revealed prefix.
        q = np.clip((x - self.a) * L / self.delta, 0.0, math.pi / 2)
        sine = np.where(x <= self.a, 0.0, np.sin(q))
        cosine = np.where(x >= self.b, 0.0, np.cos(q))
        return -self.delta * cosine * np.r_[1.0, np.cumprod(sine[:-1])]

    def jacobian(self, x: np.ndarray) -> np.ndarray:
        # Differentiate the running product directly (no division by sine).
        prefix, grad = 1.0, np.zeros(self.m)
        rows = np.empty((self.m, self.m))
        for j, r in enumerate(x):
            sine, cosine, slope = self.angle(j, r)
            rows[j] = cosine * grad
            rows[j, j] -= prefix * sine * slope
            grad *= sine
            grad[j] += prefix * cosine * slope
            prefix *= sine
        return -self.delta * rows

    def resolvent(self, p: np.ndarray, lam: float) -> np.ndarray:
        """Solve every scalar equation, including coordinates after the query."""
        y = np.empty_like(p)
        prefix = 1.0
        for j, rhs in enumerate(p):
            coeff = lam * self.delta * prefix
            lo, hi = rhs, rhs + coeff
            # The root lies in [rhs, rhs + coeff]. Treat flat pieces exactly.
            if hi <= self.a[j]:
                y[j] = hi
            elif coeff == 0.0 or lo >= self.b[j]:
                y[j] = lo
            else:
                for _ in range(64):
                    mid = (lo + hi) / 2
                    if mid == lo or mid == hi:
                        break
                    _, cosine, _ = self.angle(j, mid)
                    if mid - coeff * cosine < rhs:
                        lo = mid
                    else:
                        hi = mid
                y[j] = (lo + hi) / 2
            prefix *= self.angle(j, y[j])[0]
        return y


def check(n: int, h: int, rng: np.random.Generator) -> tuple[float, ...]:
    model = Chain(n, h)
    m, a, b, width = model.m, model.a, model.b, model.width
    norm = np.linalg.norm
    assert norm(model.field(b)) <= ATOL
    radius_err = abs(norm(b) - R)
    eq_err = residual_err = tail = budget_used = 0.0
    test_points = [b]
    for i in range(n):
        # The previous responses span the first i coordinate axes.
        p = np.zeros(m)
        p[:i] = a[:i] + width * rng.uniform(0.08, 0.72, i)
        y = model.resolvent(p, CAP)
        f = model.field(y)
        assert abs(f[i]) > ATOL  # a new coordinate is actually exposed
        tail = max(tail, norm(f[i + 1:]), norm(y[i + 1:]))
        eq_err = max(eq_err, norm(y + CAP * f - p))
        residual_err = max(residual_err, abs(norm(f) - model.delta))
        budget_used += CAP**2
        test_points.extend([p, y])
    if h:
        output = np.r_[a[:n] + width * rng.uniform(0.08, 0.72, n), 0.0]
        residual_err = max(residual_err, abs(norm(model.field(output)) - model.delta))
        test_points.append(output)
    budget_err = abs(budget_used - model.budget)
    jac_max = fd_err = 0.0
    step = width * 1.0e-5
    eye = np.eye(m)
    for _ in range(SAMPLES):
        x = a + width * rng.uniform(-0.4, 1.4, m)
        test_points.append(x)
        assert np.all(x != a) and np.all(x != b)
        jac = model.jacobian(x)
        jac_max = max(jac_max, norm(jac, ord=2))
        # Do not use a finite-difference interval that straddles a knot.
        if np.min(np.minimum(abs(x - a), abs(x - b))) > 2 * step:
            fd = np.column_stack([
                (model.field(x + step * e) - model.field(x - step * e)) / (2 * step)
                for e in eye
            ])
            fd_err = max(fd_err, norm(jac - fd, ord=2))
    anchor_min = min(float(model.field(x) @ (x - b)) for x in test_points)
    assert max(radius_err, budget_err, eq_err, residual_err, tail) <= ATOL
    assert anchor_min >= -ATOL and jac_max <= L + ATOL and fd_err < FD_ATOL
    return (model.delta, eq_err, residual_err, tail, radius_err, budget_err,
            anchor_min, jac_max, fd_err)


def main() -> None:
    print(f"Python {platform.python_version()}, NumPy {np.__version__}, float64")
    print(f"L={L} R={R} cap={CAP} seed={SEED} samples/case={SAMPLES}")
    print("N h delta eq_err residual_err tail radius_err budget_err min_inner max_J fd_err")
    rng = np.random.default_rng(SEED)
    for n in range(2, 6):
        for h in (0, 1):
            values = check(n, h, rng)
            print(n, h, *(f"{v:.6e}" for v in values))
    print(f"PASS, atol={ATOL:g}, fd_atol={FD_ATOL:g} (finite checks only)")


if __name__ == "__main__":
    main()
