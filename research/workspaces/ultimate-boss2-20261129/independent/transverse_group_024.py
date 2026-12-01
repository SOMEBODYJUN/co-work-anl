"""Integral representations of the actual old and transverse maps on the R016 member."""
from hashlib import sha256
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

HERE = Path(__file__).resolve().parent
I = sp.eye(20)
F = I[:, 19]
E = sp.eye(8)
degree = sp.Matrix([3, 1, 1, 1, 1, 1, 1, 1])
height = degree * degree.T - sp.diag(1, -1, -1, -1, -1, -1, -1, -1)
h1 = E[:, 1] + E[:, 2] - E[:, 3] - E[:, 4]
h2 = E[:, 1] + E[:, 2] - E[:, 3] - E[:, 5]
Z = sp.Matrix.hstack(h1, h2) / 2


def changed_matrices():
    data = (HERE / "actual_operator_022.out").read_bytes()
    assert sha256(data).hexdigest() == "5755391c981c2d755cc798c9ad06e2dc3b922e887b0fa74d385dc2233da67cf4"
    lines = data.decode().splitlines()
    matrices = []
    for label in ("U = pullback, y to x", "V = U^-1 = pushforward, x to y"):
        start = lines.index(label) + 1
        matrices.append(sp.Matrix([list(map(int, row.split())) for row in lines[start:start + 20]]))
    return matrices


def unpack(x):
    return sp.Matrix([[x[0], x[1]], [x[1], x[2]]]), sp.Matrix.hstack(x[3:11, :], x[11:19, :]), x[19]


def pack(q, lam, d):
    return sp.Matrix([q[0, 0], q[0, 1], q[1, 1], *lam[:, 0], *lam[:, 1], d])


def mixed(x, y):
    return (x.T * height * y).trace()


def old_element(basis, shifts):
    def pull(x):
        q, lam, d = unpack(x)
        new_q = basis.T * q * basis
        new_lam = (lam - shifts * q) * basis
        new_d = d - mixed(lam, shifts) + mixed(shifts, shifts * q) / 2
        return pack(new_q, new_lam, new_d)
    return sp.Matrix.hstack(*(pull(I[:, i]) for i in range(20)))


def old_generators():
    zero = sp.zeros(8, 2)
    basis = (sp.Matrix([[0, 1], [1, 0]]), sp.diag(-1, 1), sp.Matrix([[1, 1], [0, 1]]))
    generators = [old_element(m, zero) for m in basis]
    for slot in range(2):
        for i in range(8):
            shifts = zero.copy()
            shifts[i, slot] = 1
            generators.append(old_element(sp.eye(2), shifts))
    return generators


def transverse(n):
    """I007 formula, with first component set fixed and second component set exchanged."""
    signs = sp.diag(1, -1 if n % 2 else 1)
    def pull(x):
        q, lam, d = unpack(x)
        m = 4 * (d - mixed(lam, Z) + mixed(Z, Z * q) / 2 + q.trace() / 2)
        offset = 8 * n * q[0, 1] + 8 * n**2 * m
        new_q = q + sp.Matrix([[offset, 2 * n * m], [2 * n * m, offset]])
        new_lam = Z * new_q + (lam - Z * q) * signs
        new_d = m / 4 + mixed(new_lam, Z) - mixed(Z, Z * new_q) / 2 - new_q.trace() / 2
        return pack(new_q, new_lam, new_d)
    return sp.Matrix.hstack(*(pull(I[:, i]) for i in range(20)))


def orbit_lattice(generators, seed):
    """Positive-word module from column seeds, computed by monotone HNF closure."""
    lattice = seed
    history = []
    while True:
        enlarged = hermite_normal_form(sp.Matrix.hstack(lattice, *(g * lattice for g in generators)))
        history.append((enlarged.cols, abs(enlarged.det()) if enlarged.cols == 20 else None))
        if enlarged == lattice:
            break
        lattice = enlarged
    return lattice, history


def check_flag(group, t):
    e3 = sp.Matrix.hstack(I[:,4] + I[:,5] + I[:,6], I[:,7] + I[:,8],
                          I[:,12] + I[:,13] + I[:,14], I[:,15] + I[:,16], F)
    complement = sp.Matrix.hstack(I[:,9] - I[:,10], I[:,17] - I[:,18])
    flag = e3.row_join(complement)
    selectors = [4, 7, 12, 15, 19, 9, 17]

    def small(g):
        image = g * flag
        action = image[selectors, :].applyfunc(lambda x: x % 3)
        assert all(x % 3 == 0 for x in image - flag * action)
        assert action[5:, :5] == sp.zeros(2, 5)
        return action[5:, 5:]

    assert flag[selectors, :] == sp.eye(7)
    assert group[0] * complement == complement
    for g in group:
        assert (small(g).det() - g.det()) % 3 == 0
    assert t.det() == 1
    assert small(t**3) == sp.diag(1, 2) and t.det() % 3 == 1
    assert all(x % 3 == 0 for x in (t**3 - I) * F)
    assert all(x % 3 == 0 for x in t**6 - I)
    assert any(x % 3 for x in (t**2 * F)[:3])
    print("Flags E3 (5), B (7), B/E3 (2): determinants agree for all 20 generators.")
    print("T^3 fixes F modulo 3, acts as diag(1,2) on B/E3, ambient determinant 1.")
    print("The transverse order modulo 3 is 6; its finite cyclic group meets the G-image trivially.")


def check_orbit_modules(group):
    primal, history = orbit_lattice(group, F)
    dual, dual_history = orbit_lattice([g.T for g in group], I[:, :3])
    factors = lambda m: list(smith_normal_form(m, domain=sp.ZZ).diagonal())
    assert factors(primal) == [1] + [4]*4 + [12]*15
    assert factors(dual) == [1]*7 + [4]*2 + [12]*11
    for basis, generators in ((primal, group), (dual, [g.T for g in group])):
        assert all(x.is_Integer for x in 12 * basis.inv())
        for g in generators:
            induced = basis.inv() * g * basis
            assert all(x.is_Integer for x in induced) and abs(induced.det()) == 1
    print("Integral positive-word orbit of F, HNF history:", history)
    print("Three dual covector orbits, HNF history:", dual_history)
    print("Primal Smith factors: 1, four 4s, fifteen 12s.")
    print("Dual Smith factors: seven 1s, two 4s, eleven 12s.")

    direction, partner = E[:,6] - E[:,7], E[:,6]
    assert (direction.T * height * partner)[0] == 1
    for i, j, coordinate in ((0, 0, 0), (0, 1, 1), (1, 1, 2)):
        first, second = sp.zeros(8,2), sp.zeros(8,2)
        first[:,i], second[:,j] = direction, partner
        shift = lambda s: old_element(sp.eye(2), s)
        assert shift(first+second) - shift(first) - shift(second) + I == F * I[coordinate,:]
    print("Three rank-one mixed differences and both exponent-12 orbit modules checked.")
    print("Their products contain 144 times every integral matrix in the word algebra.")


if __name__ == "__main__":
    u, v = changed_matrices()
    group = [u, *old_generators()]
    t = transverse(1)
    assert u * v == v * u == I and abs(height.det()) == 1
    assert all(x.is_Integer for g in [t, *group] for x in g)
    assert all(t**n == transverse(n) for n in (-3, -2, -1, 0, 2, 3, 6))
    print("Actual transverse inverse, signed powers, integrality and determinant checked in dimension twenty.")
    check_flag(group, t)
    check_orbit_modules(group)
