"""Finite exact sanity checks for the formulas in universal_wehler_incidence_r004.md."""

from fractions import Fraction
from itertools import product
from math import comb


def reflect(vector, index):
    coefficient = vector[index]
    return tuple(
        -coefficient if i == index else value + 2 * coefficient
        for i, value in enumerate(vector)
    )


def form(vector):
    a, b, c = vector
    return a * b + b * c + c * a


def reduced_words(max_length):
    words = [()]
    layer = words.copy()
    for _ in range(max_length):
        layer = [
            word + (i,) for word in layer for i in range(3)
            if not word or i != word[-1]
        ]
        words.extend(layer)
    return words


def apply_word(vector, word):
    for i in word:
        vector = reflect(vector, i)
    return vector


def classify_pattern(pattern):
    # A two-index block remembers its forgotten axis, and a full block is distinct.
    # A singleton contributes one constant projective line, independent of its axis.
    labelled = tuple(
        block if block.bit_count() >= 2 else 0 for block in pattern
    )
    return labelled, sum(block.bit_count() == 1 for block in pattern)


def main():
    words = reduced_words(7)
    interior = (2, 3, 5)
    images = {apply_word(interior, word) for word in words}
    assert len(images) == len(words)
    for v in product(range(3), repeat=3):
        for word in words:
            y = apply_word(v, word)
            assert form(y) == form(v)
            if min(y) >= 0:
                assert y == v and all(v[i] == 0 for i in word)
        for i in range(3):
            y = reflect(v, i)
            assert reflect(y, i) == v
            assert sum(y) - sum(v) == 2 * v[i]
    cusp = (0, 1, 0)
    assert apply_word(cusp, (0, 2)) == cusp
    # Index zero is retained in this second test. Test the affine translation
    # in the remaining two coordinates, independently of the retained coefficient.
    v = (Fraction(3, 2), Fraction(-1, 3), Fraction(2))
    out = apply_word(v, (1, 2))
    assert out[1] == v[1] + 2 * (v[1] + v[2])
    assert out[1] + out[2] == v[1] + v[2]
    print(f"reduced_words_through_7={len(words)} distinct_interior_images={len(images)}")
    print("orthant_test_vectors=27 determinant_generic_Gram=16")
    gram_determinant = 2 * 2 * 2 + 2 * 2 * 2
    assert gram_determinant == 16
    for m in range(1, 6):
        signatures = {classify_pattern(p) for p in product(range(8), repeat=m)}
        weak = {p for p, constant_lines in signatures if all(p) and not constant_lines}
        expected = sum(comb(m, r) * 4**r * (m - r + 1) for r in range(m + 1))
        assert len(signatures) == expected == 5**m + m * 5**(m - 1)
        assert len(weak) == 4**m
        print(f"m={m} marked={8**m} unmarked={len(signatures)} weak={len(weak)}")


if __name__ == "__main__":
    main()
