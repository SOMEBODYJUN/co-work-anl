"""Finite lattice, conic-component, height and slab checks for dispatch 006."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def signed_unit_vectors(size, support, magnitude):
    for indices in combinations(range(size), support):
        for signs in product((-1, 1), repeat=support):
            vector = [0] * size
            for index, sign in zip(indices, signs):
                vector[index] = magnitude * sign
            yield tuple(vector)


def roots_and_norm_four():
    # All E8 vectors here have their eight Euclidean coordinates doubled.
    roots = set(signed_unit_vectors(8, 2, 2))
    for signs in product((-1, 1), repeat=8):
        if sum(signs) % 4 == 0:
            roots.add(signs)
    norm_four = set(signed_unit_vectors(8, 1, 4))
    norm_four.update(signed_unit_vectors(8, 4, 2))
    for signs in product((-1, 1), repeat=8):
        for index in range(8):
            vector = list(signs)
            vector[index] *= 3
            if sum(vector) % 4 == 0:
                norm_four.add(tuple(vector))
    return roots, norm_four


def difference(left, right):
    return tuple(a - b for a, b in zip(left, right))


def pairing(left, right):
    numerator = sum(a * b for a, b in zip(left, right))
    assert numerator % 4 == 0
    return numerator // 4


def simple_roots():
    basis = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0)]
    for index in range(6):
        root = [0] * 8
        root[index] = -2
        root[index + 1] = 2
        basis.append(tuple(root))
    return basis


def determinant(matrix):
    matrix = [[Fraction(x) for x in row] for row in matrix]
    value = Fraction(1)
    for column in range(len(matrix)):
        pivot = next(i for i in range(column, len(matrix)) if matrix[i][column])
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            value = -value
        diagonal = matrix[column][column]
        value *= diagonal
        for i in range(column + 1, len(matrix)):
            factor = matrix[i][column] / diagonal
            for j in range(column, len(matrix)):
                matrix[i][j] -= factor * matrix[column][j]
    return value


def label(vector, basis):
    return tuple(pairing(vector, root) % 2 for root in basis)


def component_sections(center, norm_four):
    # H_h . S_t = 0 iff |2t-h|^2 = 4, with 2t-h congruent to h mod 2E8.
    center_label = label(center, BASIS)
    nearest = set()
    for vector in norm_four:
        if label(vector, BASIS) == center_label:
            nearest.add(tuple((a + b) // 2 for a, b in zip(center, vector)))
    return nearest


def pencil_degree_on_section(center, section):
    return pairing(section, section) - pairing(center, section)


def correction_on_slice(center, other, norm_four):
    sections = component_sections(center, norm_four)
    components = set()
    intersections = []
    for section in sections:
        mate = difference(center, section)
        assert mate in sections
        pair = tuple(sorted((section, mate)))
        if pair in components:
            continue
        components.add(pair)
        degrees = sorted(pencil_degree_on_section(other, t) for t in pair)
        assert sum(degrees) == 2
        intersections.append(tuple(degrees))
    histogram = Counter(intersections)
    correction = sum((2 * first - 2) ** 2 // 2 for first, _ in intersections)
    return histogram, -16 + correction


def regular_triangular_group():
    rows = {(1, 0), (0, 1), (1, 1)}

    def unoriented(row):
        x, y = row
        return (x, y) if x > 0 or (x == 0 and y > 0) else (-x, -y)

    result = []
    for a, b, c, d in product(range(-3, 4), repeat=4):
        if abs(a * d - b * c) != 1:
            continue
        image = {unoriented((a, b)), unoriented((c, d)), unoriented((a + c, b + d))}
        if image == rows:
            result.append((a, b, c, d))
    return result


BASIS = simple_roots()
ROOTS, NORM_FOUR = roots_and_norm_four()
assert determinant([[pairing(a, b) for b in BASIS] for a in BASIS]) == 1
assert all(pairing(a, a) == 2 for a in ROOTS)
assert all(pairing(a, a) == 4 for a in NORM_FOUR)
root_labels = Counter(label(x, BASIS) for x in ROOTS)
four_labels = Counter(label(x, BASIS) for x in NORM_FOUR)
assert (len(ROOTS), len(NORM_FOUR)) == (240, 2160)
assert len(root_labels) == 120 and set(root_labels.values()) == {2}
assert len(four_labels) == 135 and set(four_labels.values()) == {16}
assert not (set(root_labels) & set(four_labels))
h1 = (4, 0, 0, 0, 0, 0, 0, 0)
h2 = (2, 2, 2, 2, 0, 0, 0, 0)
assert pairing(h1, h2) == 2
assert len({label(x, BASIS) for x in [h1, h2, difference(h1, h2)]}) == 3
print("E8 basis determinant 1; 240 roots / 120 classes; 2160 norm-four vectors / 135 classes.")

for chosen, other in [(h1, h2), (h2, h1)]:
    histogram, square = correction_on_slice(chosen, other, NORM_FOUR)
    assert histogram == {(0, 2): 4, (1, 1): 4}
    assert square == -8
print("Both K3 slices: eight component pairs; four (0,2), four (1,1); projected square -8.")
regular = regular_triangular_group()
assert len(regular) == 12
print("The three unoriented rows have 12 integral unimodular symmetries.")

row_count = 0
for a, b in product(range(-30, 31), repeat=2):
    if gcd(a, b) != 1:
        continue
    row_count += 1
    center = tuple(a * i + b * j for i, j in zip(h1, h2))
    assert label(center, BASIS) in four_labels
    for measure in [a * a + b * b + a * b, a * a + b * b - a * b]:
        assert Fraction(1, 2) - 1 + Fraction(measure, 2) >= 0
print(f"Primitive affine rows in [-30,30]^2 satisfying both sharp rank-one tests: {row_count}.")

translation_displacement_square = 8**2 * square
second_difference_fiber_coefficient = -translation_displacement_square // 4
old_fiber_degree = 2 * second_difference_fiber_coefficient
quadratic_coefficient = old_fiber_degree // 2
assert quadratic_coefficient == 128
small_determinants = []
for n in [0, 1, 2, -1, -17, 10**30]:
    diagonal = quadratic_coefficient * n * n
    mixed = 16 * n
    det_q = diagonal * diagonal - mixed * mixed
    assert det_q == 16384 * n**4 - 256 * n * n
    assert (abs(2 * mixed) <= 4) == (n == 0)
    if n in (0, 1, 2):
        small_determinants.append(det_q)
print(f"Even-translation determinants for n=0,1,2: {small_determinants}; n=10^30 checked.")

slab_count = 0
for m_num in range(1, 11):
    for m_den in range(1, 6):
        m = Fraction(m_num, m_den)
        for k_num in range(-96, 97):
            k = Fraction(k_num, 7)
            step = -((k / m + Fraction(1, 2)) // 1)
            assert -m <= 2 * (k + step * m) < m
            slab_count += 1
print(f"Primitive transverse translation reduced {slab_count} rational (m,k) pairs into its slab.")


def even_translation(degree, mixed, diagonal, steps):
    return (mixed + 4 * steps * degree,
            diagonal + 16 * steps * mixed + 32 * steps**2 * degree)


strict_drops = 0
for degree in range(1, 12):
    for mixed in range(-100, 101):
        for first, second in [(-2, 3), (1, -4), (0, 2), (3, 3)]:
            interim = even_translation(degree, mixed, 1000, first)
            assert even_translation(degree, *interim, second) == even_translation(
                degree, mixed, 1000, first + second
            )
        if abs(mixed) > 2 * degree:
            steps = -((Fraction(mixed, 4 * degree) + Fraction(1, 2)) // 1)
            new_mixed, new_diagonal = even_translation(degree, mixed, 1000, steps)
            assert abs(new_mixed) <= 2 * degree
            assert (new_diagonal - 1000) * degree == 2 * (new_mixed**2 - mixed**2) < 0
            strict_drops += 1
print(f"Even-translation composition verified; {strict_drops} strict diagonal height drops.")
