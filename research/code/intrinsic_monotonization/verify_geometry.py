"""Exact identities for the constructor's candidate results. Requires SymPy, no data files."""
from functools import lru_cache
import sys

import sympy as sy


def check(expr):
    """Fail closed, including if symbolic simplification is inconclusive."""
    entries = list(expr) if isinstance(expr, sy.MatrixBase) else [expr]
    for entry in entries:
        delta = sy.trigsimp(sy.simplify(entry))
        if delta != 0:
            raise AssertionError(delta)


def strain(g, field, coords):
    jac = field.jacobian(coords)
    drift = sy.zeros(len(coords))
    for i, coord in enumerate(coords):
        drift += field[i] * g.diff(coord)
    return (drift + g * jac + jac.T * g) / 2


def sectional(g, coords):
    """Return coordinate-plane sectional curvature via Christoffel symbols."""
    inv = g.inv()
    indices = range(len(coords))

    @lru_cache(None)
    def christ(i, j, k):
        return sy.simplify(sum(inv[i, l] * (g[l, k].diff(coords[j]) + g[l, j].diff(coords[k])
                               - g[j, k].diff(coords[l])) for l in indices) / 2)

    def curvature(i, j):
        # g(R(partial_i, partial_j) partial_j, partial_i) divided by area squared
        value = 0
        for l in indices:
            value += g[i, l] * (
                christ(l, j, j).diff(coords[i]) - christ(l, i, j).diff(coords[j])
                + sum(christ(l, i, k) * christ(k, j, j)
                      - christ(l, j, k) * christ(k, i, j) for k in indices))
        return sy.simplify(value / (g[i, i] * g[j, j] - g[i, j]**2))
    return curvature


def polar_check():
    s, theta, phi, lam, kappa = sy.symbols("s theta phi lambda kappa", positive=True)
    coords = (s, theta, phi)
    rad = sy.Function("R")(s)
    p = rad.diff(s)
    w = sy.sinh(kappa * rad) / kappa
    wp = sy.cosh(kappa * rad)
    a = sy.Function("a")(*coords)
    scales = sy.diag(p, w, w * sy.sin(theta))
    g = scales**2
    vec = sy.Matrix([lam * s * a, 0, 0])
    h = lam * s * a * p
    value = scales.inv() * strain(g, vec, coords) * scales.inv()
    mixed = [h * a.diff(theta) / (2 * a * w), h * a.diff(phi) / (2 * a * w * sy.sin(theta))]
    expected = sy.diag(lam * a * (1 + s * a.diff(s) / a + s * p.diff(s) / p),
                       h * wp / w, h * wp / w)
    for i, entry in enumerate(mixed, 1):
        expected[0, i] = expected[i, 0] = entry
    check(value - expected)
    curvature = sectional(g, coords)
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        check(curvature(i, j) + kappa**2)
    print("PASS  outer polar strain with arbitrary a(s,theta,phi), all 3 coordinate curvatures")


def rotations_check():
    x, y, z, eta = sy.symbols("x y z eta", real=True)
    A = sy.Matrix([[-1, 2], [-2, 1]])
    P = sy.Matrix([[2, -1], [-1, 2]])
    T = sy.eye(3)
    T[0, 2] = 1
    mixed_A = T.inv() * sy.diag(A, 0) * T
    mixed_P = T.T * sy.diag(P, 1) * T
    for B, Q, coords in [(A, P, (x, y)), (mixed_A, mixed_P, (x, y, z))]:
        check(Q * B + B.T * Q)
        vec = sy.Matrix(coords)
        f = (B + eta * sy.eye(len(coords))) * vec
        q = vec.dot(Q * vec)
        g = (1 + q) * Q
        check(strain(g, f, coords) - eta * (1 + 2 * q) * Q)
        if len(coords) == 2:
            check(sectional(g, coords)(0, 1) + 2 / (1 + q)**3)
            u = B * vec
            check(vec.dot(u) - (u[0]**2 - u[1]**2) / 3)
    print("PASS  nonnormal 2D and mixed 3D strain, planar curvature and exact Weak Minty identity")


def hopf_check():
    r, t, k, omega = sy.symbols("r theta kappa omega", positive=True)
    rad = r / sy.sqrt(1 - r**2)
    p = rad.diff(r)
    w = sy.sinh(k * rad) / k
    vec = sy.Matrix([r * (1 - r**2), omega])
    g = sy.diag(p**2, w**2)
    check(vec[0] * p - rad)
    check(strain(g, vec, (r, t)) - sy.diag(p**2, w * rad * sy.cosh(k * rad)))
    check(sectional(g, (r, t))(0, 1) + k**2)
    A = sy.Function("A")(r**2)
    B = sy.Function("B")(r**2)
    basis = sy.diag(1, 1/r)
    euclidean = sy.diag(1, r**2)
    form = basis * strain(euclidean, sy.Matrix([r * A, B]), (r, t)) * basis
    check(form - sy.Matrix([[A + r * A.diff(r), r * B.diff(r) / 2],
                            [r * B.diff(r) / 2, A]]))
    print("PASS  Hopf disk radial speed, strain, curvature, and general planar radial-angular block")


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]} / SymPy {sy.__version__} / exact symbolic checks")
    polar_check()
    rotations_check()
    hopf_check()
