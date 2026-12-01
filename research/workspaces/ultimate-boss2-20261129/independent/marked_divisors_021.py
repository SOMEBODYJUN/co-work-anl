"""Recover the two degree-nine divisors on the actual R018 elliptic mark."""
from ast import literal_eval
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from itertools import combinations, permutations, product
from math import gcd, lcm
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parent
u, v = sp.symbols("u v")
INF = None


def pinned(name, digest):
    path = ROOT / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    return path


def project(a, b):
    assert a or b
    return Fraction(a) / Fraction(b) if b else INF


def lift(point):
    return (point.numerator, point.denominator) if point is not INF else (1, 0)


def bracket(left, right):
    a, b = lift(left)
    c, d = lift(right)
    return a*d - b*c


def frame(point, triple):
    a, b, c = triple
    return project(bracket(point, b)*bracket(c, a), bracket(point, a)*bracket(c, b))


def old_data():
    lines = pinned(
        "reflected_mark_invariants_018.out",
        "73e0de04cd7ddd3e345cb544ec00a8e546fbbce4c84eff2a7570457ed61045f4",
    ).read_text().splitlines()
    arrays = [literal_eval(line[line.index("["):]) for line in lines
              if line.startswith("Primitive biquadratic pair")]
    gamma = next(literal_eval(line[line.index("["):]) for line in lines
                 if line.startswith("Exact Mobius coefficients"))
    pencils = [[sum(a[k+3*i+j] * u**i * v**j for i in range(3) for j in range(3))
                for k in (0, 9)] for a in arrays]
    return pencils, gamma


def homogeneous_value(form, variable, point):
    a, b = lift(point)
    poly = sp.Poly(form, variable)
    return sum(poly.nth(i)*a**i*b**(2-i) for i in range(3))


def projected_roots(resultant, variable):
    poly = sp.Poly(resultant, variable, domain=sp.QQ)
    roots = sp.polys.polytools.ground_roots(poly)
    assert poly.degree() in (7, 8) and len(roots) == poly.degree()
    assert all(mult == 1 for mult in roots.values())
    finite = sorted(Fraction(x) for x in roots)
    return finite + ([INF] if poly.degree() == 7 else [])


def basepoints(pair):
    A, B = pair
    us = projected_roots(sp.resultant(A, B, v), u)
    vs = projected_roots(sp.resultant(A, B, u), v)
    points = [(x, y) for x in us for y in vs if all(
        homogeneous_value(homogeneous_value(f, u, x), v, y) == 0 for f in pair
    )]
    assert len(points) == len(set(x for x, _ in points)) == len(set(y for _, y in points)) == 8
    return points


def coordinate_permutations(source, target):
    out = set()
    coordinates = [frame(p, source[:3]) for p in source]
    for ordered in permutations(target, 3):
        index = {frame(q, ordered): i for i, q in enumerate(target)}
        if all(value in index for value in coordinates):
            out.add(tuple(index[value] for value in coordinates))
    return out


def homography(source, target):
    rows = []
    for point, image in zip(source, target):
        x, y = lift(point)
        z, w = lift(image)
        rows.append([w*x, w*y, -z*x, -z*y])
    kernel = sp.Matrix(rows).nullspace()
    assert len(kernel) == 1
    scal = lcm(*(int(i.q) for i in kernel[0]))
    entries = [int(i*scal) for i in kernel[0]]
    common = reduce(gcd, entries)
    a, b, c, d = (e//common for e in entries)
    assert a*d-b*c and all(project(a*x+b*y, c*x+d*y) == image
                               for (x, y), image in zip(map(lift, source), target))
    return (a, b, c, d)


def pulled_form(form, matrices):
    numerator, denominator = [], []
    for (a, b, c, d), variable in zip(matrices, (v, u)):
        numerator.append(a*variable+b)
        denominator.append(c*variable+d)
    terms = sp.Poly(form, u, v).terms()
    expression = sum(coeff * numerator[0]**i * denominator[0]**(2-i) *
                     numerator[1]**j * denominator[1]**(2-j) for (i, j), coeff in terms)
    return sp.Poly(expression, u, v)


def display(point):
    return "(" + ", ".join("inf" if n is INF else str(n) for n in point) + ")"


def quadric_map():
    (old, new), gamma = old_data()
    source, target = basepoints(old), basepoints(new)
    shared_u = {x for x, _ in source} & {x for x, _ in target}
    shared_v = {y for _, y in source} & {y for _, y in target}
    assert len(shared_u) == len(shared_v) == 3
    old_q = {i for i, (x, _) in enumerate(source) if x in shared_u}
    old_r = {i for i, (_, y) in enumerate(source) if y in shared_v}
    assert old_q == {0, 1, 4} and old_r == {2, 5, 6}
    for swap in (0, 1):
        permutations_by_slot = [
            coordinate_permutations([p[j] for p in source], [p[j^swap] for p in target])
            for j in range(2)
        ]
        possibilities = set.intersection(*permutations_by_slot)
        if not swap:
            assert not possibilities
        else:
            assert possibilities == {(0, 1, 6, 7, 4, 5, 2, 3)}
            permutation = possibilities.pop()
    matrices = [homography([p[1-j] for p in source], [target[i][j] for i in permutation])
                for j in range(2)]
    assert all(source[i][0] == target[permutation[i]][0] for i in old_q)
    assert all(source[i][1] == target[permutation[i]][1] for i in old_r)
    A, B = [sp.Poly(f, u, v) for f in old]
    a, b, c, d = gamma
    transported = [d*A-b*B, -c*A+a*B]
    scale = 3761664304254791641875
    assert all(pulled_form(f, matrices) == scale*right for f, right in zip(new, transported))
    determinants = [a*d-b*c for a, b, c, d in matrices]
    differential_factor = Fraction(-determinants[0]*determinants[1], scale)
    assert differential_factor == Fraction(520, 1519)
    print("Old index, type, old point, reflected image")
    for i, p in enumerate(source):
        kind = "Q" if i in old_q else "R" if i in old_r else "base"
        print(i, kind, display(p), display(target[permutation[i]]))
    print("Ruling swap matrices", matrices)
    print("Integral coefficient identities for the inherited base map, common factor", scale)
    print("Ruling-swap pullback differential times (c*s+d)", differential_factor)

    # Identify the two residual sections from the actual Cremona centers on the old cubic.
    pinned("reflected_mark_invariants_018.py",
           "037d34662ab373a4923ac7e0604c68e396e947639d1349217ed23a632cf61e17")
    from reflected_mark_invariants_018 import MarkChart
    chart = MarkChart(False)
    for root_index, old_index in ((4, 3), (5, 7)):
        opposite = next(j for j in (3, 4, 5) if j not in (3, root_index))
        vertex = [int(j == opposite-3) for j in range(3)]
        first = chart.projection(chart.centers[0][6], vertex)
        third = chart.cremona(chart.forms[1], chart.points[root_index])
        second = chart.projection(chart.centers[1][3], third)
        assert (project(*first), project(*second)) == source[old_index]


def quadric_sections():
    # On the old quadric blown up at Q1,Q2,Q3,R1,R2,R3, then the two residual points.
    basis = [sp.eye(10)[:, i] for i in range(10)]
    f1, f2, *exceptionals = basis
    q, r, bases = exceptionals[:3], exceptionals[3:6], exceptionals[6:]
    zero = sp.zeros(10, 1)
    gamma1 = f1+f2-sum(q, zero)
    gamma2 = f1+f2-sum(r, zero)
    A = [gamma1, *r, *(f2-e for e in q)]
    B = [gamma2, *q, *(f1-e for e in r)]
    fiber = 2*f1+2*f2-sum(exceptionals, zero)

    def meet(x, y):
        return x[0]*y[1]+x[1]*y[0]-sum(x[i]*y[i] for i in range(2, 10))

    visible = A+B
    for septuple in (A, B):
        block = septuple+bases
        assert all(meet(x, x) == -1 and meet(x, fiber) == 1 for x in block)
        assert all(meet(x, y) == 0 for x, y in combinations(block, 2))
    coloring = {0: 0}
    todo = [0]
    while todo:
        i = todo.pop()
        for j, section in enumerate(visible):
            if i == j or not meet(visible[i], section):
                continue
            if j not in coloring:
                coloring[j] = 1-coloring[i]
                todo.append(j)
            assert coloring[j] != coloring[i]
    assert [coloring[i] for i in range(14)] == [0]*7+[1]*7
    for group in (A, B):
        assert sum((meet(section, fiber) for section in group+bases), 0) == 9
    print("Fourteen visible sections have one connected bipartition, 7+7.")
    print("The two proper residual sections complete both septuples to disjoint nonuples.")


def triangle_group():
    C = sp.Matrix([[2, 1], [1, 2]])
    columns = [sp.Matrix(c) for c in product((-1, 0, 1), repeat=2)
               if (sp.Matrix(c).T*C*sp.Matrix(c))[0] == 2]
    matrices = [sp.Matrix.hstack(a, b) for a, b in product(columns, repeat=2) if (a.T*C*b)[0] == 1]
    assert len(matrices) == 12 and all(m.T*C*m == C and abs(m.det()) == 1 for m in matrices)
    return matrices


def sections_and_residues():
    # Integral quotient Pic(Y)/(Z O+Z F), with E4=0 and E8 eliminated by the cubic fiber.
    zero = sp.zeros(8, 1)
    columns = [sp.eye(8)[:, i] for i in range(8)]
    a = columns[0]
    e = [*columns[1:5], zero, *columns[5:]]
    e.append(3*a-sum(e, zero))
    assert len(e) == 9 and sum(e, zero) == 3*a
    triples = [range(k, k+3) for k in (0, 3, 6)]
    h1, h2, h3 = [2*a-sum((e[i] for i in triple), zero) for triple in triples]
    m, origin, translation = e[3], a-e[5], a-e[3]
    delta = a-h3
    A_old = [*(e[i] for i in (0, 1, 2, 6, 7, 8)),
             *(a-e[i]-e[j] for i, j in combinations(triples[1], 2))]
    B_old = [*(translation-e[i] for i in range(6)),
             *(translation-(a-e[i]-e[j]) for i, j in combinations(triples[2], 2))]

    # Check all multiplicities from the six transverse old plane choices in the actual E8 lattice.
    plane = sp.eye(10)[:, 0]
    exc = [sp.eye(10)[:, j+1] for j in range(9)]
    F = 3*plane-sum(exc, sp.zeros(10, 1))
    O = exc[4]
    D1, D2, D3 = [2*plane-sum((exc[i] for i in triple), sp.zeros(10, 1))
                  for triple in triples]
    lifted_basis = sp.Matrix.hstack(plane, *(exc[i] for i in (0, 1, 2, 3, 5, 6, 7)))

    def intersection(x, y):
        return x[0]*y[0]-sum(x[i]*y[i] for i in range(1, 10))

    def orthogonal(point):
        divisor = lifted_basis*point
        degree = intersection(divisor, F)
        return divisor-degree*O-(intersection(divisor, O)+degree)*F

    def height(point):
        vector = orthogonal(point)
        return -intersection(vector, vector)

    def section(point):
        norm = height(point)
        assert norm % 2 == 0
        curve = O+orthogonal(point)+norm//2*F
        assert intersection(curve, F) == 1 and intersection(curve, curve) == -1
        return curve

    def as_set(points):
        return {tuple(p) for p in points}

    def select(points, degree, other_plane, flip=False):
        return [p for p in points if
                intersection(other_plane, section(translation-p if flip else p)) == degree]

    assert as_set(select(A_old, 3, D3, True)) == {tuple(origin)}
    assert as_set(select(B_old, 3, D2)) == {tuple(translation-m)}
    assert intersection(D1, section(e[5]-m)) == 3
    assert as_set(select(A_old, 1, D3, True)) == as_set(e[6:9])
    assert as_set(select(A_old, 2, D3, True)) == as_set(e[:3])
    assert as_set(select(B_old, 1, D2)) == as_set(translation-p for p in e[:3])
    assert as_set(select(B_old, 2, D2)) == as_set(e[i]+e[j]-m for i, j in combinations(triples[2], 2))
    residual = [translation, translation-e[5]]
    assert as_set(A_old) & as_set(B_old) == as_set(residual)
    A = [p+(delta if intersection(D3, section(translation-p)) == 2 else zero) for p in A_old]
    B = [p-(delta if intersection(D2, section(p)) == 2 else zero) for p in B_old]
    assert as_set(A) == as_set([origin, *e[6:], *(p+delta for p in e[:3]), *residual])
    assert as_set(B) == as_set(translation-p for p in e)
    assert as_set(A) & as_set(B) == as_set(residual)
    for points in (A_old, B_old, A, B):
        assert len(as_set(points)) == 9 and all(height(p-q) == 2 for p, q in combinations(points, 2))

    sums = [sum((p-origin for p in points), zero) for points in (A, B)]
    assert sums == [3*(h2+delta)-9*origin, 6*a-9*m-9*origin]
    Y1, Y3 = (p / 3 for p in sums)
    Y2 = Y3-Y1
    assert Y1 == h2+a-h3-3*origin and Y2 == a+h3-h2-3*m
    assert all(int(val)%3 == 0 for val in (Y3-2*a))
    old = sp.Matrix.vstack(h1.T, h2.T)
    new = sp.Matrix.vstack(Y1.T, Y2.T)
    residue = lambda mat: mat.applyfunc(lambda z: int(z)%3)
    linear_span = {tuple(residue(i*h1+j*h2)) for i, j in product(range(3), repeat=2)}
    assert len(linear_span) == 9 and tuple(residue(2*a)) not in linear_span
    outcomes = [residue(M*new) == residue(old) for M in triangle_group()]
    assert all(not match for match in outcomes)
    for label, vector in zip(("9y1", "9(y1+y2)", "3y1", "3y2"), [*sums, Y1, Y2]):
        print(label, tuple(vector))
    print("Input residues", residue(old).tolist())
    print("Output residues", residue(new).tolist())
    print("3(y1+y2) modulo 3", tuple(residue(Y3)))
    print("Triangle matrices tested", len(outcomes), "solutions", sum(outcomes))


if __name__ == "__main__":
    quadric_map()
    quadric_sections()
    sections_and_residues()
