"""Exact local algebra and projective-space counts for the ordinary quartic study.

Python 3 and SymPy. The derived trace, positivity and geometric exclusions are
proved in the manuscript. This finite replay checks the quantitative interfaces.
"""
import json
from fractions import Fraction
from math import comb

import sympy as sp


def choose(n, k):
    return comb(n, k) if n >= k >= 0 else 0


def monomials(degree):
    return ((a, b, degree-a-b) for a in range(degree+1) for b in range(degree-a+1))


def blowup_and_jets():
    w, u, v = sp.symbols("w u v")
    for image in [(w, w*u, w*v), (w*u, w, w*v), (w*u, w*v, w)]:
        assert sp.Matrix(image).jacobian((w, u, v)).det() in (w**2, -w**2)
        assert sp.expand(sum(t**4 for t in image) - w**4*(1+u**4+v**4)) == 0
        assert list(sp.groebner([1+u**4+v**4, 4*u**3, 4*v**3], u, v)) == [1]
    # Degree seven is the first degree with every exponent triple divisible by a cube.
    assert (2, 2, 2) in list(monomials(6))
    for exponent in monomials(7):
        a = next(i for i in range(3) if exponent[i] >= 3)
        assert sum(exponent) - 3 == 4 and exponent[a] >= 3
    assert len(list(monomials(7))) == 36
    general = {}
    for degree in range(4, 21):
        jet = [m for k in range(degree-3) for m in monomials(k)]
        from_planes = sum(choose(j-1, 2) for j in range(3, degree))
        assert len(jet) == from_planes == choose(degree-1, 3)
        genus = choose(degree-1, 2)
        for base_genus in range(genus, genus+21):
            for fibre_degree in range(1, 21):
                eligible = 2*genus-2 >= fibre_degree*(2*base_genus-2)
                assert eligible == (fibre_degree == 1 and base_genus == genus)
        if degree in (4, 5, 6):
            general[str(degree)] = {
                "canonical_discrepancy": 2-degree,
                "curve_genus": genus, "curve_square": -degree,
                "trace_jet_length": len(jet),
                "canonical_ruling_fibre_degree": degree-4,
            }
    for order in range(1, 31):
        basis = [m for k in range(order) for m in monomials(k) if m[0] < 4]
        assert len(basis) == choose(order+2, 3)-choose(order-2, 3)
    return {"blowup_charts": 3, "surface_discrepancy": -2, "ideal_correction_degree": 2,
            "union_correction_degree": 1, "degree_seven_monomials": 36,
            "ordinary_degrees_checked": [4, 20], "first_three_ordinary_points": general}


def sections_p3(degree):
    return choose(degree+3, 3)


def scroll_countertest():
    def ambient(relative_degree, base_degree):
        if relative_degree < 0:
            return 0
        return sum((i+1)*sections_p3(i+base_degree) for i in range(relative_degree+1))
    for k in range(1, 101):
        assert ambient(k, -2*k)-ambient(k-2, -2*k-4) == 0
        assert ambient(k, -k)-ambient(k-2, -k-4) == k+1
    # For k=1 the fibrewise kernel is O(-1); for k>=2 only ordinary P3
    # line bundles occur after direct image, all with zero first cohomology.
    return {"degrees_checked": [1, 100], "anticanonical_positive_pieces": [0]*6,
            "other_pencil_first_six_positive_pieces": list(range(2, 8)),
            "quartic_cone_normal_degrees_KP_Z_KZ": [1, -1, 0]}


def product_sections():
    def product(n):
        return choose(n+2, 2)**2 if n >= 0 else 0
    def counts(n):
        p = product(n)-product(n-9)
        z = p-product(n-9)+product(n-18)
        return {"prime": p, "surface": z}
    c, b = Fraction(5, 3), Fraction(1, 2)
    d = 2-b
    equal = []
    for a in range(1, 1001):
        n = (9*a+9)//10
        assert 0 < n <= 9*a+1 and c*n/a >= d > c*(n-1)/a
        if c*n/a == d:
            equal.append(a)
    assert equal == list(range(10, 1001, 10))
    full = counts(90)
    filtered = {}
    for k in (9, 12):
        smooth_length = choose(k+2, 3)
        surface_length = smooth_length-choose(k-2, 3)
        assert smooth_length-surface_length == sum(choose(j+2, 2) for j in range(k-4))
        filtered[str(k)] = {"prime_jet_length": smooth_length, "surface_jet_length": surface_length,
                            "prime_sections": full["prime"]-smooth_length,
                            "surface_sections": full["surface"]-surface_length}
    raw = [0, 9, 12]
    corrected = [int(n-6*d) for n in raw]
    assert corrected == [-9, 0, 3]
    return {"fixed_twist_levels_checked": 1000, "equality_levels_mod_10": [0],
            "complete_spaces": {str(n): counts(n) for n in (9, 15, 18, 30, 90)},
            "raw_and_corrected_orders_degree_six": [raw, corrected],
            "order_filtered_components_90H": filtered}


def main():
    print(json.dumps({"ordinary_point": blowup_and_jets(),
                      "negative_scroll_changed_degree": scroll_countertest(),
                      "ample_product": product_sections()}, indent=2))


if __name__ == "__main__":
    main()
