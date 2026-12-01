"""Check the exact reflection, cone membership and wall tests used in B020."""

from itertools import product
from math import comb


def reflect(point, wall, degree):
    a, b = point
    if wall == 1:
        return a + degree * b, -b
    return -a, b + degree * a


def quadratic(point, degree):
    a, b = point
    return a * a + degree * a * b + b * b


def reduce_height(point, degree):
    """Record whether the specified reflections reach the nef quadrant."""
    a, b = point
    while min(a, b) < 0:
        old_height = a + b
        if old_height <= 0:
            return None
        a, b = reflect((a, b), 1 if b < 0 else 2, degree)
        assert a + b < old_height
    return a, b


def determinant(left, right):
    return left[0] * right[1] - left[1] * right[0]


def main():
    box = range(-40, 41)
    for dimension in (3, 4, 5, 8, 20):
        degree = 2 * dimension
        included = 0
        points = list(product(box, repeat=2))
        for point in points:
            expected = point == (0, 0) or (
                sum(point) > 0 and quadratic(point, degree) > 0
            )
            assert (reduce_height(point, degree) is not None) == expected
            included += int(expected)
            for wall in (1, 2):
                image = reflect(point, wall, degree)
                assert reflect(image, wall, degree) == point
                assert quadratic(image, degree) == quadratic(point, degree)

        first_side = [(1, 0)]
        for _ in range(12):
            last = first_side[-1]
            next_ray = reflect((last[1], last[0]), 1, degree)
            assert determinant(last, next_ray) == -1
            assert quadratic(next_ray, degree) == 1
            first_side.append(next_ray)
        other_side = [(b, a) for a, b in first_side]
        for left, right in product(first_side, other_side):
            # The summands can lie in very distant marked chambers.
            test_sum = tuple(3 * x + 7 * y for x, y in zip(left, right))
            assert reduce_height(test_sum, degree) is not None

        # Coefficients in [Y] = 2 (H1+H2)^n in the ambient Chow ring.
        self_degree = 2 * comb(dimension, 0)
        trace_degree = 2 * comb(dimension, 1)
        height_unit = 2 * comb(2 * dimension - 1, dimension)
        assert self_degree == 2 and trace_degree == degree
        assert reflect((1, 1), 1, degree) == (1 + degree, -1)
        print(
            f"n={dimension} box={len(points)} included={included} "
            f"adjacent_pairs={len(first_side)-1} mixed_sums={len(first_side)**2} "
            f"projection_degree={self_degree} trace={trace_degree} "
            f"ample_height_unit={height_unit}"
        )


if __name__ == "__main__":
    main()
