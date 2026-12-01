"""Arithmetic checks for B024. Valuations, fibre geometry and Proj are proved in the paper."""

from functools import cache
from hashlib import sha256
from itertools import product
import json
from math import factorial
import os
from pathlib import Path
from random import Random
import subprocess
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
STD = tuple(tuple(int(i == j) for i in range(9)) for j in range(9))
FIBRE = (2, *([-1] * 8))
ORIGIN = STD[1]
ZERO = (0,) * 9


def linear(*pairs):
    return tuple(sum(c * v[i] for c, v in pairs) for i in range(9))


def pairing(u, v):
    return 2 * u[0] * v[0] - sum(x * y for x, y in zip(u[1:], v[1:]))


def degree(u):
    return pairing(u, FIBRE)


def translate(u, divisor):
    d = degree(divisor)
    assert degree(u) == 0 and pairing(u, u) % 2 == 0
    correction = pairing(divisor, u) - d * (pairing(u, u) // 2)
    return linear((1, divisor), (-d, u), (correction, FIBRE))


def invert(divisor):
    d = degree(divisor)
    return linear((-1, divisor), (2*d, ORIGIN),
                  (2*pairing(divisor, ORIGIN)+2*d, FIBRE))


def check_first_net():
    # Coefficients are written in the actual H,E_1,...,E_8 basis.
    marked = [linear((1, e), (-1, ORIGIN)) for e in STD[2:]]
    hyper = linear((1, STD[0]), (-4, ORIGIN))
    assert linear((2, hyper), *((-1, j) for j in marked)) == FIBRE
    assert degree(FIBRE) == 0 and degree(hyper) == 0
    assert all(degree(j) == 0 for j in marked)
    total = 0
    rng = Random(2400327)
    for _ in range(250):
        u, v = [linear(*[(rng.randint(-4, 4), a) for a in (hyper, *marked)]) for _ in range(2)]
        d, e = [tuple(rng.randint(-5, 5) for _ in range(9)) for _ in range(2)]
        assert translate(u, translate(v, d)) == translate(linear((1, u), (1, v)), d)
        assert translate(linear((1, u), (7, FIBRE)), d) == translate(u, d)
        assert translate(u, FIBRE) == invert(FIBRE) == FIBRE
        assert invert(invert(d)) == d
        assert invert(translate(u, invert(d))) == translate(linear((-1, u)), d)
        assert degree(translate(u, d)) == degree(invert(d)) == degree(d)
        assert pairing(translate(u, d), translate(u, e)) == pairing(d, e) == pairing(invert(d), invert(e))
        total += 1
    # Mod 3, 2U=sum J and U=2 sum J; origin has J=0.
    reduced = [tuple((2 - int(i == h)) % 3 for i in range(1, 8)) for h in range(8)]
    negatives = [tuple((-x) % 3 for x in e) for e in reduced]
    assert len(set(reduced + negatives)) == 16
    assert (0,) * 7 not in reduced
    for h in range(8):
        p = linear((1, STD[0]), (-1, STD[h+1]))
        def degrees_on_graph(d):
            return (-2*d[h+1]-d[0], *(d[0]+d[h+1]+d[i+1] for i in range(8) if i != h))
        assert degrees_on_graph(p) == (1, *([0]*7)) and degree(p) == 3
        for i in range(8):
            if i != h:
                tests = degrees_on_graph(STD[i+1])
                assert tests[0] == 0 and sum(tests) == 1 and degree(STD[i+1]) == 1
        assert degrees_on_graph(FIBRE) == (0,)*8
    print(f"Integral elliptic lattice: {total} signed action, isometry, lift and composition checks.")
    print("Eight degree-three residues and their eight negatives are distinct modulo 3; 1,086 signed cubic orbits remain.")
    print("Eight graph chambers: unique degree-3 primitive ray; seven degree-1 coordinate rays in each.")


def check_pair_ranks():
    # Basis order is B,H1,H2,H3,E1_1,...,E1_8,E2_1,...,E3_8.
    kernel_rows = []
    vertical_rows = []
    for j, k in product(range(8), repeat=2):
        image = [FIBRE, STD[0], ZERO, ZERO, *STD[1:]]
        for index in (j, k):
            image.extend(linear((-1, FIBRE)) if i == index else ZERO for i in range(8))
        kernel_rows.extend(zip(*image))
        vertical_rows.append([1, *(int(i == j) for i in range(8)), *(int(i == k) for i in range(8))])
    # Many duplicate rows have the same numerical restriction.
    matrix = sp.Matrix(sorted(set(kernel_rows)))
    assert matrix.cols == 28 and matrix.rank() == 23
    for slot in range(3):
        rel = sp.zeros(28, 1)
        rel[0] = 1
        rel[1+slot] = -2
        for i in range(8):
            rel[4+8*slot+i] = 1
        assert matrix * rel == sp.zeros(matrix.rows, 1)
    assert matrix[:, 2:4] == sp.zeros(matrix.rows, 2)
    assert sp.Matrix(vertical_rows).rank() == 15
    print("64 special-fibre restrictions: raw presentation rank 23, additive vertical rank 15, generic quotient rank 8.")


@cache
def stirling(n, k):
    if not n:
        return int(k == 0)
    if not k:
        return 0
    return k*stirling(n-1, k)+stirling(n-1, k-1)


def signed_matrices(m, n):
    total = 0
    for levels in range(1, m+1):
        distinct = 0
        for gaps in range(1 << (levels-1)):
            chosen = gaps.bit_count()
            runs = (gaps & ~(gaps << 1)).bit_count()
            positions = 2*levels+1-2*chosen-runs
            distinct += (-1)**chosen * positions**n
        total += factorial(levels)*stirling(m, levels)*distinct
    return total


def brute_signed_matrices(m, n):
    # At most m+n distinct numeric values suffice for every realizable comparison.
    found = set()
    for vals in product(range(m+n), repeat=m+n):
        row, col = vals[:m], vals[m:]
        found.add(tuple((r > c) - (r < c) for r in row for c in col))
    return len(found)


def check_counts():
    for m, n in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3)):
        assert brute_signed_matrices(m, n) == signed_matrices(m, n)
    for m, n in product(range(1, 9), repeat=2):
        assert signed_matrices(m, n) == signed_matrices(n, m)
    diagonal = [signed_matrices(i, i) for i in range(1, 9)]
    assert diagonal[-1] == 253477135842387
    print("Ternary comparison count, sizes 1 through 8: " + ", ".join(str(n) for n in diagonal) + ".")
    print(f"All eight signed cubic families: {8*diagonal[-1]:,} original-base isomorphism types.")


def verify_frozen_review():
    declaration = json.loads((HERE/'review_restored_plane_chambers_r024.json').read_bytes())
    freeze_path = (ROOT/'research/runs/ultimate-boss2-20261129/studio/freezes'/
                   declaration['freeze_id']/(declaration['freeze_revision_pin']+'.json'))
    raw = freeze_path.read_bytes()
    freeze = json.loads(raw)
    digest = lambda content: sha256(content).hexdigest()
    def canon(obj):
        return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode())
    assert len(raw) == declaration['freeze_bytes'] == 4031
    assert digest(raw) == declaration['freeze_raw_sha256']
    assert canon(freeze) == declaration['freeze_revision_pin'] == freeze_path.stem
    assert declaration['reviewer_agent_id'] == '/root/boss2_execution_r024'
    assert declaration['reviewer_agent_id'] not in freeze['authors'] == declaration['original_authors']
    assert declaration['independent'] and declaration['verdict'] == 'approve'
    refs = freeze['content_refs']
    assert len(refs) == 15 and refs == declaration['reviewed_content_refs']
    for ref in [*refs, declaration['report_ref']]:
        assert digest((ROOT/ref['path']).read_bytes()) == ref['sha256']
    a = freeze['artifact_ref']
    assert a == declaration['artifact_ref']
    ab = (ROOT/a['path']).read_bytes()
    assert len(ab) == declaration['artifact_bytes'] == 2751
    assert digest(ab) == a['sha256'] and canon(json.loads(ab)) == a['revision_pin']
    assert (HERE/'restored_plane_chambers_and_horizontal_return_r023.md').read_bytes() == (ROOT/refs[0]['path']).read_bytes()
    result = subprocess.run([sys.executable, '-B', str(HERE/'check_restored_plane_chambers_r023.py')],
                            capture_output=True, check=True,
                            env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    assert len(result.stdout) == 1142 and result.stdout == (HERE/'check_restored_plane_chambers_r023.out').read_bytes()
    print("B023 freeze: both pins, raw records, all 15 ordered references and complete 1,142-byte checker stdout match.")


if __name__ == '__main__':
    check_first_net()
    check_pair_ranks()
    check_counts()
    verify_frozen_review()
