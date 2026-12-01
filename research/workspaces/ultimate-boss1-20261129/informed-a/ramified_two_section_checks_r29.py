"""Exact local differential, orbifold, norm and genus-two checks for A29."""
from fractions import Fraction
from itertools import product
import json

import sympy as sp


def rotation_piece(degree, n, reflection_order, pole_order):
    # At a rotation pole, pullback w=z^n has order n*ord + degree*(n-1).
    mark = lambda m: degree * (m - 1) // m
    at_pole = (degree * (n - 1) + mark(pole_order)) // n
    at_minus = mark(reflection_order)
    return at_pole, at_minus, max(0, 1 - 2 * degree + 2 * at_pole + at_minus)


def dihedral():
    w = sp.symbols("w")
    checks = {}
    for degree, polar_exponent in ((3, 2), (4, 3)):
        coefficient = 1 / (w**polar_exponent * (w + 1)**2)
        ratio = sp.cancel(coefficient.subs(w, 1 / w) * sp.diff(1 / w, w)**degree / coefficient)
        assert ratio == (-1)**degree
        checks[str(degree)] = str(ratio)
    counts = {3: 0, 4: 0}
    sample = {}
    for n, reflection_order, pole_order in product(range(2, 34, 2), range(2, 12), range(1, 12)):
        if reflection_order == 2 and pole_order > 2:
            continue
        r = n + 2 * int(pole_order > 1)
        orbifold_degree = -2 + n * (1 - Fraction(1, reflection_order))
        orbifold_degree += 2 * (1 - Fraction(1, pole_order))
        if r < 4 or orbifold_degree <= 0:
            continue
        assert rotation_piece(2, n, reflection_order, pole_order)[2] == 0
        k = 3 if reflection_order > 2 else 4
        if k == 4:
            assert rotation_piece(3, n, reflection_order, pole_order)[2] == 0
            assert r >= 6
        pole, reflection, dim = rotation_piece(k, n, reflection_order, pole_order)
        assert pole >= k - 1 and reflection >= 2 and dim >= 1
        counts[k] += 1
        if (n, reflection_order, pole_order) in [(2, 3, 2), (4, 2, 2), (6, 2, 1), (8, 7, 1)]:
            sample[str((n, reflection_order, pole_order))] = {
                "first_supplied_degree": k, "poles_on_rotation_quotient": [pole, pole, reflection],
                "whole_rotation_invariant_piece": dim}
    return {"inversion_pullback": checks, "tested_configurations": counts, "examples": sample}


def divisor_presentation():
    F, H1, H2, J1, J2 = range(5)
    results = []
    for a in range(3, 34):
        relations = sp.Matrix([[1, -a, 0, 0, 0], [1, 0, -a, 0, 0],
                               [1, 0, 0, -2, 0], [1, 0, 0, 0, -2]])
        canonical = sp.Matrix([-2, a - 1, a - 1, 1, 1])
        sign = sp.Matrix([-1, 0, 0, 1, 1])
        norm = sp.Matrix([4, -(a + 1), -(2 * a + 1), 0, 0])
        assert norm - canonical - sign == relations.T * sp.Matrix([2, 3, 1, 1])
        assert 2 * sign == relations.T * sp.Matrix([0, 0, -1, -1])
        if a in (3, 4, 11):
            dims = [max(0, 1 - k + 2 * (k*(a-1)//a)) for k in range(1, 9)]
            assert dims[:2] == [0, 1]
            results.append({"a": a, "blowups": [a + 1, 2*a + 1], "P1_to_P8": dims})
    return results


def local_and_curve():
    b, t = sp.symbols("b t")
    multiplication = sp.Matrix([[0, b], [1, 0]])  # t on 1,t
    deck = sp.diag(1, -1)
    assert multiplication**2 == b*sp.eye(2) and deck*multiplication*deck == -multiplication
    assert sp.cancel(sp.diff(t*t,t)/(2*t)) == 1
    sigma = sp.diag(-1, 1)  # dx/y, x dx/y for (-x,y)
    beta = -sigma
    assert (sigma + sp.eye(2)).col_join(beta + sp.eye(2)).rank() == 2
    square_sigma = sp.diag(1, -1, 1)
    assert len((square_sigma-sp.eye(3)).nullspace()) == 2
    cases = 0
    for genus, target_genus, branch_h in product(range(6), range(10), range(2, 22, 2)):
        branch_beta = branch_h - 4*(target_genus - genus)
        if branch_beta < 0:
            continue
        lower = genus - target_genus + branch_h//2
        assert lower == Fraction(branch_h + branch_beta, 4) and lower > 0
        if lower == 1:
            assert (branch_h, branch_beta) in [(2, 2), (4, 0)]
        cases += 1
    return {"branch_basis": ["dt", "t dt"], "genus_two_joint_linear_anti": 0,
            "genus_two_joint_quadratic_plus": 2, "hurwitz_tests": cases}


if __name__ == "__main__":
    print(json.dumps({"dihedral": dihedral(), "spectral_norm": divisor_presentation(),
                      "branch_and_genus": local_and_curve()}, indent=2))
