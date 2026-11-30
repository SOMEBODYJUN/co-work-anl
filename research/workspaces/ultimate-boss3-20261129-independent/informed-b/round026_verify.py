"""Reconstruct the full B26 action over the integers and rationals. Requires SymPy."""
from hashlib import sha256
from itertools import combinations_with_replacement, permutations, product
import json
from pathlib import Path

import sympy as sp


M = sp.Matrix
half = sp.Rational(1, 2)
here = Path(__file__).resolve().parent
surface = sp.diag(1, *([-1] * 9))
E = sp.eye(10)
H, O = E[:, 0], E[:, 9]
zero = sp.zeros(10, 1)
F = M([3] + [-1] * 9)
A = sum([E[:, i] for i in (1, 2, 3)], zero)
N = H - E[:, 4]
Q = 2 * H - sum([E[:, i] for i in range(5, 10)], zero)


def intersection(x, y):
    return (x.T * surface * y)[0]


def mu(x):
    degree = intersection(x, F)
    return x - degree * O - (degree + intersection(x, O)) * F


def absolute(left=zero, right=zero, diagonal=0):
    return M.vstack(left - right[9] * F, (right + right[9] * F)[:9, :], M([diagonal]))


def pair_curve(p, q):
    return M.hstack(p.T * surface, (q.T * surface)[:, :9], M([intersection(p, q)]))


def old_tensor_entry(indices):
    factors = [0 if j < 10 else 1 for j in indices if j < 19]
    lines = [E[:, j if j < 10 else j - 10] for j in indices if j < 19]
    diagonals = 3 - len(lines)
    if diagonals == 3:
        return -12
    if diagonals == 2:
        return -intersection(F, lines[0])
    if diagonals == 1:
        return intersection(*lines)
    if len(set(factors)) == 1:
        return 0
    repeated = next(f for f in factors if factors.count(f) == 2)
    twice = [d for d, f in zip(lines, factors) if f == repeated]
    once = next(d for d, f in zip(lines, factors) if f != repeated)
    return intersection(*twice) * intersection(once, F)


U, V, z = absolute(A + F, A, -1), absolute(right=N), absolute(F)
W = [absolute(right=E[:, i]) for i in (1, 2, 3)]
base = M.hstack(U, V, *W)
e = sp.eye(5)
basis = [e[:, i] for i in range(5)]
Db = sp.diag(1, 1, -1, -1, -1)
Db[:2, :2] = M([[0, 1], [1, 0]])
first = [pair_curve(E[:, i], E[:, j]) for i, j in permutations((1, 2, 3), 2)]
second = [pair_curve(p, N - E[:, i]) for i in (1, 2, 3) for p in (E[:, i], Q)]
assert all((c * U)[0] == -1 and (c * V)[0] == 0 for c in first)
assert all((c * U)[0] == (c * V)[0] == 0 for c in second)
forms = [sp.zeros(20) for _ in range(5)]
for indices in combinations_with_replacement(range(20), 3):
    value = old_tensor_entry(indices)
    if value:
        for i, j, k in set(permutations(indices)):
            for t in range(5):
                forms[t][i, j] += value * base[k, t]
for c in first + second:
    for t in range(5):
        forms[t] -= (c * base[:, t])[0] * c.T * c

origin = absolute(E[:, 4])
raw = M.hstack(*[absolute(E[:, i]) - 2 * origin for i in range(5, 9)],
               absolute(right=E[:, 4]) - 2 * origin)
J = M.hstack(*[absolute(v) for v in [E[:, 1], E[:, 2], E[:, 3], Q]],
             *[absolute(right=E[:, i]) for i in range(5, 10)])
curves = M.hstack(*[basis[0] - basis[i] for i in (2, 3, 4)],
                  M([1, 1, -1, -1, -1]), *[basis[1] for _ in range(5)])
R = J - half * base * curves
full = M.hstack(origin, raw, J, base)
assert abs(full.det()) == 1
h, m = full.inv()[0, :], full.inv()[1:6, :]
standard = sp.ones(5)
for j in range(4):
    standard[j, j] = 0
assert abs(standard.det()) == 1
u = standard * m
anti = M([2, 2, -1, -1, -1])
slice_form = sum([anti[i] * form for i, form in enumerate(forms)], sp.zeros(20))
degrees = anti.T * Db * curves
normalized = sp.diag(*[1 / d for d in degrees])
gram = J.T * slice_form * J
assert gram == -2 * sp.diag(*degrees)
rho = gram.inv() * R.T * slice_form
shape = raw * standard.inv()
adjusted = shape - J * gram.inv() * J.T * slice_form * shape
L = adjusted - base * Db.inv() * M.vstack(*[origin.T * form * adjusted for form in forms])
height_base = M([2, 3 * half, -1, -1, -1])
height = base * height_base
sign_rows = normalized * J.T * slice_form * shape
q = normalized * J.T * slice_form * origin
assert q == M([0] * 4 + [1] * 5)
origin_star = origin - R * rho * origin
for i, form in enumerate(forms):
    assert base.T * form == Db[:, i] * h
    assert J.T * form * J == -2 * sp.diag(*(Db * curves)[i, :])
    assert J.T * form * shape == sp.diag(*(Db * curves)[i, :]) * sign_rows
    assert J.T * form * origin == sp.diag(*(Db * curves)[i, :]) * q
    assert R.T * form * L == sp.zeros(9, 5) and origin_star.T * form * L == sp.zeros(1, 5)
    assert R.T * form * origin_star == sp.zeros(9, 1)
    assert -L.T * form * L == (Db * height_base)[i] * sp.eye(5)
assert u * L == sp.eye(5) and rho * R == sp.eye(9)
assert rho * L == sp.zeros(9, 5) and rho * origin_star == sp.zeros(9, 1)


def action(t):
    parity = [int(n) % 2 for n in sign_rows * t]
    expected = [sum(t) % 2] * 4 + [(sum(t) - j) % 2 for j in t]
    assert parity == expected
    swaps = sp.diag(*[-2 * b for b in parity])
    return sp.eye(20) + L*t*h + height*(t.T*u + half*(t.T*t)[0]*h) + R*swaps*rho


oldP = M([[*list(F.T*surface), *([0]*9), 1], [*([0]*19), -1],
          [*([0]*10), *list((F.T*surface)[:, :9]), 1]])
ub, vb = basis[:2]
exceptionals = basis[2:]
fifth = 2*ub + vb - sum(exceptionals, sp.zeros(5, 1))
eprime = [ub-w for w in exceptionals] + [ub+vb-sum(exceptionals, sp.zeros(5, 1))]
conics = [fifth-w for w in eprime]
planes = [vb+w for w in eprime]
assert vb == 2*fifth - sum(eprime, sp.zeros(5, 1))
assert oldP*base*fifth == M([4, 2, 3]) and oldP*base*vb == M([0, 0, 2])
for i in range(4):
    assert planes[i]+conics[i] == fifth+vb
    assert oldP*base*conics[i] == M([2, 1, 2]) and oldP*base*planes[i] == M([2, 1, 3])
    assert (conics[i].T*Db*vb)[0] == 1
    j = 3 if i < 3 else 0
    assert planes[i]-conics[j] == vb-exceptionals[i if i < 3 else 0]
assert [s for s in range(3) if (4-2*s)*(2*s) >= 4] == [1]


def old_data(x):
    left, right = x[:10, :], M.vstack(x[10:19, :], M([0]))
    return oldP*x, mu(left), mu(right), intersection(left + right, O) - x[19]


def translate(x, left, right):
    (p, b, q0), v1, v2, k = old_data(x)
    k += intersection(v1, left) + intersection(v2, right)
    k -= half * (p*intersection(left, left) + 2*b*intersection(left, right)
                 + q0*intersection(right, right))
    return absolute((p+b)*O + v1 - p*left - b*right + (k+p+q0+b)*F,
                    (q0+b)*O + v2 - b*left - q0*right, -b)


def old_matrix(right):
    return M.hstack(*[translate(col, zero, right) for col in sp.eye(20).columnspace()])


def integers(mat):
    assert all(v.is_Integer for v in mat)
    return [[int(v) for v in row] for row in mat.tolist()]


def strings(mat):
    return [[str(v) for v in row] for row in mat.tolist()]


def row_strings(col):
    return [str(v) for v in col]


def digest(data):
    return sha256(data).hexdigest()


gen = [action(t) for t in basis]
for t, matrix in zip(basis, gen):
    assert all(v.is_Integer for v in matrix) and matrix * action(-t) == sp.eye(20)
    assert matrix * base == base and u * matrix == u + t*h and h * matrix == h
    assert all(matrix.T * form * matrix == form for form in forms)
    flags = [int(j) % 2 for j in sign_rows*t]
    for j, swap in enumerate(flags):
        assert matrix*J[:, j] == (base*curves[:, j]-J[:, j] if swap else J[:, j])
    for s, other in zip(basis, gen):
        assert matrix * other == other * matrix == action(t + s)
old_certificate = here / "round016_review_certificate.json"
assert digest(old_certificate.read_bytes()) == "7dda63e5759c0f327882dda2b77f8c9b233b5df8d6c3aebb3a1473e82141f5ed"
old_rows = json.loads(old_certificate.read_bytes())["absolute_computation"]["five_integral_20_by_20_generators_rows"]
for t, rows in zip(basis, old_rows):
    assert integers(action(2 * standard * t)) == rows
characters = {tuple(int(s)%2 for s in sign_rows*M(t)) for t in product((0, 1), repeat=5)}
assert len(characters) == 32
assert M.vstack(*[matrix-sp.eye(20) for matrix in gen]).rank() == 15
assert M.vstack(*[matrix**2-sp.eye(20) for matrix in gen]).rank() == 6

x0 = U + half*V
shift = E[:, 5] - E[:, 6]
tau, back = old_matrix(shift), old_matrix(-shift)
assert tau * back == sp.eye(20)
y = tau*x0
assert (h*y)[0] == 12 and u*y == M([7, 5, 6, 6, 6])
assert list(rho*y) == [0]*4 + [-5*half, 5*half, 0, 0, 0]
assert (h*z)[0] == 4 and u*z == 2*sp.ones(5, 1) and rho*z == sp.zeros(9, 1)
assert oldP*height == M([4, 2, 4]) and oldP*L == M([-2, -1, -2])*sp.ones(1, 5)
assert oldP*R == M([0, -half, -half])*M([[1]*4+[0]*5])
assert h*back*L == M([[-10, -6, -8, -8, -8]]) and (h*back*height)[0] == 16
for t in basis + [-b for b in basis] + [M([2, -3, 0, 1, -2])]:
    norm = (t.T*t)[0]
    inc = 24*norm + 4*(t[0]-t[1])
    assert oldP*action(t)*y == M([2+inc, 1+inc/2, 3+inc])
    assert oldP*action(t)*z == norm*M([8, 4, 8])
    assert (h*back*action(-t)*z)[0] == 4+32*norm+8*(t[0]-t[1])

shift2 = E[:, 1] - E[:, 5]
word, inverse = gen[0]*old_matrix(shift2), old_matrix(-shift2)*action(-basis[0])
assert word*inverse == sp.eye(20) and (h*inverse*z)[0] == 28
start, direction = word*x0, word*(V/2 - W[0])
p0, a0, b0, k0 = old_data(start)
p1, a1, b1, k1 = old_data(direction)
assert p0 == M([18, 9, 19]) and p1 == M([8, 4, 8])
assert (h*start)[0] == 10 and (h*direction)[0] == 4
assert a1[0] == -34 and b1[0] == -63*half and k0 == 21 and k1 == 9

# Every pair flip used to complete a compatible plane marking is an integral isometry.
split = [1, 2, 3, 5, 6, 7, 8, 9]
for i, j in permutations(split, 2):
    root = N - E[:, i] - E[:, j]
    reflection = E + root*root.T*surface
    assert reflection.T*surface*reflection == surface and reflection*F == F and reflection*N == N
    assert reflection*E[:, i] == N-E[:, j] and reflection*E[:, j] == N-E[:, i]

print(json.dumps({
    "basis": "H1,E11..E19,H2,E21..E28,delta; standard MW columns as in manuscript",
    "component_degrees_on_anticanonical_slice": list(map(int, degrees)),
    "component_pairings_on_raw_standard_lifts": integers(sign_rows),
    "component_pairings_on_origin": list(map(int, q)),
    "component_permutation_image_size": len(characters),
    "fixed_dimensions_full_and_doubled": [5, 14],
    "twice_orthogonal_lifts": integers(2*L),
    "twice_divisor_valued_height_per_standard_norm": list(map(int, 2*height_base)),
    "five_full_integral_generator_matrix_sha256": [
        digest(json.dumps(integers(g), separators=(",", ":")).encode()) for g in gen],
    "matches_all_doubled_matrices_in_B16_basis": True,
    "y_new_degree_and_standard_vector": [12, [7, 5, 6, 6, 6]],
    "nonzero_shift_minimum_reduced_trace": 45,
    "nonzero_transported_fibre_minimum_degree_on_z": 28,
    "alternate_word_fibre_degree_on_z": 28,
    "interval_absolute_origin_and_direction": [row_strings(start), row_strings(direction)],
    "interval_old_origin": [row_strings(p0), row_strings(a0), row_strings(b0), str(k0)],
    "interval_old_direction": [row_strings(p1), row_strings(a1), row_strings(b1), str(k1)],
    "interval_new_degree_origin_and_slope": [10, 4],
}, indent=2, sort_keys=True))
