"""Principal-kernel group words on the R016 lattice, from the published I024 word."""
import ast
from pathlib import Path

import numpy as np

from transverse_group_024 import changed_matrices, old_generators, transverse

HERE = Path(__file__).resolve().parent
EYE = np.eye(20, dtype=np.int64)
NAMES = ("U", "S", "D", "L", *(f"t{j}{i}" for j in (1, 2) for i in range(8)))


def power(matrix, exponent, modulus):
    assert exponent >= 0
    result = EYE
    matrix = matrix % modulus
    while exponent:
        if exponent & 1:
            result = result @ matrix % modulus
        matrix = matrix @ matrix % modulus
        exponent //= 2
    return result


class SignedWords:
    """Nonzero signed letters index actual generators, starting with U=1."""
    def __init__(self):
        u, v = changed_matrices()
        old = old_generators()
        self.matrices = {i: np.asarray(m, dtype=np.int64)
                         for i, m in enumerate([u, *old], start=1)}
        self.matrices.update({-i: np.asarray(m, dtype=np.int64)
                              for i, m in enumerate([v, *(h.inv() for h in old)], start=1)})
        assert all(np.array_equal(self.matrices[i] @ self.matrices[-i], EYE)
                   for i in range(1, 21))

    def evaluate(self, word, modulus):
        result = EYE
        for letter in word:
            result = result @ (self.matrices[letter] % modulus) % modulus
        return result


def inverse(word):
    return tuple(-i for i in reversed(word))


def conjugate(word, path):
    return path + word + inverse(path)


def word12():
    printed = (HERE / "congruence_words_024.out").read_text().splitlines()[2]
    pairs = ast.literal_eval(printed[printed.index(":") + 1:].strip())
    code = {name: i for i, name in enumerate(NAMES, 1)}
    b = ((code["t13"],)*3 + (1,) + (code["t10"],)*3 + (-1,))*3
    c = conjugate(b, (code["t11"],)) + conjugate(b, (code["t14"],))
    w = ()
    assert len(pairs) == 64
    for seed, path in pairs:
        w += conjugate((code[seed],)*6, tuple(code[g] for g in path))
    return w + c


class Echelon:
    """Two disjoint bitplanes over F_3, one over F_2. Carry coordinates of lifts."""
    def __init__(self, p):
        assert p in (2, 3)
        self.p = p
        self.pivots = {}

    def encode(self, mat):
        def plane(x):
            return int.from_bytes(np.packbits(x.ravel(), bitorder="little").tobytes(), "little")
        return plane(mat == 1), plane(mat == 2)

    def add(self, x, y):
        a, b = x
        c, d = y
        if self.p == 2:
            return a ^ c, 0
        left_zero, right_zero = ~(a | b), ~(c | d)
        return ((a & right_zero) | (left_zero & c) | (b & d),
                (b & right_zero) | (left_zero & d) | (a & c))

    def negative(self, v):
        return v if self.p == 2 else (v[1], v[0])

    def reduce(self, vec, coeff=(0, 0)):
        while vec[0] | vec[1]:
            j = (vec[0] | vec[1]).bit_length()-1
            if j not in self.pivots:
                return j, vec, coeff
            row, labels = self.pivots[j]
            if vec[0] & (1 << j):
                row, labels = self.negative(row), self.negative(labels)
            vec = self.add(vec, row)
            coeff = self.add(coeff, labels)
        return -1, vec, coeff

    def insert(self, mat, label):
        j, vec, coeff = self.reduce(self.encode(mat), (1 << label, 0))
        if j < 0:
            return False
        if vec[1] & (1 << j):
            vec, coeff = self.negative(vec), self.negative(coeff)
        self.pivots[j] = (vec, coeff)
        return True


def tangent(matrix, level, p):
    diff = matrix - EYE
    assert np.all(diff % level == 0)
    return (diff // level) % p


def evaluate_node(group, node, modulus, sign=1):
    """Evaluate an actual power, conjugate or commutator without expanding large exponents."""
    kind=node[0]
    if kind=="p":
        _,word,e=node
        direction=word if sign*e>=0 else inverse(word)
        return power(group.evaluate(direction,modulus),abs(e),modulus)
    if kind=="c":
        _,path,child=node
        return (group.evaluate(path,modulus) @ evaluate_node(group,child,modulus,sign) %modulus
                @ group.evaluate(inverse(path),modulus) %modulus)
    assert kind=="b"
    _,a,b=node
    if sign<0:
        a,b=b,a
    x=evaluate_node(group,a,modulus)
    y=evaluate_node(group,b,modulus)
    xi=evaluate_node(group,a,modulus,-1)
    yi=evaluate_node(group,b,modulus,-1)
    return x @ y %modulus @ xi %modulus @ yi %modulus


def node_length(node):
    kind=node[0]
    if kind=="p":
        return len(node[1])*abs(node[2])
    if kind=="c":
        return 2*len(node[1])+node_length(node[2])
    return 2*(node_length(node[1])+node_length(node[2]))
