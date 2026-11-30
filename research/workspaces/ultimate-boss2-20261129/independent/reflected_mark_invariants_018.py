"""Recover the two marked biquadratic pencils and check the base isomorphism over Q."""

from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import comb, gcd, lcm, prod
from pathlib import Path
from random import Random
import json

import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix

import chord_quartic_checks_016 as chord


P = chord.P
HERE = Path(__file__).resolve().parent


def pinned(name, digest):
    path = HERE / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    return path


pinned("chord_quartic_checks_016.py", "8d3eda581fb767b88429e23320c9cdc5cc621e8beec718ceae561cfe46833253")
certificate = json.loads(pinned(
    "chord_pencil_certificate_016.json", "978655ebe2f95756a9c7a7e42f4742c8155941050b32516ca095cfe19b2c50fb"
).read_text())


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0]]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def primitive(row):
    denominator = reduce(lcm, (int(Fraction(q).denominator) for q in row), 1)
    values = [int(q * denominator) for q in row]
    common = reduce(gcd, values, 0)
    return [v // max(1, common) for v in values]


class MarkChart:
    """One ordered root is the base section p(-4/3), and the second varies freely."""

    def __init__(self, modular):
        self.modular = modular
        self.reduce = (lambda a: a % P) if modular else (lambda a: a)
        self.divide = (lambda a, b: a * pow(int(b) % P, -1, P) % P) if modular else Fraction
        roots = chord.R if modular else chord.ROOTS
        self.second_cubic = chord.GF if modular else [Fraction(int(q.p), int(q.q)) for q in chord.G]
        self.points = [[r, 1, self.divide(r**3 + 1, r)] for r in roots]
        self.centers = []
        self.forms = []
        for slot in (1, 2):
            indices = list(range(3 * slot, 3 * slot + 3))
            triple = [self.points[i] for i in indices]
            forms = [cross(triple[(i + 1) % 3], triple[(i + 2) % 3]) for i in range(3)]
            self.forms.append(forms)
            centers = [self.cremona(forms, self.points[i]) for i in range(9) if i not in indices]
            # The joining line opposite triple point i contracts to the ith coordinate vertex.
            centers.extend([[int(j == i) for j in range(3)] for i in range(3)])
            self.centers.append(centers)
        self.sections = certificate["sections"]
        self.relations = certificate["relations"]
        self.monomials = certificate["quartic_monomials"]
        if modular:
            self.sections = np.array([[v % P for v in row] for row in self.sections], dtype=np.int64)
            self.relations = np.array([[v % P for v in row] for row in self.relations], dtype=np.int64)
            self.monomials = np.array(self.monomials, dtype=int)

    def cremona(self, forms, point):
        linear = [self.reduce(dot(form, point)) for form in forms]
        return [self.reduce(linear[(i + 1) % 3] * linear[(i + 2) % 3]) for i in range(3)]

    def projection(self, center, point):
        pivot = next(i for i in range(3) if self.reduce(center[i]))
        return [self.reduce(center[pivot] * point[i] - center[i] * point[pivot])
                for i in range(3) if i != pivot]

    def quartic_pair(self, u, v, z, binary, roots):
        if self.modular:
            row = chord.rooted_row(u, v, z, binary, roots)
            sections = self.sections @ np.array(row, dtype=np.int64) % P
            products = np.prod(sections[self.monomials], axis=1) % P
            return list(map(int, self.relations @ products % P))
        a, b, c, _ = binary
        sextics = [u**i * v**j for i in range(7) for j in range(7 - i)]
        quartics = [u**i * v**j for i in range(5) for j in range(5 - i)]
        top = [u**i * v**(4 - i) for i in range(5)]
        row = sextics + [z * v0 for v0 in sextics]
        for root in roots[:2]:
            k = b + 3 * a * root
            ell = 2 * c + 3 * b * root + 3 * a * root**2
            row.extend(k * m for m in quartics)
            row.extend(ell * m for m in quartics)
            row.extend((k * v - ell * u) * m for m in top)
        row = primitive(row)
        sections = [dot(section, row) for section in self.sections]
        products = [prod(sections[k] for k in monomial) for monomial in self.monomials]
        return primitive([dot(relation, products) for relation in self.relations])

    def sample(self, u, r, chosen_centers=None):
        norm = self.reduce
        x, _, height = self.points[3]
        v = norm(-u * x - height)
        if not norm(r - x):
            return None
        q = [r, 1, norm(-u * r - v)]
        denominator = norm(sum(c * q[0]**i * q[2]**k
                               for c, (i, j, k) in zip(self.second_cubic, chord.MON)))
        if not denominator:
            return None
        z = self.divide(-(r**3 + u * r**2 + v * r + 1), denominator)
        if not z:
            return None
        binary_second = [0] * 4
        for (i, j, k), value in zip(chord.MON, self.second_cubic):
            for e in range(k + 1):
                binary_second[3 - i - e] += value * comb(k, e) * (-u)**e * (-v)**(k - e)
        f = [norm(a + z * b) for a, b in zip([1, u, v, 1], binary_second)]
        if not f[0]:
            return None
        t = norm(self.divide(-f[1], f[0]) - x - r)
        if not norm(t - r) or not norm(t - x):
            return None
        assert not norm(((f[0] * t + f[1]) * t + f[2]) * t + f[3])
        directions = []
        projections = (q, [t, 1, norm(-u * t - v)])
        for slot, (forms, centers, point) in enumerate(zip(self.forms, self.centers, projections)):
            image = self.cremona(forms, point)
            if chosen_centers is None:
                directions.append([self.projection(center, image) for center in centers])
            else:
                directions.append(self.projection(centers[chosen_centers[slot]], image))
        pair = self.quartic_pair(u, v, z, f, (x, r, t))
        if not any(pair):
            return None
        return directions, (z, 1), pair

    def equation(self, directions, value):
        U, V = directions
        monomials = [self.reduce(U[0]**i * U[1]**(2 - i) * V[0]**j * V[1]**(2 - j))
                     for i in range(3) for j in range(3)]
        a, b = value
        return [self.reduce(b * x) for x in monomials] + [self.reduce(-a * x) for x in monomials]


def ruling_centers():
    chart = MarkChart(True)
    # The rational and reduction charts use the same coordinate pivots in each plane.
    rational = MarkChart(False)
    for group_q, group_p in zip(rational.centers, chart.centers):
        for q, p in zip(group_q, group_p):
            assert next(i for i, x in enumerate(q) if x) == next(i for i, x in enumerate(p) if x)
    rng = Random(180319)
    samples = []
    while len(samples) < 42:
        sample = chart.sample(rng.randrange(P), rng.randrange(P))
        if sample:
            samples.append(sample)
    candidates = []
    for b in range(9):
        for c in range(9):
            ranks = []
            for pencil in (1, 2):
                rows = [chart.equation([d[0][0][b], d[0][1][c]], d[pencil]) for d in samples]
                ranks.append(len(chord.echelon(rows)[1]))
            if max(ranks) <= 17:
                candidates.append((b, c, *ranks))
    print("Ruling center indices and the two ranks", candidates, flush=True)
    assert candidates == [(6, 3, 17, 17)]
    return candidates[0][:2]


def biquadratic(rows):
    # Select a 17-row minor over the prime field, then solve and check over Q.
    small = [[chord.mod(q) for q in row] for row in rows]
    _, pivots = chord.echelon(np.array(small).T)
    assert len(pivots) == 17
    matrix = DomainMatrix.from_list([primitive(rows[j]) for j in pivots], sp.ZZ)
    kernel = matrix.nullspace().to_Matrix().tolist()
    assert len(kernel) == 1
    vector = primitive(kernel[0])
    assert all(dot(row, vector) == 0 for row in rows)
    return vector


def exact_forms(centers):
    chart = MarkChart(False)
    samples = []
    for u in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5):
        for r in (-3, 4, -5, 6, -7, 8):
            sample = chart.sample(u, r, centers)
            if sample:
                samples.append(sample)
    return [biquadratic([chart.equation(d[0], d[pencil]) for d in samples]) for pencil in (1, 2)]


def verify_grid(centers, pairs):
    """Bidegree (76,40) bounds both polynomial identities after clearing denominators."""
    chart = MarkChart(False)
    accepted_lines = 0
    for u in range(100):
        accepted_points = 0
        for r in range(3, 100):
            sample = chart.sample(u, r, centers)
            if not sample or any(not any(direction) for direction in sample[0]):
                continue
            for pencil, pair in enumerate(pairs, 1):
                assert dot(chart.equation(sample[0], sample[pencil]), pair) == 0
            accepted_points += 1
            if accepted_points == 41:
                break
        if accepted_points == 41:
            accepted_lines += 1
        if accepted_lines == 77:
            break
    assert accepted_lines == 77
    print("Exact ordered-chord identities on 77 distinct lines, 41 rational points per line.", flush=True)


def invariants(pair, modulus=None):
    t = sp.Symbol("t")
    domain = sp.GF(modulus) if modulus else sp.ZZ
    parameter = sp.Poly(t, t, domain=domain)
    coeff = [sp.Poly(pair[i], t, domain=domain) - parameter * pair[9 + i] for i in range(9)]
    discr = [sp.Poly(0, t, domain=domain) for _ in range(5)]
    for i in range(3):
        for j in range(3):
            discr[i + j] += coeff[3 * i + 1] * coeff[3 * j + 1] - 4 * coeff[3 * i] * coeff[3 * j + 2]
    e, d, c, b, a = discr
    I = 12 * a * e - 3 * b * d + c**2
    J = 72 * a * c * e + 9 * b * c * d - 27 * a * d**2 - 27 * b**2 * e - 2 * c**3
    return I, J


def branch_signature(pair):
    I, J = invariants(pair, P)
    D = 4 * I**3 - J**2
    T = 2 * I * J.diff() - 3 * I.diff() * J
    assert (I.degree(), J.degree(), D.degree(), T.degree()) == (4, 6, 12, 8)
    assert D.gcd(D.diff()).degree() == T.gcd(T.diff()).degree() == T.gcd(I * J * D).degree() == 0
    T = T.monic()
    values = [int(T.resultant(k * D - 4 * I**3)) % P for k in range(9)]
    matrix = [[pow(k, l, P) for l in range(9)] + [values[k]] for k in range(9)]
    reduced, pivots = chord.echelon(matrix)
    assert pivots == list(range(9))
    s = sp.Symbol("s")
    image = sp.Poly.from_list(list(map(int, reduced[:, 9][::-1])), s, modulus=P).monic()
    assert image.degree() == 8 and image.gcd(image.diff()).degree() == 0
    return [int(x) % P for x in image.all_coeffs()]


def modular_map(pair):
    I, J = invariants(pair)
    numerator = 4 * I**3
    denominator = numerator - J**2
    critical = 2 * I * J.diff() - 3 * I.diff() * J
    return numerator.to_field(), denominator.to_field(), critical.to_field().monic()


def base_projectivity(pairs):
    t = sp.Symbol("t")
    parameter = sp.Poly(t, t, domain=sp.QQ)
    curves = [modular_map(pair) for pair in pairs]
    powers = []
    for numerator, denominator, critical in curves:
        j_value = numerator * sp.invert(denominator, critical) % critical
        row = [sp.Poly(1, t, domain=sp.QQ)]
        for _ in range(7):
            row.append(row[-1] * j_value % critical)
        powers.append(row)

    def coefficients(polynomials):
        return sp.Matrix([[pol.nth(i) for pol in polynomials] for i in range(8)])

    old_coordinate = coefficients(powers[0]).inv() * sp.Matrix([0, 1, 0, 0, 0, 0, 0, 0])
    new_critical = curves[1][2]
    old_argument = sum((q * j for q, j in zip(old_coordinate, powers[1])), sp.Poly(0, t, domain=sp.QQ))
    columns = [parameter, parameter**0, -(parameter * old_argument % new_critical), -old_argument]
    kernel = coefficients(columns).nullspace()
    assert len(kernel) == 1
    a, b, c, d = primitive(kernel[0])
    assert a * d != b * c
    top, bottom = a * parameter + b, c * parameter + d

    def transformed(polynomial, degree):
        terms = (polynomial.nth(i) * top**i * bottom**(degree - i) for i in range(degree + 1))
        return sum(terms, sp.Poly(0, t, domain=sp.QQ))

    old_f, old_g, _ = curves[0]
    new_f, new_g, _ = curves[1]
    assert transformed(old_f, 12) * new_g == transformed(old_g, 12) * new_f
    old_I, old_J = invariants(pairs[0])
    new_I, new_J = invariants(pairs[1])
    scaled_I = transformed(old_I, 4)
    scaled_J = transformed(old_J, 6)
    ratio_I = new_I.LC() / scaled_I.LC()
    ratio_J = new_J.LC() / scaled_J.LC()
    assert scaled_I * ratio_I == new_I.to_field() and scaled_J * ratio_J == new_J.to_field()
    factor_squared = ratio_J / ratio_I
    assert factor_squared**2 == ratio_I and factor_squared**3 == ratio_J
    print("Exact Mobius coefficients from new s to old z", [a, b, c, d], flush=True)
    print("Degree-24 j identity and separate degree-4, degree-6 invariant identities verified over Q.", flush=True)
    scale = sp.Rational(1519, 520)
    assert scale**2 == factor_squared
    print("Rational Weierstrass scaling constant", scale, flush=True)


def main():
    centers = ruling_centers()
    pairs = exact_forms(centers)
    for pencil, pair in enumerate(pairs, 1):
        print("Primitive biquadratic pair", pencil, pair, flush=True)
        print("Monic degree-eight critical-value polynomial modulo 1009", branch_signature(pair), flush=True)
    base_projectivity(pairs)
    verify_grid(centers, pairs)


if __name__ == "__main__":
    main()
