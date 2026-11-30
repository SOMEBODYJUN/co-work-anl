"""Exact arithmetic for the B31 K3 pair, simultaneous jets and residual cutoff.

Run with Python and SymPy. All output is deterministic JSON on standard output.
The lattice count uses a small coordinate dynamic program, not a word search.
"""

from collections import Counter
from itertools import permutations, product
from math import isqrt
import json

import sympy as sp


s, t, n = sp.symbols("s t n", nonnegative=True)
# Surface basis A (three disjoint sections), F (old fibre), N (conic ruling).
surface = sp.Matrix([[-3, 3, n], [3, 0, 2], [n, 2, 0]])
A, fibre, N = [sp.eye(3)[:, i] for i in range(3)]


def pairing(left, right):
    return (left.T * surface * right)[0]


def old_cube(left, right, diagonal):
    """Original small-model tensor for the two factor lines and strict diagonal."""
    return sp.expand(
        3 * pairing(left, left) * pairing(fibre, right)
        + 3 * pairing(right, right) * pairing(fibre, left)
        + 3 * diagonal * pairing(left + right, left + right)
        - 3 * diagonal**2 * pairing(fibre, left + right)
        - 12 * diagonal**3
    )


cube = old_cube(s * (A + fibre), s * A + t * N, -s)
assert sp.expand(cube + 6 * s**3 - 6 * s**2 * t * n) == 0
# On the original N-ruling K3 the classes are pi*A, e and the diagonal section.
k3_pairing = sp.Matrix([[-6, 3, n], [3, 0, 1], [n, 1, -2]])
restriction = sp.Matrix([1, n + 2, -1])
k3_square = sp.expand((restriction.T * k3_pairing * restriction)[0])
assert k3_square == 2 * n

r = sp.symbols("r")
assert sp.expand((1 - r) ** 3 - 1 + 3 * r - r**2 * (3 - r)) == 0
assert (r**2 * (3 - r)).subs(r, 1) == (3 * r - 1).subs(r, 1) == 2
points = list(permutations(range(3), 2))
fibres = [
    Counter(point[0] for point in points),
    Counter(point[1] for point in points),
    Counter(tuple(sorted(point)) for point in points),
]
assert all(sorted(direction.values()) == [2, 2, 2] for direction in fibres)
weights = [s, s + 2 * t, s]
for direction in range(3):
    assert sp.simplify(weights[direction] - 3 * s / 3).is_nonnegative
    capacity = sum(weights) - weights[direction]
    assert sp.simplify(capacity - 2 * s).is_nonnegative
assert 3 * s / 3 == s


plane = sp.eye(10)
H = plane[:, 0]
sections = [plane[:, j] for j in (1, 2, 3)]
N_example = H - plane[:, 1]
N_marked = H - plane[:, 4]
plane_pairing = sp.diag(1, *[-1] * 9)


def meet(left, right):
    return (left.T * plane_pairing * right)[0]


n_values = [meet(N_example, section) for section in sections]
assert n_values == [1, 0, 0]
assert [meet(N_marked, section) for section in sections] == [0, 0, 0]
half = sp.Rational(1, 2)
example_cube = cube.subs({s: 1, t: half, n: sum(n_values)})
orders = [max(0, 1 - half * n_values[j]) for i, j in points]
assert sorted(orders) == [half, half, 1, 1, 1, 1]
lower = example_cube + sum(order**3 for order in orders)
example_I = example_cube / 30 - sp.Rational(11, 5)
example_h = half * 2 * meet(N_marked, N_example)
assert (example_cube, lower, example_I, example_h) == (
    -3, sp.Rational(5, 4), -sp.Rational(23, 10), 1
)
assert 2 * half == 1  # (u + v/2)^2 in the aligned marked base.


# In a simple-root basis each separate-factor translation has norm 4 or 6.
# The term linear in w in its k-change can be removed by a single row operation
# since its projection to m is the invertible map -P_5.
p5_lattice = sp.kronecker_product(sp.Matrix([[2, 1], [1, 3]]), sp.eye(8))
translations = [sp.zeros(17, 1)]
for i in range(16):
    root = sp.eye(16)[:, i]
    square = 4 if i < 8 else 6
    for sign in (-1, 1):
        movement = -sign * p5_lattice * root
        translations.append(movement.col_join(sp.Matrix([sp.Rational(square, 2)])))
translation_span = sp.Matrix.hstack(*translations).rank()
extra_matrices = sp.Matrix([[2, 0, 2], [0, 0, 1], [0, 2, 2]])
thickened_dimension = translation_span + extra_matrices.rank()
assert len(translations) == 33 and translation_span == 17 and thickened_dimension == 20
nonzero_mass = sp.Rational(1, 32)
polytope_upper_I = example_I + 6 * nonzero_mass / 2
polytope_lower_volume = (1 - nonzero_mass) ** 3 * lower
polytope_maximum_cube = 30 * (polytope_upper_I + sp.Rational(11, 5))
assert polytope_upper_I == -sp.Rational(353, 160)
assert polytope_lower_volume == sp.Rational(148955, 131072)
assert polytope_maximum_cube == -sp.Rational(3, 16)


def trace_cost(p, b, q):
    return 5 * p / 8 - b / 2 + q / 2


corners = [
    tuple(sp.Rational(a, 16) for a in corner)
    for corner in product((31, 33), (15, 17), (47, 49))
]
cost_max = max(trace_cost(*corner) for corner in corners)
sum_max = max(p + q for p, _, q in corners)
assert cost_max == sp.Rational(301, 128)
assert sum_max == sp.Rational(41, 8)
height_budget = cost_max + sum_max / 2
radius_squared = height_budget * 8 / 5
assert height_budget == sp.Rational(629, 128)
assert radius_squared == sp.Rational(629, 80) < 8
assert (11 * 27 - 17**2) == 8  # 256 times the lower bound for det(P − 5I/4).
eta = sp.Rational(1, 124416000000)
degree_ceiling = 4 * (cost_max - sp.Rational(1, 1200) - eta)
assert degree_ceiling == sp.Rational(301, 32) - sp.Rational(1, 300) - 4 * eta


def e8_shells(max_square):
    """Count E8 vectors by norm using integral doubled coordinates."""
    budget = 4 * max_square
    limit = isqrt(budget)
    result = Counter()
    for parity in (0, 1):
        allowed = [
            a for a in range(-limit, limit + 1)
            if a % 2 == parity
        ]
        states = {(0, 0): 1}
        for _ in range(8):
            following = Counter()
            for (total, residue), ways in states.items():
                for a in allowed:
                    new_total = total + a * a
                    if new_total <= budget:
                        following[new_total, (residue + a) % 4] += ways
            states = following
        for (total, residue), ways in states.items():
            if residue == 0:
                assert total % 8 == 0
                result[total // 4] += ways
    return result


single_shells = e8_shells(16)
pair_shells = Counter()
for norm_u, count_u in single_shells.items():
    for norm_v, count_v in single_shells.items():
        if norm_u + norm_v <= 16:
            pair_shells[norm_u + norm_v] += count_u * count_v
assert single_shells[0] == pair_shells[0] == 1
assert single_shells[2] == 240 and pair_shells[2] == 480
assert all(norm % 2 == 0 for norm in pair_shells)

print(json.dumps({
    "original_mixed_cube": str(cube),
    "restriction_square_on_original_conic_k3": str(k3_square),
    "three_direction_fibre_counts": [sorted(direction.values()) for direction in fibres],
    "example": {
        "incidences_N_dot_sections": [int(value) for value in n_values],
        "original_cube": str(example_cube),
        "six_jet_orders_sorted": [str(value) for value in sorted(orders)],
        "lower_volume": str(lower),
        "height_I": str(example_I),
        "one_actual_old_elliptic_degree": str(example_h),
    },
    "old_translation_polytope": {
        "old_translation_centres": len(translations),
        "fixed_matrix_affine_dimension": translation_span,
        "after_adding_three_independent_matrix_segments": thickened_dimension,
        "largest_certified_height_I": str(polytope_upper_I),
        "weakest_certified_volume_lower_bound": str(polytope_lower_volume),
        "largest_certified_original_cube": str(polytope_maximum_cube),
    },
    "max_trace_cost_on_box": str(cost_max),
    "uniform_negative_height_budget": str(height_budget),
    "euclidean_squared_distance_cutoff": str(radius_squared),
    "strict_old_degree_ceiling": str(degree_ceiling),
    "e8_pair_shells_through_norm_squared_16": dict(sorted(pair_shells.items())),
    "e8_pair_total_through_norm_squared_16": sum(pair_shells.values()),
}, indent=2, sort_keys=True))
