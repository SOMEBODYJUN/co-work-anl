"""小规模稠密对照，及不构造大矩阵的存储检查。"""

import numpy as np
import pytest

from mdph_qp.factor import FactorSystem


def _sample(n=23, k=5, b=3):
    rng = np.random.default_rng(184)
    R = rng.standard_normal((k, k))
    return dict(
        d=rng.uniform(0.01, 0.1, n),
        F=rng.normal(size=(n, k)),
        Sigma=R @ R.T / max(k, 1),
        B=rng.normal(size=(b, n)),
        rho=rng.uniform(0.05, 2.0, n + b),
        sigma=1e-5,
    )


@pytest.mark.parametrize("b,k", [(3, 5), (0, 4), (3, 0), (0, 0)])
def test_matches_dense_after_inputs_change(b, k):
    args = _sample(k=k, b=b)
    n = args["d"].size
    P = np.diag(args["d"]) + args["F"] @ args["Sigma"] @ args["F"].T
    A = np.vstack((np.eye(n), args["B"]))
    H = P + args["sigma"] * np.eye(n) + A.T @ np.diag(args["rho"]) @ A
    system = FactorSystem(**args)
    for data in args.values():
        if isinstance(data, np.ndarray):
            data.fill(0)
    X = np.random.default_rng(777).standard_normal((n, 4))
    for x in (X[:, 1], X, X[:, ::2]):
        np.testing.assert_allclose(system.matvec(x), P @ x, rtol=1e-11, atol=1e-11)
        np.testing.assert_allclose(system.solve(x), np.linalg.solve(H, x),
                                   rtol=1e-11, atol=1e-11)


def test_singular_covariance_and_dependent_exposures():
    args = _sample(n=21, k=3, b=2)
    args["Sigma"][:] = [[1, 1, 0], [1, 1, 0], [0, 0, 0]]
    args["d"].fill(0)
    args["B"][1] = args["B"][0]
    args["rho"][:2] = 0
    args["sigma"] = 0.05
    system = FactorSystem(**args)
    n = system.n
    x = np.arange(n, dtype=float)
    v = args["F"][:, 0] + args["F"][:, 1]
    Px = v * (v @ x)
    np.testing.assert_allclose(system.matvec(x), Px, rtol=1e-12, atol=1e-12)
    B, rho = args["B"], args["rho"]
    rhs = Px + (rho[:n] + args["sigma"]) * x + B.T @ (rho[n:] * (B @ x))
    np.testing.assert_allclose(system.solve(rhs), x, rtol=1e-11, atol=1e-11)


def test_zero_covariance_no_exposure_and_very_small_risk():
    args = _sample(k=1, b=0)
    args.update(B=None, sigma=0.0)
    args["d"].fill(0)
    args["Sigma"].fill(0)
    system = FactorSystem(**args)
    assert system.width == 0
    np.testing.assert_array_equal(system.matvec(args["rho"]), 0.0)
    np.testing.assert_allclose(system.solve(args["rho"]), 1.0)
    args["Sigma"].fill(1e-30)
    args["F"].fill(1e15)
    system = FactorSystem(**args)
    np.testing.assert_allclose(system.matvec(np.ones(system.n)), system.n)


@pytest.mark.parametrize("field,value", [
    ("F", np.ones((22, 5))), ("B", np.ones((2, 24))),
    ("d", -np.ones(23)), ("d", np.ones((23, 1))), ("Sigma", np.eye(6)),
    ("Sigma", np.triu(np.ones((5, 5)))), ("Sigma", np.diag([1, 1, 1, 1, -0.1])),
    ("Sigma", -np.eye(5) * 1e-25), ("sigma", -1.0),
    ("rho", np.ones(25)), ("rho", -np.ones(26)), ("rho", np.full(26, np.nan)),
    ("sigma", np.inf), ("sigma", [1.0]), ("F", np.ones((23, 5)) * 1j),
])
def test_invalid_inputs(field, value):
    args = _sample()
    args[field] = value
    with pytest.raises(ValueError):
        FactorSystem(**args)


def test_diagonal_and_operand_checks():
    args = _sample()
    system = FactorSystem(**args)
    for bad in (1.0, np.zeros((22, 1)), np.zeros((23, 1, 1)), np.full(23, np.inf)):
        with pytest.raises(ValueError):
            system.solve(bad)
        with pytest.raises(ValueError):
            system.matvec(bad)
    args["d"][0] = args["rho"][0] = args["sigma"] = 0.0
    with pytest.raises(ValueError, match="strictly positive"):
        FactorSystem(**args)


def test_linear_storage_and_factor_reuse(monkeypatch):
    n, k, b = 10_000, 6, 2
    system = FactorSystem(**_sample(n, k, b))
    assert system.nbytes == 8 * (n * (2 + k + b) + (k + b)**2)

    def no_factorization(*args, **kwargs):
        pytest.fail("the cached factor should be reused")

    monkeypatch.setattr("mdph_qp.factor.linalg.cho_factor", no_factorization)
    x = system.solve(np.ones(n))
    np.testing.assert_allclose(system.solve(np.full(n, 2.0)), 2 * x)
