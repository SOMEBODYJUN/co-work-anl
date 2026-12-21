"""Frozen scaled problem u = D u_s, P_s = c D P D, A_s = E A D."""
import numpy as np
import scipy.sparse as sp


def _peak(A, axis):
    if min(A.shape) == 0:
        return np.zeros(A.shape[1-axis])
    return abs(A).max(axis=axis).toarray().ravel()


def ruiz(P, A, q, rounds):
    D, E = np.ones(P.shape[0]), np.ones(A.shape[0])
    if not rounds:
        return P, A, D, E, 1.
    for _ in range(rounds):
        p = np.maximum(_peak(P,0), _peak(A,0))
        a = _peak(A,1)
        d, e = (np.clip(np.where(t>0,t,1),1e-8,1e8)**(-.5) for t in (p,a))
        d, e = np.clip(D*d,1e-8,1e8)/D, np.clip(E*e,1e-8,1e8)/E
        P = (sp.diags(d) @ P @ sp.diags(d)).tocsc()
        A = (sp.diags(e) @ A @ sp.diags(d)).tocsc() if len(e) else A
        D *= d
        E *= e
        if max(np.max(abs(d-1)),np.max(abs(e-1),initial=0)) < .02:
            break
    cost = max(np.mean(_peak(P, 0)), np.max(abs(D*q)))
    c = float(1/np.clip(cost,1e-6,1e6)) if cost else 1.
    return c*P, A, D, E, c


def row_weights(P, A):
    """A.T @ diag(w) @ A <= P by diagonal dominance and weighted Cauchy."""
    d = 2 * P.diagonal() - np.asarray(abs(P).sum(axis=1)).ravel()
    if (d < 0).any():
        return np.zeros(A.shape[0])
    a = abs(A).tocoo()
    s = np.asarray(a.sum(axis=1)).ravel()
    c = a.T @ s
    ratio = np.divide(d, c, out=np.zeros_like(d), where=c>0)
    w = np.full(A.shape[0],np.inf)
    np.minimum.at(w,a.row,ratio[a.col])
    w[~np.isfinite(w)] = 0
    return w
