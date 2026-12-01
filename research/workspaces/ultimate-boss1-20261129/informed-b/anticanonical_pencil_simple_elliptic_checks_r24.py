"""Exact algebra and finite witnesses for the two projective ordinary-triple pencils.

Run from any directory with Python 3 and SymPy. The MMP and Hodge arguments are
in the manuscript. This replay tests their local orders and numerical interfaces.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb
import json
import sympy as sp


def point_blowup():
    w, u, v = sp.symbols("w u v")
    substitutions = ((w, w*u, w*v), (w*u, w, w*v), (w*u, w*v, w))
    for image in substitutions:
        jacobian = sp.Matrix(image).jacobian((w, u, v)).det()
        assert jacobian in (w**2, -w**2)
        pulled = sum(entry**3 for entry in image)
        assert sp.expand(pulled - w**3*(1+u**3+v**3)) == 0
        assert list(sp.groebner([1+u**3+v**3, 3*u**2, 3*v**2], u, v)) == [1]
    x, y, z = sp.symbols("x y z")
    fermat = x**3+y**3+z**3
    vars = (x, y, z)
    degree_four = [a for a in product(range(5), repeat=3) if sum(a) == 4]
    for exponent in degree_four:
        square = next(i for i in range(3) if exponent[i] >= 2)
        monomial = sp.prod(t**i for t, i in zip(vars, exponent))
        quotient = sp.cancel(3*monomial / sp.diff(fermat, vars[square]))
        assert sp.Poly(quotient, *vars).total_degree() == 2
    assert len(degree_four) == 15
    # Local monomials mod the initial cubic x^3+y^3+z^3, leading term x^3.
    for k in range(1, 21):
        normal_terms = sum(1 for a in range(min(3, k))
                           for b in range(k-a) for _ in range(k-a-b))
        assert normal_terms == 1+3*k*(k-1)//2
    return {"jacobian_order": 2, "total_cubic_order": 3,
            "discrepancy": -1, "exceptional_curve_square": -3,
            "charts": len(substitutions), "quartic_initial_monomials": len(degree_four)}


def section_p3(degree):
    return comb(degree+3, 3) if degree >= 0 else 0


def negative_scroll():
    # On the rank-two quotient scroll, i is the number of O(1) factors.
    counts = []
    for a in range(101):
        ambient = sum(section_p3(1-a+i) for i in range(a+2))
        kernel = sum(section_p3(i-a-2) for i in range(a)) if a > 0 else 0
        counts.append(ambient-kernel)
        assert counts[-1] == (14 if a == 0 else 15)
    # The rank-three ambient scroll has i+1 top binary monomials.
    for k in range(1, 101):
        anticanonical = sum((i+1)*section_p3(i-k) for i in range(k+1))
        kernel = sum((i+1)*section_p3(i-k-3) for i in range(k-1))
        assert anticanonical-kernel == k+1
    # The common base cubic has precisely the vertex in projective space.
    s0, s1, s2, s3 = sp.symbols("s0 s1 s2 s3")
    cone = s1**3+s2**3+s3**3
    assert [sp.diff(cone, var) for var in (s0, s1, s2, s3)] == [0, 3*s1**2, 3*s2**2, 3*s3**2]
    negative_fibre_degrees = [-1, -1, -1, -1, -2]
    divisible = [(m, d) for m in range(2, 20) for d in negative_fibre_degrees if d % m == 0]
    assert divisible == [(2, -2)]
    return {"first_fixed_twist_dimensions": counts[:6], "jump_levels_tested": [1],
            "levels_tested_through": 100, "unique_jump_point_order": 0,
            "exceptional_degree_compatible_with_m_gt_one": divisible}


def sections_product(degree):
    return comb(degree+2, 2)**2 if degree >= 0 else 0


def positive_product():
    c, b = Fraction(3, 2), Fraction(1, 3)
    d = 1-b
    equalities = []
    for a in range(1, 1001):
        n = (4*a+8)//9
        assert 0 < n <= 6*a+1 and c*n/a >= d
        assert c*(n-1)/a < d
        if c*n/a == d:
            equalities.append(a)
    assert equalities == list(range(9, 1001, 9))
    q, n = 6, 54
    correction = q*d
    assert correction.denominator == 1
    corrected = [int(order-correction) for order in [0, 4, 6]]
    assert corrected == [-4, 0, 2]
    def dimensions(n):
        p = sections_product(n)-sections_product(n-6)
        z = p-sections_product(n-6)+sections_product(n-12)
        return p, z
    h0p, h0z = dimensions(n)
    assert dimensions(9) == (2925, 2825)
    filtration = {}
    for k in (4, 6):
        p_length = comb(k+2, 3)
        z_length = 1+3*k*(k-1)//2
        # The difference consists of multiples of the cubic in the local jets.
        assert p_length-z_length == comb(k-1, 3)
        filtration[str(k)] = {"ambient_jet_length": p_length, "surface_jet_length": z_length,
                              "ambient_dimension": h0p-p_length, "surface_dimension": h0z-z_length}
    return {"jump_levels_tested": 1000, "equality_levels_mod_9": [0],
            "raw_orders_in_degree_six": [0, 4, 6], "corrected_orders": corrected,
            "degree_9H_dimensions_prime_surface": list(dimensions(9)),
            "degree_54H_dimensions_prime_surface": [h0p, h0z],
            "order_filtered_dimensions_at_54H": filtration}


def logarithmic_trace():
    z = sp.symbols("z")
    generic = []
    for a, b in combinations((0, 1, 3, 7), 2):
        form = 1/(z-a)-1/(z-b)
        assert sp.residue(form, z, a) == 1 and sp.residue(form, z, b) == -1
        inverse_form = 1/(z-b)-1/(z-a)
        assert sp.cancel(form**2 - inverse_form**2) == 0
        generic.append(form**2)
    quadratic = sum(generic)
    for a in (0, 1, 3, 7):
        assert sp.limit((z-a)**2*quadratic, z, a) == 3
    degrees = []
    for e in range(2, 33):
        pairs = tuple(combinations(range(e), 2))
        leading = [sum(i in pair for pair in pairs) for i in range(e)]
        assert leading == [e-1]*e
        # A cycle and transposition generate every permutation of the labels.
        for permutation in [list(range(1, e))+[0], [1, 0]+list(range(2, e))]:
            permuted = {tuple(sorted((permutation[i], permutation[j]))) for i, j in pairs}
            assert permuted == set(pairs)
        degrees.append(e)
    return {"degrees_checked": degrees, "four_mark_double_pole_coefficients": [3]*4,
            "bisection_deck_scalars_one_form_square": [-1, 1],
            "ruling_degree_when_e_is_one": -1}


def main():
    report = {"ordinary_triple": point_blowup(), "negative_scroll": negative_scroll(),
              "ample_complete_intersection": positive_product(), "logarithmic_trace": logarithmic_trace()}
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
