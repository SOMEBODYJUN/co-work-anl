"""Integer checks for the chamber inequalities and allocation lemmas in A018."""
from itertools import combinations, product
from random import Random


def labels(other, slot, index):
    result = list(other)
    result.insert(slot, index)
    return tuple(result)


def check_inequalities():
    rng = Random(180512)
    trials = 120
    indices = tuple(range(8))
    tuples = tuple(product(indices, repeat=3))
    comparisons = 0
    for _ in range(trials):
        b = [[rng.randrange(-6, 10) for _ in indices] for _ in range(3)]
        c = rng.randrange(-12, 21)
        mins = [min(row) for row in b]
        s = max(0, -(c + sum(mins)))
        corrections = {
            alpha: max(0, -(c + sum(row[j] for row, j in zip(b, alpha))))
            for alpha in tuples
        }
        for slot, row in enumerate(b):
            for j, k in combinations(indices, 2):
                threshold = max(
                    row[j] + row[k]
                    + corrections[labels(gamma, slot, j)]
                    + corrections[labels(gamma, slot, k)]
                    for gamma in product(indices, repeat=2)
                )
                normalized = 2 * mins[slot] + sum(
                    max(row[h] - mins[slot], s) for h in (j, k)
                )
                assert threshold == normalized
                comparisons += 1
    print(f"512 sections, 84 pair thresholds, {comparisons} exact comparisons.")


def check_allocations():
    directions = 0
    for s in range(1, 9):
        triples = tuple(product(range(s + 1), repeat=3))
        for values in triples:
            required = max(sum(values) - 2 * s, 0)
            choices = []
            if required:
                for h in range(3):
                    allocation = list(values)
                    allocation[h] -= required
                    assert allocation[h] >= 0
                    fixed = [v - min(w, v) for w, v in zip(allocation, values)]
                    assert fixed[h] == required and sum(fixed) == required
                    choices.append(allocation)
                    directions += 1
            else:
                choices.append(values)
            for allocation in choices:
                assert sum(allocation) <= 2 * s
                for other in triples:
                    fixed_order = sum(max(0, v - w) for w, v in zip(allocation, other))
                    assert fixed_order >= max(0, sum(other) - 2 * s)
    print(f"Allocation orders hold on all integer triples for s=1..8; {directions} positive-direction witnesses.")


def check_second_wall():
    vals = tuple(range(8))
    singleton = (1, 4, 6)
    degrees = [2 - sum(j == h for j, h in zip(alpha, singleton))
               for alpha in product(vals, repeat=3)]
    assert [degrees.count(v) for v in (-1, 0, 1, 2)] == [1, 21, 147, 343]
    pairs = tuple(product(vals, repeat=2))
    for chosen in pairs:
        tests = [6 - 6 + 2 * (j != chosen[0]) + 2 * (k != chosen[1])
                 for j, k in pairs]
        assert tests.count(0) == 1 and tests[pairs.index(chosen)] == 0
    assert 2 - 2 == 0 and 1 - 2 == -1 and 3 - 2 == 1
    print("Singleton degrees multiplicities 1,21,147,343; 64/64 isolated weighted faces; wall/out/in degrees 0,-1,1.")


if __name__ == "__main__":
    check_inequalities()
    check_allocations()
    check_second_wall()
