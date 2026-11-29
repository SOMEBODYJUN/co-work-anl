"""Certify degree-one pencil rank on all 27 marks of the R016 member."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

import numpy as np
import chord_quartic_checks_016 as chord

P = chord.P


def pinned(name, digest):
    path = Path(__file__).with_name(name)
    assert sha256(path.read_bytes()).hexdigest() == digest
    return path


pinned("chord_quartic_checks_016.py", "8d3eda581fb767b88429e23320c9cdc5cc621e8beec718ceae561cfe46833253")
certificate = json.loads(pinned("chord_pencil_certificate_016.json",
    "978655ebe2f95756a9c7a7e42f4742c8155941050b32516ca095cfe19b2c50fb").read_text())
SECTIONS = np.array([[v % P for v in a] for a in certificate["sections"]], dtype=np.int64).T
RELATIONS = np.array([[v % P for v in a] for a in certificate["relations"]], dtype=np.int64).T
MONOMIALS = np.asarray(certificate["quartic_monomials"], dtype=int)
ALL = np.arange(P, dtype=np.int64)


def binary_at_one(u, v):
    return [(a + b) % P for a, b in zip([1, u, v, 1], chord.binary(u, v, chord.GF))]


def basepoint(i):
    r = chord.R[i]
    return (r, (r**3 + 1) * pow(r, -1, P) % P)  # [X/Y:1:Z/Y]


def residual(i, j):
    a, b = chord.R[i], chord.R[j]
    t = -pow(a*b % P, -1, P) % P
    u, v = -(a+b+t) % P, (a*b+a*t+b*t) % P
    f = binary_at_one(u, v)
    assert f[0] and chord.univar(f, a) == chord.univar(f, b) == 0
    r = (-f[1]*pow(f[0], -1, P) - a - b) % P
    assert len({r, a, b}) == 3 and chord.univar(f, r) == 0
    return (r, (-u*r-v) % P)


def witnesses(slot, point):
    r, height = point
    first = None
    pencil_witness = None
    independent = []
    independent_u = []
    for u in range(P):
        v = (-u*r-height) % P
        f = binary_at_one(u, v)
        a, b, c, e = f
        if not a:
            continue
        roots = list(map(int, ALL[(((a*ALL+b)*ALL+c)*ALL+e) % P == 0]))
        assert r in roots
        if len(roots) != 3:
            continue
        roots.remove(r)
        roots.insert(slot, r)
        if any((s, (-u*s-v) % P) in group for s, group in zip(roots, MARKING)):
            continue
        row = np.array(chord.rooted_row(u, v, 1, f, roots), dtype=np.int64)
        values = row @ SECTIONS % P
        if len(independent) < 4:
            candidate = independent + [values]
            if len(chord.echelon(np.stack(candidate))[1]) > len(independent):
                independent.append(values)
                independent_u.append(u)
        if pencil_witness and len(independent) == 4:
            return (*pencil_witness, ",".join(map(str, independent_u)))
        quartics = np.prod(values[MONOMIALS], axis=1) % P
        A, B = map(int, quartics @ RELATIONS % P)
        if A == B == 0:
            continue
        if first is None:
            first = (u, A, B)
            continue
        u0, A0, B0 = first
        det = (A0*B-B0*A) % P
        if det and pencil_witness is None:
            pencil_witness = (u0, u, det)
            if len(independent) == 4:
                return (*pencil_witness, ",".join(map(str, independent_u)))
    raise AssertionError("No nonzero minor on this marked curve")


MARKING = [{basepoint(i) for i in range(3*k, 3*k+3)} for k in range(3)]


def main():
    for slot in range(3):
        inside = list(range(3*slot, 3*slot+3))
        labels = [(str(i+1), basepoint(i)) for i in range(9) if i not in inside]
        labels += [(f"{i+1}-{j+1}", residual(i, j)) for i, j in combinations(inside, 2)]
        for label, point in labels:
            print(slot+1, label, *point, *witnesses(slot, point))
    print("All 27 old curves at z=1 certify rank two for H and rank four for L on their marks.")


if __name__ == "__main__":
    main()
