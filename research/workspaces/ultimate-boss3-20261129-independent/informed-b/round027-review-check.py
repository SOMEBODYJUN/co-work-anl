"""Independent B27 checks for B26. Run with Python 3 and SymPy."""

from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path

import sympy as sp


M = sp.Matrix
half = sp.Rational(1, 2)
work = Path(__file__).resolve().parent
surface_form = sp.diag(1, *([-1] * 9))
axes = sp.eye(10)
H, O = axes[:, 0], axes[:, 9]
F = M([3] + [-1] * 9)
A = axes[:, 1] + axes[:, 2] + axes[:, 3]
N = H - axes[:, 4]
Q = 2 * H - sum((axes[:, j] for j in range(5, 10)), sp.zeros(10, 1))
zero = sp.zeros(10, 1)


def surface(x, y):
    return x[0] * y[0] - sum(x[i] * y[i] for i in range(1, 10))


def absolute(left=zero, right=zero, t=0):
    return M.vstack(left - right[9] * F, (right + right[9] * F)[:9, :], M([t]))


def parts(x):
    return x[:10, :], M.vstack(x[10:19, :], M([0])), x[19]


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


U, V, z = absolute(A + F, A, -1), absolute(right=N), absolute(F)
W = [absolute(right=axes[:, j]) for j in (1, 2, 3)]
o = absolute(axes[:, 4])
raw = M.hstack(*[absolute(axes[:, j]) - 2 * o for j in range(5, 9)],
               absolute(right=axes[:, 4]) - 2 * o)
B = M.hstack(U, V, *W)
J = M.hstack(*[absolute(v) for v in (axes[:, 1], axes[:, 2], axes[:, 3], Q)],
             *[absolute(right=axes[:, j]) for j in range(5, 10)])
original_frame = M.hstack(o, raw, J, B)
assert abs(original_frame.det()) == 1
quotient = original_frame.inv()[:6, :]
h = quotient[0, :]
base_metric = sp.diag(1, 1, -1, -1, -1)
base_metric[:2, :2] = M([[0, 1], [1, 0]])
unit = sp.eye(5)
e = [unit[:, j] for j in range(5)]
curves = M.hstack(*[e[0] - v for v in e[2:]], M([1, 1, -1, -1, -1]),
                  *([e[1]] * 5))
S = sp.ones(5) - sp.diag(1, 1, 1, 1, 0)
assert abs(S.det()) == 1

# Polarization of the cubic on arbitrary divisors, including both sets of flops.
centres = [(axes[:, i], axes[:, j]) for i, j in permutations((1, 2, 3), 2)]
centres += [(p, N - axes[:, j]) for j in (1, 2, 3) for p in (axes[:, j], Q)]
centre_rows = []
for p, t in centres:
    row = M.hstack(p.T * surface_form, (t.T * surface_form)[:, :9], M([[surface(p, t)]]))
    centre_rows.append(tuple(map(int, row)))
fibre = tuple(map(int, F))


@cache
def cubic(x):
    left, right, t = x[:10], (*x[10:19], 0), x[19]
    total = add(left, right)
    single_factor_squares = surface(left, left) * surface(fibre, right)
    single_factor_squares += surface(right, right) * surface(fibre, left)
    diagonal_terms = 3*t*surface(total, total) - 3*t*t*surface(fibre, total) - 12*t**3
    flop_terms = sum(sum(a*b for a, b in zip(row, x))**3 for row in centre_rows)
    return 3 * single_factor_squares + diagonal_terms - flop_terms


def polar(x, y, w):
    numerator = cubic(add(x, y, w)) - cubic(add(x, y)) - cubic(add(x, w)) - cubic(add(y, w))
    numerator += cubic(x) + cubic(y) + cubic(w)
    assert numerator % 6 == 0
    return numerator // 6


absolute_units = [tuple(map(int, v)) for v in sp.eye(20).columnspace()]
forms = []
for base_class in B.columnspace():
    w = tuple(map(int, base_class))
    forms.append(M(20, 20, lambda i, j: polar(absolute_units[i], absolute_units[j], w)))


def push(x, y):
    return base_metric * M([(x.T * I * y)[0] for I in forms])


anti = M([2, 2, -1, -1, -1])
weights = list(anti.T * base_metric * curves)
antiform = sum((c*I for c, I in zip(anti, forms)), sp.zeros(20))
divide_weights = sp.diag(*(1/w for w in weights))
origin_hits = divide_weights * J.T * antiform * o
raw_hits = divide_weights * J.T * antiform * raw
assert list(origin_hits) == [0]*4 + [1]*5
standard_hits = raw_hits * S.inv()
for k, I in enumerate(forms):
    intersection_weights = sp.diag(*(base_metric * curves)[k, :])
    assert J.T * I * J == -2 * intersection_weights
    assert J.T * I * raw == intersection_weights * raw_hits
    assert J.T * I * o == intersection_weights * origin_hits
    assert B.T * I == base_metric[:, k] * h


def reconstruct(eta):
    """Solve the images of the integral origin, raw MW lifts, primes and pullbacks."""
    gamma = S.inv() * eta
    r = raw_hits * gamma
    swap = [int(v) % 2 for v in r]
    target = M([1 - q if flag else q for flag, q in zip(swap, origin_hits)])
    coeffs = (origin_hits + r - target) / 2
    assert all(v.is_Integer for v in coeffs)
    provisional = o + raw * gamma + J * coeffs
    moved_origin = provisional + B * ((push(o, o) - push(provisional, provisional)) / 2)
    moved_raw = []
    for j in range(5):
        initial = raw[:, j]
        corrected = initial + J * sp.diag(*swap) * raw_hits[:, j]
        moved_raw.append(corrected + B * (push(o, initial) - push(moved_origin, corrected)))
    moved_primes = [B * curves[:, j] - J[:, j] if flag else J[:, j]
                    for j, flag in enumerate(swap)]
    moved = M.hstack(moved_origin, *moved_raw, *moved_primes, B) * original_frame.inv()
    assert all(v.is_Integer for v in moved)
    return moved


generators = [reconstruct(v) for v in e]
for v, T in zip(e, generators):
    assert T * reconstruct(-v) == sp.eye(20)
    assert all(T.T * I * T == I for I in forms)
    assert S * quotient[1:, :] * T == S * quotient[1:, :] + v * h
    assert h * T == h
assert all(a*b == b*a for a, b in combinations(generators, 2))
full_rank = M.vstack(*[g-sp.eye(20) for g in generators]).rank()
doubled_rank = M.vstack(*[g*g-sp.eye(20) for g in generators]).rank()

# Obtain the orthogonal lifts from the nine component intersections and origin.
lifts = []
for v in e:
    lifted = raw * S.inv() * v + J * (standard_hits * v / 2)
    lifts.append(lifted - B * push(o, lifted))
L = M.hstack(*lifts)
R = J - B * curves / 2
ostar = o + R * ((origin_hits - half * sp.ones(9, 1)) / 2)
frame = M.hstack(ostar, L, R, B)
dual = frame.inv()
DH = M([2, 3*half, -1, -1, -1])
for k, I in enumerate(forms):
    assert L.T * I * L == -(base_metric * DH)[k] * sp.eye(5)
    assert R.T * I * L == sp.zeros(9, 5) and ostar.T * I * L == sp.zeros(1, 5)
assert dual[0, :] == h and dual[1:6, :] == S * quotient[1:, :]
for eta, T in zip(e, generators):
    flags = [int(x) % 2 for x in standard_hits * eta]
    explicit = sp.eye(20) + L*eta*h + B*DH*(eta.T*dual[1:6, :] + h/2)
    explicit -= 2*R*sp.diag(*flags)*dual[6:15, :]
    assert T == explicit


def product_matrix(coefficients):
    matrix = sp.eye(20)
    for g, power in zip(generators, coefficients):
        if power:
            matrix *= g**int(power)
    return matrix


def digest_matrix(mat):
    values = [[int(x) for x in row] for row in mat.tolist()]
    return sha256(json.dumps(values, separators=(',', ':')).encode()).hexdigest()


author = json.loads((work / 'round026_certificate.json').read_bytes())
historic = json.loads((work / 'round016_review_certificate.json').read_bytes())
digests = [digest_matrix(g) for g in generators]
assert digests == author['five_full_integral_generator_matrix_sha256']
assert 2*L == M(author['twice_orthogonal_lifts'])
for v, rows in zip(e, historic['absolute_computation']['five_integral_20_by_20_generators_rows']):
    assert product_matrix(2*S*v) == M(rows)
eta_test = M([-3, 1, 0, 5, -2])
assert reconstruct(eta_test) == product_matrix(eta_test)


def old_parameters(x):
    l, r, d = parts(x)
    def project(t):
        degree = surface(F, t)
        return t - degree * O - (degree + surface(O, t)) * F
    P = M([surface(F, l) + d, -d, surface(F, r) + d])
    return P, project(l), project(r), surface(l+r, O)-d


def right_translation(direction):
    section = O + direction - surface(direction, direction)*F/2
    columns = []
    for x in sp.eye(20).columnspace():
        l, r, t = parts(x)
        P, m1, m2, _ = old_parameters(x)
        p, b, q = P
        # Evaluate directly on the original section pair (O, section).
        k = surface(l, O) + surface(r, section) + t*surface(O, section)
        left = (p+b)*O + m1 - b*direction + (k+p+q+b)*F
        right = (q+b)*O + m2 - q*direction
        columns.append(absolute(left, right, -b))
    return M.hstack(*columns)


oldP = M.hstack(*[old_parameters(v)[0] for v in sp.eye(20).columnspace()])
for x in sp.eye(20).columnspace():
    P, m1, m2, k = old_parameters(x)
    p, b, q = P
    assert (h*x)[0] == 4*k + 6*p + 4*q + 2*b + surface(m1, 2*A+2*F-N) + surface(m2, 2*N)
_, sa, _, _ = old_parameters(absolute(2*A+2*F-N))
_, sb, _, _ = old_parameters(absolute(2*N))
gram = -(M.hstack(sa, sb).T * surface_form * M.hstack(sa, sb)) / 16
coercive = M([[3*half, half/2], [half/2, 1]]) - gram/2
assert gram == M([[sp.Rational(7, 4), 1], [1, 1]])
assert coercive == M([[sp.Rational(5, 8), -half/2], [-half/2, half]]) and coercive.det() == half/2
x0 = U + V/2
r = axes[:, 5] - axes[:, 6]
tau, back = right_translation(r), right_translation(-r)
assert tau * back == sp.eye(20)
y = tau * x0
observations = M.vstack(oldP, h*back)
arguments = M.hstack(y, z)
diffs = [g*g-sp.eye(20) for g in generators]
assert all(d*f*g == sp.zeros(20) for d in diffs for f in diffs for g in diffs)

# On each parity coset all matrix entries are quadratic in the five half-exponents.
# The 21 evaluation points determine the constant, linear, square and mixed terms.
nodes = [sp.zeros(5, 1), *e, *[2*v for v in e], *[v+w for v, w in combinations(e, 2)]]
even_images = [product_matrix(2*n)*arguments for n in nodes]
characters = set()
for sig in product((0, 1), repeat=5):
    residue = M(sig)
    flags = tuple(int(x) % 2 for x in standard_hits*residue)
    assert flags == (sum(sig) % 2,)*4 + tuple((sum(sig)-x) % 2 for x in sig)
    characters.add(flags)
    measure = observations * product_matrix(residue)
    for n, even in zip(nodes, even_images):
        eta = residue + 2*n
        norm = eta.dot(eta)
        delta = eta[0]-eta[1]
        shift = 24*norm + 4*delta
        result = measure * even
        assert result[:3, 0] == M([2+shift, 1+shift/2, 3+shift])
        assert result[:3, 1] == norm*M([8, 4, 8])
        assert result[3, 1] == 4+32*norm-8*delta
assert len(characters) == 32 and (h*y)[0] == 12

r = axes[:, 1] - axes[:, 5]
word = generators[0] * right_translation(r)
inverse_word = right_translation(-r) * reconstruct(-e[0])
assert word * inverse_word == sp.eye(20) and (h*inverse_word*z)[0] == 28
interval = [word*x0, word*(V/2-W[0])]
assert [[str(x) for x in col] for col in interval] == author['interval_absolute_origin_and_direction']
old_traces = []
for col, family in zip(interval, ('origin', 'direction')):
    P, m1, m2, k = old_parameters(col)
    old_traces.append(int(P[0] + P[2]))
    assert [[str(x) for x in a] for a in (P, m1, m2)]+[str(k)] == author['interval_old_'+family]
assert old_traces == [37, 16] and [(h*col)[0] for col in interval] == [10, 4]

# Del Pezzo face lattice from independent intersections of its ten facet equalities.
rays = [e[1], *[e[0]+e[1]-sum((w for w in e[2:] if w != v), sp.zeros(5, 1)) for v in e[2:]],
        e[0], *[e[0]+e[1]-v for v in e[2:]], e[0]+2*e[1]-sum(e[2:], sp.zeros(5, 1)),
        2*e[0]+e[1]-sum(e[2:], sp.zeros(5, 1))]
labels = ['V', 'K1', 'K2', 'K3', 'K4', 'J1', 'J2', 'J3', 'J4', 'L']
facets = [*e[2:], *[e[0]-v for v in e[2:]], *[e[1]-v for v in e[2:]],
          e[0]+e[1]-sum(e[2:], sp.zeros(5, 1))]
incidence = M.hstack(*facets).T * base_metric * M.hstack(*rays)
assert min(incidence) == 0
faces = {tuple(j for j in range(10) if all(incidence[i, j] == 0 for i in range(10) if mask >> i & 1))
         for mask in range(2**10)}
face_dims = Counter()
edge_types = Counter()
for face in faces:
    dim = M.hstack(*(rays[j] for j in face)).rank() if face else 0
    face_dims[dim] += 1
    if dim == 2:
        edge_types[''.join(sorted(labels[j][0] for j in face))] += 1

# Test the geometric two-component changes, including choices involving E9.
indices = (1, 2, 3, 5, 6, 7, 8, 9)
switch = {}
for i, j in combinations(indices, 2):
    root = N - axes[:, i] - axes[:, j]
    permutation = axes.copy()
    permutation.col_swap(i, j)
    switch[i, j] = (axes + root*root.T*surface_form) * permutation
configurations = 0
for chosen in combinations(indices, 3):
    for bits in product((0, 1), repeat=3):
        changed = [i for i, bit in zip(chosen, bits) if bit]
        if len(changed) % 2:
            changed.append(next(k for k in indices if k not in chosen))
        changes = axes
        for first, second in zip(changed[::2], changed[1::2]):
            changes = changes * switch[tuple(sorted((first, second)))]
        assert changes.T * surface_form * changes == surface_form
        assert changes * F == F and changes * N == N
        assert all(changes*axes[:, i] == (N-axes[:, i] if bit else axes[:, i]) for i, bit in zip(chosen, bits))
        configurations += 1

print(json.dumps({
    'method': 'polarized corrected cubic, integral origin and five raw lifts solved before orthogonalization',
    'independent_generator_digests': digests,
    'matched_historical_doubled_entries': 5*20*20,
    'component_characters': len(characters),
    'full_and_doubled_fixed_dimensions': [20-full_rank, 20-doubled_rank],
    'height_twice': list(map(int, 2*DH)),
    'all_word_quadratic_checks': {'parity_cosets': 32, 'unisolvent_nodes_per_coset': len(nodes)},
    'interval_displayed_trace_origin_slope': old_traces,
    'interval_transport_degree_on_z': int((h*inverse_word*z)[0]),
    'nef_faces_cone_dimensions_zero_through_five': [face_dims[i] for i in range(6)],
    'edge_types': dict(sorted(edge_types.items())),
    'prescribed_section_triple_and_component_choices': configurations,
}, indent=2, sort_keys=True))
