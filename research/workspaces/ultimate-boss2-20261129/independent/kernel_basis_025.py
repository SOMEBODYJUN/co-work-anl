"""Verify principal group layers and reconstruct true signed words at levels 24, 36, 48, 72, 144."""
from collections import deque
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np

from congruence_lifts_025 import (
    EYE, Echelon, SignedWords, evaluate_node, inverse, node_length, power, tangent, transverse, word12,
)

HERE = Path(__file__).resolve().parent


def direct_rank(matrices, prime):
    """An independent scalar, left-to-right, row elimination."""
    rows = np.stack(matrices).reshape(len(matrices), 400).astype(np.int16) % prime
    rank = 0
    for j in range(400):
        available = np.flatnonzero(rows[rank:, j])
        if not available.size:
            continue
        i = rank + int(available[0])
        rows[[rank, i]] = rows[[i, rank]]
        rows[rank] = rows[rank] * pow(int(rows[rank, j]), -1, prime) % prime
        rows[rank+1:] = (rows[rank+1:] - rows[rank+1:, j:j+1] * rows[rank]) % prime
        rank += 1
        if rank == len(rows):
            break
    return rank


class NormalSpan:
    def __init__(self, group, entry):
        self.level = entry["level"]
        self.prime = entry["prime"]
        self.seeds = entry["seeds"]
        self.table = Echelon(self.prime)
        self.labels = []
        self.matrices = []
        self.history = []
        generators = [(group.matrices[i] % self.prime, group.matrices[-i] % self.prime)
                      for i in range(1, 21)]
        modulus = self.level * self.prime
        for sid, seed in enumerate(self.seeds):
            queue = deque()

            def append(matrix, path):
                if self.table.insert(matrix, len(self.labels)):
                    queue.append(len(self.labels))
                    self.matrices.append(matrix)
                    self.labels.append((sid, path))

            actual = evaluate_node(group, seed, modulus)
            append(tangent(actual, self.level, self.prime), ())
            while queue:
                index = queue.popleft()
                _, path = self.labels[index]
                for j, (g, gi) in enumerate(generators, 1):
                    append(g @ self.matrices[index] @ gi % self.prime, (j,)+path)
            self.history.append(len(self.labels))
        # Replay each retained orbit matrix directly from the underlying relation in the larger ring.
        for (sid, path), mat in zip(self.labels, self.matrices):
            node = ("c", path, self.seeds[sid])
            actual = evaluate_node(group, node, modulus)
            assert np.array_equal(mat, tangent(actual, self.level, self.prime))
            assert int(np.trace(mat)) % self.prime == 0
        assert direct_rank(self.matrices, self.prime) == len(self.labels) == entry["dimension"]

    def solution(self, target):
        pivot, _, answer = self.table.reduce(self.table.encode(target))
        assert pivot == -1
        ones, twos = self.table.negative(answer)
        factors = []
        reconstructed = np.zeros_like(EYE)
        for i, (sid, path) in enumerate(self.labels):
            sign = ((ones >> i) & 1) - ((twos >> i) & 1)
            if sign:
                factors.append([sign * (sid+1), list(path)])
                reconstructed += sign * self.matrices[i]
        assert np.array_equal(reconstructed % self.prime, target)
        return factors

    def evaluate(self, group, factors, modulus, reverse=False):
        out = EYE
        for signed, path in (reversed(factors) if reverse else factors):
            sign = (1 if signed > 0 else -1) * (-1 if reverse else 1)
            node = ("c", path, self.seeds[abs(signed)-1])
            out = out @ evaluate_node(group, node, modulus, sign) % modulus
        return out

    def length(self, factors):
        return sum(2 * len(path) + node_length(self.seeds[abs(signed)-1]) for signed, path in factors)


def certificate(verbose):
    group = SignedWords()
    w = word12()
    target = np.asarray(transverse(6), dtype=np.int64)
    entries = json.loads((HERE/"principal_seeds_025.json").read_bytes())
    layers = [NormalSpan(group, entry) for entry in entries]
    assert [(a.level, a.prime) for a in layers] == [(12,2),(12,3),(24,2)]
    binary, ternary, binary_next = layers
    bases = [entry["seeds"] for entry in entries]
    # The only non-power seed at level 24 is verified as an actual commutator.
    comm = bases[2][0]
    assert comm[0] == "b"
    for child, level in zip(comm[1:], (6,12)):
        assert np.array_equal(evaluate_node(group, child, level), EYE)
    lifted = []
    for layer in layers:
        m = layer.level*layer.prime
        previous_inv = group.evaluate(inverse(w), m)
        if layer is binary_next:
            previous_inv = previous_inv @ binary.evaluate(group, lifted[0],m,reverse=True) % m
        missing = tangent(target @ previous_inv % m, layer.level, layer.prime)
        lifted.append(layer.solution(missing))
    labels = ("24","36","48")
    serialized = dict(zip(labels, lifted))
    if verbose:
        for layer, name, factors in zip(layers,labels,lifted):
            print("K", layer.level, "over F",layer.prime, "successive normal ranks",layer.history,
                  "direct scalar rank",len(layer.labels), "correction factors",len(factors),
                  "expanded correction letters",layer.length(factors))
    # Work modulo 720 to check extra entries mod five as well as all five claimed levels.
    m = 720
    c2, c3, c4 = [a.evaluate(group, part,m) for a,part in zip(layers,lifted)]
    w0=group.evaluate(w,m)
    candidates = (
        (24,c2 @ w0 %m),
        (36,c3 @ w0 %m),
        (48,c4 @ c2 %m @ w0 %m),
        (72,power(c2,3,m) @ power(c3,4,m) %m @ w0 %m),
        (144,power(c4 @ c2 %m,9,m) @ power(c3,4,m) %m @ w0 %m),
    )
    assert np.array_equal(w0%12,target%12)
    for modulus, operator in candidates:
        assert np.array_equal(operator %modulus,target %modulus)
        diff = np.argwhere((operator-target)%5)
        assert len(diff)
        i,j=map(int,diff[0])
        if verbose:
            print("All 400 agree mod",modulus,"; first different entry mod 5 (one-based)",
                  (i+1,j+1), "word/target",(int(operator[i,j]%5),int(target[i,j]%5)))
    return serialized


if __name__ == "__main__":
    if sys.argv[1:]==["--emit"]:
        print(json.dumps(certificate(False),separators=(",",":")))
    else:
        assert not sys.argv[1:]
        actual=certificate(True)
        published=(HERE/"transverse_words_025.json").read_bytes()
        assert json.loads(published)==actual
        print("Printed signed conjugator certificate",len(published),sha256(published).hexdigest())
