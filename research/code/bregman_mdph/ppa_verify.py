"""Finite checks for ../../topics/bregman_mdph/ppa.md. Run with python3 ppa_verify.py."""
import json
import platform
import sympy as sp
import mpmath as mp


mp.mp.dps = 100
D = mp.mpf
tol = D("1e-80")
max_error = D(0)
checks = 0
strict = 0


def zero(error):
    global checks, max_error
    checks += 1
    max_error = max(max_error, abs(error))
    assert abs(error) < tol, error


def positive(value):
    global strict
    strict += 1
    assert value > 0, value


def nstr(value):
    return mp.nstr(value, 32)


def norm2(v):
    return mp.fdot(v, v)


def vec(*a):
    return mp.matrix(list(a))


def symbolic():
    L, m, gam, mu, b, a = sp.symbols("L m gam mu b a", positive=True)
    c = (m - gam) / L
    theta = c * m / (4 * L)
    p, q = sp.symbols("p q", real=True)
    s = 2 - sp.sqrt(3)
    quartic = (p ** 4 - q ** 4) / 4 - q ** 3 * (p - q)
    opposite = (q ** 4 - p ** 4) / 4 - p ** 3 * (q - p)
    identities = [
        1 / a + (1 - 1 / a) * b - (b + (1 - b) / a),
        (1 - a) / a + 1 - 1 / a,
        -4 * theta**2 * L / m + 2 * c * theta - c**2 * m / (4 * L),
        (1 + mu / L)**2 - (1 + 2 * mu / L) - (mu / L)**2,
        4 * quartic - (p - q)**2 * (p**2 + 2 * p * q + 3 * q**2),
        4 * (quartic - s * opposite)
        - (p - q)**2 * (1 - 3 * s) * (p + (2 + sp.sqrt(3)) * q)**2,
    ]
    for expression in identities:
        assert sp.simplify(expression) == 0
    return len(identities)


def lee_kim():
    # F = L (qQ-I), h=L||.||²/2. Includes strict weak, boundary and expansion.
    L = D(3)
    Q = mp.matrix([[3, -4], [4, 3]]) / 5
    initial = vec(2, -1)
    results = []
    for q in (D("0.9"), D(1), D("1.1"), D("1.5")):
        gamma = L * (1 - 3 * q / 5)
        rhoL = 2 * (1 - 3 * q / 5) / (1 + q**2 - 6 * q / 5)
        F = L * (q * Q - mp.eye(2))
        x = initial
        steps = []
        residual = []
        b = 1 - rhoL
        E0 = L * norm2(initial) / 2
        for k in range(1, 16):
            y = Q.T * x / q
            w = F * y
            d = L * norm2(x - y) / 2
            steps.append(d)
            residual.append(norm2(w))
            zero(mp.norm(w - L * (x - y)))
            zero(mp.fdot(w, y) + rhoL * norm2(w) / (2 * L))
            zero(L * (norm2(x) - norm2(y)) / 2 - b * d)
            zero(norm2(w) - 2 * L * d)
            zero(norm2(y) - norm2(initial) / q**(2 * k))
            if q > 1:
                correction = rhoL / max(D(1), 2 * gamma / L)
                improved = E0 / (k * b + correction)
                positive(E0 / (k * b) - improved)
                positive(improved - min(steps))
                positive(2 * L * improved - min(residual))
            elif q == 1:
                zero(d - steps[0])
                zero(norm2(w) - residual[0])
                positive(d)
                positive(residual[0])
            else:
                positive(norm2(y) - norm2(x))
            x = y
        results.append({"q": nstr(q), "rhoL": nstr(rhoL),
                        "energy15_over_initial": nstr(norm2(x) / norm2(initial))})

    # Non-quadratic BPP. h(t)=mt²/2+(L-m)log cosh t, F=-gam I+J skew.
    # Start from x_k, construct the initial point by inverting grad h.
    m, L = D(2), D(3)
    grad = lambda x: m*x + (L-m)*mp.tanh(x)
    h1 = lambda x: m*x*x/2 + (L-m)*mp.log(mp.cosh(x))
    grad2 = lambda x: vec(*[grad(t) for t in x])
    h2 = lambda x: mp.fsum(h1(t) for t in x)
    def divergence(u, v):
        return h2(u) - h2(v) - mp.fdot(grad2(v), u-v)

    for gamma in map(D, ["0", "0.4", "1", "1.5", "1.98"]):
        F = mp.matrix([[-gamma, -4], [4, -gamma]])
        rho = 2*gamma/(gamma**2 + 16)
        b = 1 - rho*L
        positive(b)
        y = vec(1, -1)
        z = vec(0, 0)
        steps = []
        for k in range(1, 9):
            w = F * y
            target = grad2(y) + w
            x = vec(*[mp.findroot(lambda t: grad(t)-u, u/m) for u in target])
            step = divergence(y, x)
            steps.append(step)
            E0 = divergence(z, x)
            zero(mp.norm(grad2(x) - grad2(y) - w))
            zero(E0 - divergence(z, y) - step - mp.fdot(y, w))
            zero(mp.fdot(w, y) + rho * norm2(w)/2)
            if gamma > 0:
                C = rho*L/max(D(1), 2*gamma/m)
            else:
                C = (m-gamma)**2*m/(4*L**3) if k >= 2 else D(0)
            positive(E0 / (k*b + C) - min(steps))
            if C > 0:
                positive(E0 / (k*b) - E0 / (k*b + C))
            y = x

    # For k=1 and rho=0 the normal cone at the singleton solves in one step.
    p = vec(-2, 3)
    graph_value = grad2(initial) - grad2(p)
    d1 = h2(p) - h2(initial) - mp.fdot(grad2(initial), p-initial)
    E0 = mp.fdot(grad2(initial), initial) - h2(initial) + h2(p) - mp.fdot(grad2(initial), p)
    zero(E0 - d1)
    positive(d1)
    positive(norm2(graph_value))  # selected graph value need not minimize at p
    # Strong MVI: F=mu I and h=L||x||^2/2, equality each step.
    mu = D("1.25")
    E = L * norm2(initial) / 2
    x = initial
    for k in range(1, 16):
        y = x / (1 + mu/L)
        zero(mp.norm(mu*y - L*(x-y)))
        zero(L * norm2(y)/2 - E / (1 + mu/L)**(2*k))
        positive(E/(1 + 2*mu/L)**k - L*norm2(y)/2)
        x = y
    return results


def laude_patrinos():
    s = 2 - mp.sqrt(3)
    h = lambda v: mp.fsum(a**4 for a in v) / 4
    g = lambda v: vec(*[a**3 for a in v])
    D_h = lambda v, w: h(v) - h(w) - mp.fdot(g(w), v-w)
    rho = D("0.25")
    delta = 1 - rho
    threshold = delta * (1 + s)
    # A = 0, T^{-1} = -rho*g. Exact anisotropic update and dual profile.
    cube_root = lambda t: mp.sign(t) * mp.root(abs(t), 3)
    solve = lambda x: vec(*[cube_root(a/delta) for a in x])
    for lam in (D("0.75"), D("0.9"), threshold):
        x = vec(2, -3)
        for k in range(16):
            v = solve(x)
            z = x - g(v)
            new = x - lam * g(v)
            w = solve(new)
            zero(mp.norm(z + rho*g(v)))
            zero(mp.norm(new - (1-lam/delta)*x))
            zero(h(v) - h(w) - (delta/lam)*D_h(v,w)
                 - (delta/lam - 1)*D_h(w,v))
            for t in map(D, ["-0.5", "0.4", "1"]):
                u = v + t*(w-v)
                zero(h(u) - D_h(u, v) - h(v) - t * mp.fdot(g(v), w-v))
            if mp.norm(x) > 0:
                positive(h(v) - h(w))
            x = new

    # The infimum on an equal level is approached from above.
    ratios = []
    for k in (1, 2, 4, 8):
        t = D(10)**(-k)
        v = vec(t, 1)
        u = vec(-s*t, mp.root(1 + (1 - s**4)*t**4, 4))
        zero(h(u) - h(v))
        ratio = D_h(v,u) / D_h(u,v)
        positive(ratio - s)
        if ratios:
            positive(ratios[-1] - ratio)
        ratios.append(ratio)
    t = D("0.1")
    v = vec(t, 1)
    u = vec(-s*t, mp.root(1 + (1 - s**4)*t**4, 4))
    w = v + D("1.001") * (u-v)
    lam = D("0.98")
    positive(lam - threshold)
    positive(h(w) - h(v))
    x0 = vec(1, -2)
    diff = w-v
    b = -lam*g(v) - delta*(g(w) - g(v))
    xi = mp.fdot(b, diff) / norm2(diff)
    positive(xi)
    K = xi * mp.eye(2) + (b*diff.T - diff*b.T) / norm2(diff)
    A = lambda z: x0 - delta*g(v) + K*(z-v)
    inverse_T = lambda z: A(z) - rho*g(z)
    x1 = x0 - lam*g(v)
    zero(mp.norm(K*diff-b))
    zero(mp.norm(K + K.T - 2*xi*mp.eye(2)))
    zero(mp.norm(x0-g(v) - inverse_T(v)))
    zero(mp.norm(x1-g(w) - inverse_T(w)))
    # Independently solve both nonlinear inclusions, starting away from the pair.
    for x, expected in [(x0, v), (x1, w)]:
        def system(a, b):
            z = vec(a, b)
            return tuple(A(z) + delta*g(z) - x)
        computed = mp.findroot(system, (D("0.3"), D("0.75")))
        zero(mp.norm(computed - expected))

    # Euclidean endpoint with lambda=2(1-rho)=1 gives a nonzero two-cycle.
    x = x0
    for k in range(10):
        v0 = x / D("0.5")
        x_next = x - v0
        zero(mp.norm(x_next - (-1)**(k+1) * x0))
        positive(norm2(v0))
        x = x_next
    return {"quartic_beta": nstr(s), "lambda_threshold_rho_1_4": nstr(threshold),
            "level_ratios": list(map(nstr, ratios)), "lambda_attack": nstr(lam),
            "energy_increase": nstr(h(w) - h(v)), "symmetric_part": nstr(xi)}


if __name__ == "__main__":
    result = {"python": platform.python_version(), "mpmath": mp.__version__,
              "sympy": sp.__version__, "dps": mp.mp.dps, "symbolic": symbolic(),
              "LK": lee_kim(), "LP": laude_patrinos()}
    result.update(equality_checks=checks, positive_checks=strict, max_abs_error=nstr(max_error))
    print(json.dumps(result, ensure_ascii=False, indent=2))

