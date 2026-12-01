"""Independent exact identities for the conductor review, with symbolic variables.

These algebraic checks supplement the geometric proof in the review. They do
not assert existence of an original fourfold or prove a finite-cover theorem.
No author program is imported.
"""

import json
from fractions import Fraction
from sympy import Matrix, groebner, simplify, symbols


def main():
    d, n, e, a, b, c, s, t = symbols('d n e a b c s t')
    # The Hodge difference is orthogonal to L on the actual common cut.
    gram = Matrix([[0, d, d], [d, n, 0], [d, 0, d-n]])
    delta = Matrix([0, 1, -1])
    assert (gram * delta)[0] == 0
    assert simplify((delta.T * gram * delta)[0]) == d
    assert simplify(gram.det()) == -d**3
    # Ramified lift: pullback D has two components, each losing its contact e.
    lift = Matrix([[n-e, e], [e, n-e]])
    v = Matrix([1, -1])
    assert simplify((v.T * lift * v)[0]) == 2*n-4*e
    assert simplify((s-t)*(s+t)-(s*s-t*t)) == 0
    local = groebner([s-t, s+t], s, t)
    assert {str(p.as_expr()) for p in local.polys} == {'s', 't'}
    # Check the inverse dual action, beyond the author's involution controls.
    R = Matrix([[1, a, b], [0, 1, c], [0, 0, 1]])
    dual = R.inv().T
    restriction = Matrix.eye(3).col_join(dual)
    residues = Matrix.eye(3).col_join(-R)
    assert simplify(restriction.T * residues) == Matrix.zeros(3)
    assert Matrix.eye(3).row_join(Matrix.eye(3)) * residues == Matrix.eye(3)-R
    # A coefficient test uses gcd divisibility, not an equality of numerical classes.
    q = Fraction(1, 2)
    assert (2*q).denominator == 1 and q.denominator != 1
    assert (6*Fraction(7,6)).denominator == 1
    assert all((v*Fraction(7,6)).denominator == 1 for v in [12,18,30])
    print(json.dumps({
        'split_difference_square': 'd', 'split_gram_determinant': '-d^3',
        'ramified_difference_square': '2*n-4*e',
        'simple_branch_local_intersection_length': 1,
        'residue_pair_for_arbitrary_invertible_action': '(alpha,-R alpha)',
        'sum_of_actual_residues': '(I-R) alpha',
        'index_mismatch_control': {'q': '1/2', 'm_D': 2, 'm_Tprime': 1},
        'symbolic_checks_passed': True,
        'geometric_existence_or_general_abundance_certified': False,
    }, indent=2))


if __name__ == '__main__':
    main()
