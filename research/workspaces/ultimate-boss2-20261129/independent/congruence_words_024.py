"""Construct genuine products of old sixth powers and their conjugates modulo twelve."""
from collections import deque

import numpy as np

from modular_algebra_024 import WordModule
from transverse_group_024 import I, changed_matrices, old_generators, transverse


def reduction(mat, modulus):
    assert all(x.is_Integer for x in mat)
    return np.array(mat.applyfunc(lambda x: x % modulus), dtype=np.int64)


def witness():
    u, _ = changed_matrices()
    h = old_generators()
    generators = [u, *h]
    names = ["U", "S", "D", "L", *(f"t{j}{i}" for j in (1, 2) for i in range(8))]
    mod2 = [reduction(g, 2) for g in generators]
    inv2 = [reduction(g.inv(), 2) for g in generators]
    bits = WordModule(1)
    pivots, originals, labels = {}, [], []
    pending = deque()

    def reduce(column):
        combination = 0
        while column:
            pivot = column.bit_length() - 1
            if pivot not in pivots:
                break
            vector, choice = pivots[pivot]
            column ^= vector
            combination ^= choice
        return column, combination

    def append(matrix, seed, path):
        vector, combination = reduce(bits.encode(matrix)[0])
        if vector:
            i = len(originals)
            pivots[vector.bit_length() - 1] = vector, combination ^ (1 << i)
            originals.append(matrix)
            labels.append((seed, path))
            pending.append(i)

    for i in range(3, len(generators)):
        six = generators[i]**6
        assert all(x % 6 == 0 for x in six - I)
        append(reduction((six - I) / 2, 2), i, ())
    target = transverse(6)
    seed_word = (generators[7]**3 * u * generators[4]**3 * u.inv())**3
    prefix = generators[5] * seed_word * generators[5].inv() * generators[8] * seed_word * generators[8].inv()
    assert np.array_equal(reduction(target, 6), reduction(prefix, 6))
    directed = target * prefix.inv()
    assert all(x % 6 == 0 for x in directed - I)
    wanted = bits.encode(reduction((directed - I) / 2, 2))[0]
    while pending and reduce(wanted)[0]:
        idx = pending.popleft()
        seed, path = labels[idx]
        for j, g in enumerate(mod2):
            append(g @ originals[idx] @ inv2[j] % 2, seed, (j,) + path)
    remain, choice = reduce(wanted)
    assert not remain
    word = np.eye(20, dtype=np.int64)
    mod60 = [reduction(g, 60) for g in generators]
    inv60 = [reduction(g.inv(), 60) for g in generators]
    parts = []
    for i, (seed, path) in enumerate(labels):
        if not (choice >> i) & 1:
            continue
        base = reduction(generators[seed]**6, 60)
        for j in reversed(path):
            base = mod60[j] @ base @ inv60[j] % 60
        word = word @ base % 60
        parts.append((names[seed], [names[j] for j in path]))
    word = word @ reduction(prefix, 60) % 60
    assert np.array_equal(word % 12, reduction(target, 12))
    delta = (word - reduction(target, 60)) % 5
    rows = np.argwhere(delta)
    assert len(rows)
    i, j = rows[0]
    print("Right prefix is t11 B t11^-1 t14 B t14^-1, B=(t13^3 U t10^3 U^-1)^3.")
    print("Number of sixth-power conjugates in the verified mod-12 word:",len(parts))
    print("Pairs (sixth-power seed, conjugator read left to right):",parts)
    print("All 400 entries of the product equal the transverse sixth power modulo 12.")
    print("Different integral operators: entry (row, column) one-based", (int(i+1), int(j+1)),
          "has residues (word, T^6) modulo five", (int(word[i,j] % 5), int(target[i,j] % 5)))


if __name__ == "__main__":
    witness()
