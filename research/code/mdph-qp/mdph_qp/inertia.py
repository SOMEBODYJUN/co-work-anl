"""等式切空间上的低秩惯性检验与等价稀疏提升。推导见 docs/07_nonconvex.md。"""

import numpy as np
from scipy import linalg, sparse


def _real(x):
    if np.iscomplexobj(x):
        raise ValueError("需要实数输入")
    a = np.array(x, dtype=float, copy=True)
    if not np.isfinite(a).all():
        raise ValueError("需要有限输入")
    return a


def _sym(x):
    return 0.5 * (x + x.T)


class EqualityInertia:
    """P=diag(d)+FFᵀ−UUᵀ，E x=b。仅处理 d>0 且 E 行独立的模型。

    d、F、U、E 的形状分别为 (n,), (n,k), (n,r), (m,n)。空块可用零列或零行。
    对固定 P、E，可随 q、b 或上下限变化重用。guard 是无量纲数值保护带。
    """

    def __init__(self, d, F, U, E, *, guard=1e-8):
        d, F, U, E = map(_real, (d, F, U, E))
        if d.ndim != 1 or not d.size or np.any(d <= 0) or not 0 < guard < 1:
            raise ValueError("d 必须为严格正向量，guard 必须在 (0,1) 内")
        n = len(d)
        if any(a.ndim != 2 or a.shape[0] != n for a in (F, U, E.T)):
            raise ValueError("F、U 或 E 维数不符")
        self.d, self.F, self.U, self.E = d, F, U, E
        k, r, m = F.shape[1], U.shape[1], E.shape[0]
        # 对 [U, Eᵀ] 应用 M⁻¹，M=diag(d)+FFᵀ，只分解 k 阶矩阵。
        rhs = np.column_stack((U, E.T))
        sol = rhs / d[:, None]
        if k and rhs.size:
            W = F / d[:, None]
            sol -= W @ linalg.solve(np.eye(k) + F.T @ W, F.T @ sol, assume_a="pos")
        if not np.isfinite(sol).all():
            raise ValueError("逆作用溢出，请重标度")
        B, H = sol[:, :r], sol[:, r:]
        if m:
            schur = _sym(E @ H)
            ev = linalg.eigvalsh(schur)
            if ev[0] <= max(0, ev[-1]) * 1e-12:
                raise ValueError("等式相关或病态，请先处理冗余等式和标度")
            C = linalg.solve(schur, E @ B, assume_a="pos") if r else np.empty((m, 0))
        else:
            C = np.empty((0, r))
        self.C = C
        self.V = V = U - E.T @ C
        self.R = R = B - H @ C
        self.K = _sym(V.T @ R)
        self.direction = None
        self.full_max = self.tangent_max = 0.0
        self.route = "convex"
        if not r:
            return
        self.full_max = float(linalg.eigvalsh(_sym(U.T @ B))[-1])
        values, vectors = linalg.eigh(self.K)
        self.tangent_max = float(values[-1])

        # 检查数值投影。病态输入无法靠裁剪小负特征值恢复等价性。
        MR = d[:, None] * R + F @ (F.T @ R)
        err = linalg.norm(MR - V) / max(1, linalg.norm(V))
        orth = linalg.norm(E @ R) / max(1, linalg.norm(E) * linalg.norm(R))
        if not np.isfinite(err + orth) or max(err, orth) > guard / 10 or values[0] < -guard:
            self.route = "uncertain"
        elif self.tangent_max > 1 + guard:
            w = R @ vectors[:, -1]
            self.direction = w / linalg.norm(w)
            self.route = "tangent_negative"
        elif self.tangent_max >= 1 - guard:
            self.route = "uncertain"

    def matvec(self, x):
        """原始不定 Hessian 的作用。"""
        return self.d * x + self.F @ (self.F.T @ x) - self.U @ (self.U.T @ x)

    def lift(self, q, b, lower, upper):
        """生成 OSQP 的 P,q,A,l,u 和需加回目标的常数。只支持有限持仓上下限。

        变量按 (x,s,y,t) 排列，前 m+n 条约束依次是等式和持仓上下限。
        P 返回完整对称矩阵，传 OSQP 时可取上三角。
        """
        if self.route != "convex":
            raise ValueError("切向负曲率或数值临界，拒绝凸提升")
        q, b, lo, hi = map(_real, (q, b, lower, upper))
        m, n = self.E.shape
        k, r = self.F.shape[1], self.U.shape[1]
        if b.shape != (m,) or any(a.shape != (n,) for a in (q, lo, hi)) or np.any(lo > hi):
            raise ValueError("向量维数或上下限不合法")
        I = sparse.eye(n, format="csc")
        P = sparse.block_diag(
            (sparse.csc_matrix((n, n)), sparse.diags(self.d),
             sparse.eye(k), sparse.csc_matrix(np.eye(r) - self.K)), format="csc"
        )
        E, F, V, R = map(sparse.csc_matrix, (self.E, self.F, self.V, self.R))
        A = sparse.bmat([
            [E, None, None, None],
            [I, None, None, None],
            [-I, I, None, R],
            [None, -F.T, sparse.eye(k), None],
            [-V.T, None, None, sparse.eye(r)],
        ], format="csc")
        h = self.C.T @ b
        zeros = np.zeros(n + k + r)
        return dict(P=P, q=np.r_[q - self.V @ h, zeros], A=A,
                    l=np.r_[b, lo, zeros], u=np.r_[b, hi, zeros]), -0.5 * (h @ h)

    def recover(self, primal, dual):
        """返回原始 x、等式乘子、箱约束乘子，正号对应上界。"""
        m, n = self.E.shape
        x = np.asarray(primal[:n])
        eta = dual[:m] + self.C @ (self.U.T @ x)
        return x, eta, dual[m:m + n]
