"""B33 exact coefficient and cutoff checks; print a deterministic JSON certificate.

Python 3 and SymPy. No Cartier or lattice isometry is certified as an actual map
by this code. The only coordinate dynamic program counts short shells of E8.
"""

from collections import Counter
from itertools import product
from math import isqrt
import json

import sympy as sp


p, b, q, k, m1, m2, u, v, alpha = sp.symbols("p b q k m1 m2 u v alpha", real=True)
matrix = sp.Matrix([[p, b], [b, q]])
m = sp.Matrix([m1, m2])
theta = matrix.inv() * m
height = k - (m.T * theta)[0] / 2
schur = q - b**2 / p
old_curve = k - m1 * u - m2 * v + (p * u**2 + 2 * b * u * v + q * v**2) / 2
assert sp.cancel(old_curve - height - ((sp.Matrix([u, v]) - theta).T
                                       * matrix * (sp.Matrix([u, v]) - theta))[0] / 2) == 0

# Every eight-dimensional scalar identity follows by summing the coordinate
# terms. The terms independent of lattice vectors occur just once.
surface_u = m1 - b * v
surface_t = p + k - m2 * v + q * v**2 / 2
surface_curve = -p - surface_u * u + p * u**2 / 2 + surface_t
assert sp.expand(surface_curve - old_curve) == 0
assert sp.cancel(surface_t - surface_u**2 / (2 * p) - p
                 - height - schur * (theta[1] - v)**2 / 2) == 0

delta2 = sp.symbols("delta2", nonnegative=True)
surface_pairing = sp.Matrix([[-1, 0, 1], [0, -1, 0], [1, 0, 0]])
nef_test = sp.Matrix([1, alpha, 1 + (alpha**2 - delta2) / 2])
section = sp.Matrix([1, u, u**2 / 2])
assert sp.expand((nef_test.T * surface_pairing * nef_test)[0] - (1 - delta2)) == 0
assert sp.expand((nef_test.T * surface_pairing * section)[0]
                 - ((alpha - u)**2 - delta2) / 2) == 0
surface_line = sp.Matrix([p, surface_u, surface_t])
assert sp.expand((surface_line.T * surface_pairing * nef_test)[0]
                 - (surface_t - surface_u * alpha + p * (alpha**2 - delta2) / 2)) == 0

plus, minus, d, j = sp.symbols("plus minus d j", nonnegative=True)
p1, b1, q1 = p - 2 * (plus + minus), b - plus + minus, q - 2 * (plus + minus)
assert sp.expand(q1 - p1 - (q - p)) == 0
assert sp.expand(p1 + 2 * b1 - (p + 2 * b - 4 * plus)) == 0
shear = sp.Matrix([[1, -1], [0, 1]])
assert shear.T * sp.Matrix([[p, p], [p, q]]) * shear == sp.diag(p, q - p)
assert shear.inv().T * sp.Matrix([0, 1]) == sp.Matrix([0, 1])

# Cost bound for a nef summand in an arbitrary capped cone, without placing
# the summand in the matrix box.
ratio, excess, lam = sp.symbols("ratio excess lam", positive=True)
lattice_l = b * (1 - b / p)
exact_ratio = sp.cancel((schur / lattice_l).subs({p: ratio * b, q: ratio * b + d}))
assert sp.cancel(exact_ratio - (ratio + 1 + d * ratio / (b * (ratio - 1)))) == 0
ratio_bound = (ratio + 1 + lam * (ratio + 2) * ratio / (ratio - 1)).subs(ratio, 1 + excess)
assert sp.cancel(ratio_bound - (2 + 4 * lam + (1 + lam) * excess + 3 * lam / excess)) == 0
lambda_min = sp.Rational(14, 67)
ratio_floor = 2 + 4 * lambda_min + 2 * sp.sqrt(3 * lambda_min * (1 + lambda_min))
assert sp.simplify(67 * ratio_floor - (190 + 2 * sp.sqrt(3402))) == 0
strict_ratio_numerator = 32**2 * 3402 - 1851**2
assert strict_ratio_numerator == 57447 > 0

K = (p + q - b) / 2 + (p - b) * (q - b) * b / (2 * (p * q - b**2))
deep_parameter = 3 * lattice_l / (8 * schur)
bound_nearest = p + schur * (1 - 2 * deep_parameter / 3 + deep_parameter**2)
bound_deep = p - lattice_l + schur * (1 + deep_parameter)**2
assert sp.cancel(bound_nearest - bound_deep) == 0
assert sp.cancel(K - bound_nearest / 2
                 - lattice_l * (1 - 73 * lattice_l / (16 * schur)) / 8) == 0

box = [(sp.Rational(a, 16), sp.Rational(c, 16), sp.Rational(e, 16))
       for a, c, e in product((31, 33), (15, 17), (47, 49))]
height_cost = p + schur / 2
cost_values = [height_cost.subs({p: a, b: c, q: e}) for a, c, e in box]
cost_max = max(cost_values)
assert cost_max == sp.Rational(595, 176)
assert height_cost.subs({p: 2, b: 1, q: 3}) == sp.Rational(13, 4)
assert sp.diff(height_cost, p) == 1 + b**2 / (2 * p**2)
assert sp.diff(height_cost, b) == -b / p and sp.diff(height_cost, q) == sp.Rational(1, 2)
schur_min = min(schur.subs({p: a, b: c, q: e}) for a, c, e in box)
assert schur_min == sp.Rational(73, 31)
assert min(a + 2 * c for a, c, e in box) > 0
assert max(a + 2 * c for a, c, e in box) == sp.Rational(67, 16)
assert min(e - a for a, c, e in box) == sp.Rational(14, 16)
assert (11 * 27 - 17**2) > 0
euclidean_budget = 8 * cost_max / 5
strict_norm_margin = (16 - euclidean_budget)**2 - 112
assert euclidean_budget == sp.Rational(119, 22)
assert 16 - euclidean_budget > 0 and strict_norm_margin == sp.Rational(81, 484) > 0
row_budget = 2 * cost_max / schur_min
assert row_budget == sp.Rational(18445, 6424) < 3

# The centroid of four equidistant points of squared mutual distance eight.
assert sp.Rational(4 - 1, 2 * 4) * 8 == 3
assert 2**8 * 3 * (8 + 1) == 6912

# Uniform parity in doubled Euclidean coordinates and sum of doubles zero
# modulo four give precisely E8. Count a norm and a residue, never vectors.
def e8_shells(max_square):
    integer_budget = 4 * max_square
    limit = isqrt(integer_budget)
    shell = Counter()
    for parity in (0, 1):
        choices = [a for a in range(-limit, limit + 1) if a % 2 == parity]
        counts = {(0, 0): 1}
        for _ in range(8):
            following = Counter()
            for (square, residue), multiplicity in counts.items():
                for a in choices:
                    total = square + a * a
                    if total <= integer_budget:
                        following[total, (residue + a) % 4] += multiplicity
            counts = following
        for (square, residue), multiplicity in counts.items():
            if residue == 0:
                assert square % 8 == 0
                shell[square // 4] += multiplicity
    return shell


short_shells = e8_shells(12)
assert short_shells == {0: 1, 2: 240, 4: 2160, 6: 6720, 8: 17520, 10: 30240, 12: 60480}
pair_shells = Counter()
for a, count_a in short_shells.items():
    for c, count_c in short_shells.items():
        if a + c <= 12:
            pair_shells[a + c] += count_a * count_c
assert sum(pair_shells.values()) == 182020321

# For a (-1,-1) section, mu*L E^2 = -LC and E^3 = 2. In the negative
# chamber LC = -d, so its corrected cubic changes by d^3.
assert sp.expand(3 * d**2 * d - 2 * d**3 - d**3) == 0
r = sp.symbols("r")
assert sp.expand((1 - r)**3 - 1 + 3 * r - r**2 * (3 - r)) == 0
assert (r**2 * (3 - r)).subs(r, 1) == (3 * r - 1).subs(r, 1) == 2
# Joint jet cohomology sum before replacing the integer order by its limit.
n, level = sp.symbols("n level", integer=True, positive=True)
jet_sum = sp.summation(j * (n * d - j), (j, 1, level))
order = sp.symbols("order", positive=True)
assert sp.expand(jet_sum.subs(level, n * order)).coeff(n, 3) == d * order**2 / 2 - order**3 / 3

old_cube = -6 + 6 * sp.Rational(1, 2)
depths = [1, 1, 1, 1, sp.Rational(1, 2), sp.Rational(1, 2)]
exact_example = old_cube + sum(value**3 for value in depths)
assert old_cube == -3 and exact_example == sp.Rational(5, 4)
plane = sp.eye(10)
surface_form = sp.diag(1, *[-1] * 9)
example_ruling = plane[:, 0] - plane[:, 1]
model_ruling = plane[:, 0] - plane[:, 4]
marked_degree = (model_ruling.T * surface_form * example_ruling)[0]
assert marked_degree == 1

result = {
    "nef_remainder": {
        "upper_p_plus_twice_b": "67/16",
        "lower_q_minus_p": "7/8",
        "lower_t_over_L": "(190+2*sqrt(3402))/67",
        "strict_ratio_comparison_integer": strict_ratio_numerator,
        "diagonalizing_old_basis": shear.tolist(),
    },
    "full_negative_orders": {
        "volume_correction_per_section": "d^3",
        "nef_square_budget": "2*det(P)",
        "elliptic_primitive_slope_budget": "(a,b)*P*(a,b)^t",
        "actual_example_volume": str(exact_example),
        "marked_chart_example_degree": str(marked_degree),
    },
    "surface_restriction": {
        "height_floor_box": str(-cost_max),
        "height_floor_central_matrix": "-13/4",
        "negative_pair_euclidean_distance_squared_upper": str(euclidean_budget),
        "strict_comparison_to_squared_norm_14": str(strict_norm_margin),
        "normalized_pair_squared_norm_cutoff": 12,
        "E8_pair_shells": dict(sorted(pair_shells.items())),
        "normalized_whole_shell_count": sum(pair_shells.values()),
        "second_coordinate_squared_radius_upper": str(row_budget),
        "pointwise_maximum_negative_pairs_bound": 6912,
    },
}
print(json.dumps(result, sort_keys=True, indent=2, default=int))
