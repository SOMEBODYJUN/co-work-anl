"""组合因子模型的线性系统。只把因子和少数稠密约束放进小矩阵。"""

import numpy as np
from scipy import linalg


def _array(name, data):
    if np.iscomplexobj(data):
        raise ValueError(f"{name} must be real")
    value = np.asarray(data, dtype=np.float64)
    if not np.isfinite(value).all():
        raise ValueError(f"{name} must be finite")
    return value


def _psd_root(Sigma):
    """返回 R 使 R @ R.T = Sigma。不求逆，允许零特征值。"""
    k = Sigma.shape[0]
    if k == 0:
        return np.empty((0, 0))
    eps = np.finfo(np.float64).eps
    tol = (16 * k * eps) * np.max(np.abs(Sigma))
    if np.max(np.abs(Sigma - Sigma.T)) > tol:
        raise ValueError("Sigma must be symmetric")
    eig, vectors = linalg.eigh(0.5 * Sigma + 0.5 * Sigma.T, check_finite=False)
    if eig[0] < -(16 * k * eps) * np.max(np.abs(eig)):
        raise ValueError("Sigma must be positive semidefinite")
    # 只截掉浮点误差范围内的负值，不按绝对阈值舍弃小的正风险。
    keep = eig > 0.0
    return vectors[:, keep] * np.sqrt(eig[keep])


class FactorSystem:
    """对 A = [I; B] 缓存 H = P + sigma I + A.T diag(rho) A 的分解。

    P = diag(d) + F Sigma F.T。d、F、Sigma、B 和 rho 的形状依次为
    (n,), (n, k), (k, k), (b, n) 和 (n + b,)。B 可以为 None。
    solve 作用于 H，matvec 只作用于 P。实例不依赖输入数组的后续状态。
    """

    def __init__(self, d, F, Sigma, B, rho, sigma):
        d = _array("d", d)
        F = _array("F", F)
        Sigma = _array("Sigma", Sigma)
        rho = _array("rho", rho)
        sigma = _array("sigma", sigma)
        if d.ndim != 1 or not d.size or np.any(d < 0):
            raise ValueError("d must be a nonempty nonnegative vector")
        n = self.n = d.size
        if F.ndim != 2 or F.shape[0] != n:
            raise ValueError("F must have shape (n, k)")
        k = F.shape[1]
        if Sigma.shape != (k, k):
            raise ValueError("Sigma must have shape (k, k)")
        B = np.empty((0, n)) if B is None else _array("B", B)
        if B.ndim != 2 or B.shape[1] != n:
            raise ValueError("B must have shape (b, n)")
        if rho.shape != (n + B.shape[0],) or np.any(rho < 0):
            raise ValueError("rho must be a nonnegative vector of length n + b")
        if sigma.ndim or sigma < 0:
            raise ValueError("sigma must be a nonnegative scalar")

        diag = d + sigma + rho[:n]
        if np.any(diag <= 0) or not np.isfinite(diag).all():
            raise ValueError("d + sigma + rho[:n] must be strictly positive and finite")
        self._d = d.copy()
        self._inv = 1.0 / diag
        if not np.isfinite(self._inv).all():
            raise ValueError("inverse diagonal overflow, rescale the problem")

        # H = diag(diag) + U U.T。列优先存放使风险子矩阵也是连续的视图。
        root = _psd_root(Sigma)
        self.rank = rank = root.shape[1]
        self.width = width = rank + B.shape[0]
        self._U = U = np.empty((n, width), order="F")
        np.matmul(F, root, out=U[:, :rank])
        np.multiply(B.T, np.sqrt(rho[n:]), out=U[:, rank:])
        self._chol = None
        if width:
            scaled = U * np.sqrt(self._inv)[:, None]
            gram = scaled.T @ scaled
            gram.flat[:: width + 1] += 1.0
            self._chol = linalg.cho_factor(gram, lower=True, overwrite_a=True)

    @property
    def nbytes(self):
        """缓存数值数组字节数，不含输入、临时量及 BLAS 工作区。"""
        size = self._d.nbytes + self._inv.nbytes + self._U.nbytes
        return size if self._chol is None else size + self._chol[0].nbytes

    def _operand(self, x):
        x = _array("operand", x)
        if x.ndim not in (1, 2) or x.shape[0] != self.n:
            raise ValueError("operand must have shape (n,) or (n, p)")
        return x

    def solve(self, rhs):
        """以缓存的小型 Cholesky 分解计算 H^{-1} rhs，支持多个右端项。"""
        rhs = self._operand(rhs)
        inv = self._inv if rhs.ndim == 1 else self._inv[:, None]
        y = inv * rhs
        if self._chol is None:
            return y
        z = linalg.cho_solve(self._chol, self._U.T @ y, check_finite=False)
        return inv * (rhs - self._U @ z)

    def matvec(self, x):
        """计算目标函数的风险项 P @ x，不含正则和 ADMM 罚项。"""
        x = self._operand(x)
        d = self._d if x.ndim == 1 else self._d[:, None]
        y = d * x
        if self.rank:
            L = self._U[:, : self.rank]
            y += L @ (L.T @ x)
        return y
