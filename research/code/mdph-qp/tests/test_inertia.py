"""以小矩阵的显式零空间、原始目标和原始 KKT 检验稀疏提升。"""

import numpy as np
import pytest
from scipy.linalg import null_space

from mdph_qp.inertia import EqualityInertia


@pytest.mark.parametrize("r,m,k", [(3, 4, 5), (1, 0, 2), (0, 2, 0), (0, 0, 0)])
def test_lift_identity_and_dual_map(r, m, k):
    rng = np.random.default_rng(22)
    n = 20
    d = rng.uniform(0.5, 2, n)
    E = rng.normal(size=(m, n))
    F = rng.normal(size=(n, k))
    # 制造很大的法向分量，叠加非零小切向分量。
    U = E.T @ rng.normal(size=(m, r)) + rng.normal(size=(n, r)) * 0.02
    x, q = rng.normal(size=(2, n))
    b = E @ x
    p = EqualityInertia(d, F, U, E)
    assert p.route == "convex"
    if r and m:
        assert p.full_max > 1 and 0 < p.tangent_max < 1
    data, offset = p.lift(q, b, x - 1, x + 1)
    t = p.V.T @ x
    s = x - p.R @ t
    v = np.r_[x, s, F.T @ s, t]
    ax = data["A"] @ v
    assert np.all(ax >= data["l"] - 1e-11) and np.all(ax <= data["u"] + 1e-11)
    assert np.linalg.eigvalsh(data["P"].toarray())[0] >= -1e-12
    P = np.diag(d) + F @ F.T - U @ U.T
    np.testing.assert_allclose(p.matvec(x), P @ x, atol=1e-11)
    actual = 0.5 * v @ (data["P"] @ v) + data["q"] @ v + offset
    np.testing.assert_allclose(actual, 0.5 * x @ P @ x + q @ x, atol=1e-11)
    eta = rng.normal(size=m)
    z = rng.normal(size=n)
    _, eta_orig, z_orig = p.recover(v, np.r_[eta, z, np.zeros(n + k + r)])
    lhs = P @ x + q + E.T @ eta_orig + z_orig
    rhs = d * x + F @ (F.T @ x) - p.V @ (p.V.T @ x) + data["q"][:n] + E.T @ eta + z
    np.testing.assert_allclose(lhs, rhs, atol=1e-11)


@pytest.mark.parametrize("magnitude", [0.2, 2.5])
def test_tangent_sign_matches_dense_nullspace(magnitude):
    rng = np.random.default_rng(34)
    n = 24
    d = rng.uniform(1, 2, n)
    E = rng.normal(size=(4, n))
    F = rng.normal(size=(n, 3))
    U = rng.normal(size=(n, 5)) * magnitude / np.sqrt(n)
    p = EqualityInertia(d, F, U, E)
    P = np.diag(d) + F @ F.T - U @ U.T
    Z = null_space(E)
    smallest = np.linalg.eigvalsh(Z.T @ P @ Z)[0]
    if magnitude < 1:
        assert smallest > 0 and p.route == "convex" and p.direction is None
    else:
        assert smallest < 0 and p.route == "tangent_negative"
        w = p.direction
        np.testing.assert_allclose(E @ w, 0, atol=1e-12)
        assert w @ P @ w < -0.1
        with pytest.raises(ValueError):
            p.lift(np.zeros(n), np.ones(4), np.zeros(n), np.ones(n))


def test_boundary_and_redundant_equalities():
    d = np.ones(3)
    F = np.empty((3, 0))
    U = np.eye(3, 1)
    E = np.eye(3)[1:]
    p = EqualityInertia(d, F, U, E)
    assert p.route == "uncertain"
    with pytest.raises(ValueError):
        p.lift(d, np.zeros(2), -d, d)
    with pytest.raises(ValueError):
        EqualityInertia(d, F, U, np.vstack((E, E[0])))
    with pytest.raises(ValueError):
        EqualityInertia(-d, F, U, E)
    with pytest.raises(ValueError):
        EqualityInertia(d, F, U, E * np.nan)


def test_large_sparse_and_recovered_kkt():
    osqp = pytest.importorskip("osqp")
    n = 1000
    rng = np.random.default_rng(81)
    E = np.ones((1, n))
    F = rng.normal(size=(n, 4)) / np.sqrt(n)
    U = (1.1 + 0.2 * rng.normal(size=(n, 1))) / np.sqrt(n)
    p = EqualityInertia(np.ones(n), F, U, E)
    assert p.full_max > 1 > p.tangent_max
    q = rng.normal(size=n) / n
    lo, hi = np.zeros(n), np.full(n, 3 / n)
    data, offset = p.lift(q, [1], lo, hi)
    assert data["A"].nnz + data["P"].nnz < 15 * n
    solver = osqp.OSQP()
    solver.setup(**data, eps_abs=1e-10, eps_rel=1e-10, polishing=True, verbose=False)
    sol = solver.solve(raise_error=False)
    assert sol.info.status == "solved"
    x, eta, z = p.recover(sol.x, sol.y)
    np.testing.assert_allclose(E @ x, [1], atol=1e-8, rtol=0)
    np.testing.assert_allclose(x, np.clip(x + z, lo, hi), atol=1e-8)
    np.testing.assert_allclose(p.matvec(x) + q + E.T @ eta + z, 0, atol=1e-8)
    np.testing.assert_allclose(0.5 * x @ p.matvec(x) + q @ x, sol.info.obj_val + offset,
                               atol=1e-10, rtol=0)
