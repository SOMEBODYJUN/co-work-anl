"""Deterministic floating-point regression for the joint Hessenberg lower bound.

For a state v, Dv = b*x and Yv = b*Tx are bidiagonal maps.  Testing the
symmetric-part bound via D' and Y' avoids building an N by N dense matrix.
The positive-definiteness bisection is numerical, not a rigorous certificate.
"""
from __future__ import annotations

import math
import platform
from fractions import Fraction

import numpy as np
import scipy
import scipy.linalg as la
from scipy.sparse import diags


def sweep(x, a, b):
    t = np.empty_like(x)
    v = np.empty_like(x)
    v[-1] = x[-1]
    for j in range(x.size - 2, -1, -1):
        v[j] = b * x[j] + a * v[j + 1]
        t[j + 1] = a * x[j] - b * v[j + 1]
    t[0] = -v[0]
    return t, v


def lower_bands(matrix):
    bands = np.zeros((3, matrix.shape[0]))
    for j in range(min(3, matrix.shape[0])):
        bands[j, :matrix.shape[0]-j] = matrix.diagonal(-j)
    return bands


def check(delta, n):
    d = n + 1
    tau = 1.0 - delta
    b = math.sqrt(delta / 2)
    a = math.sqrt(1 - delta / 2)
    D = diags((np.r_[np.ones(d - 1), b], -a), (0, 1), shape=(d, d), format="csr")
    Y = diags((np.r_[-b, -np.ones(d - 1)], a), (0, -1), shape=(d, d), format="csr")
    norm = D.T @ D
    ortho = float(abs(norm - Y.T @ Y).sum(axis=1).max())
    assert ortho <= 2e-14
    # For every vector, x'Tx <= h*x'x iff h*D'D - sym(D'Y) is PSD.
    trend = lower_bands(norm)
    cross = lower_bands((D.T @ Y + Y.T @ D) * 0.5)
    lo, hi = -1.0, 1.0
    for _ in range(47):
        h = 0.5 * (lo + hi)
        try:
            la.cholesky_banded(h * trend - cross, lower=True)
        except la.LinAlgError:
            lo = h
        else:
            hi = h
    margin = tau - hi
    assert margin >= -2e-9
    z = np.r_[b * a ** np.arange(n), a ** n]
    tz, _ = sweep(z, a, b)
    tz[0] += 1
    projected = z.copy()
    projected[-1] = 0
    tx, _ = sweep(projected, a, b)
    tx[0] += 1
    theory = (1.0 - delta / 2) ** n
    value = float(tx @ tx)
    root_error = max(abs(z @ z - 1), np.linalg.norm(tz))
    tail_error = max(abs(value - theory), abs(z[-1]**2 - theory))
    assert max(root_error, tail_error) <= 2e-11
    # Fixed probe, independent of the chosen root or minimizer in the prefix.
    x = np.sin(np.arange(1, d + 1) * 0.374)
    t, v = sweep(x, a, b)
    energy = b*b * (x @ x + v @ v) + b*(1-b) * (v[0]**2 + v[-1]**2)
    assert abs(b * ((x - t) @ v) - energy) <= 1e-12 * (x @ x)
    assert max(np.linalg.norm(D @ v - b*x), np.linalg.norm(Y @ v - b*t)) <= 1e-11
    assert abs(t @ t - x @ x) <= 1e-11 * (x @ x)
    if d <= 101:
        eye = np.eye(d)
        T = np.column_stack([sweep(e, a, b)[0] for e in eye])
        assert np.linalg.norm(T.T @ T - eye, np.inf) <= 1e-12
        assert not np.any(np.tril(T, -2))
        assert abs(la.eigvalsh((T + T.T) / 2)[-1] - hi) <= 1e-11
    print(f"{delta:7.3f} {n:5d} {n*delta:5.1f} {ortho:9.2e} {margin:10.3e} "
          f"{root_error:10.2e} {tail_error:10.2e} {value:13.10f} {theory:13.10f}")


if __name__ == "__main__":
    print(f"Python {platform.python_version()} NumPy {np.__version__} SciPy {scipy.__version__}")
    print("delta       N   N*δ  orth_err  WM_margin   root_err   tail_err    projection        theory")
    for denominator in (1, 10, 100, 1000):
        for goal in (Fraction(1, 10), 1, 10):
            n = goal * denominator
            if n >= 1:
                check(1 / denominator, int(n))
