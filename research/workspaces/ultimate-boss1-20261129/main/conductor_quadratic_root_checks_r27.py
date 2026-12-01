"""Independent resolution-invariance and original section-map checks.

No author code is imported. In particular the surface test changes the chosen
resolution by blowups, rather than only checking the displayed minimal chain.
The geometric existence and Hodge arguments are in the accompanying report.
"""
import json
from fractions import Fraction
from math import gcd

from sympy import Matrix, Rational, simplify, symbols


def normal_pairing(matrix):
    """First two curves are strict lifts; every remaining curve is exceptional."""
    proper = matrix[:2, :2]
    boundary = matrix[:2, 2:]
    exceptional = matrix[2:, 2:]
    return proper - boundary * exceptional.inv() * boundary.T


def point_blowup(matrix, incident):
    # The old curves have multiplicity one at an ordinary point of intersection.
    incidence = Matrix([int(i in incident) for i in range(matrix.rows)])
    strict = matrix - incidence * incidence.T
    return strict.row_join(incidence).col_join(incidence.T.row_join(Matrix([[-1]])))


def changing_resolutions():
    rows = []
    for k in (2, 3, 5, 8):
        matrix = Matrix.zeros(k + 1)
        for i in range(2, k + 1):
            matrix[i, i] = -2
            if i < k:
                matrix[i, i + 1] = matrix[i + 1, i] = 1
        matrix[0, 2] = matrix[2, 0] = 1
        matrix[1, k] = matrix[k, 1] = 1
        initial = normal_pairing(matrix)
        expected = Matrix([[Rational(k-1, k), Rational(1, k)],
                           [Rational(1, k), Rational(k-1, k)]])
        assert initial == expected
        # Blow up the first boundary/exceptional intersection and then each
        # of the two newly separated intersections. The graph is no longer the
        # original minimal all-minus-two chain.
        matrix = point_blowup(matrix, {0, 2})
        assert normal_pairing(matrix) == initial
        first_new = matrix.rows - 1
        matrix = point_blowup(matrix, {2, first_new})
        assert normal_pairing(matrix) == initial
        matrix = point_blowup(matrix, {0, first_new})
        assert normal_pairing(matrix) == initial
        assert all(value > 0 for value in (-matrix[2:, 2:]).LDLdecomposition()[1].diagonal())
        rows.append({'k': k, 'exceptional_curves_after_extra_blowups': matrix.rows-2,
                     'numerical_cross': str(initial[0, 1]),
                     'numerical_self_increment': str(initial[0, 0])})
    return rows


def hodge_and_spectral_sections():
    normal, cross, r, fibre_degree, genus, n = symbols('M I r d g n')
    gram = Matrix([[normal-cross, cross], [cross, normal-cross]])
    difference = Matrix([1, -1])
    square = (difference.T * gram * difference)[0]
    assert simplify(square - (2*normal-4*cross)) == 0
    smooth_contacts = r*fibre_degree/4
    node_contacts = r*fibre_degree/4
    total_cross = smooth_contacts + node_contacts/2
    canonical = Rational(3, 2)*r*fibre_degree
    assert simplify(4*total_cross-canonical) == 0
    assert simplify(canonical/2-total_cross-node_contacts/2-smooth_contacts) == 0
    # Full even section powers on the spectral base, not a replacement for
    # the actual Cartier obstruction map on X.
    degree = n*(6*genus-6)
    rr = degree+1-genus
    assert simplify(rr-(6*n-1)*(genus-1)) == 0
    original_lower = 1+rr.subs(n, 1)-genus-2
    assert simplify(original_lower-(4*genus-6)) == 0
    assert original_lower.subs(genus, 2) == 2
    return {'difference_square': str(square),
            'spectral_even_plurigenus': str((6*n-1)*(genus-1)),
            'original_second_section_lower_bound_with_q_at_most_two': str(original_lower)}


def actual_cyclic_curve():
    degree = 6
    monodromy = (3, 3, 2, 4)
    assert sum(monodromy) % degree == 0 and gcd(degree, *monodromy) == 1
    multiplicities = [degree // gcd(degree, a) for a in monodromy]
    ramification = sum(degree-degree//m for m in multiplicities)
    twice_genus_minus_two = -2*degree + ramification
    assert twice_genus_minus_two == 2
    orbifold = -2+sum(Fraction(m-1, m) for m in multiplicities)
    assert orbifold == Fraction(1, 3)
    base_degree_of_second_power = -4+sum(2*(m-1)//m for m in multiplicities)
    assert base_degree_of_second_power == 0
    # The q=0 sufficient bound is 1 + P2 - q(X) - h2(T), with h2(T)<=0
    # for q(D)=q(Z)=1 and pg(Z)=0; it supplies at least two sections.
    assert 1+(base_degree_of_second_power+1)-0-0 == 2
    return {'degree_six_cover_genus': 2, 'multiplicities': multiplicities,
            'orbifold_canonical_degree': str(orbifold), 'P2': 1}


if __name__ == '__main__':
    print(json.dumps({'nonminimal_surface_resolutions': changing_resolutions(),
                      'hodge_and_sections': hodge_and_spectral_sections(),
                      'residual_projective_curve_cover': actual_cyclic_curve()}, indent=2))
