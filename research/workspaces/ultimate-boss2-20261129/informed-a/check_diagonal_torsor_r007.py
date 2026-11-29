"""Exact finite arithmetic checks for the coupled elliptic-square example."""

from itertools import product


IDENTITY = ((1, 0), (0, 1))
SWAP = ((0, 1), (1, 0))
SHEAR = ((1, 1), (0, 1))
SIGN = ((1, 0), (0, -1))
GENERATORS = (
    ((0, 0), (0, 1)),
    IDENTITY,
    ((2, 1), (1, 2)),
)


def multiply(left, right):
    columns = tuple(zip(*right))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in columns)
                 for row in left)


def transpose(matrix):
    return tuple(zip(*matrix))


def congruence(form, basis):
    return multiply(transpose(basis), multiply(form, basis))


def determinant(matrix):
    (a, b), (c, d) = matrix
    return a*d-b*c


def inverse(matrix):
    (a, b), (c, d) = matrix
    sign = determinant(matrix)
    assert abs(sign) == 1
    return ((sign*d, -sign*b), (-sign*c, sign*a))


def mod_two(matrix):
    return tuple(tuple(x % 2 for x in row) for row in matrix)


def linear_combination(coefficients, matrices):
    return tuple(tuple(sum(c*m[i][j] for c, m in zip(coefficients, matrices))
                       for j in range(2)) for i in range(2))


def reduced_form(form):
    """Give an integral basis for 0 <= 2v <= a <= c on semidefinite inputs."""
    basis = IDENTITY
    while True:
        (a, v), (_, c) = form
        if c < a:
            basis = multiply(basis, SWAP)
            form = congruence(form, SWAP)
            continue
        if a == 0:
            assert v == 0
            return form, basis
        multiple = (2*v+a) // (2*a)
        step = ((1, -multiple), (0, 1))
        basis = multiply(basis, step)
        form = congruence(form, step)
        (a, v), (_, c) = form
        if c < a:
            continue
        if v < 0:
            basis = multiply(basis, SIGN)
            form = congruence(form, SIGN)
        return form, basis


def chosen_cone():
    representatives = (IDENTITY, SWAP, SHEAR, multiply(SWAP, SHEAR),
                       multiply(SHEAR, SWAP), multiply(multiply(SWAP, SHEAR), SWAP))
    table = {mod_two(matrix): matrix for matrix in representatives}
    finite_units = {((a, b), (c, d)) for a, b, c, d in product(range(2), repeat=4)
                    if (a*d-b*c) % 2 == 1}
    assert set(table) == finite_units and len(table) == 6
    rays = {congruence(form, rep) for form in GENERATORS for rep in representatives}
    assert all(determinant(form) >= 0 for form in rays)
    return table, rays


def test_cones():
    table, rays = chosen_cone()
    print(f"Six residue representatives give {len(rays)} distinct matrices among 18 generators.")
    counts = [0, 0, 0]
    for a, c in product(range(19), repeat=2):
        for v in range(-18, 19):
            form = ((a, v), (v, c))
            if determinant(form) < 0:
                continue
            reduced, basis = reduced_form(form)
            original_basis = inverse(basis)
            rep = table[mod_two(original_basis)]
            level_unit = multiply(inverse(rep), original_basis)
            assert mod_two(level_unit) == IDENTITY
            (first, mix), (_, last) = reduced
            coefficients = last-first, first-2*mix, mix
            assert min(coefficients) >= 0
            selected_generators = tuple(congruence(gen, rep) for gen in GENERATORS)
            witness = linear_combination(coefficients, selected_generators)
            assert congruence(witness, level_unit) == form
            rank = 2 if determinant(form) else int(a+c > 0)
            counts[rank] += 1
    print(f"Integral grid witnesses using genuine level-two units, ranks 0,1,2: {counts}.")


def fold_pair(coefficients, index):
    """Represent a + b sqrt(2) by the integer pair (a,b)."""
    a, b = coefficients[index]
    return tuple((-a, -b) if i == index else (u+2*a, v+2*b)
                 for i, (u, v) in enumerate(coefficients))


def test_joint_action():
    # b and c are the two coordinate points in the marked copy of E[2]^2.
    b, c = ((1,), (0,)), ((0,), (1,))
    assert multiply(SWAP, b) == c and c != b
    for size in (4, 5, 6):
        initial = ((1, 0), (0, 1)) + ((0, 0),)*(size-2)
        folded = fold_pair(initial, 0)
        assert folded == ((-1, 0), (2, 1)) + ((2, 0),)*(size-2)
        assert fold_pair(folded, 0) == initial
        for r in (*range(-32, 33), 10**50):
            row = ((2*r, 1),)
            form = multiply(transpose(row), row)
            unit = ((1, 0), (-2*r, 1))
            assert mod_two(unit) == IDENTITY
            assert congruence(form, unit) == GENERATORS[0]
            assert mod_two(multiply(unit, b)) == b and mod_two(multiply(unit, c)) == c
    print("Elliptic swap moves the geometric deck point. Level-two reductions fix both points.")
    print("Joint rank-one and exact quadratic-irrational face checks pass in 4, 5 and 6 coordinates.")


if __name__ == "__main__":
    test_cones()
    test_joint_action()
