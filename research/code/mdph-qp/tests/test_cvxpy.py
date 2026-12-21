"""Exercise CVXPY's full reduction and inversion pipeline."""

import numpy as np
import pytest

cp = pytest.importorskip("cvxpy", minversion="1.10")
from mdph_qp.cvxpy_adapter import MDPH


def test_offset_and_mixed_duals():
    x = cp.Variable(2)
    constraints = [x >= 0, x[0] <= 0.8, cp.sum(x) == 1]
    p = cp.Problem(cp.Minimize(cp.sum_squares(x) - 3*x[0] + 6), constraints)
    value = p.solve(solver=MDPH(), eps_abs=1e-8, eps_rel=1e-8)
    assert p.status == cp.OPTIMAL
    assert value == pytest.approx(4.28, abs=1e-6)
    assert p.solution.opt_val == pytest.approx(4.28, abs=1e-6)
    np.testing.assert_allclose(x.value, [0.8, 0.2], atol=1e-6)
    np.testing.assert_allclose(constraints[0].dual_value, [0, 0], atol=1e-6)
    assert constraints[1].dual_value == pytest.approx(1.8, abs=1e-6)
    assert constraints[2].dual_value == pytest.approx(-0.4, abs=1e-6)
    assert p.solver_stats.solver_name == "MDPH"
    assert p.solver_stats.extra_stats.info.obj_val == pytest.approx(-1.72, abs=1e-6)


def test_parameter_updates_and_cache_invalidation():
    solver = MDPH()
    x = cp.Variable(bounds=[-0.5, 2.0])
    q, a = cp.Parameter(), cp.Parameter()
    p = cp.Problem(cp.Minimize(cp.square(x) + q*x), [a*x <= 1])
    for cost, coeff, warm, reuse, expected in [
        (2.0, 1.0, True, False, -0.5),
        (-3.0, 1.0, True, True, 1.0),
        (-3.0, 2.0, True, False, 0.5),
        (-3.0, 2.0, False, False, 0.5),
    ]:
        q.value, a.value = cost, coeff
        p.solve(solver=solver, warm_start=warm, eps_abs=1e-7, eps_rel=1e-7)
        assert x.value == pytest.approx(expected, abs=1e-6)
        assert p.solver_stats.extra_stats.info.reused == reuse


def test_unconstrained_non_diagonally_dominant_qp():
    x = cp.Variable(2)
    P = np.array([[1., 2.], [2., 5.]])
    p = cp.Problem(cp.Minimize(0.5 * cp.quad_form(x, P) - np.array([3., 7.]) @ x))
    p.solve(solver=MDPH(), eps_abs=1e-8, eps_rel=1e-8)
    np.testing.assert_allclose(x.value, [1, 1], atol=1e-6)


def test_failure_is_not_a_solution():
    x = cp.Variable()
    p = cp.Problem(cp.Minimize(cp.square(x)), [x >= 1, x <= 0])
    for limit in (1, 1000):
        with pytest.raises(cp.error.SolverError):
            p.solve(solver=MDPH(), max_iter=limit)
        assert p.solver_stats.extra_stats.info.status in ("iteration_limit", "primal_infeasible_approx")
        assert x.value is None
