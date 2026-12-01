"""Independent wall-rank upper/lower certificates and pencil stabilizer arithmetic."""

from contextlib import redirect_stdout
from functools import reduce
from hashlib import sha256
from io import StringIO
from itertools import product
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

import sympy as sp


def primitive_integer_column(vector):
    denominator = lcm(*(int(value.q) for value in vector))
    entries = [int(denominator * value) for value in vector]
    divisor = reduce(gcd, entries)
    return [entry // divisor for entry in entries]


def wall_certificates():
    source = Path(__file__).with_name("shallow_flop_checks_008.py")
    assert sha256(source.read_bytes()).hexdigest() == (
        "cde14ec3a49df55eb224e2891ef4a15ff46de4bdcafebc694b6aab51b841fe4d"
    )
    with redirect_stdout(StringIO()):
        values = run_path(str(source))
    rows = []
    for a, b, _ in sorted(values["null"]):
        first, second = sp.Matrix(a), sp.Matrix(b)
        rows.append([
            first.dot(first), 2 * first.dot(second), second.dot(second),
            *(-4 * first), *(-4 * second), 8,
        ])
    matrix = sp.Matrix(rows)
    assert matrix.rows == len(set(map(tuple, rows))) == 81
    kernel = sp.Matrix.hstack(*[
        sp.Matrix(primitive_integer_column(v)) for v in matrix.nullspace()
    ])
    assert kernel.shape == (20, 3) and kernel.rank() == 3
    assert matrix * kernel == sp.zeros(81, 3)
    indices = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 22, 23]
    minor = matrix.extract(indices, list(range(17))).det(method="bareiss")
    assert minor == 2**50
    print("Wall rank 17; certified lower minor modulo 5:", minor % 5)
    print("Three independent integer kernel columns (upper rank 17):")
    for col in range(3):
        print(tuple(int(v) for v in kernel[:, col]))

    # Solve directly for the unique normalized annihilator of the actual marks.
    cols = []
    for (p, q), simplex in zip(((1, 0), (0, 1), (1, 1)), values["tt"]):
        for t in sorted(simplex):
            t = sp.Matrix(t)
            cols.append(sp.Matrix([
                8*p*p, 8*p*q, 8*q*q, *(4*p*t), *(4*q*t), t.dot(t)-8,
            ]))
    annihilators = sp.Matrix.hstack(*cols).T.nullspace()
    assert len(annihilators) == 1
    mean = annihilators[0] / annihilators[0][-1]
    assert 8 * 81 * mean == matrix.T * sp.ones(81, 1)
    assert all(8 * mean != matrix.row(i).T for i in range(81))
    print("Independently solved normalized mark annihilator equals the mean of the 81 rows.")


def pencil_certificates():
    form = sp.Matrix([[2, 1], [1, 2]])
    # Norm two implies each coordinate has absolute value at most one.
    candidates = [sp.Matrix(column) for column in product(range(-1, 2), repeat=2)]
    unit_columns = [u for u in candidates if u.dot(form * u) == 2]
    matrices = [sp.Matrix.hstack(u, v) for u, v in product(unit_columns, repeat=2)
                if u.dot(form * v) == 1]
    assert len(unit_columns) == 6 and len(matrices) == 12
    assert all(m.T * form * m == form and abs(m.det()) == 1 for m in matrices)
    residues = {tuple(int(v) % 3 for v in m) for m in matrices}
    assert len(residues) == 12
    assert [m for m in matrices if all(v % 3 == 0 for v in m-sp.eye(2))] == [sp.eye(2)]
    print("Integral triangle isometries:", len(matrices), "pairwise distinct modulo 3.")
    print("Kernel of the action modulo 3 has order 1.")
    squared_root_length = 2
    single_frame = (12*form[0, 0]) * squared_root_length / 2
    assert single_frame == 24 and single_frame**2 == 576
    print("Root-translation leading evaluations:", single_frame, single_frame)
    print("Unique nonzero eigenvalue of the scaled product limit:", single_frame**2)


if __name__ == "__main__":
    wall_certificates()
    pencil_certificates()

