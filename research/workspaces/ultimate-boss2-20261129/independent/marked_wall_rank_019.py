"""Exact linear algebra for the 81 ordinary walls and their barycentre."""

from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path

import sympy as sp


def main():
    source = Path(__file__).with_name("shallow_flop_checks_008.py")
    digest = sha256(source.read_bytes()).hexdigest()
    assert digest == "cde14ec3a49df55eb224e2891ef4a15ff46de4bdcafebc694b6aab51b841fe4d"
    with redirect_stdout(StringIO()):
        data = run_path(str(source))
    dot = data["dot"]
    # If a=2s1 and b=2s2, this row is eight times evaluation on sigma_s.
    evaluations = []
    for a, b, _ in sorted(data["null"]):
        evaluations.append([
            dot(a, a), 2 * dot(a, b), dot(b, b),
            *[-4 * k for k in a], *[-4 * k for k in b], 8,
        ])
    matrix = sp.Matrix(evaluations)
    assert matrix.rows == 81 and len(set(map(tuple, evaluations))) == 81

    # Each column is eight times one marked prime in the same divisor basis.
    primes = []
    for direction, nearest in zip(((1, 0), (0, 1), (1, 1)), data["tt"]):
        p, q = direction
        for t in sorted(nearest):
            primes.append(sp.Matrix([
                8 * p * p, 8 * p * q, 8 * q * q,
                *[4 * p * k for k in t], *[4 * q * k for k in t],
                dot(t, t) - 8,
            ]))
    marked = sp.Matrix.hstack(*primes)
    assert marked.rank() == 19
    average = sp.ones(1, 81) * matrix / (8 * 81)
    assert average * marked == sp.zeros(1, 27) and average[-1] == 1
    assert all(matrix.row(i) * marked != sp.zeros(1, 27) for i in range(81))
    row_basis = matrix.T.rref()[1]
    column_basis = matrix.rref()[1]
    assert len(row_basis) == len(column_basis) == 17
    minor = matrix.extract(row_basis, column_basis).det()
    assert minor == 2**50
    print("Distinct ordinary covectors:", matrix.rows)
    print("Rank of marked prime columns:", marked.rank())
    print("Rank of ordinary covectors:", len(row_basis))
    print("Independent rows, zero-based:", row_basis)
    print("Independent columns, zero-based:", column_basis)
    print("Determinant in eightfold integral coordinates:", minor)
    print("Mean covector, normalized on F:", list(average))
    print("The mean vanishes on all 27 primes; none of the 81 rows does.")


if __name__ == "__main__":
    main()
