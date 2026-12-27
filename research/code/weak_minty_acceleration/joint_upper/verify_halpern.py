"""Symbolic identities and deterministic finite checks of the prior two-center bound.

Python 3.12, SymPy 1.14 and NumPy 2.3.5. No numerical verification of the
universal guarantee is claimed. The oracle counter includes every endpoint.
"""
from math import ceil, sqrt

import numpy as np
import sympy as sp


def exact_identities():
    j, h, v, vp, w, b, y, f, u, delta = sp.symbols("j h v vp w b y f u delta")

    def energy(i, g, q):
        return i * (g + q)**2 / 2 + g * (g + q)

    hp = -(j + 1) * v / (j + 2)
    assert sp.cancel((j + 2) * energy(j + 1, hp, vp) - (j + 1) * energy(j, h, v)
                     - (j + 1) * (j + 2) * ((vp - v)**2 - (hp - h)**2) / 2) == 0
    r = y - w + b / 2 + v
    s = u - (w + 2 * y) / 3 + f
    assert sp.expand(v * (w - y) - (1 - delta) * v**2 - (
        delta * v**2 + b**2 / 8 - 2 * v * r / 3 + b * r / 6 - r**2 / 6
        + ((y - w)**2 - (v - b)**2) / 6)) == 0
    assert sp.expand(f * (w - u) - (1 - delta) * f**2 - (
        delta * f**2 + b**2 / 6 + v**2 / 3 - (y - w)**2 / 9 - s**2 / 2
        - 2 * f * r / 3 + ((u - w)**2 - (f - b)**2) / 6
        + ((u - y)**2 - (f - v)**2) / 3)) == 0
    print("exact scalar remainders: energy=0 moderate=0 large=0")


def norm(x):
    return np.linalg.norm(x)


def run(label, delta, field, x0, root, blocks=8):
    t = delta ** 0.25
    k = ceil(2 + 32 / sqrt(delta))
    calls = 0
    second = 0
    initial = norm(x0 - root)**2
    # Include floating point roundoff at the scale of the block inputs.
    tol = 2e-10
    w = x0
    best = np.inf

    def read(x):
        nonlocal calls, best
        v = field(x)
        calls += 1
        best = min(best, norm(v)**2)
        return v

    def solve(c):
        y = c
        for j in range(k):
            y = c - (j + 1) / (j + 2) * read(y)
        v = read(y)
        assert norm(y - c + v) <= 2 * norm(v) / (k + 2) + tol * (1 + norm(c))
        return y, v

    for _ in range(blocks):
        before = calls
        b = read(w)
        y, v = solve(w - b / 2)
        if t * norm(v) > norm(b):
            y, v = solve((w + 2 * y) / 3)
            second += 1
        assert norm(v) > 0
        depth = np.dot(v, w - y) / norm(v) - (1 - delta) * norm(v)
        assert depth >= t * norm(b) / 16 - tol * (1 + norm(v))
        wplus = w - depth * v / norm(v)
        drop = norm(w - root)**2 - norm(wplus - root)**2
        assert drop >= sqrt(delta) * norm(b)**2 / 256 - tol
        assert calls - before in (k + 2, 2 * k + 3)
        w = wplus
    assert calls == (k + 2) * blocks + (k + 1) * second
    assert best <= 256 * initial / (sqrt(delta) * blocks) + tol
    print(f"{label:10}  {round(1 / delta):5}   {k:4}    {second:2}    {calls:5}   {best:.6e}")


def saturation_chain(x):
    gap = (1 / sqrt(len(x))) / 2
    widths = np.r_[gap, np.clip(x[:-1], 0, gap)]
    return np.clip(x - 2 * gap, -widths, widths)


def rotation(tau, r):
    re, im = -tau * r**2, r * sqrt(1 - (tau * r)**2)
    matrix = np.array([[re, -im], [im, re]])
    return lambda x: matrix @ x


if __name__ == "__main__":
    exact_identities()
    print("field         1/delta    K   second   calls    best squared")
    for margin in (1.0, 1 / 16, 1 / 256, 1 / 4096):
        for radius in (1.0, 0.25):
            run(f"rot{radius}", margin, rotation(1 - margin, radius),
                np.array([1., 0.]), np.zeros(2))
        run("clip-chain", margin, saturation_chain, np.zeros(16), np.full(16, 1 / 4))
