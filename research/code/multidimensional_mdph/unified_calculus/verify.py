"""Exact checks for the nonnegative-lag estimates. Python 3.12, SymPy 1.14."""
from sympy import Matrix, Rational as Q, eye, zeros, symbols, factor, expand, kronecker_product


def moments(beta):
    m = len(beta)
    B = sum((i + 1) * x for i, x in enumerate(beta))
    C = B**2 + sum((i + 1)**2 * x for i, x in enumerate(beta))
    b = [sum(beta[i:]) for i in range(m)]
    A = [sum((j + 1 + B) * beta[j] for j in range(i, m)) for i in range(m)]
    c = [sum(A[j] + C * b[j] / (1 - B) for j in range(i, m)) for i in range(m)]
    assert B < 1 and c[0] == C / (1 - B)
    return B, C / (1 - B)**2, b, c


def lag_identity(beta):
    # One real coordinate suffices for these quadratic identities.
    m = len(beta)
    B, T, b, c = moments(beta)
    x = list(symbols(f'x0:{m+1}'))
    G, a = symbols('G a')
    u = [x[i] - x[i+1] for i in range(m)]
    z = sum(beta[i] * (x[0] - x[i+1]) for i in range(m))
    step = z - G

    def energy(history):
        return history[0]**2 + sum(
            c[i] * (history[i] - history[i+1])**2 - b[i] * history[i+1]**2
            for i in range(m))

    # Reconstruct both Jensen remainders from the vectors before telescoping.
    gaps = sum(beta[i] * ((i+1) * sum(t*t for t in u[:i+1]) - (x[0] - x[i+1])**2)
               for i in range(m))
    gaps += B * sum(bi * t*t for bi, t in zip(b, u)) - z*z
    gaps += c[0] * (sum(bi * (t-step)**2 for bi, t in zip(b, u))
                    + (1-B) * (-G/(1-B) - step)**2)
    minty = 2 * G * (x[0] + z) - (1+a) * G**2
    diff = energy([x[0]+step]+x[:-1]) - energy(x)
    assert expand(diff + (a-T)*G**2 + gaps + minty) == 0
    h = Matrix([*beta, -1])
    W = h*h.T
    for i in range(m):
        W[i, i] += beta[i]
    assert W.rank() == 1 + sum(t != 0 for t in beta)
    print(f"m={m} B={B} T={T} rank(W)={W.rank()} identity=exact")


def explicit_identities():
    a, s, rho, d, g, j, r, rp, y = symbols(
        'a s rho d g j r rp y')
    # Common distance increment with the weak Minty slope substituted.
    inc = -2*s*a*d*g + (2*s*rho + s*s)*g*g
    # EG+: nonnegative slack is an oracle row plus a weighted square.
    gamma = s * (2*a/(1+a) - 2*rho - s)
    eg_rhs = a*a*d*d - (g-d)**2 + (1-a)*(g - (1+a)*d)**2 / (1+a)
    assert factor(2*a*d*g - 2*a*g*g/(1+a) - eg_rhs) == 0
    gap = s * eg_rhs
    assert factor(inc + gamma*g*g + gap) == 0
    # OGDA+: the next memory bound uses one Lipschitz row.
    diff = inc + a * ((s*g+a*(g-d))**2 - (g-d)**2)
    gamma = s * (2*(a-rho) - s*(1+a)/(1-a))
    assert factor(diff + gamma*g*g + a*(1-a*a)*(g-d-s*g/(1-a))**2) == 0
    # Halpern: paired-call difference, with y = x_j - u.
    error, radius = symbols('error radius')
    yp = (j+1) * (y-r+error) / (j+2)
    potential = lambda k, z, v: k*(k+1)*v*v + 2*(k+1)*v*z
    gap = (j+1)*(j+2)*((rp-r)**2-2*(rp-r)*(yp-y))
    gap += 2*(j+1)*error*(r + (j+2)*(rp-r))
    assert factor(potential(j+1, yp, rp) - potential(j, y, r) - gap) == 0
    lower = (j+1)*((j+2)*r*r - 2*r*radius)
    dual = j*(j+1)*r*r/2 - 2*(j+1)*radius**2/(j+4)
    assert factor(lower - dual - (j+1)*((j+4)*r-2*radius)**2/(2*(j+4))) == 0
    print("EG+, OGDA+, Halpern quadratic balances=exact")


def native_check(beta, nu, w):
    """Independent original prox maps; exact infinite sum for stable data."""
    B, T, _, _ = moments(beta)
    eta = 1 - 2*nu - T
    mu = -nu*w*w/(1+w)
    P = Matrix([[1, -w], [-w, 1]])
    A = Matrix([[mu, w], [-w, mu]])
    assert P.is_positive_definite and 1+mu > 0
    assert (mu*eye(2) + nu*A.T*P.inv()*A).is_positive_semidefinite
    e, f = eye(2)[0, :], eye(2)[1, :]
    xp = (e - w*f) / (1+mu)
    yp = (f + w*(2*xp-e)) / (1+mu)
    prox = xp.col_join(yp)
    assert P*(eye(2)-prox) == A*prox
    row = Matrix([[1+sum(beta), *[-v for v in beta]]])
    current = prox * kronecker_product(row, eye(2))
    n = current.cols
    L = current.col_join(eye(n)[:-2, :])
    # Cohn reduction of real characteristic polynomial: a failed endpoint
    # inequality excludes stability; a strict reverse proves an exterior root.
    coeffs = L.charpoly().all_coeffs()
    while len(coeffs) > 1:
        lead, tail = coeffs[0], coeffs[-1]
        if abs(tail) > abs(lead):
            assert eta < 0
            print(f"PDHG nu={nu} omega={w} exterior root=certified")
            return
        assert abs(lead) > abs(tail)
        coeffs = [(lead*x - tail*y) / (lead**2-tail**2)
                  for x, y in zip(coeffs, reversed(coeffs))][:-1]
    assert eta >= 0
    if eta == 0:
        print(f"PDHG nu={nu} omega={w} stable fixed problem at class boundary")
        return
    Q0 = current.T*A.T*P.inv()*A*current
    # Solve the Stein equation in the space of real symmetric matrices.
    pairs = [(i,j) for i in range(n) for j in range(i+1)]
    entries = symbols(f'h0:{len(pairs)}')
    H = zeros(n)
    for v, (i, j) in zip(entries, pairs):
        H[i,j] = H[j,i] = v
    R = H - L.T*H*L
    coeff = Matrix([R[i,j] for i,j in pairs]).jacobian(entries)
    sol = coeff.inv(method='DM') * Matrix([Q0[i,j] for i,j in pairs])
    H = H.xreplace(dict(zip(entries, sol)))
    assert H - L.T*H*L == Q0
    initial = Matrix([1, 0] * (len(beta)+1))
    total = (initial.T * H * initial)[0]
    fraction = total * eta / (1-B)
    assert 0 < fraction <= 1
    print(f"PDHG nu={nu} omega={w} infinite sum/bound={fraction.evalf(12)}")
    return fraction


def physical_lag4():
    """Reconstruct a native PPA step attaining the LP optimum without any optimizer."""
    from json import loads
    from pathlib import Path
    from sympy import sqrt
    folder = Path(__file__).parent
    case = loads((folder / "lag4.json").read_text())
    cert = loads((folder / "lag4.certificate.json").read_text())
    I = eye(4)
    K = Matrix(case["curvature"]).applyfunc(Q)
    e4 = I[:, 3]
    q = Matrix([1,1,1,-1])
    proj = q*q.T/4
    S = sqrt(Q(3,5))*(I-proj) + sqrt(Q(1,5))*proj
    R = sqrt(Q(2,5))*(I-proj) + sqrt(Q(4,5))*proj
    assert (S*S + K - I).expand().is_zero_matrix and (R*R - K).expand().is_zero_matrix
    Sinv = sqrt(Q(5,3))*(I-proj) + sqrt(5)*proj
    assert (Sinv*S-I).expand().is_zero_matrix
    U = S.col_join(R)
    V = I.col_join(zeros(4))
    nodes = [Matrix(t).applyfunc(Q) for t in case["nodes"]]
    h = nodes[-1]
    normal0 = Q(9,10)*Sinv*e4
    normals = [(normal0+S*t).expand() for t in nodes]
    physical = [v.dot(v).expand() for v in normals]
    physical += sum([list((2*S*v).expand()) for v in normals], [])
    assert list(map(Q, cert["primal"])) == physical
    assert sum(Q(a)*d for a,d in zip(case["objective"], physical)) == Q(-3001,2400)
    # F = V * J * S^{-1} * U^T. Its kernel equals ker(U^T).
    a = (Sinv*normals[-1]).expand()
    J = e4*e4.T/a[3] + I - a*a.T/a.dot(a)
    assert a[3] == Q(5,4) and J.is_positive_definite and J*a == e4
    F = V*J*Sinv*U.T
    x = U*normal0
    y = x + V*h
    G = V*e4
    assert (F*y-G).expand().is_zero_matrix and (F*V - V*J).expand().is_zero_matrix
    assert (2*G.dot(y)).expand() == Q(-1,5)
    print("4D PPA physical LP witness: exact distance balance=-3001/2400")


if __name__ == '__main__':
    four = [Q(1,10), Q(1,30), Q(1,60)]
    edge = [Q(1,9), Q(1,24), Q(1,45)]
    for weights in ([Q(0)], [Q(1,3)], [Q(1,7), Q(1,11)], four, edge,
                    [Q(0), Q(1,16), Q(1,80), Q(0), Q(1,55)]):
        lag_identity(weights)
    assert moments(four)[:2] == (Q(13,60), Q(1549,2209))
    assert moments(edge)[1] == 1
    explicit_identities()
    ratios = [native_check(four, Q(1,10), Q(1,k)) for k in (20, 100, 1000)]
    assert ratios[0] < ratios[1] < ratios[2] and ratios[2] > Q(99,100)
    native_check(four, Q(1,5), Q(1,1000))
    native_check(edge, Q(0), Q(1,1000))
    physical_lag4()
