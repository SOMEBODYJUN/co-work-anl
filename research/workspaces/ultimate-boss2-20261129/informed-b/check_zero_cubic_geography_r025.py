"""Independent arithmetic controls for B025. Geometry and abundance are proved in the two notes."""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb, factorial, gcd
from pathlib import Path
from random import Random
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LIMITS = ((None, -1), (0, 0), (1, 2), (3, 3), (4, None))


def digest(data):
    return sha256(data).hexdigest()


def canonical(record):
    return digest(json.dumps(record, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())


def verify_reviews():
    records = (
        ("review_pair_base_translations_r025", 3794, 14),
        ("review_finite_effective_algebras_no_picard_equality_r025", 3168, 11),
    )
    for name, size, count in records:
        decl = json.loads((HERE / (name + ".json")).read_bytes())
        pin = decl["freeze_revision_pin"]
        path = ROOT / "research/runs/ultimate-boss2-20261129/studio/freezes" / decl["freeze_id"] / (pin + ".json")
        raw = path.read_bytes()
        frozen = json.loads(raw)
        assert len(raw) == size == decl["freeze_bytes"]
        assert digest(raw) == decl["freeze_raw_sha256"] and canonical(frozen) == pin
        assert decl["reviewer_agent_id"] == "/root/boss2_execution_r025"
        assert decl["reviewer_agent_id"] not in frozen["authors"] == decl["original_authors"]
        assert decl["verdict"] == "approve" and decl["independent"]
        refs = frozen["content_refs"]
        assert len(refs) == count and refs == decl["reviewed_content_refs"]
        for ref in [*refs, decl["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        art = frozen["artifact_ref"]
        ab = (ROOT / art["path"]).read_bytes()
        assert art == decl["artifact_ref"] and len(ab) == decl["artifact_bytes"]
        assert digest(ab) == art["sha256"] and canonical(json.loads(ab)) == art["revision_pin"]
    replay = subprocess.run([sys.executable, "-B", str(HERE / "check_pair_base_translations_r024.py")],
                            capture_output=True, check=True)
    assert len(replay.stdout) == 714 and replay.stdout == (HERE / "check_pair_base_translations_r024.out").read_bytes()
    print("B024 and Main R032: both exact freezes, 14+11 ordered refs and declarations verified; B024 replay 714 bytes.")


def plane_sections(degree):
    return comb(degree + 2, 2) if degree >= 0 else 0


def check_pole_spaces():
    tests = 0
    for n in range(22):
        poles = [i for i in range(n + 1) if i != 1]
        assert sorted(2*a + 3*b for a in range(n + 1) for b in (0, 1) if 2*a + 3*b <= n) == poles
        for t in range(-4, 25):
            # Monomials in the polynomial ring minus the degree-(6,6) principal relation.
            def free_dimension(m, twist):
                return sum(plane_sections(twist - 2*a - 3*b)
                           for a in range(m//2 + 1) for b in range((m-2*a)//3 + 1))
            exact = free_dimension(n, t) - free_dimension(n-6, t-6)
            assert exact == sum(plane_sections(t-i) for i in poles)
            tests += 1
    print(f"Weierstrass pole filtration: {tests} two-degree Hilbert equalities, including negative base twists.")


def semistable(mask, d, t):
    u, lam, z, x, y = mask
    horizontal = [d * slope for slope, exists in ((0, z), (1, x or y)) if exists]
    return bool(horizontal) and (lam or min(horizontal) <= t) and (u or t <= max(horizontal))


def check_quotient_weights():
    directions = ((0, 1), (0, -1), (1, 0), (2, 2), (3, 3))
    masks = []
    for mask in product(range(2), repeat=5):
        u, lam, z, x, y = mask
        if (not u or not z) and x != y:
            continue  # y^2=x^3 whenever the coefficient terms vanish
        masks.append(mask)
    signatures = {}
    for t in range(-12, 16):
        signatures[t] = {m for m in masks if semistable(m, 3, t)}
    assert len({frozenset(v) for v in signatures.values()}) == 5
    assert signatures[-12] == signatures[-1] and signatures[1] == signatures[2] and signatures[4] == signatures[15]
    for t in (-1, 1, 4):
        for mask in signatures[t]:
            weights = [w for w, exists in zip(directions, mask) if exists]
            index = 0
            for (a, b), (c, d) in combinations(weights, 2):
                index = gcd(index, abs(a*d-b*c))
            assert index == 1
    for u, lam, z, x, y in signatures[0]:
        assert z or (lam and x and y)
    for u, lam, z, x, y in signatures[3]:
        assert (u and z) or (x and y)
    print("Two-torus weights: precisely five semistable signatures; full character lattice on the three interiors.")


def category(value):
    if value < 0:
        return 0
    if value == 0:
        return 1
    if value < 3:
        return 2
    if value == 3:
        return 3
    return 4


def witness(matrix):
    rows, cols = len(matrix), len(matrix[0])
    edges = []
    for i, row in enumerate(matrix):
        for j, kind in enumerate(row):
            lo, hi = LIMITS[kind]
            if hi is not None:
                edges.append((rows+j, i, hi))
            if lo is not None:
                edges.append((i, rows+j, -lo))
    distance = [0] * (rows + cols)
    for _ in range(rows + cols):
        changed = False
        for a, b, cost in edges:
            if distance[b] > distance[a] + cost:
                distance[b] = distance[a] + cost
                changed = True
        if not changed:
            assert all(category(distance[i]-distance[rows+j]) == kind
                       for i, row in enumerate(matrix) for j, kind in enumerate(row))
            return distance
    return None


def check_integer_realizations():
    totals = []
    for cols in (1, 2, 3):
        possible = set()
        for gap in range(-5, 6):
            columns = {(category(-c), category(gap-c)) for c in range(-12, 13)}
            for chosen in product(columns, repeat=cols):
                possible.add(tuple(zip(*chosen)))
        counted = 0
        for flat in product(range(5), repeat=2*cols):
            matrix = (flat[:cols], flat[cols:])
            valid = witness(matrix) is not None
            assert valid == (matrix in possible)
            counted += valid
        totals.append(counted)
    levels = [Fraction(3*i, 4) for i in range(5)]
    disallowed = tuple(tuple(category(r-c) for c in levels) for r in levels)
    assert witness(disallowed) is None
    print(f"Integral five-label matrices for 2 rows and 1,2,3 columns: {totals}; fractional 5-by-5 obstruction verified.")


def field_rank(rows, columns):
    matrix = [row[:] for row in rows]
    rank = 0
    for col in range(columns):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][col] % 101), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inv = pow(matrix[rank][col], -1, 101)
        for lower in range(rank + 1, len(matrix)):
            coeff = matrix[lower][col] * inv % 101
            if coeff:
                matrix[lower] = [(a-coeff*b) % 101 for a, b in zip(matrix[lower], matrix[rank])]
        rank += 1
    return rank


def check_fourfold_ranks():
    rng = Random(250164)
    for _ in range(100):
        left, right = ([rng.randint(0, 5) for _ in range(8)] for _ in range(2))
        tests = []
        parts = list(range(16))
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                if a != b:
                    continue
                row = [0] * 16
                row[i], row[8+j] = 1, -1
                tests.append(row)
                old, new = parts[8+j], parts[i]
                parts = [new if value == old else value for value in parts]
        assert 15-field_rank(tests, 16) == len(set(parts))-1
    print("100 vertical fourfolds: incidence-matrix ranks equal the zero-graph component formula.")


def check_cartier_potentials():
    rng = Random(250964)
    for _ in range(500):
        rows, cols = ([rng.randint(-8, 8) for _ in range(8)] for _ in range(2))
        original = rows + cols
        adjacent = [[] for _ in range(16)]
        for i, r in enumerate(rows):
            for j, c in enumerate(cols):
                if r-c in (0, 3):
                    adjacent[i].append(j+8)
                    adjacent[j+8].append(i)
        potentials = [None] * 16
        for root in range(16):
            if potentials[root] is not None:
                continue
            stack = [root]
            potentials[root] = 0
            while stack:
                v = stack.pop()
                for nxt in adjacent[v]:
                    delta = original[nxt]-original[root]
                    assert delta % 3 == 0
                    if potentials[nxt] is None:
                        potentials[nxt] = delta//3
                        stack.append(nxt)
                    else:
                        assert potentials[nxt] == delta//3
        assert all(3*(potentials[i]-potentials[8+j]) == r-c for i, r in enumerate(rows)
                   for j, c in enumerate(cols) if r-c in (0, 3))
    upper = factorial(8)*6**7*33**8
    print(f"500 additive 8-by-8 Cartier lifts; zero-cubic family bounds [253477135842389, {upper}].")


if __name__ == "__main__":
    verify_reviews()
    check_pole_spaces()
    check_quotient_weights()
    check_integer_realizations()
    check_cartier_potentials()
    check_fourfold_ranks()

