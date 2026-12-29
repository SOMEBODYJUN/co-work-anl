"""Deterministic audits of the identities in ../../topics/bregman_mdph/splitting_games.md.

No network or inputs. Run with python3 and mpmath 1.3.0. Signed means m in
(-1,1) denote probabilities ((1+m)/2,(1-m)/2). θ = atanh(m) is the true
half log-odds. Each binary loss vector is (g,-g), so Δθ=-ηg.
"""
import mpmath as mp

mp.mp.dps = 100
q = mp.mpf
tol = q("1e-78")
errors = []
checks = []


def eq(a, b):
    errors.append(abs(a - b))
    assert errors[-1] < tol, (a, b, errors[-1])


def le(a, b):
    checks.append(max(q(0), a - b))
    assert checks[-1] < tol, (a, b, checks[-1])


def norm2(v):
    return mp.fdot(v, v)


def tanh(v):
    return v.apply(mp.tanh)


def entropy_div(u, v):
    """Bernoulli relative entropy, directly in probabilities."""
    return mp.fsum((1 + e * a) / 2 * mp.log((1 + e * a) / (1 + e * b))
                   for a, b in zip(u, v) for e in (-1, 1))


def energy(theta):
    return mp.fsum(mp.log(mp.cosh(x)) for x in theta)


J = mp.matrix([[0, 1], [-1, 0]])
zero = mp.matrix([0, 0])


def harmonic():
    """Check actual OFTRL and EGFTRL iterates, plus a continuum of WMEQ."""
    t0 = mp.matrix(["0.72", "-0.6"])
    x0 = tanh(t0)
    eq(energy(t0), entropy_div(zero, x0))
    eta = q("0.49")
    # WMEQ = {0,0} x [-1,1] by a third zero-loss player.
    direction = -eta * J * x0
    y = mp.matrix([x0[0], x0[1], q("0.35")])
    anchor = mp.matrix([0, 0, y[2]])
    for t in (-2, 0, q("0.25"), 1, 3):
        u = tanh(t0 + t * direction)
        w = mp.matrix([u[0], u[1], y[2]])
        eq(entropy_div(anchor, w) - entropy_div(y, w), energy(t0))
    eq(energy(t0 + direction) - energy(t0), entropy_div(x0, tanh(t0 + direction)))
    assert energy(t0 + direction) > energy(t0)

    z, old = t0 + direction, x0
    base, phi = t0, q(0)
    eg = t0
    eg_step = q("0.93")
    N = 100
    for k in range(1, N + 1):
        x, b = tanh(z), tanh(base)
        eq(norm2(z - (base - eta * J * old)), 0)
        pred = 2 * J * x - J * old
        znext = z - eta * pred
        bnext = znext + eta * J * x
        eq(norm2(bnext - (base - eta * J * x)), 0)
        a2 = norm2(x - b)
        le(norm2(b - old) / 2, phi)
        phi_next = eta**2 * norm2(J * (x - old)) / 2
        potential = energy(base) + phi
        eq(energy(bnext) - energy(base),
           -entropy_div(x, b) - entropy_div(tanh(bnext), x)
           + eta * mp.fdot(J * (old - x), tanh(bnext) - x))
        le(energy(bnext) + phi_next - potential,
           -(1 - 4 * eta**2) * (a2 / 2 + phi))
        le(energy(z), (1 + eta + 2 * eta**2) * potential)
        z, old, base, phi = znext, x, bnext, phi_next

        egx = tanh(eg)
        mid = tanh(eg - eg_step * J * egx)
        new = eg - eg_step * J * mid
        le(energy(new) - energy(eg), -(1 - eg_step**2) * norm2(mid - egx) / 2)
        eg = new
    print("harmonic initial E, OFTRL E101, EGFTRL E100:",
          *(mp.nstr(v, 15) for v in (energy(t0), energy(z), energy(eg))))

    def eg_update(x, step):
        return x - step * J * tanh(x - step * J * tanh(x))
    for step in (q("0.85"), q(1), q("1.1")):
        Jac = mp.matrix(2)
        for i in range(2):
            for j in range(2):
                e = mp.eye(2)[:, j]
                Jac[i, j] = mp.diff(lambda t: eg_update(t * e, step)[i], 0)
        eq(mp.det(Jac), 1 - step**2 + step**4)
        eq(norm2(Jac[:, 0]), mp.det(Jac))
        print("EGFTRL eta, linearized modulus squared:", step, mp.nstr(mp.det(Jac), 20))


def coupled():
    """Four-player nonharmonic finite game. Both blocks actually interact."""
    c, delta = q(2), q(1) / 16
    eta, eta0 = q(1) / 8, q(1) / 4
    lo, hi = 1 - 2 * delta, 1 + 2 * delta
    kappa = lambda f: 1 + delta * (f[0] + f[1])
    e0 = mp.log(mp.cosh(q("0.5")))
    m = mp.sech(mp.acosh(mp.exp(e0)) + eta0 * hi) ** 2
    H = hi + 2 * c * delta / (m * lo)
    rho = 1 - (1 - (eta * H)**2) * m**2 * eta**2 * lo**2 * mp.exp(-2 * e0)
    assert 0 < eta * H < 1 and 0 < rho < 1
    print("coupled eta*H, static contraction rho:", mp.nstr(eta * H, 18), mp.nstr(rho, 18))
    radius = q("1e-4")
    cutoff = mp.log(mp.cosh(radius))
    m0 = mp.sech(radius + eta0 * hi)**2
    h0 = hi + 2 * c * delta / (m0 * lo)
    a0 = (1 - (eta * h0)**2) * m0**2 * lo**2
    d0 = c**2 * (1 + eta * hi)**2
    cap = q(1) / 8
    normalized = mp.sech(cap)**2 * c**2 / (c**2 + hi**2)
    print("certified uniform normalized curvature:", mp.nstr(normalized, 17))
    for label, ratio in (("direct", 1), ("uniform", (c**2 + lo**2) / (c**2 + hi**2))):
        a_cert = a0 - (1 - mp.sech(cap)**2 * ratio) * d0
        rho_cert = 1 - a_cert * eta**2 * mp.exp(-2 * cutoff)
        total_change = eta * c * (1 + eta * hi) * mp.sqrt(2 * cutoff) / (1 - mp.sqrt(rho_cert))
        assert 0 < rho_cert < 1 and q(1) / 24 + total_change < cap
        print(label, "A, rho, summed motion bound:", *(mp.nstr(v, 16) for v in (a_cert, rho_cert, total_change)))

    def eg(z, p):
        r, f = tanh(z), tanh(p)
        rm = tanh(z - eta * kappa(f) * J * r)
        fm = tanh(p - eta * c * J * r)
        dn, dt = -eta * kappa(fm) * J * rm, -eta * c * J * rm
        le(m**2 * eta**2 * lo**2 * norm2(r), norm2(rm - r))
        le(norm2(kappa(fm) * J * rm - kappa(f) * J * r), H**2 * norm2(rm - r))
        le(energy(z + dn), rho * energy(z))
        eq(energy(z), entropy_div(zero, r))
        eq(energy(z + dn) - energy(z),
           -entropy_div(rm, r) - entropy_div(tanh(z + dn), rm)
           + eta * mp.fdot(kappa(f) * J * r - kappa(fm) * J * rm, tanh(z + dn) - rm))
        return dn, dt

    eps = q("1e-28")
    z, p = mp.matrix([mp.atanh(eps), 0]), zero
    dn, dt = eg(z, p)
    set_diff = energy(z + dn) - energy(z)
    frozen_diff = set_diff + entropy_div(tanh(p), tanh(p + dt))
    assert set_diff < 0 < frozen_diff
    # Exact analytic identities elsewhere are checked at 1e-78. Taylor
    # remainders divided by eps² have first-order asymptotic error.
    errors_taylor = [abs(set_diff / eps**2 - eta**2 * (eta**2 - 1) / 2),
                     abs(frozen_diff / eps**2 - eta**2 * ((1 + c**2)*eta**2 + c**2 - 1) / 2)]
    assert max(errors_taylor) < q("1e-26")
    print("set and frozen changes / eps²:", *(mp.nstr(t / eps**2, 17) for t in (set_diff, frozen_diff)))
    print("max Taylor coefficient error:", mp.nstr(max(errors_taylor), 8))

    z, p = mp.matrix(["0.3", "-0.2"]), mp.matrix(["0.1", "0.35"])
    le(energy(z), e0)
    M = max(map(abs, p)) + eta * c * (1 + eta * hi) * mp.sqrt(2 * e0) / (1 - mp.sqrt(rho))
    min_curvature = mp.inf
    for k in range(120):
        dn, dt = eg(z, p)
        if k in (0, 1, 50, 119):
            def B(t):
                return energy(z + t * dn) - entropy_div(tanh(z), tanh(z + t * dn)) - entropy_div(tanh(p), tanh(p + t * dt))
            eq(B(0) + mp.diff(B, 0) - B(1), entropy_div(tanh(p), tanh(p + dt)))
            for t in (0, q(1) / 3, q(1)):
                curv = -mp.diff(B, t, 2)
                eq(curv, mp.fsum(d**2 * mp.sech(u + t * d)**2 for d, u in zip(dt, p)))
                le(mp.sech(M)**2 * norm2(dt), curv)
                assert curv > 0
                min_curvature = min(min_curvature, curv / (norm2(dt) + norm2(dn)))
        z, p = z + dn, p + dt
    print("coupled E120, min sampled normalized curvature:", mp.nstr(energy(z), 16), mp.nstr(min_curvature, 16))


def splitting():
    """Check DRE constants for TP v4 and the 2020 author version."""
    gamma = q("0.9")
    s = 1 + gamma
    u = s / (1 + gamma)
    v = 2*u-s
    sn = s + v - u
    envelope = lambda y: (1 - gamma) * (y / (1 + gamma))**2 / 2
    decrease = envelope(s) - envelope(sn)
    b = 1 / (2 * gamma)
    old = b * (s - sn)**2 / (1 + gamma)**2
    new = (b + q("0.5") - gamma) * (s - sn)**2 / (1 + gamma)**2
    le(new, decrease)
    assert decrease < old
    eq(v, (1 - gamma) * (u - v) / gamma)
    assert v > (1 - gamma) * (u - v) / (2 * gamma)
    print("TP corrected bound, DRE drop, v4 bound:", *(mp.nstr(x, 15) for x in (new, decrease, old)))
    gamma, relax = q("0.75"), q(3)
    b = (2 - relax) / (2 * relax * gamma)
    eq(b + (q("0.5") - gamma / relax) / relax, -q(5) / 36)
    eq(b + (q("0.5") - gamma / relax), q(1) / 36)
    # TP-compatible nonconvex DRS: phi1=0, phi2=(x²-1)², gamma=1/8.
    vv = q("0.2")
    ss = vv + vv * (vv**2 - 1) / 2
    eq(ss, q("0.104"))
    assert 0 < ss < vv < q("0.5")
    print("TP distance to DRS Fix increases:", ss, "->", vv)


if __name__ == "__main__":
    print("mpmath", mp.__version__, "dps", mp.mp.dps, "deterministic")
    harmonic()
    coupled()
    splitting()
    print("identity checks, max abs error:", len(errors), mp.nstr(max(errors), 8))
    print("inequalities, max violation:", len(checks), mp.nstr(max(checks), 8))
