"""Exact additive spans of all matrix words, at 2 and 3, on the integral R016 lattice."""
from collections import deque

import numpy as np

from transverse_group_024 import changed_matrices, old_generators, transverse


class WordModule:
    def __init__(self, precision):
        self.precision = precision
        self.pivots = [{} for _ in range(precision)]
        self.pending = deque()

    def encode(self, a):
        a = np.asarray(a, dtype=np.uint8).ravel()
        return tuple(int.from_bytes(np.packbits((a >> j) & 1, bitorder="little").tobytes(), "little")
                     for j in range(self.precision))

    def decode(self, planes):
        result = np.zeros(400, dtype=np.uint8)
        for j, n in enumerate(planes):
            digit = np.unpackbits(np.frombuffer(n.to_bytes(50, "little"), dtype=np.uint8), bitorder="little")
            result += digit << j
        return result.reshape(20, 20)

    def reduce(self, planes):
        digits = list(planes)
        for level, basis in enumerate(self.pivots):
            while digits[level]:
                pivot = digits[level].bit_length() - 1
                if pivot not in basis:
                    return level, pivot, tuple(digits)
                subtract = basis[pivot]
                loan = 0
                for j in range(level, self.precision):
                    a, b = digits[j], subtract[j]
                    digits[j] = a ^ b ^ loan
                    loan = ((~a) & b) | ((~(a ^ b)) & loan)
        return self.precision, -1, tuple(digits)

    def insert(self, planes):
        level, pivot, remainder = self.reduce(planes)
        if level == self.precision:
            return
        self.pivots[level][pivot] = remainder
        self.pending.append(self.decode(remainder))
        if level + 1 < self.precision:
            self.insert((0,) + remainder[:-1])

    def generate(self, generators):
        self.insert(self.encode(np.eye(20, dtype=np.uint8)))
        while self.pending:
            element = self.pending.popleft()
            for g in generators:
                self.insert(self.encode(g @ element))
        return self

    def contains(self, m):
        return self.reduce(self.encode(m))[0] == self.precision


def mod_matrix(m, modulus):
    return np.array(m.applyfunc(lambda x: x % modulus), dtype=np.uint8)


class OddPrimeModule:
    """Row-pivot reduction of 400 entries over Z/p^k, used for the prime 3."""
    def __init__(self, prime, precision):
        self.prime = prime
        self.precision = precision
        self.modulus = prime**precision
        self.pivots = [{} for _ in range(precision)]
        self.pending = deque()

    def reduce(self, matrix):
        row = np.asarray(matrix, dtype=np.int64).ravel().copy() % self.modulus
        for level in range(self.precision):
            scale = self.prime**level
            while True:
                digits = (row // scale) % self.prime
                nonzero = np.flatnonzero(digits)
                if not nonzero.size:
                    break
                pivot = int(nonzero[-1])
                basis = self.pivots[level].get(pivot)
                if basis is None:
                    return level, pivot, row
                row = (row - int(digits[pivot]) * basis) % self.modulus
        return self.precision, -1, row

    def insert(self, matrix):
        level, pivot, row = self.reduce(matrix)
        if level == self.precision:
            return
        unit = int(row[pivot]) // self.prime**level
        row = row * pow(unit, -1, self.modulus) % self.modulus
        self.pivots[level][pivot] = row
        self.pending.append(row.reshape(20, 20))
        if level + 1 < self.precision:
            self.insert(self.prime * row)

    def generate(self, generators):
        self.insert(np.eye(20, dtype=np.int64))
        while self.pending:
            element = self.pending.popleft()
            for g in generators:
                self.insert(g @ element)
        return self


if __name__ == "__main__":
    u, _ = changed_matrices()
    group = [u, *old_generators()]
    t = transverse(1)
    binary = WordModule(3).generate([mod_matrix(g, 8) for g in group])
    ternary = OddPrimeModule(3, 2).generate([np.array(g, dtype=np.int64) % 9 for g in group])
    ranks2 = [len(b) for b in binary.pivots]
    ranks3 = [len(b) for b in ternary.pivots]
    assert ranks2 == [158, 165, 400] and ranks3 == [247, 400]
    assert binary.reduce(binary.encode(mod_matrix(t, 8)))[0] == 1
    assert binary.contains(mod_matrix(t**2, 8))
    assert ternary.reduce(np.array(t, dtype=np.int64) % 9)[0] == 0
    assert ternary.reduce(np.array(t**3, dtype=np.int64) % 9)[0] == 2
    print("All-word additive ranks for 2^0 / 2^1 / 2^2 layers mod 8:", ranks2)
    print("All-word additive ranks for 3^0 / 3^1 layers mod 9:", ranks3)
    print("T fails the mod-4 additive test, T^2 passes mod 8; T fails mod 3, T^3 passes mod 9.")
    print("With the integral 144-matrix bound: exact additive Smith factors 1^158, 2^7, 4^82, 12^153.")
