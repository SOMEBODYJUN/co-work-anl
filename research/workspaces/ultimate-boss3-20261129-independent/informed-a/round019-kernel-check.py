"""Check (10) against ordinary jet matrices for small polynomial flags over Q."""

from collections import Counter
from itertools import product
from math import comb, gcd


def primitive(row):
    divisor = 0
    for value in row:
        divisor = gcd(divisor, value)
    return [value // divisor for value in row] if divisor > 1 else row


class RationalRowSpace:
    def __init__(self):
        self.rows = {}

    def remainder(self, row):
        row = list(row)
        for pivot in sorted(self.rows):
            pivot_row = self.rows[pivot]
            if row[pivot]:
                scale = pivot_row[pivot]
                coefficient = row[pivot]
                row = primitive([
                    scale * value - coefficient * basis_value
                    for value, basis_value in zip(row, pivot_row)
                ])
        return row

    def add(self, row):
        row = self.remainder(row)
        if any(row):
            pivot = next(i for i, value in enumerate(row) if value)
            self.rows[pivot] = primitive(row)


def max_order(polynomials):
    if not polynomials:
        return None
    degree = max(len(poly) for poly in polynomials) - 1
    rows = [
        [poly[i] if i < len(poly) else 0 for poly in polynomials]
        for i in range(degree + 1)
    ]
    all_rows = RationalRowSpace()
    for row in rows:
        all_rows.add(row)
    prefix = RationalRowSpace()
    for order, row in enumerate(rows):
        prefix.add(row)
        if len(prefix.rows) == len(all_rows.rows):
            return order
    raise AssertionError("the full coefficient matrix was not reached")


def predicted_order(slot_orders, degree, jet_order):
    first, second = slot_orders
    for k in range(degree + 1):
        for a in range(degree - k + 1):
            for b in range(degree - k - a + 1):
                if first[a] is not None and second[b] is not None:
                    if k + first[a] + second[b] >= jet_order:
                        return k
    return None


def raw_coefficients(first_flag, second_flag, degree, root):
    columns = []
    for a in range(degree + 1):
        for first_cost, first in first_flag:
            if first_cost > a:
                continue
            for second_cost, second in second_flag:
                if second_cost <= degree - a:
                    columns.append((a, first, second))
    rows = {}
    for index, (a, first, second) in enumerate(columns):
        for i, x in enumerate(first):
            for j, y in enumerate(second):
                if not x or not y:
                    continue
                for k in range(a + 1):
                    key = (i, j, k)
                    row = rows.setdefault(key, [0] * len(columns))
                    row[index] = x * y * comb(a, k) * root ** (a - k)
    return rows


def measured_order(rows, jet_order):
    constraints = RationalRowSpace()
    for key, row in rows.items():
        if sum(key) < jet_order:
            constraints.add(row)
    for key in sorted(rows, key=lambda exponents: exponents[2]):
        if any(constraints.remainder(rows[key])):
            return key[2]
    return None


def main():
    # The flags include repeated leading terms and weights with no new section.
    flags = [
        ((0, (1,)), (2, (1, 1)), (4, (1, 1, 0, 1))),
        ((0, (1, 1)), (0, (2, 2, 1)), (3, (0, 1, 0, 2))),
        ((0, (1,)),),
        ((1, (1, 2)), (2, (3, 6, 1)), (4, (0, 0, 1, 1))),
    ]
    tests = Counter()
    for f, g, degree, root in product(range(4), range(4), (2, 3, 4), (-1, 2)):
        pair = (flags[f], flags[g])
        slot_orders = [
            [max_order([p for cost, p in flag if cost <= a])
             for a in range(degree + 1)]
            for flag in pair
        ]
        rows = raw_coefficients(*pair, degree, root)
        for height in range(9):
            expected = predicted_order(slot_orders, degree, height)
            measured = measured_order(rows, height)
            if measured != expected:
                raise AssertionError((f, g, degree, root, height, expected, measured))
            if measured is None:
                tests["empty"] += 1
            elif measured == 0:
                tests["zero fixed order"] += 1
            else:
                tests["positive fixed order"] += 1
    print("Rational jet matrices checked:", sum(tests.values()))
    for outcome in sorted(tests):
        print(f"{outcome}: {tests[outcome]}")


if __name__ == "__main__":
    main()
