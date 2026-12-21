"""Original-unit diagnostics. Upper multipliers positive, lower negative."""
import numpy as np


def norm(x):
    return float(np.max(np.abs(x), initial=0.0))


def check(Px, q, A, l, u, x, y, atol, rtol, z=None):
    # Without the internal auxiliary variable use a natural-map residual.
    a, aty = A @ x, A.T @ y
    proj = np.clip(a + y, l, u)
    if z is None:
        z = proj
    r, s, t = norm(a-z), norm(Px + q + aty), norm(a-proj)
    tp = atol + rtol * max(norm(a), norm(z))
    td = atol + rtol * max(norm(Px), norm(q), norm(aty))
    obj = float(x @ (0.5 * Px + q))
    finite = bool(np.isfinite([r,s,t,tp,td,obj]).all() and np.isfinite(y).all())
    return dict(primal=r, dual=s, natural=t, eps_primal=tp, eps_dual=td,
                violation=norm(a-np.clip(a,l,u)), obj_val=obj,
                passed=bool(finite and r <= tp and s <= td and t <= tp))


def ray(A, l, u, q, matvec, dx, dy, tol):
    """Validate an approximate ray. Do not report unboundedness without a feasible point."""
    if norm(dy) > 0:
        h = dy / norm(dy)
        pos, neg = h > 0, h < 0
        if (np.isfinite(u[pos]).all() and np.isfinite(l[neg]).all()
                and norm(A.T @ h) <= tol and u[pos] @ h[pos]+l[neg] @ h[neg] < -tol):
            return "primal_infeasible_approx", h
    if norm(dx) > 0:
        h = dx / norm(dx)
        if q @ h < -tol and norm(matvec(h)) <= tol:
            d = A @ h
            if ((d[np.isfinite(u)] <= tol).all() and (d[np.isfinite(l)] >= -tol).all()):
                return "dual_infeasible_approx", h
    return None, None
