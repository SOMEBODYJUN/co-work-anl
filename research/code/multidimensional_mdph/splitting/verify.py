"""Recompute SPL-1 v1. Run with Python 3 and SymPy. No random sampling."""
from itertools import product
from platform import python_version

import mpmath as mp
import sympy as sp

R, Mat, eye, diag = sp.Rational, sp.Matrix, sp.eye, sp.diag
b = R(104, 25)
kappa = R(9, 8) * (1 + b**2)
A2 = diag(2, R(1, 2))
B2 = Mat([[2, R(624, 313)], [R(624, 313), R(1, 2)]])
U2 = Mat([[2, R(312, 313)], [0, R(25, 313)]])
J2 = Mat([[0, -1], [1, 0]])
H0 = Mat([[2, -1, 2], [2, 2, -1], [-1, 2, 2]]) / 3
R6 = diag(H0, eye(3))
A, B, U, J0 = [sp.kronecker_product(x, eye(3)) for x in (A2, B2, U2, J2)]
J = R6 * J0 * R6.T
Q = R6 * U * (eye(6) + B).inv()
s0 = Mat([1, 0, 0, 0, -1, 1]) / sp.sqrt(3)
s3 = sp.ones(3, 1) / sp.sqrt(3)


def directions(s, j, blocks):
    t = (eye(len(s)) + b * j) * s
    W = Mat.hstack(*(p * t for p in blocks))
    a = W.T * s
    return a, W.T * (eye(len(s)) - s * s.T) * W


def algebra():
    assert (eye(2) + B2).is_positive_definite and B2.det() < 0
    assert A2 * B2 != B2 * A2 and U2.T * U2 == A2 + B2
    inv_d = U2.inv().T * (eye(2) + A2) * (eye(2) + B2) * U2.inv()
    assert inv_d == R(9, 4) * (eye(2) - b * J2)
    assert H0.T * H0 == eye(3)
    assert H0 + H0.T - eye(3) == sp.ones(3, 3) / 3
    assert J.T == -J and J.T * J == eye(6)
    assert 2 * kappa * Q * (eye(6) + A).inv() * U.T * R6.T == eye(6) + b * J
    assert b**2 / (4 * (1 + b**2)) > R(1, 5)
    assert 22 + 11 / (1 - R(11, 1000)) < 34
    h = R(1, 100000)
    rho = (1 + h) * (2 + h) / 2
    assert 1 + 2 * R(1002, 1000) * sp.sqrt(1 + b**2) < 11
    assert R(3, 5) + sp.sqrt(1 + b**2) / 20 < R(815, 1000)
    bound = (R(815, 1000) + (rho - 1) * 2 * sp.sqrt(1 + b**2))**2
    bound += 34 * h * rho**2 * 4 * (1 + b**2)
    assert bound < R(84, 100)**2

    blocks = [diag(*([int(i == j) for j in range(3)] * 2)) for i in range(3)]
    a, tangent = directions(s0, J, blocks)
    assert a == Mat([-237, 179, 283]) / 225
    assert tangent.is_positive_definite and a.dot(a) == R(168299, 50625)
    assert R(3, 5) * a.dot(Mat([-1, 1, 1])) - sp.sqrt(1 + b**2)/20 > R(164, 100)
    assert (eye(3) - Mat([1, 1, 2]) * Mat([[1, 1, 2]]) / 7).eigenvals()[R(1, 7)] == 1
    c = 1 / (2*kappa - 1)
    assert 2*kappa*c / (1+c) == 1
    a3, tangent3 = directions(s3, diag(J2, 0), [diag(1, 0, 0), diag(0, 1, 1)])
    assert tangent3.is_positive_definite and a3.dot(a3) > 2
    assert a3 == Mat([1-b, 2+b]) / 3
    print("Exact normal coefficients 6D", a.T, "squared norm", a.dot(a))
    print("Exact normal coefficients 3D", a3.T, "squared norm", a3.dot(a3))
    for signs in product((-1, 1), repeat=3):
        E = diag(*(signs * 2))
        N = (E * J - J * E) / 2
        assert (E + b * N)**2 == eye(6) + b**2 * N**2
        expected = {0: 6} if len(set(signs)) == 1 else {0: 2, R(5, 9): 4}
        assert (N**2).eigenvals() == expected
    print("Eight cube vertices exact, critical delta", sp.N(1/sp.sqrt(1 + 5*b**2/9), 14))
    print("Squared contraction upper bound on the correlated band", sp.N(bound, 12))


def real(x):
    return mp.mpf(str(sp.N(x, mp.mp.dps + 4)))


def numeric_matrix(x):
    return mp.matrix([[real(v) for v in row] for row in x.tolist()])


def test_prox(a, g, u, rot, j, s, lam, e):
    """One original step with both proximal solves. Check the reduced map only afterwards."""
    a, g, u, rot, j, s = map(numeric_matrix, (a, g, u, rot, j, s))
    n = len(s)
    I = mp.eye(n)
    C = a + g
    q = rot * u * (I+g)**-1
    relaxation = mp.diag(list(map(real, lam)))
    w = (1+e)*s
    z = mp.lu_solve(q, w)
    x = mp.lu_solve(I+g, z)
    energy = mp.norm(u*x)**2
    assert energy < 2
    grad_h = (real(kappa)*(energy-1)-1)*C*x
    y = mp.lu_solve(I+a, 2*x-z-grad_h)
    assert mp.norm((I+a)*(x-y) - (C*x+grad_h)) < mp.mpf("1e-65")
    z_next = z + mp.lu_solve(q, relaxation*q*(y-x))
    w_next = q*z_next
    rho = (1+e)*(2+e)/2
    t = (I + real(b)*j)*s
    assert mp.norm(w_next-(w-e*rho*relaxation*t)) < mp.mpf("1e-65")
    ratio = (mp.norm(w_next)-1) / e
    assert ratio**2 <= (1-rho*mp.fdot(s, relaxation*t))**2 + 34*abs(e)*rho**2*mp.norm(relaxation*t)**2
    return ratio


def numerical():
    mp.mp.dps = 80
    six = (A, B, U, R6, J, s0)
    e = mp.mpf("1e-6")
    for orientation in (1, -1):
        outcomes = []
        for sigma, p, q, r in product((-1, 1), repeat=4):
            lam = [1 + R(3, 5)*sigma*theta + R(1, 20)*zeta
                   for theta, zeta in zip((orientation, 1, 1), (p, q, r))]
            for delta in [e, -e]:
                outcomes.append(abs(test_prox(*six, lam*2, delta)))
        if orientation == 1:
            assert max(outcomes) < mp.mpf(".84")
        else:
            assert min(outcomes) > mp.mpf("1.64")
        print("6D raw prox, theta1", orientation, "distance ratio range",
              mp.nstr(min(outcomes), 11), mp.nstr(max(outcomes), 11))
    ratio = test_prox(*six, [1]*6, e)
    assert abs(ratio/e - real((b**2-3)/2)) < mp.mpf("1e-4")
    print("6D equal steps, e_next/e^2", mp.nstr(ratio/e, 11))
    c = 1 / (2*kappa-1)
    three = (diag(A2, 0), diag(B2, c), diag(U2, sp.sqrt(c)), eye(3), diag(J2, 0), s3)
    for p, q in product((-1, 1), repeat=2):
        ratio = test_prox(*three, [1 + R(i, 10) for i in [p, q, q]], e)
        assert abs(ratio) < mp.mpf(".43")
    print("3D raw prox, four vertices below 0.43")


if __name__ == "__main__":
    print("Python", python_version(), "SymPy", sp.__version__, "mpmath", mp.__version__)
    algebra()
    numerical()
