"""Good-reduction evaluation minors for the R016 threefold and two old fibers."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
from random import Random

import numpy as np
import chord_quartic_checks_016 as chord
from marked_rank_017 import ALL, P, SECTIONS, binary_at_one


def mod_matrix(A):
    # All entries here are integral doubles with magnitude below 2**53.
    return A - P*np.floor(A/P)


def pivot_columns(matrix, width=32):
    """Block forward elimination; return leftmost independent column indices."""
    tail = np.asarray(matrix, dtype=np.float64, order="C")
    pivots = []
    for offset in range(0, tail.shape[1], width):
        block = np.asarray(tail[:, :width], dtype=np.int64).copy()
        original_rows = np.arange(block.shape[0])
        columns = []
        for j in range(block.shape[1]):
            i = len(columns)
            hits = np.flatnonzero(block[i:, j])
            if not len(hits):
                continue
            chosen = i + int(hits[0])
            block[[i, chosen]] = block[[chosen, i]]
            original_rows[[i, chosen]] = original_rows[[chosen, i]]
            pivot = pow(int(block[i, j]), -1, P)
            row = block[i, j:]*pivot % P
            # The first column is a view, so stage the full product before assignment.
            block[i+1:, j:] = (block[i+1:, j:] - block[i+1:, j:j+1]*row) % P
            columns.append(j)
        pivots.extend(offset+j for j in columns)
        if tail.shape[1] <= width:
            break
        if not columns:
            tail = tail[:, width:]
            continue
        n = len(columns)
        top, remaining = original_rows[:n], original_rows[n:]
        if not len(remaining):
            break
        minor = tail[np.ix_(top, columns)].astype(np.int64)
        augmented = np.hstack((minor, np.eye(n, dtype=np.int64)))
        inverse, pivot_ids = chord.echelon(augmented)
        assert pivot_ids == list(range(n))
        weights = mod_matrix(tail[np.ix_(remaining, columns)] @ inverse[:, n:].astype(np.float64))
        tail = mod_matrix(tail[remaining, width:] - weights @ tail[top, width:])
    return pivots


def smooth_rows(rng, count):
    samples = []
    while len(samples) < count:
        u, v = rng.randrange(P), rng.randrange(P)
        a, b, c, e = f = binary_at_one(u, v)
        if not a:
            continue
        roots = list(map(int, ALL[(((a*ALL+b)*ALL+c)*ALL+e) % P == 0]))
        if len(roots) != 3:
            continue
        rng.shuffle(roots)
        samples.append(chord.rooted_row(u, v, 1, f, roots))
    return samples


def evaluations(values, monomials):
    out = np.empty((len(values), len(monomials)), dtype=np.int64)
    for j, mon in enumerate(monomials):
        col = values[:, mon[0]].copy()
        for factor in mon[1:]:
            col = col*values[:, factor] % P
        out[:, j] = col
    return out


def candidates(previous):
    if previous == {()}:
        return [(j,) for j in range(9)]
    result = set()
    for mon in previous:
        for j in range(mon[-1], 9):
            new = mon + (j,)
            if all(new[:i]+new[i+1:] in previous for i in range(len(new))):
                result.add(new)
    return sorted(result)


def main():
    rng = Random(1701923)
    threefold = np.array(chord.all_rows(rng, 1640), dtype=np.int64) @ SECTIONS % P
    nodal = np.array(chord.nodal_rows(rng, 1250), dtype=np.int64) @ SECTIONS % P
    smooth = np.array(smooth_rows(rng, 1020), dtype=np.int64) @ SECTIONS % P
    previous = {()}
    for k in range(1, 9):
        expected = 3*k**3+6*k
        mons = candidates(previous)
        data = evaluations(threefold[:expected+50], mons)
        piv = pivot_columns(data)
        assert len(piv) == expected
        basis = [mons[i] for i in piv]
        previous = set(basis)
        print("degree", k, "threefold basis", len(basis), "from", len(mons), flush=True)
        if k == 5:
            matrix = evaluations(nodal[:450], basis)
            rank = len(pivot_columns(matrix))
            print("degree 5, single old fiber, rank lower bound", rank, flush=True)
            assert rank >= 369
        if k == 8:
            matrix = evaluations(np.concatenate((nodal[:1020], smooth)), basis)
            rank = len(pivot_columns(matrix))
            print("degree 8, union of two old fibers, rank lower bound", rank, flush=True)
            assert rank == 1581
            print("Complete h^0(8L-2F)=3, the symmetric-square pencil.", flush=True)


if __name__ == "__main__":
    main()
