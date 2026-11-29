"""Exact comparison of two small models, the Weil movable cone and its Cartier slice."""

from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from math import gcd


RAYS = tuple(product((-1, 1), repeat=3))
COLUMNS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
PLUS = COLUMNS[0]
MINUS = (-1, -1, -1)


def dot(left, right):
    return sum(a*b for a, b in zip(left, right))


def mul(a, b):
    return tuple(x*y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def parity(a):
    return a[0]*a[1]*a[2]


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j * a * det([r[:j] + r[j+1:] for r in rows[1:]])
               for j, a in enumerate(rows[0]) if a)


def solve(rows, rhs):
    denominator = det(rows)
    if not denominator:
        return None
    return tuple(Fraction(det([row[:j] + (rhs[i],) + row[j+1:]
                               for i, row in enumerate(rows)]), denominator)
                 for j in range(len(rows)))


def fan(offset):
    vertices = {}
    for normals in combinations(RAYS, 3):
        point = solve(normals, tuple(-offset[v] for v in normals))
        if point is not None and all(dot(v, point) + offset[v] >= 0 for v in RAYS):
            vertices[point] = frozenset(v for v in RAYS if dot(v, point) == -offset[v])
    return frozenset(vertices.values())


def primitive(vector):
    entries = [Fraction(x) for x in vector]
    common = 1
    for x in entries:
        common = common*x.denominator // gcd(common, x.denominator)
    integers = [int(common*x) for x in entries]
    divisor = reduce(gcd, (abs(x) for x in integers), 0)
    return tuple(x // divisor for x in integers) if divisor else tuple(integers)


def cone_rays(rows, dim):
    """Primitive rays of a full-dimensional pointed H-cone, using maximal minors."""
    rows = sorted(set(primitive(row) for row in rows if any(row)))
    rays = set()
    for chosen in combinations(rows, dim-1):
        vector = tuple((-1)**i * det([r[:i] + r[i+1:] for r in chosen])
                       for i in range(dim))
        if not any(vector):
            continue
        for direction in (primitive(vector), primitive(neg(vector))):
            if all(dot(row, direction) >= 0 for row in rows):
                rays.add(direction)
    return rays


def degree(v):
    column = v if parity(v) == 1 else neg(v)
    return tuple(int(u == column) for u in COLUMNS) + (parity(v),)


def degree_sum(offset):
    return tuple(sum(offset[v]*degree(v)[j] for v in RAYS) for j in range(5))


def residual(i, sign):
    j, k = [t for t in range(3) if t != i]
    return tuple(v[j]*v[k] if v[i] == sign else 0 for v in RAYS)


def rank(rows):
    rows = [list(map(Fraction, r)) for r in rows]
    pivot = 0
    for col in range(len(rows[0])):
        nonzero = next((i for i in range(pivot, len(rows)) if rows[i][col]), None)
        if nonzero is None:
            continue
        rows[pivot], rows[nonzero] = rows[nonzero], rows[pivot]
        lead = rows[pivot][col]
        rows[pivot] = [x/lead for x in rows[pivot]]
        for i in range(pivot+1, len(rows)):
            coeff = rows[i][col]
            rows[i] = [x-coeff*y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def nef_rows(cones):
    """Apply all local Cartier inequalities to the plane b_v=c+t*[v=p]."""
    constraints = []
    for cone in cones:
        normals = next(t for t in combinations(sorted(cone), 3) if det(t))
        linear_c = solve(normals, (-1, -1, -1))
        linear_t = solve(normals, tuple(-int(u == PLUS) for u in normals))
        for v in RAYS:
            constraints.append((1+dot(v, linear_c), int(v == PLUS)+dot(v, linear_t)))
    return constraints


def cone_on_plane(rows):
    constant, delta = (2, 2, 2, 2, 0), (1, 0, 0, 0, 1)
    return cone_rays([(dot(h, constant), dot(h, delta)) for h in rows], 2)


def action(sign, point):
    even = sign if parity(sign) == 1 else neg(sign)
    return tuple(point[COLUMNS.index(mul(even, u))] for u in COLUMNS) + (parity(sign)*point[4],)


def run():
    coarse = fan({v: 1 for v in RAYS})
    source = fan({v: 4 + 2*(v == PLUS) for v in RAYS})
    models = [fan({v: 20 + 4*(v == PLUS) + direction*2*(v == MINUS) for v in RAYS})
              for direction in (1, -1)]
    assert len(coarse) == 6 and len(source) == 9
    for model in models:
        assert len(model) == 12 and all(len(cone) == 3 for cone in model)
        assert all(any(cell <= sigma for sigma in source) for cell in model)
        assert set().union(*model) == set(RAYS)
    changed = []
    for sign in (-1, 1):
        for i in range(3):
            face = frozenset(v for v in RAYS if v[i] == sign)
            first, second = ({cell for cell in model if cell <= face} for model in models)
            if first != second:
                changed.append((i+1, sign))
    assert changed == [(1, -1), (2, -1), (3, -1)]
    regular = [s for s in RAYS if all(frozenset(mul(s, v) for v in cell) in source
                                       for cell in source)]
    assert regular == [PLUS]
    print("maximal cones Z, X, Y+, Y-:", [len(coarse), len(source), *(len(m) for m in models)])
    print("square diagonals which change between the two Q-factorializations:", changed)
    print("sign automorphisms regular on X:", regular)

    degrees = [degree(v) for v in RAYS]
    char_rows = [tuple(v[i] for v in RAYS) for i in range(3)]
    circuit_minus = [residual(i, -1) for i in range(3)]
    circuits = circuit_minus + [residual(i, 1) for i in range(3)]
    assert rank(degrees) == 5 and rank(char_rows) == 3
    assert all(sum(degrees[i][j]*c[i] for i in range(8)) == 0
               for c in char_rows for j in range(5))
    assert rank(circuit_minus) == 3 and rank(circuits) == 4
    print("ranks of degree map, principal characters, negative-square and all-square equations:",
          [rank(degrees), rank(char_rows), rank(circuit_minus), rank(circuits)])
    h = {v: 4 + 2*(v == PLUS) for v in RAYS}
    transformed = {v: h[neg(v)] for v in RAYS}
    def defects(offset):
        return [dot(r, tuple(offset[v] for v in RAYS)) for r in circuit_minus]
    assert defects(h) == [0]*3 and defects(transformed) == [2]*3
    print("degrees of H and inversion(H):", degree_sum(h), degree_sum(transformed))
    print("negative-square circuits of H and inversion(H):", defects(h), defects(transformed))

    # The dual rays of the degree cone give its inequalities.  Omitting each prime
    # in turn gives independent inequalities for codimension-one generation.
    eff_rows = cone_rays(degrees, 5)
    direct_mov_rows = set().union(*(cone_rays(degrees[:i]+degrees[i+1:], 5)
                                    for i in range(len(degrees))))
    formula_rows = []
    for i in range(4):
        formula_rows.append(tuple(int(i == j) for j in range(4))+(0,))
        formula_rows.extend(tuple(1-2*int(j == i) for j in range(4))+(s,) for s in (-1, 1))
    true_rays = cone_rays(direct_mov_rows, 5)
    formula_rays = cone_rays(formula_rows, 5)
    predicted = set()
    for count in (2, 3, 4):
        for subset in combinations(range(4), count):
            for sign in (-1, 1):
                predicted.add(tuple(int(j in subset) for j in range(4))+(sign*(count-2),))
    assert true_rays == formula_rays == predicted
    assert cone_rays(eff_rows, 5) == set(degrees)
    print("effective rays and direct deletion-cone inequalities:", len(degrees), len(direct_mov_rows))
    print("movable rays by numbers of nonzero columns:",
          {n: sum(sum(x != 0 for x in r[:4]) == n for r in true_rays) for n in (2, 3, 4)})
    print("all primitive corrected movable rays:", sorted(true_rays))
    assert cone_on_plane(eff_rows) == {(0, 1), (1, -2)}
    assert cone_on_plane(direct_mov_rows) == {(1, -2), (1, 2)}
    assert cone_rays(nef_rows(source), 2) == {(1, 0), (1, 2)}
    print("Cartier slice primitive rays (c,t), effective, movable and nef:",
          sorted(cone_on_plane(eff_rows)), sorted(cone_on_plane(direct_mov_rows)),
          sorted(cone_rays(nef_rows(source), 2)))

    test_point = (4, 3, 2, 3, 1)
    def interior_chamber(w):
        return w[0] > max(w[1:4]) and w[4] > 0
    assert all(dot(row, test_point) > 0 for row in formula_rows)
    orbit = {action(s, test_point) for s in RAYS}
    assert len(orbit) == 8 and sum(interior_chamber(w) for w in orbit) == 1
    for s in RAYS:
        assert {action(s, p) for p in true_rays} == true_rays
        assert all(action(s, degree(v)) == degree(mul(s, v)) for v in RAYS)
    print("orbit size and count in open ordinary chamber at interior witness:", len(orbit),
          sum(interior_chamber(w) for w in orbit))
    print("over Z/G, dimensions (Weil, Cartier), kernel of absolute to relative:",
          (5-1, 2-1), (1, 1, 1, 1, 0))
    print("all exact checks passed")


if __name__ == "__main__":
    run()
