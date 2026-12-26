"""Exact SymPy checks for CF1 and CF3, no numerical sampling or extra inputs."""
import sys

import sympy as sp


def check(delta):
    for entry in list(delta) if isinstance(delta, sp.MatrixBase) else [delta]:
        reduced = sp.trigsimp(sp.cancel(sp.expand(entry)))
        if reduced != 0:
            raise AssertionError(reduced)


def strain(g, f, coords):
    jac = f.jacobian(coords)
    drift = sum((f[i] * g.diff(x) for i, x in enumerate(coords)), sp.zeros(len(coords)))
    return (drift + jac.T * g + g * jac) / 2


def cf1():
    s, t, eps = sp.symbols("s t epsilon", real=True)
    D, E = 1 + t**2, 1 + 2*t**2
    H = t * (1 + eps * sp.sin(s) / D)
    f = sp.Matrix([0, H])
    Hs = eps * t * sp.cos(s) / D
    Ht = 1 + eps * (1 - t**2) * sp.sin(s) / D**2
    check(strain(sp.eye(2), f, (s, t)).det() + Hs**2 / 4)
    check(f.jacobian((s, t)).subs(t, 0) - sp.diag(0, 1 + eps * sp.sin(s)))
    for W2, WWp, curvature in [
        (E/D, t/D**2, (6*t**4 + 2*t**2 - 1) / (D*E)**2),
        (sp.cosh(t)**2, sp.sinh(t)*sp.cosh(t), -1),
    ]:
        S = strain(sp.diag(W2, 1), f, (s, t))
        check(S - sp.Matrix([[H * WWp, Hs/2], [Hs/2, Ht]]))
        check(S.det() - H * WWp * Ht + Hs**2 / 4)
        # K = -W''/W, evaluated from the metric coefficient W^2 without square roots.
        K = -W2.diff(t, 2) / (2*W2) + W2.diff(t)**2 / (4*W2**2)
        check(K - curvature)
    e = sp.Symbol("e", nonnegative=True)
    check((1-e)**2 - e**2/4 - (1-3*e/2)*(1-e/2))
    print("PASS CF1  two strains and determinants, K1 and K2, zero-line spectrum")


def cf3():
    r, theta, z, eps = sp.symbols("r theta z epsilon", real=True)
    f = r**2 / (1 + r**2)
    D = 1 + z**2
    H = z * (1 + eps*f/D)
    base = sp.diag(1, sp.sinh(r)**2)
    g = sp.diag(sp.cosh(z)**2 * base, 1)
    coords = (r, theta, z)
    check(strain(g, sp.Matrix([0, 1, 0]), coords))
    expected = sp.diag(H*sp.sinh(z)*sp.cosh(z)*base,
                       1 + eps*f*(1-z**2)/D**2)
    expected[0, 2] = expected[2, 0] = eps*z*f.diff(r)/(2*D)
    check(strain(g, sp.Matrix([0, 1, H]), coords) - expected)
    # For r >= 0 the displayed sum of squares gives 0 <= f'(r) <= 1.
    check(f.diff(r) - 2*r/(1+r**2)**2)
    check((1-f.diff(r))*(1+r**2)**2 - ((r-1)**2 + r**2 + r**4))
    # This determinant is at least 7/16 for 0 <= eps <= 1/2.
    half = sp.Rational(1, 2)
    check(1-eps-eps**2/4 - sp.Rational(7, 16) - (half-eps)*(1+(half+eps)/4))
    check(H.diff(z).subs(z, 0) - (1 + eps*f))
    print("PASS CF3  Killing rotation, warped strain, gradient bound, transverse rate")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]} / SymPy {sp.__version__} / exact identities")
    cf1()
    cf3()
