"""Finite algebra supporting the two original anticanonical pencils. Run with python -B."""
import json
from itertools import product

import sympy as sp


def weighted_hypersurface_coefficients(weights, relation_degree, cap):
    polynomial = [1] + [0] * cap
    for weight in weights:
        for degree in range(weight, cap + 1):
            polynomial[degree] += polynomial[degree - weight]
    return [c - (polynomial[i - relation_degree] if i >= relation_degree else 0)
            for i, c in enumerate(polynomial)]


def chart_checks(exponents, degree):
    x, y, z, v, w = variables = sp.symbols("x y z v w")
    finite_cover = x**degree + y**degree + z**degree + w*v**(degree-1) + w**degree
    weighted = sum(a**n for a, n in zip((x, y, z), exponents)) + w*v**(degree-1) + w**degree
    # No singular point in any of the five affine covers of the punctured cone.
    # The same computation is made upstairs on ordinary P4.
    chart_counts = {}
    for name, equation in (("weighted", weighted), ("ordinary_cover", finite_cover)):
        gradients = [equation.diff(a) for a in variables]
        for a in variables:
            remaining = tuple(b for b in variables if a != b)
            dehomogenized = [entry.subs(a, 1) for entry in gradients]
            assert list(sp.groebner(dehomogenized, *remaining)) == [1]
        chart_counts[name] = len(variables)
    # v=1, w=0: the weight-one chart gives the exact analytic equation.
    assert weighted.diff(w).subs({v: 1, w: 0}) == 1
    assert weighted.subs({v: 1, w: 0}) == sum(a**n for a, n in zip((x,y,z), exponents))
    weights = tuple(degree//n for n in exponents)
    assert sum(weights) == degree
    prohibited = []
    for coords in product((0, 1), repeat=5):
        nonzero_weights = [i for i, active in zip(weights+(1,1), coords) if active]
        if nonzero_weights and sp.gcd_list(nonzero_weights) != 1:
            occupied = [i for i, active in enumerate(coords) if active]
            assert len(occupied) == 1 and occupied[0] in (0, 1)
            assert weighted.subs(dict(zip(variables, coords))) != 0
            prohibited.append(occupied[0])
    return chart_counts, prohibited


def model(exponents, degree, elliptic_degree):
    weights = tuple(degree//n for n in exponents)
    chart_counts, prohibited = chart_checks(exponents, degree)
    cap = 36
    e = weighted_hypersurface_coefficients(weights, degree, cap)
    z = weighted_hypersurface_coefficients(weights+(1,), degree, cap)
    v = weighted_hypersurface_coefficients(weights+(1,1), degree, cap)
    assert e == [1] + [elliptic_degree*i for i in range(1, cap+1)]
    assert z == [1+elliptic_degree*i*(i+1)//2 for i in range(cap+1)]
    assert all(v[i] - (v[i-1] if i else 0) == z[i] for i in range(cap+1))
    # The relative conic sequence on U and each original smooth member P.
    for k in range(2,cap+1):
        kernel_degrees = [i-(k+1) for i in range(k-1)]
        assert max(kernel_degrees) == -3
        ambient_degrees = [i-k for i in range(k+1)]
        assert sum((i+1) for i, a in enumerate(ambient_degrees) if a >= 0) == k+1
        assert sum(1 for a in ambient_degrees if a >= 0) == 1
    # The formal-neighbourhood ideals and the higher Cartier sequences differ by an index.
    strict_lengths = [sum(e[:a]) for a in range(1, cap+1)]
    h2 = [sum(z[1:a]) for a in range(1, cap+1)]
    for a in range(1, cap+1):
        assert strict_lengths[a-1] == 1+elliptic_degree*a*(a-1)//2
        assert h2[a-1] == a-1 + elliptic_degree*(a**3-a)//6
        assert 12*(1+h2[a-1]) == 2*elliptic_degree*a**3 + (12-2*elliptic_degree)*a
    # Direct intersection on Y = P_V(O + H), xi^2 = xi H.
    xi, H, c2 = sp.symbols("xi H c2")
    integrand = (c2+4*xi*H-2*H**2)*(2*xi+H)*(xi-H)
    on_base = sp.rem(integrand, xi**2-xi*H, xi).expand().coeff(xi)
    assert on_base == H*c2 - 2*H**3
    return {"equation_exponents": list(exponents), "exceptional_weights": list(weights),
            "gradient_charts_with_unit_ideal": chart_counts,
            "nontrivial_stabilizer_coordinate_vertices_missed": prohibited,
            "normal_degree": -elliptic_degree, "last_checked_degree": cap,
            "elliptic_Hilbert_first_nine": e[:9], "cone_Hilbert_first_nine": z[:9],
            "strict_pluricanonical_trace_colength_a1_to_a8": strict_lengths[:8],
            "H2_P_aZ_a1_to_a8": h2[:8], "Z_cubed": elliptic_degree,
            "c2_P_dot_Z": 12-2*elliptic_degree}


if __name__ == "__main__":
    print(json.dumps([model((2,3,6),6,1), model((2,4,4),4,2)], indent=2))
