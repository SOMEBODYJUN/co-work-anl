"""对照直接求解，覆盖局部耦合、原始与缩放后的组合模型。"""

import numpy as np
import pytest
from scipy import sparse

from benchmarks.portfolio import build
from mdph_qp.bordered import BorderedSystem
from mdph_qp.scaling import ruiz


@pytest.mark.parametrize("rounds", [0, 6])
def test_portfolio(rounds):
    model = build(n=80, k=7, seed=83)
    P, A, *_ = ruiz(model.P, model.A, model.q, rounds)
    rho = np.where(model.l == model.u, 100., .1)
    sigma = 1e-6
    system = BorderedSystem(P, A, rho, sigma)
    assert system.width == 7 + 10 + 3 + 2
    rhs = np.random.default_rng(97).standard_normal((A.shape[1], 3))
    x = system.solve(rhs)
    check = P @ x + sigma * x + A.T @ (rho[:, None] * (A @ x))
    np.testing.assert_allclose(check, rhs, atol=1e-9, rtol=1e-9)
    np.testing.assert_allclose(system.solve(rhs[:, 1]), x[:, 1], atol=1e-10, rtol=1e-10)


@pytest.mark.parametrize("global_rows", [0, 1, 4])
def test_nondiagonal_local_terms(global_rows):
    rng = np.random.default_rng(61)
    n = 21
    P = sparse.diags([np.ones(n-1), 2*np.ones(n), np.ones(n-1)], [-1, 0, 1])
    A = np.vstack((np.eye(n) + np.eye(n, k=1), rng.normal(size=(global_rows, n))))
    rho = rng.uniform(.1, 2., size=A.shape[0])
    rho[1] = 0
    rhs = rng.normal(size=n)
    system = BorderedSystem(P, A, rho, .01)
    assert system.width == global_rows
    H = P.toarray() + .01 * np.eye(n) + A.T @ (rho[:, None] * A)
    np.testing.assert_allclose(system.solve(rhs), np.linalg.solve(H, rhs),
                               atol=1e-10, rtol=1e-10)


def test_empty_constraints_and_diagonal_base():
    system = BorderedSystem(np.eye(3), sparse.csr_matrix((0, 3)), [], .5)
    assert system.width == 0
    np.testing.assert_allclose(system.solve([1., 2., 3.]), np.array([1., 2., 3.])/1.5)
    for rhs in (0, np.zeros((2, 1)), [np.inf, 2., 3.]):
        with pytest.raises(ValueError):
            system.solve(rhs)


def test_dimensions_and_allocation_guard(monkeypatch):
    p, a = np.eye(3), np.ones((2, 3))
    for invalid in [
        (p, a, [1], .1), (p, a, [1, -1], .1), (p, a, [1, 1], 0.),
        (p[:2], a, [1, 1], .1), (p, a[:, :2], [1, 1], .1),
        (np.triu(np.ones_like(p)), a, [1, 1], .1), (p, a * np.nan, [1, 1], .1),
        (p, a * 1j, [1, 1], .1),
    ]:
        with pytest.raises(ValueError):
            BorderedSystem(*invalid)
    monkeypatch.setattr(BorderedSystem, "MAX_DENSE_BYTES", 8)
    with pytest.raises(ValueError, match="sparse KKT"):
        BorderedSystem(p, a, [1, 1], .1)


def test_bordered_solver_matches_augmented_kkt():
    pytest.importorskip("qdldl")
    from mdph_qp import Solver

    p = build(n=30, k=7, seed=42)
    results = []
    for backend in ("bordered", "qdldl"):
        solver = Solver().setup(p.P, p.q, p.A, p.l, p.u, backend=backend,
                                assume_psd=True, policy="fixed", max_iter=500)
        result = solver.solve()
        assert result.info.status == "solved"
        results.append(result)
    np.testing.assert_allclose(results[0].x, results[1].x, rtol=1e-7, atol=1e-7)
    np.testing.assert_allclose(results[0].info.obj_val, results[1].info.obj_val,
                               rtol=1e-8, atol=1e-8)
