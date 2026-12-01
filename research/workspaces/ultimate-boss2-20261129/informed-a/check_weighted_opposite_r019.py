"""Exact finite arithmetic checks for the simultaneous weighted chamber."""
from itertools import product
from random import Random

labels = range(8)
pairs = tuple(product(labels, repeat=2))
triples = tuple(product(labels, repeat=3))


def degrees(c, a, b):
    p = [-c - b[0][h] - b[1][j] - b[2][k] for h, j, k in triples]
    e1 = [a[0] + 2 * (c + b[1][j] + b[2][k]) for j, k in pairs]
    e2 = [a[1] + 2 * (c + b[0][h] + b[2][k]) for h, k in pairs]
    e3 = [a[2] + 2 * (c + b[0][h] + b[1][j]) for h, j in pairs]
    return p, e1, e2, e3


def old_degrees_of_subset(slot, subset):
    a = [0, 0, 0]
    a[3 - slot] = 2
    b = [[0] * 8 for _ in range(3)]
    for index in subset:
        b[slot][index] = -1
    return degrees(0, a, b)


def check_subsets():
    for mask in range(256):
        chosen = {i for i in labels if mask & (1 << i)}
        pr, er1, er2, er3 = old_degrees_of_subset(1, chosen)
        ps, es1, es2, es3 = old_degrees_of_subset(2, chosen)
        assert pr == [int(j in chosen) for h, j, k in triples]
        assert ps == [int(k in chosen) for h, j, k in triples]
        assert er1 == [-2 * (j in chosen) for j, k in pairs]
        assert es1 == [-2 * (k in chosen) for j, k in pairs]
        assert er2 == es3 == [0] * 64
        assert er3 == [2 * (j not in chosen) for h, j in pairs]
        assert es2 == [2 * (k not in chosen) for h, k in pairs]


def levels(values):
    previous = 0
    for height in sorted(set(values)):
        if height > previous:
            yield height - previous, {i for i, value in enumerate(values) if value >= height}
        previous = height


def check_decompositions():
    rng = Random(19064)
    odd = 0
    for _ in range(120):
        b = [[rng.randint(-10, 10) for _ in labels] for _ in range(3)]
        slack = rng.randint(0, 9)
        c = -sum(max(row) for row in b) - slack
        a = [2 * max(b[0]) + rng.randint(0, 2 * slack),
             -2 * (c + min(b[0]) + min(b[2])) + rng.randint(0, 5),
             -2 * (c + min(b[0]) + min(b[1])) + rng.randint(0, 5)]
        p, e1, e2, e3 = degrees(c, a, b)
        x = [max(b[1]) - value for value in b[1]]
        y = [max(b[2]) - value for value in b[2]]
        twice_w = -a[0] - 2 * (c + max(b[1]) + max(b[2]))
        assert twice_w >= 0
        if a[0] % 2:
            odd += 1
        # Form 2T as actual a_i,b_ij coordinates from the lines in (4).
        ta = [0, 0, 0]
        tb = [[0] * 8 for _ in range(3)]
        terms = [(twice_w, 1, set(labels))]
        for slot, values in [(1, x), (2, y)]:
            terms.extend((2 * size, slot, subset) for size, subset in levels(values))
        for coefficient, slot, subset in terms:
            ta[3 - slot] += 2 * coefficient
            for index in subset:
                tb[slot][index] -= coefficient
        tp, te1, te2, te3 = degrees(0, ta, tb)
        assert tp == [-e1[j * 8 + k] for h, j, k in triples]
        assert te1 == [2 * value for value in e1]
        assert te2 == [4 * (max(y) - y[k]) for h, k in pairs]
        assert te3 == [4 * (max(x) - x[j]) for h, j in pairs]
        for actual, correction in zip((p, e1, e2, e3), (tp, te1, te2, te3)):
            assert all(2 * entry >= removed for entry, removed in zip(actual, correction))
    return odd


if __name__ == "__main__":
    check_subsets()
    print("512 subset generators checked in the original divisor coordinates.")
    odd = check_decompositions()
    print(f"120 decompositions checked on all 512 plane and 192 three-space degrees; {odd} have odd old first-slot degree.")
    p, e1, e2, e3 = degrees(-1, [1, 3, 3], [[0] * 8 for _ in range(3)])
    assert tuple(map(set, (p, e1, e2, e3))) == ({1}, {-1}, {1}, {1})
    print("D* has plane degree 1, three-space degrees (-1,1,1), and new exceptional degree 1/2.")
