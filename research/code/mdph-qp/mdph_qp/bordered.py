"""稀疏局部约束与少量全局约束的精确 Woodbury 消元。"""

import numpy as np
from scipy import linalg, sparse
from scipy.sparse.linalg import splu

from .factor import _array


def _matrix(data, name):
    if np.iscomplexobj(data) or np.ndim(data) != 2:
        raise ValueError(f"{name} must be a real matrix")
    result = sparse.csr_matrix(data, dtype=np.float64, copy=True)
    result.sum_duplicates()
    result.eliminate_zeros()
    if not np.isfinite(result.data).all():
        raise ValueError(f"{name} must be finite")
    return result


class BorderedSystem:
    """P 须由调用方验证凸性。每行至多两个非零元的约束进入稀疏基矩阵。"""

    MAX_WIDTH = 512
    MAX_DENSE_BYTES = 512 * 1024**2

    def __init__(self, P, A, rho, sigma):
        P, A = _matrix(P, "P"), _matrix(A, "A")
        rows, n = A.shape
        self.n = n
        if n == 0 or P.shape != (n, n):
            raise ValueError("P and A have incompatible dimensions")
        rho, sigma = _array("rho", rho), _array("sigma", sigma)
        if rho.shape != (rows,) or np.any(rho < 0):
            raise ValueError("rho must be a nonnegative vector with one entry per row")
        if sigma.ndim or sigma <= 0:
            raise ValueError("sigma must be a positive scalar")
        scale = np.max(np.abs(P.data), initial=0.0)
        skew = np.max(np.abs((P - P.T).data), initial=0.0)
        if skew > 128 * np.finfo(float).eps * scale or np.any(P.diagonal() < 0):
            raise ValueError("P must be symmetric with nonnegative diagonal")

        wide = (np.diff(A.indptr) > 2) & (rho > 0)
        self.width = m = int(wide.sum())
        # Y、至多两份小矩阵和最多一份非对角块回代工作区。
        self.dense_estimate = 8 * (2 * n * m + 2 * m * m)
        if m > self.MAX_WIDTH or self.dense_estimate > self.MAX_DENSE_BYTES:
            raise ValueError("too many global constraints for Woodbury; use sparse KKT")

        local = (~wide) & (rho > 0)
        S = A[local]
        T = (0.5 * P + 0.5 * P.T + sparse.eye(n, format="csr") * sigma
             + S.T @ S.multiply(rho[local, None])).tocsr()
        T = (0.5 * T + 0.5 * T.T).tocsr()
        T.eliminate_zeros()
        if not np.isfinite(T.data).all() or np.any(T.diagonal() <= 0):
            raise ValueError("invalid base matrix")
        # 独立的对角项直接相除。只有耦合的变量需要 SuperLU。
        idx = self._idx = np.flatnonzero(np.diff(T.indptr) > 1)
        self.dense_estimate = max(self.dense_estimate, 8 * m * (n + 2 * idx.size))
        if self.dense_estimate > self.MAX_DENSE_BYTES:
            raise ValueError("too many coupled variables for Woodbury, use sparse KKT")
        self._inv = 1.0 / T.diagonal()
        if not np.isfinite(self._inv).all():
            raise ValueError("inverse diagonal overflow, rescale the problem")
        self._lu = None
        self.nbytes = self._inv.nbytes + idx.nbytes
        if idx.size:
            block = T[idx][:, idx].tocsc()
            self._lu = splu(block, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0)
            if (not np.array_equal(self._lu.perm_r, self._lu.perm_c)
                    or np.any(self._lu.U.diagonal() <= 0)):
                raise ValueError("base matrix must be positive definite")
            # 稀疏因子的数值、行号、列指针及置换向量，忽略分配器开销。
            self.nbytes += 12 * self._lu.nnz + 4 * (4 * idx.size + 2)

        if m:
            G = A[wide]
            weights = np.sqrt(rho[wide])
            Y = G.T.toarray(order="F")
            Y *= weights
            self._base(Y, out=Y)
            self._Y = Y
            C = G @ Y
            C *= weights[:, None]
            C.flat[::m + 1] += 1.0
            self._chol = linalg.cho_factor(C, lower=True, overwrite_a=True)
            self.nbytes += Y.nbytes + self._chol[0].nbytes

    def _base(self, rhs, out=None):
        if self._lu is not None:
            coupled = self._lu.solve(rhs[self._idx])
        inv = self._inv if rhs.ndim == 1 else self._inv[:, None]
        result = np.multiply(inv, rhs, out=out)
        if self._lu is not None:
            result[self._idx] = coupled
        return result

    def solve(self, rhs):
        """求解 (P + sigma I + A.T diag(rho) A) x = rhs。"""
        v = _array("rhs", rhs)
        if v.ndim not in (1, 2) or v.shape[0] != self.n:
            raise ValueError("rhs must have shape (n,) or (n, p)")
        y = self._base(v)
        if self.width:
            z = linalg.cho_solve(self._chol, self._Y.T @ v, check_finite=False)
            y -= self._Y @ z
        return y
