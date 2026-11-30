"""B24 bounded checks over Q. The unbounded proof is in the adjacent review."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def multiply(first, second):
    out = Counter()
    for (i, j), left in first.items():
        for (k, l), right in second.items():
            out[i + k, j + l] += left * right
    return {term: value for term, value in out.items() if value}


def reduced_vector(polynomial, width, height, shift=(0, 0)):
    return {
        (x + shift[0]) * height + y + shift[1]: Fraction(value)
        for (x, y), value in polynomial.items()
        if x + shift[0] < width and y + shift[1] < height
    }


def reduce_by_basis(vector, basis):
    vector = vector.copy()
    while vector:
        pivot = min(vector)
        if pivot not in basis:
            break
        factor = vector[pivot]
        for column, entry in basis[pivot].items():
            value = vector.get(column, 0) - factor * entry
            if value:
                vector[column] = value
            else:
                vector.pop(column, None)
    return vector


def ideal_basis(residue, width, height, in_maximal_ideal):
    basis = {}
    for shift in product(range(width), range(height)):
        if in_maximal_ideal and shift == (0, 0):
            continue
        vector = reduce_by_basis(reduced_vector(residue, width, height, shift), basis)
        if vector:
            pivot = min(vector)
            factor = vector[pivot]
            basis[pivot] = {column: value / factor for column, value in vector.items()}
    return basis


def coordinate_blocks(polynomial, width, height, degree):
    blocks = defaultdict(dict)
    for (x, y), value in polynomial.items():
        first, i = divmod(x, width)
        second, j = divmod(y, height)
        assert first + second >= degree
        if first + second == degree:
            blocks[first][i, j] = value
    return blocks


def residues(width, height):
    terms = list(product(range(width), range(height)))
    for first, second in combinations(terms, 2):
        if first[0] < second[0] and first[1] > second[1]:
            yield {first: 1, second: -1}
    # Three collinear support terms also exercise cancellations during multiplication.
    for i in range(width - 2):
        for j in range(2, height):
            yield {(i, j): 1, (i + 1, j - 1): 1, (i + 2, j - 2): -1}
    for y in range(1, height):
        yield {(0, y): 1}


def local_checks():
    counts = Counter()
    for width, height in [(2, 4), (3, 4), (3, 5), (4, 5), (4, 8), (6, 7), (3, 8)]:
        for b in residues(width, height):
            counts["residues"] += 1
            principal = ideal_basis(b, width, height, False)
            radical_times_principal = ideal_basis(b, width, height, True)
            tau = len(principal)
            assert len(radical_times_principal) == tau - 1
            lower = b
            for order in range(2, 10):
                current = multiply(lower, b)
                degree = order - 1
                if any(x // width + y // height < degree for x, y in current):
                    break
                counts["admissible"] += 1
                counts["nonmonomial"] += len(b) > 1
                counts["order_eight"] += order == 8
                blocks = coordinate_blocks(current, width, height, degree)
                if any((0, 0) in coeff for coeff in blocks.values()):
                    counts["unit_leading"] += 1
                    assert order * tau == width * height
                strict = order * tau > width * height
                target = radical_times_principal if strict else principal
                counts["strict"] += strict
                nxt = coordinate_blocks(multiply(current, b), width, height, degree)
                for coefficient in nxt.values():
                    vec = reduced_vector(coefficient, width, height)
                    assert not reduce_by_basis(vec, target)
                    counts["nonzero_top_coefficients"] += 1
                    counts["strict_nonzero_top_coefficients"] += strict
                lower = current
    print("Rectangular ideals and exact rational multiplication ranks")
    for key in sorted(counts):
        print(f"{key} = {counts[key]}")


def numerical_checks():
    # For the only possible coarse deficits, multiply both bounds by four.
    # ceil(n/4) <= 1+floor(3n/16) is necessary before the strict rank loss.
    print("Small even degrees (n, required tau, coarse maximum, strict maximum T)")
    for n in range(4, 18, 2):
        required = (n + 3) // 4
        maximum = 1 + 3 * n // 16
        max_top = maximum - int(8 * maximum > n)
        assert max_top < required
        print(n, required, maximum, max_top)
    gap = (Fraction(1, 8), Fraction(21, 4), Fraction(13, 4), Fraction(21, 4))
    low = (Fraction(1, 2), 7, 5, 5)
    high = (Fraction(3, 8), Fraction(7, 4), Fraction(7, 4), Fraction(-1, 4))
    assert tuple(a - b for a, b in zip(low, high)) == gap
    assert Fraction(5) + Fraction(1, 4) - 2 == gap[2]
    assert 3 * (1 + 2 * 6) + 7 == 46 and comb(13, 2) - comb(9, 2) == 42
    order_list = tuple(j // 2 + 3 * j // 7 for j in range(1, 10))
    assert order_list == (0, 1, 2, 3, 4, 5, 6, 7, 7)
    assert 8 * 64 + 6 * 32 + 2 * 7 == 718 and 20 * 64 + 5 * 7 == 1315
    print("Quartic trace 46 against 42; degree-12 stress lengths 718 and 1315")


if __name__ == "__main__":
    local_checks()
    numerical_checks()
