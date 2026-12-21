"""Check the native adapters against known KKT points, independent of any solver."""

import numpy as np
import pytest
from scipy import sparse

from benchmarks.external import make


@pytest.fixture(params=("osqp", "clarabel", "scs", "highs"))
def name(request):
    pytest.importorskip("highspy" if request.param == "highs" else request.param)
    return request.param


def test_mixed_rows_and_vector_updates(name):
    # Non-diagonal Hessian, a free row, an equality, two half-lines,
    # both sides of a box, and an inactive box. The first variable is negative.
    P = sparse.diags([1.0, 4.0, 1.0], [-1, 0, 1], shape=(6, 6), format="csc")
    A = sparse.csc_matrix([
        [1, 1, 1, 1, 1, 1],
        [1, 1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0],
    ], dtype=float)
    l = np.array([-np.inf, 0, 1, -np.inf, -2, -3, -4])
    u = np.array([np.inf, 0, np.inf, 2, 2, 3, 4])
    x = np.array([-1, 1, 1, 2, -2, 3.0])
    y = np.array([0, -0.2, -1, 2, -3, 4, 0])
    q = -(P @ x + A.T @ y)
    adapter = make(name, P, q, A, l, u, 1e-8, 10000)
    native = adapter.solver
    first = adapter.solve()
    assert isinstance(first["status"], str)
    assert isinstance(first["iterations"], int) and first["iterations"] >= 0

    delta = np.linspace(0.1, 0.6, len(x))
    next_q = -(P @ (x + delta) + A.T @ (2 * y))
    adapter.update(next_q, l + A @ delta, u + A @ delta)
    second = adapter.solve()
    assert adapter.solver is native
    assert "rebuild" not in adapter.reuse
    np.testing.assert_allclose(first["x"], x, atol=2e-6)
    np.testing.assert_allclose(first["y"], y, atol=2e-6)
    np.testing.assert_allclose(second["x"], x + delta, atol=2e-6)
    np.testing.assert_allclose(second["y"], 2 * y, atol=2e-6)


def test_row_type_changes_and_free_rows(name):
    A = P = sparse.eye(2, format="csc")
    q = np.array([-2.0, -3.0])
    inf = np.inf
    adapter = make(name, P, q, A, [-inf, -inf], [1, inf], 1e-8, 10000)
    np.testing.assert_allclose(adapter.solve()["x"], [1, 3], atol=2e-6)
    # Same cone dimensions but a different active row.
    adapter.update(q, [-inf, -inf], [inf, 1])
    if name in ("scs", "clarabel"):
        assert "rebuild" in adapter.reuse
    np.testing.assert_allclose(adapter.solve()["y"], [0, 2], atol=2e-6)
    adapter.update(q, [-inf, -inf], [inf, inf])
    free = adapter.solve()
    np.testing.assert_allclose(free["x"], -q, atol=2e-6)
    np.testing.assert_allclose(free["y"], [0, 0], atol=2e-6)
    adapter.update(q, [1, 0], [1, 0])
    np.testing.assert_allclose(adapter.solve()["y"], [1, 3], atol=2e-6)


def test_infeasibility_certificates_are_not_solutions(name):
    A = sparse.csc_matrix([[1.0], [1.0]])
    adapter = make(name, sparse.eye(1), [0], A, [1, -np.inf], [np.inf, 0], 1e-7, 10000)
    result = adapter.solve()
    assert "infeasible" in result["status"].lower()
    assert result["x"] is None and result["y"] is None


def test_unbounded_then_bounded_linear_problem(name):
    P = sparse.csc_matrix((1, 1))
    A = sparse.eye(1, format="csc")
    adapter = make(name, P, [-1], A, [-np.inf], [np.inf], 1e-7, 10000)
    result = adapter.solve()
    assert result["x"] is None and result["y"] is None
    adapter.update([-1], [0], [2])
    solution = adapter.solve()
    np.testing.assert_allclose(solution["x"], [2], atol=2e-6)
    np.testing.assert_allclose(solution["y"], [1], atol=2e-6)


def test_invalid_update_rejected_before_native_call(name):
    A = sparse.eye(1, format="csc")
    adapter = make(name, A, [0], A, [1], [2], 1e-7, 10000)
    with pytest.raises(ValueError):
        adapter.update([3], [2], [1])
    with pytest.raises(ValueError):
        adapter.update([3], [], [1])
    with pytest.raises(ValueError):
        adapter.update([np.nan], [1], [2])
    np.testing.assert_allclose(adapter.solve()["x"], [1], atol=2e-6)
