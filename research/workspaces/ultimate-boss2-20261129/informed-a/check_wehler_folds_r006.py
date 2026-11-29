"""Exact finite checks accompanying the Wehler quotient proofs."""

from itertools import permutations, product


def reflect(vector, index):
    pivot = vector[index]
    return tuple(
        -pivot if slot == index else entry + 2 * pivot
        for slot, entry in enumerate(vector)
    )


def quadratic(vector):
    size = len(vector)
    return sum(vector) ** 2 - (size - 2) * sum(entry**2 for entry in vector)


def permute(vector, permutation):
    result = list(vector)
    for index, image in enumerate(permutation):
        result[image] = vector[index]
    return tuple(result)


def apply_word(vector, word):
    for index in word:
        vector = reflect(vector, index)
    return vector


def test_words(size, depth):
    start = tuple(range(1, size + 1))
    states = {start}
    layers = [(start, ())]
    for _ in range(depth):
        next_layer = []
        for vector, word in layers:
            for index in range(size):
                if word and word[-1] == index:
                    continue
                image = reflect(vector, index)
                assert reflect(image, index) == vector
                assert sum(image) - sum(vector) == 2 * (size - 2) * vector[index]
                assert quadratic(image) == quadratic(start)
                assert image[index] < 0
                assert all(image[j] > -image[index] for j in range(size) if j != index)
                assert image not in states
                states.add(image)
                new_word = word + (index,)
                assert apply_word(image, reversed(new_word)) == start
                next_layer.append((image, new_word))
        layers = next_layer
    theoretical = 1 + size * sum((size - 1) ** d for d in range(depth))
    assert len(states) == theoretical
    return theoretical


def word_parity(word, size):
    return tuple(word.count(index) % 2 for index in range(size))


def sign_surd(rational, radical):
    """Return the sign of rational + radical * sqrt(2) using only integers."""
    if rational == 0:
        return (radical > 0) - (radical < 0)
    if radical == 0 or (rational > 0) == (radical > 0):
        return 1 if rational > 0 else -1
    difference = rational**2 - 2 * radical**2
    assert difference != 0
    return (1 if rational > 0 else -1) * (1 if difference > 0 else -1)


def test_semilinear_pair():
    size = 4
    coordinate_swap = (1, 0, 2, 3)

    def conjugation(pair):
        return (
            permute(pair[1], coordinate_swap),
            permute(pair[0], coordinate_swap),
        )

    def simultaneous(pair):
        return reflect(pair[0], 0), reflect(pair[1], 1)

    a = (1, 0, 0, 0)
    b = (0, 0, 1, 0)
    source_a = (a, permute(a, coordinate_swap))
    source_b = (b, permute(b, coordinate_swap))
    assert all(conjugation(pair) == pair for pair in (source_a, source_b))
    folded_a = simultaneous(source_a)
    folded_b = simultaneous(source_b)
    for pair in (source_a, source_b, folded_a, folded_b, ((1, 2, 3, 4), (8, 7, 6, 5))):
        assert conjugation(simultaneous(pair)) == simultaneous(conjugation(pair))
        assert simultaneous(simultaneous(pair)) == pair
    only_first = (reflect(source_a[0], 0), source_a[1])
    assert conjugation(only_first) != only_first
    negative = [
        (block, index)
        for block in range(2)
        for index in range(size)
        if sign_surd(folded_a[block][index], folded_b[block][index]) < 0
    ]
    assert negative == [(0, 0), (1, 1)]
    for block in range(2):
        for i in range(size):
            for j in range(i + 1, size):
                assert sign_surd(
                    folded_a[block][i] + folded_a[block][j],
                    folded_b[block][i] + folded_b[block][j],
                ) >= 0
    integral_heights = tuple(sum(map(sum, pair)) for pair in (folded_a, folded_b))
    returned = tuple(sum(map(sum, pair)) for pair in (source_a, source_b))
    assert integral_heights == (10, 2) and returned == (2, 2)
    return negative, integral_heights, returned


def test_permutation_conjugacy(size):
    vector = tuple(range(1, size + 1))
    count = 0
    for permutation in permutations(range(size)):
        for index in range(size):
            assert permute(reflect(vector, index), permutation) == reflect(
                permute(vector, permutation), permutation[index]
            )
        count += 1
    conjugates = 0
    for length in range(4):
        for word in product(range(size), repeat=length):
            for index in range(size):
                conjugate = word + (index,) + tuple(reversed(word))
                assert word_parity(conjugate, size) == word_parity((index,), size)
                conjugates += 1
    return count, conjugates


if __name__ == "__main__":
    for number_of_coordinates in (4, 5, 6):
        checked = test_words(number_of_coordinates, depth=5)
        print(f"m={number_of_coordinates}: distinct reduced-word images through length 5 = {checked}")
    permutations_checked, conjugates_checked = test_permutation_conjugacy(4)
    print(f"coordinate-permutation conjugation checks on S4 = {permutations_checked} permutations")
    print(f"conjugated reflection labels checked in (Z/2)^4 = {conjugates_checked}")
    negative_slots, before, after = test_semilinear_pair()
    print(f"permuted blocks: negative orbit = {negative_slots}")
    print(f"irrational height coefficients (1, sqrt(2)): {before} -> {after}")
    for dimension in (3, 4, 5):
        m = dimension + 1
        print(f"generic Sym^2(W), dim={2 * dimension}: weak targets={m + 1}, contraction targets={2 * m}")
