"""Exact checks for AD4-v1. Python >=3.10, SymPy. No random sampling."""
from collections import Counter
from itertools import combinations, product
import sympy as sp

R, eye, diag = sp.Rational, sp.eye, sp.diag
P4 = sp.ones(4) / 4
H4 = eye(4) - 2 * P4
a, eta, c = R(3, 4), R(1, 4), R(1, 3)
A4, B4 = a * H4, eye(4) + a * H4
assert H4**2 == eye(4)
lift = lambda M: sp.kronecker_product(M, eye(2))
A, B, F = lift(A4), lift(B4), lift(eye(4) - A4)
assert B * F == (1 - a*a)*eye(8)
assert R(1, 6)*R(55, 6) > R(25, 21)**2


def pos(M):
    """Sylvester's criterion in exact arithmetic."""
    return M == M.T and all(M[:j, :j].det() > 0 for j in range(1, M.rows+1))


def check_lmi(lam):
    D = diag(*lam)
    M = D - A4 * D * A4
    t2 = sum(lam) * sum(1/x for x in lam) / 16
    assert pos(M) == (t2 < R(625, 576))
    assert pos(6 * (1 - a*a)*B4 - M)
    return t2


def param(eps, d=R(3, 10)):
    return tuple(1 + d*x for x in eps)


signs = list(product([-1, 1], repeat=4))
critical = [check_lmi(param(eps, R(7, 25))) for eps in signs]
assert max(critical) == R(625, 576) and critical.count(max(critical)) == 6
trim = []
for j in range(4):
    for eps in product([-1, 1], repeat=3):
        trim.append(check_lmi(param(eps[:j] + (0,) + eps[j:])))
assert max(trim) == R(15577, 14560) < R(625, 576)
odd, even = ([eps for eps in signs if sp.prod(eps) == k] for k in (-1, 1))
for J in combinations(range(4), 3):
    def marginal(law):
        return Counter(tuple(eps[i] for i in J) for eps in law)
    assert marginal(odd) == marginal(even) and len(marginal(odd)) == 8
assert set(check_lmi(param(eps)) for eps in odd) == {R(391, 364)}
assert R(391, 364) * R(7001, 6999) < R(625, 576)
assert sum(1 for eps in even if check_lmi(param(eps)) > R(625, 576)) == 6
print("16 vertices, delta=7/25, singular =", critical.count(max(critical)))
print("32 triple sections, delta=3/10, max product =", max(trim))
print("four triple marginals identical, odd product = 391/364")


def physical(v):
    """Compute C_s, Gram and tangent Gram in original coordinates s=F^(1/2)v."""
    assert (v.T * F * v)[0] == 1
    C = c * B.inv() * diag(*[v[i:i+2, :] for i in range(0, 8, 2)])
    G, alpha = C.T * F * C, C.T * F * v
    return C, G, alpha, G - alpha * alpha.T


bad = (1, 1, -1, -1)
def near_bad(y):
    z = sp.Matrix([u for sign in bad for u in (1 - 7*sign, y)])
    return z / sp.sqrt((z.T*F*z)[0])


s0 = near_bad(0)
sv = near_bad(R(1, 4))
_, _, beta, tangent0 = physical(s0)
_, _, betav, tangent1 = physical(sv)
Lbad = sp.Matrix(param(bad))
assert beta.dot(Lbad) == -R(1, 42) and tangent0.rank() == 3
assert betav.dot(Lbad) == -R(4, 301) and pos(tangent1)
assert -R(4, 301) + R(4, 10000) < -R(1, 100)
print("bad limiting ratios =", 1 - beta.dot(Lbad), 1 - betav.dot(Lbad))
print("tangent Gram ranks =", tangent0.rank(), tangent1.rank())

# Obstruction for every constant SPD metric at delta=1/4.
z = sp.Matrix([1, -sp.sqrt(7)]) / sp.sqrt(8)
d = R(1, 4)
T = sp.Matrix([[4, 4*sp.sqrt(7)*d], [4*d/(7*sp.sqrt(7)), R(4, 7)]])
parts = tuple(z[i]*(T*z)[i] for i in range(2))
assert parts == (-R(3, 8), R(27, 56))
assert sum(abs(x) for x in parts)**2 > 6*sum(parts)
print("constant SPD test =", parts, "lower/upper =", sum(map(abs, parts))**2, 6*sum(parts))

# The four-dimensional simplex.
v0 = sp.Matrix([-1, 1, 1, -1, 2, 0, 2, 0]) / 3
C, G, alpha, U = physical(v0)
assert alpha == sp.Matrix([-46, 50, 100, 100]) / 189
assert 35721*U == sp.Matrix([[4112, -3856, -1556, -1556],
                              [-3856, 3728, 1156, 1156],
                              [-1556, 1156, 2456, 2312],
                              [-1556, 1156, 2312, 2456]])
assert pos(U - eye(4)/2000)
X0 = sp.Matrix([[250, 250, 250, 125], [130, 30, 30, 401],
                [25, 75, 25, 401], [25, 25, 75, 401]])/250
p = sp.ones(4, 1)*63/68
eps = R(1, 100000)
X = (1 - eps)*X0 + eps*p*sp.ones(1, 4)
assert alpha.T*X0 == sp.Matrix([[0, 0, 0, 2]]) and alpha.dot(p) == 1
assert (X0 - p*sp.ones(1, 4)).det() == -R(567, 10625)
assert X.det() != 0 and 0 < min(X) <= max(X) < 2
assert pos(X.T*U*X - eye(4)/10000)
assert (X.T*X).trace() < 13
delta_diag = X[:, 3].dot((U - diag(*U.diagonal()))*X[:, 3])
assert delta_diag > R(35, 100)
print("simplex exact rank gap > 1/10000 vs allowed <", 8*eps)
print("fourth vertex discarded off-diagonal =", delta_diag)

# Reconstruct actual proximal optimalities and outputs on both sides of S.
# Reverse parametrization by rho makes every nonlinear identity exact.
tested = 0
for rho in (1-R(1, 10**8), 1+R(1, 10**8)):
    r = rho * (1 - eta + eta*rho**2)
    v, u = r*v0, rho*v0
    d = A*v
    grad_g = eta*((u.T*F*u)[0]-1)*F*u - A*u
    assert grad_g + u - (v-d) == sp.zeros(8, 1)
    for lam in [p, *X.columnspace(), *(sp.Matrix(param(sign)) for sign in signs)]:
        L = lift(diag(*lam))
        b = v + L*(u-v)
        vp = B.inv()*(b+d)
        dp = d + b-vp
        assert A*vp == dp
        assert vp == v - (r-rho)*C*lam/c
        assert grad_g+dp == (L-eye(8))*(u-v) - (vp-v)
        assert u-vp == (u-v) - (vp-v)
        tested += 1
print("exact original proximal and KKT checks =", tested)


# At the scalar endpoint even a nonzero input can land at the extra KKT point.
ell = R(1, 2)
rho = sp.sqrt(5)
r = rho*(1 - eta + eta*rho**2)
assert r == 2*sp.sqrt(5)
assert r - ell*(r-rho)/(1-a) == 0
print("scalar endpoint 1/2, r=2*sqrt(5) in mean subspace: r_next = 0")
