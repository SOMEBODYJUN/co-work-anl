"""Verify the linear, binary and del Pezzo calculations in B29. Requires SymPy."""

from functools import reduce
from hashlib import sha256
from itertools import combinations, product
from math import gcd
import json
from pathlib import Path

import sympy as sp


here = Path(__file__).resolve().parent
old_certificate = (here / "round026_certificate.json").read_bytes()
assert sha256(old_certificate).hexdigest() == (
    "7a1899d3defdf83a8e3dacdb30f898a6f9d197171f825056be8d724a37b6ef57"
)
reviewed = json.loads(old_certificate)
matrix = sp.Matrix
half = sp.Rational(1, 2)
plane = sp.eye(10)
line = plane[:, 0]
surface = sp.diag(1, *[-1] * 9)
fibre = matrix([3] + [-1] * 9)
zero = sp.zeros(10, 1)


def absolute(left=zero, right=zero, diagonal=0):
    """Eliminate the second exceptional E9 by the equality of the two fibres."""
    return matrix.vstack(
        left - right[9] * fibre, (right + right[9] * fibre)[:9, :], matrix([diagonal])
    )


triple = sum((plane[:, i] for i in (1, 2, 3)), zero)
ruling = line - plane[:, 4]
graph = 2 * line - sum((plane[:, i] for i in range(5, 10)), zero)
base = matrix.hstack(
    absolute(triple + fibre, triple, -1),
    absolute(right=ruling),
    *(absolute(right=plane[:, i]) for i in (1, 2, 3)),
)
base_unit = sp.eye(5)
u, v, *exceptionals = [base_unit[:, i] for i in range(5)]
all_exceptionals = sum(exceptionals, sp.zeros(5, 1))
curves_over_split = (
    [u - e for e in exceptionals] + [u + v - all_exceptionals] + [v] * 5
)
split_primes = matrix.hstack(
    *(absolute(plane[:, i]) for i in (1, 2, 3)),
    absolute(graph),
    *(absolute(right=plane[:, i]) for i in range(5, 10)),
)
differences = split_primes - half * base * matrix.hstack(*curves_over_split)
orthogonal_lifts = half * matrix(reviewed["twice_orthogonal_lifts"])
origin = absolute(plane[:, 4])
origin_rho = matrix([half / 2] * 4 + [-half / 2] * 5)
origin_star = origin - differences * origin_rho
absolute_frame = matrix.hstack(origin_star, orthogonal_lifts, differences, base)
inverse = absolute_frame.inv()
h, n, rho = inverse[0, :], inverse[1:6, :], inverse[6:15, :]
assert rho * origin == origin_rho

old_degree = list(fibre.T * surface)
old_polarization = matrix([
    old_degree + [0] * 9 + [1],
    [0] * 19 + [-1],
    [0] * 10 + old_degree[:9] + [1],
])
p_row, b_row = old_polarization[0, :], old_polarization[1, :]
parity_row = sum((rho[i, :] for i in range(4)), sp.zeros(1, 20))
assert parity_row == p_row - 2 * b_row

mixed_direction = matrix([2, 1, 2])
odd_direction = matrix([0, 1, 1])
height_vector = base * matrix([2, 3 * half, -1, -1, -1])
assert old_polarization * height_vector == 2 * mixed_direction
assert old_polarization * orthogonal_lifts == -mixed_direction * sp.ones(1, 5)
assert old_polarization * differences == -half * odd_direction * matrix([[1] * 4 + [0] * 5])


def translation(exponent):
    total = sum(exponent)
    parities = [total % 2] * 4 + [(total - entry) % 2 for entry in exponent]
    swaps = sp.diag(*[-2 * bit for bit in parities])
    return (
        sp.eye(20) + orthogonal_lifts * exponent * h
        + height_vector * (exponent.T * n + half * exponent.dot(exponent) * h)
        + differences * swaps * rho
    )


generator_hashes = []
for axis in range(5):
    exponent = base_unit[:, axis]
    operation = translation(exponent)
    assert h * operation == h and n * operation == n + exponent * h
    assert operation * translation(-exponent) == sp.eye(20)
    rows = [[int(value) for value in row] for row in operation.tolist()]
    assert matrix(rows) == operation
    encoded = json.dumps(rows, separators=(",", ":")).encode()
    generator_hashes.append(sha256(encoded).hexdigest())
assert generator_hashes == reviewed["five_full_integral_generator_matrix_sha256"]

p, b, q, gamma = sp.symbols("p b q gamma")
old_matrix = matrix([[p, b], [b, q]])
mixed_matrix = matrix([[2, 1], [1, 2]])
odd_matrix = matrix([[0, 1], [1, 1]])
reflection = matrix([[1, 1], [0, -1]])
assert reflection.det() == -1 and reflection ** 2 == sp.eye(2)
assert (reflection.T * (old_matrix + gamma * mixed_matrix + (p - 2*b) * odd_matrix)
        * reflection - old_matrix - gamma * mixed_matrix).applyfunc(sp.expand) == sp.zeros(2)

# A rational numerical input distinguishes a native odd test and its actual old correction.
control_p = 2
control_b = sp.Rational(15, 16)
control_c = control_p - 2 * control_b
control_d = sp.Rational(65, 128)
control_gamma = 1 - 2 * control_d
assert 4 * control_gamma + control_c == sp.Rational(1, 16)
assert 4 * control_gamma == -sp.Rational(1, 16)

base_pairing = sp.diag(1, 1, -1, -1, -1)
base_pairing[:2, :2] = matrix([[0, 1], [1, 0]])


def intersect(left, right):
    return (left.T * base_pairing * right)[0]


curves = (
    exceptionals + [u - e for e in exceptionals] + [v - e for e in exceptionals]
    + [u + v - all_exceptionals]
)
nef_rays = (
    [v, u] + [u + v - e - f for e, f in combinations(exceptionals, 2)]
    + [u + v - e for e in exceptionals]
    + [u + 2 * v - all_exceptionals, 2 * u + v - all_exceptionals]
)
normals = matrix.vstack(*(curve.T * base_pairing for curve in curves))
computed_nef_rays = set()
for active in combinations(range(10), 4):
    kernel = normals[list(active), :].nullspace()
    if len(kernel) != 1:
        continue
    ray = kernel[0]
    denominator = sp.ilcm(*(sp.denom(entry) for entry in ray))
    integral = [int(denominator * entry) for entry in ray]
    divisor = reduce(gcd, integral)
    for sign in (1, -1):
        candidate = matrix([sign * entry // divisor for entry in integral])
        if all(entry >= 0 for entry in normals * candidate):
            computed_nef_rays.add(tuple(candidate))
assert computed_nef_rays == {tuple(ray) for ray in nef_rays}
anti = 2 * u + 2 * v - all_exceptionals
assert [intersect(anti, curve) for curve in curves] == [1] * 10
assert [intersect(curve, curve) for curve in curves] == [-1] * 10
nef_gram = matrix([[intersect(left, right) for right in nef_rays] for left in nef_rays])
assert list(nef_gram.diagonal()) == [0] * 5 + [1] * 5
assert all(nef_gram[i, j] >= 1 for i, j in combinations(range(10), 2))
assert [intersect(anti, ray) for ray in nef_rays] == [2] * 5 + [3] * 5

conic_floors, triple_floors = [], []
for p_num, b_num, q_num in product((31, 33), (15, 17), (47, 49)):
    pp, bb, qq = [sp.Rational(value, 16) for value in (p_num, b_num, q_num)]
    assert pp * qq > bb * bb and 0 < bb < pp < qq
    conic_floors.append(min((pp + qq) / 3, pp, qq))
    triple_floors.append(min((pp + qq) / 5, abs(qq - pp)))
assert min(conic_floors) == sp.Rational(13, 8)
assert min(triple_floors) == sp.Rational(7, 8)

print(json.dumps({
    "reviewed_B26_certificate_sha256": sha256(old_certificate).hexdigest(),
    "matched_actual_undoubled_generators": len(generator_hashes),
    "sum_first_four_component_rows_in_original_basis": [int(x) for x in parity_row],
    "symbolic_old_correction_involution": [
        [int(value) for value in row] for row in reflection.tolist()
    ],
    "native_and_corrected_trace_changes_on_rational_control": [
        str(4 * control_gamma + control_c), str(4 * control_gamma)
    ],
    "reconstructed_del_pezzo_nef_rays": len(computed_nef_rays),
    "base_nef_intersection_matrix": [[int(entry) for entry in row] for row in nef_gram.tolist()],
    "base_anticanonical_degrees": [int(intersect(anti, ray)) for ray in nef_rays],
    "box_minima_of_return_bounds_conic_and_triple": [
        str(min(conic_floors)), str(min(triple_floors))
    ],
    "elliptic_gap_denominator": "geometric constant L_X as defined in (13), not computed",
}, indent=2, sort_keys=True))
