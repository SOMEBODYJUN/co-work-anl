#!/usr/bin/env python3
"""Module 3. Deterministic, small dense tests. Run with Python 3 and NumPy."""
import numpy as np
from numpy.linalg import norm, eigvalsh, solve

np.set_printoptions(precision=9, suppress=False)
I2, I4 = np.eye(2), np.eye(4)


def check(a, b, atol=5e-13):
    np.testing.assert_allclose(a, b, rtol=1e-11, atol=atol)


def report_history(records, at):
    return " ".join(f"{j}:{records[j]:.8g}" for j in at)


def sharp_data(slo, shi, delta):
    K = (slo + shi) / (2 * np.sqrt(slo * shi))
    d = delta * K
    C = 1 + delta**2 * (K**2 - 1)
    endpoint = 4 * (1 - d) / (1 - delta**2)
    upper = 4 * (1 + d) / (1 - delta**2)
    opt = 2 * (1 - d * np.sqrt((C - 1) / (1 - delta**2))) / C
    def rate(alpha):
        t = alpha / 2
        return d * t + np.sqrt((1 - t)**2 + delta**2 * (K**2 - 1) * t**2)
    check(rate(endpoint), 1)
    return K, endpoint, upper, opt, rate


def drs():
    print("\nA. DRS, smooth quadratic + shifted weighted l1")
    B = np.diag([0.5, 0.55])
    J = I2 - B.T @ B
    M = I2 + B.T @ B
    root = np.diag(np.sqrt(np.diag(J)))
    invM = np.diag(1 / np.sqrt(np.diag(M)))
    H = np.array([[1.12, -0.24], [-0.24, 0.98]])
    c = np.array([-0.8, 0.15])
    b = np.array([0.1, -0.2])
    a = np.array([0.4, -0.3])
    lam = np.array([0.3, 0.2])
    Jd = np.diag(J)
    slo, shi = np.sort(Jd / np.diag(M))
    eigs = eigvalsh(H)
    delta = max(abs((1 - eigs) / (1 + eigs)))
    rho = np.sqrt(shi / slo) * delta
    K, alpha_pair, upper, opt, rate = sharp_data(slo, shi, delta)
    kappa = 1 - shi**2
    eta = alpha_pair * slo**2 / 2 - 1
    eta_hi = upper * shi**2 / 2 - 1
    alpha_sep = 2 * (1 + eta) / (1 - kappa)
    L = shi * (1 + delta) / (1 - delta)
    print("spec(B^T B), spec(H), s:", eigvalsh(B.T @ B), eigs, np.array([slo, shi]))
    print(f"delta={delta:.10f} K={K:.10f} kappa={kappa:.10f} eta=[{eta:.10f},{eta_hi:.10f}] "
          f"L={L:.10f} alpha_sep={alpha_sep:.10f} alpha_pair={alpha_pair:.10f}")
    print(f"alpha_R={4/(1+delta):.10f} optimum_class={opt:.10f} q_class={rate(opt):.10f}")
    assert eta_hi < 0 and 2.5 < alpha_sep < 3.2 < alpha_pair

    # The solution below is used only for auditing distances and anchors.
    xi_star = b + np.array([0.34 / 1.12, 0.0])
    sub = -H @ xi_star - c
    check(sub[0], lam[0])
    assert abs(sub[1]) < lam[1]
    shift = root @ ((I2 + H) @ xi_star + c)
    s0 = np.r_[a, shift]
    A1 = np.block([[np.zeros((2, 2)), B], [B.T, root @ H @ root]])
    a1 = np.r_[a, root @ c]
    A2smooth = np.block([[np.zeros((2, 2)), -B], [-B.T, np.zeros((2, 2))]])
    print("spec of both smooth Hessian blocks:", eigvalsh(A1), eigvalsh(A2smooth))
    print("commutator norm:", norm(A1 @ A2smooth - A2smooth @ A1, 2))
    assert min(eigvalsh(I4 + A1)) > 0 and min(eigvalsh(I4 + A2smooth)) > 0

    def e(x):
        return invM @ (x[2:] - B.T @ (x[:2] - a) - shift)

    def soft(z):
        return b + np.sign(z - b) * np.maximum(abs(z - b) - lam, 0)

    def evaluate(x):
        # Direct first prox via the 4 x 4 Hessian, second via its Schur complement.
        p = solve(I4 + A1, x - a1)
        v = 2 * p - x
        qn = solve(root, soft(solve(root, v[2:] + B.T @ (v[:2] + a))))
        q = np.r_[v[:2] + B @ qn + a, qn]
        residual = p - q
        check(residual[:2], B @ residual[2:])
        # Independent graph check, including the kink of the l1 term.
        certificate = solve(root, v[2:] - qn + B.T @ q[:2])
        z = root @ qn - b
        active = abs(z) > 2e-12
        check(certificate[active], np.sign(z[active]) * lam[active])
        assert np.all(abs(certificate) <= lam + 2e-11)
        return residual, p, q

    check(evaluate(s0)[0], 0)
    init = np.array([1.0, -1.0, -0.5, 1.6])
    x = init.copy()
    sample = []
    for alpha in (1.0, 1.9, 2.0, 2.5, 3.2, 3.7, 4.0):
        history, x = [], init.copy()
        for _ in range(21):
            E = e(x)
            history.append(norm(E))
            r, p, q = evaluate(x)
            h = invM @ J @ r[2:]
            check(e(x - r), E - h)
            assert norm(E - 2 * h) <= rho * norm(E) + 1e-12
            if norm(r) > 1e-6:
                ke = 1 - (h @ h) / (r @ r)
                et = (E @ h) / (r @ r) - 1
                assert ke >= kappa - 1e-8 and eta - 1e-8 <= et <= eta_hi + 1e-8
                assert norm(E - h) <= L * norm(r) + 1e-12
                sample.append((ke, et))
            new = x - alpha * r
            factor = rate(alpha)
            assert norm(e(new)) <= factor * norm(E) + 2e-12
            x = new
        print(f"alpha={alpha:4.1f} d_k", report_history(history, (0, 1, 2, 5, 10, 20)))
    print("sample [kappa,eta] min/max:", np.min(sample, axis=0), np.max(sample, axis=0))
    Qloc = np.diag([1, -1]) @ solve(I2 + H, I2 - H)
    vals = np.linalg.eigvals((I2 - Qloc) / 2)
    print("local spec(I-Q)/2:", vals, "local asymptotic boundary", min(2 * vals.real / abs(vals)**2))
    assert norm(e(s0)) < 1e-14
    Ptan = I4 - np.vstack((-B, I2)) @ solve(M, np.hstack((-B.T, I2)))
    N = np.vstack((-B, I2)) @ invM
    print("fixed-anchor ratios on the reachable graph")
    for h in (1e-2, 1e-4, 1e-6, 1e-8):
        xh = s0 + h * N[:, 0]
        rh = evaluate(xh)[0]
        th = Ptan @ rh
        xh -= np.sqrt(h) * th / norm(th)
        r, p, q = evaluate(xh)
        check(r, rh)
        yh = xh - r
        phi = np.r_[p, p - yh]
        p0 = evaluate(s0)[1]
        anchor = np.r_[p0, p0 - s0]
        graph = np.r_[r, -r]
        check(graph @ (phi - anchor), r @ (yh - s0))
        print(f"h={h:.0e} DR={r @ (yh-s0)/(r@r):.8g} "
              f"lift={(graph @ (phi-anchor))/(graph@graph):.8g}")

    print("\nA2. Same norm bound, opposite reflected signs")
    # B = 0.6 I, phi_hat = t/2 ||.||^2, psi_hat = 0.
    for t in (2.0, 0.5):
        exact = 2 * (1 + 1 / t)
        B0 = 0.6 * I2
        Kf = np.block([[np.zeros((2, 2)), B0], [B0.T, 0.64 * t * I2]])
        Kg = np.block([[np.zeros((2, 2)), -B0], [-B0.T, np.zeros((2, 2))]])
        print("t=", t, "exact endpoint", exact, "optimal alpha", exact / 2)
        for alpha in sorted({2.0, 2.5, 3.0, exact, exact + 0.1}):
            x = init.copy()
            d = lambda x: norm(x[2:] - B0.T @ x[:2]) / np.sqrt(1.36)
            d0 = d(x)
            for _ in range(6):
                p = solve(I4 + Kf, x)
                q = solve(I4 + Kg, 2 * p - x)
                x -= alpha * (p - q)
            check(d(x) / d0, abs(1 - alpha * t / (1 + t))**6)
            print(f"alpha={alpha:4.1f} d6/d0={d(x)/d0:.8g}")


def sharp_example():
    print("\nA3. One operator attaining the worst one-step factor for every alpha")
    slo, shi, delta = 0.2, 0.8, 0.45
    K, endpoint, _, opt, rate = sharp_data(slo, shi, delta)
    s = np.array([slo, shi])
    B = np.diag(np.sqrt((1 - s) / (1 + s)))
    J = I2 - B @ B
    M = I2 + B @ B
    sqrtJ = np.diag(np.sqrt(np.diag(J)))
    invM = np.diag(1 / np.sqrt(np.diag(M)))
    phi = (1 - delta) / (1 + delta)
    Kf = np.block([[np.zeros((2, 2)), B], [B, phi * J]])
    print(f"K={K:.8f} alpha_sharp={endpoint:.10f} alpha_R={4/(1+delta):.10f} "
          f"alpha_opt={opt:.10f} q_opt={rate(opt):.10f}")
    N = np.vstack((-B, I2)) @ invM

    def residual(x):
        p = solve(I4 + Kf, x)
        v = 2 * p - x
        # psi_hat is the indicator of span{(1,1)}.
        qn = solve(sqrtJ, np.ones(2) * np.mean(solve(sqrtJ, v[2:] + B @ v[:2])))
        return p - np.r_[v[:2] + B @ qn, qn]

    for alpha in (opt, 2.0, endpoint, 2.4, 4/(1+delta), 2.8):
        actual = np.column_stack([N.T @ (x - alpha * residual(x)) for x in N.T])
        _, sv, vh = np.linalg.svd(actual)
        check(sv[0], rate(alpha))
        u = N @ vh[0]
        for _ in range(24):
            u -= alpha * residual(u)
        print(f"alpha={alpha:.9f} worst_d1={sv[0]:.10g} d24={norm(N.T @ u):.10g}")
        if alpha == 2.4:
            assert sv[0] > 1 and norm(N.T @ u) < 0.01
    # A wider reproducible grid of endpoint pairs and reflection factors.
    for lo in (0.02, 0.3, 0.8):
        for hi in (lo, 0.85):
            for d0 in (0.0, 0.25, 0.999):
                a, b = lo, hi
                k, edge, _, _, q = sharp_data(a, b, d0)
                for alpha in np.linspace(0, 5, 21):
                    A = (1 - alpha/2) * I2 + alpha/2 * d0 * np.array([[0, np.sqrt(a/b)], [np.sqrt(b/a), 0]])
                    check(q(alpha), norm(A, 2))
                assert (edge > 2) == (d0 < np.sqrt(a/b))


def shells():
    print("\nB. Two coupled anisotropic shells, dimensions 2+2")
    A = np.array([np.diag([1.0, 0.75]), [[1.0, 0.2], [0.2, 1.0]]])
    W = np.array([[1.0, 0.25], [0.25, 1.25]])
    b = np.array([0.5, 0.4])
    Omega = np.kron(I2, np.array([[0.0, -1], [1, 0.0]]))
    gamma, beta, trial_max = 0.225, 2.0, 6.0
    C, c = I4 + beta * Omega, np.sqrt(1 + beta**2)
    bounds = eigvalsh(A)
    dminus, dplus = np.sqrt(2 * b[:, None] * bounds).T
    m = eigvalsh(np.diag(dminus) @ W @ np.diag(dminus))[0]
    U = eigvalsh(np.diag(dplus) @ W @ np.diag(dplus))[-1]
    Amax = np.max(bounds)
    R = min(dminus) / Amax
    B = max((W @ b) * bounds[:, 1])
    K = 2 * Amax * max(dplus) * norm(W, 2)
    ell = c / (1 - gamma * c**2 * B)
    assert ell > 0
    endpoint = 2 * (1 + 1 / (gamma * U))
    rates = gamma * np.array([m, U]) / (1 + gamma * np.array([m, U]))
    opt = 2 / sum(rates)
    output_tol = 0.001
    xi = K * output_tol / m
    D = 1 + max(1, abs(1 - trial_max)) * gamma * c * (U + K * output_tol)
    eps = 4 * xi + 4 * D * output_tol / R
    kap = beta**2 / c**2 - eps
    eta = (1 - c * xi) / (gamma * c**2 * U * (1 + xi)**2) - beta**2 / c**2 - eps
    L = 1 / (gamma * c * m * (1 - xi))
    assert xi < 1 / c and D * output_tol < R / 2 and kap > 0
    assert trial_max < 2 * (1 + eta) / (1 - kap)
    q5 = np.sqrt(1 - 5 * (2 * (1 + eta) - 5 * (1 - kap)) / (1 + L)**2)
    print("spec(A), spec(W):", bounds, eigvalsh(W))
    print(f"m={m:.10f} U={U:.10f} R={R:.10f} B={B:.10f} K={K:.10f} ell={ell:.10f}")
    print(f"alpha_inf={endpoint:.10f} alpha_local_minimax={opt:.10f} "
          f"eta_at_U={1/(gamma*c*c*U)-beta**2/c**2:.10f}")
    print(f"radius={output_tol/ell:.10g} xi={xi:.10f} D={D:.10f} eps={eps:.10f} "
          f"kappa={kap:.10f} eta={eta:.10f} L={L:.10f} "
          f"algebraic_bound={2*(1+eta)/(1-kap):.10f} q5={q5:.10f}")

    def fields(y):
        ys = y.reshape(2, 2)
        normals = np.einsum("ijk,ik->ij", A, ys)
        mismatch = 0.5 * (ys * normals).sum(axis=1) - b
        G = np.zeros((2, 4))
        for i in range(2):
            G[i, 2*i:2*i+2] = normals[i]
        wg = W @ mismatch
        Hess = G.T @ W @ G
        for i in range(2):
            Hess[2*i:2*i+2, 2*i:2*i+2] += wg[i] * A[i]
        return C @ G.T @ wg, C @ Hess, Hess

    def resolvent(x):
        y = x.copy()
        for _ in range(20):
            F, DF, _ = fields(y)
            defect = y + gamma * F - x
            if norm(defect) < 3e-16:
                break
            y -= solve(I4 + gamma * DF, defect)
        assert norm(y + gamma * fields(y)[0] - x) <= 3e-15
        return y

    def project(z):
        # Local Newton on each scalar normal-coordinate equation.
        projected = []
        Jac = np.zeros((4, 4))
        for i, zi in enumerate(z.reshape(2, 2)):
            lag = 0.0
            for _ in range(12):
                mat = I2 + lag * A[i]
                pi = solve(mat, zi)
                ai = A[i] @ pi
                f = 0.5 * pi @ ai - b[i]
                if abs(f) < 2e-16:
                    break
                lag += f / (ai @ solve(mat, ai))
            assert min(eigvalsh(mat)) > 0 and abs(f) <= 3e-15
            t = Omega[:2, :2] @ ai
            Jac[2*i:2*i+2, 2*i:2*i+2] = np.outer(t, t) / (t @ mat @ t)
            projected.append(pi)
        return np.concatenate(projected), Jac

    # Extreme eigenvectors used for validation only after the data-only test.
    p = np.r_[1.0, 0.0, 1 / np.sqrt(3), 1 / np.sqrt(3)]
    Fp, DFp, Hp = fields(p)
    check(Fp, 0)
    hspec, vec = np.linalg.eigh(Hp)
    n = vec[:, -1]
    if n[0] > 0:  # Fix the eigenvector sign across linear algebra libraries.
        n = -n
    check(hspec[-1], U)
    print("extreme point spec(H), spec(sym DF):", hspec, eigvalsh((DFp + DFp.T) / 2))
    assert min(eigvalsh((DFp + DFp.T) / 2)) < 0
    dist = lambda x: norm(x - project(x)[0])
    init = p + 5e-5 * n
    q2 = np.einsum("ij,ijk,ik->i", init.reshape(2,2), A, init.reshape(2,2))
    gamma_init = norm((np.sqrt(q2) - np.sqrt(2*b)) / np.sqrt(bounds[:, 0]))
    print(f"initial data-only test: Gamma={gamma_init:.10g}")
    assert dist(init) <= gamma_init < output_tol / ell
    for alpha in (1.0, 2.0, 5.0, opt, 6.0, endpoint - 0.1, endpoint, endpoint + 0.1):
        history, x = [], init.copy()
        for _ in range(11):
            history.append(dist(x))
            y = resolvent(x)
            w = x - y
            if alpha <= trial_max and norm(w) > 1e-9:
                assert dist(y) < L * norm(w) + 1e-13
                assert w @ (y - project(x)[0]) / (w @ w) > eta - 2e-6
                for tau in np.linspace(1 - trial_max, 1, 13):
                    DP = project(y + tau * w)[1]
                    assert (w @ DP @ w) / (w @ w) > kap - 1e-9
            x -= alpha * w
            if alpha <= trial_max:
                assert dist(x) < output_tol / ell
            if alpha == 5:
                assert dist(x) <= q5 * history[-1] + 3e-15
        print(f"alpha={alpha:.7f} d1/d0={history[1]/history[0]:.9f} d_k",
              report_history(history, (0, 1, 2, 5, 10)))
    for h in (1e-3, 1e-4, 1e-5, 1e-6):
        x = p + h * n
        w = x - resolvent(x)
        qedge = dist(x - endpoint * w) / dist(x)
        qbad = dist(x - (endpoint + 0.1) * w) / dist(x)
        assert qbad > 1
        tangent = -Omega @ n
        ph = project(p + np.sqrt(h) * tangent)[0]
        yh = ph + h * n
        fyh = fields(yh)[0]
        check(resolvent(yh + gamma * fyh), yh)
        print(f"h={h:.0e} edge ratio={qedge:.10f} beyond={qbad:.10f} "
              f"anchor={fyh @ (yh-p)/(fyh@fyh):.8g}")
    # Shrinking tube test near the sharp first-order endpoint.
    for j in (1, 2, 3):
        cap = endpoint - 10**(-j)
        tol = output_tol
        for _ in range(80):
            xi = K * tol / m
            D = 1 + max(1, abs(1 - cap)) * gamma * c * (U + K * tol)
            eps = 4 * xi + 4 * D * tol / R
            kap = beta**2 / c**2 - eps
            eta = (1 - c * xi) / (gamma * c**2 * U * (1 + xi)**2) - beta**2 / c**2 - eps
            if kap > 0 and D * tol < R / 2 and xi < 1 / c and cap < 2 * (1 + eta) / (1 - kap):
                break
            tol *= 0.5
        else:
            raise AssertionError("No certified tube")
        print(f"cap={cap:.8f} certified input radius={tol/ell:.9g}")



def symbolic_examples():
    import sympy as sp

    diagonal, off_scale, r = sp.symbols("a b r", positive=True)
    matrix = sp.Matrix([[diagonal, off_scale * r], [off_scale / r, diagonal]])
    gram = matrix.T * matrix
    K = (r + 1/r) / 2
    inner_sq = diagonal**2 + off_scale**2 * (K**2 - 1)
    assert sp.simplify(sp.trace(gram) - 2 * (off_scale**2 * K**2 + inner_sq)) == 0
    assert sp.simplify(gram.det() - (off_scale**2 * K**2 - inner_sq)**2) == 0
    R = sp.Rational
    W = sp.Matrix([[1, R(1, 4)], [R(1, 4), R(5, 4)]])
    Dminus = sp.diag(sp.sqrt(R(3, 4)), sp.sqrt(R(16, 25)))
    Dplus = sp.diag(1, sp.sqrt(R(24, 25)))
    assert min((Dminus * W * Dminus).eigenvals()) == R(3, 5)
    assert max((Dplus * W * Dplus).eigenvals()) == R(11, 10) + sp.sqrt(7)/10
    b = sp.Matrix([R(1, 2), R(2, 5)])
    wb = W * b
    B0 = max(wb[0], R(6, 5) * wb[1])
    assert B0 == R(3, 4) and R(9, 40) * 5 * B0 == R(27, 32)
    print("Exact DRS singular-value identity and coupled-shell extremal eigenvalues passed")

if __name__ == "__main__":
    symbolic_examples()
    drs()
    sharp_example()
    shells()
    print("\nAll deterministic checks passed.")
