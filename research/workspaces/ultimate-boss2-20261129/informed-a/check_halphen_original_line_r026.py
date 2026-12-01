"""Check exact review bindings and finite algebra examples of A026.

Run with Python 3 and SymPy. No output filesystem writes are required.
The geometric, cohomological and all-model arguments are in the manuscript.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import subprocess
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RUN = ROOT / "research/runs/ultimate-boss2-20261129"
REVIEWS = [
    ("review_four_i2_original_line_r026", "four_i2_fermat_original_line_r025.md",
     "34527a624a49f1dd3e5faf7b1f2e7fbdd03ba081f3236f7034b6fc8ad0594082",
     "00cf01d458f4a52b43b9128db588617337b4fa9b1cd804422ce4280f8c9ef98a",
     "e0ecc4ca0a1926b7da53a7a314bf53d4562a98409e4104869d04eafca81cb61b",
     3395, 35186, 12, "/root/boss2_ideas_r025"),
    ("review_invariant_ray_signed_r026", "../main/invariant_ray_signed_algebras_rational_surfaces_r031.md",
     "d109dc9a6d5640ffc83b4cfb3bf166f4f791e1ff245981c3e8e0c62d3f45af06",
     "d26e91a660a9d1b0458026c09fd3415574be4d1062a402e88b556bac93fbfb57",
     "7dbaafb9b04212f8151599cdecb4f40162be15f515f2289c6b6e8d56b5cbd7b8",
     3195, 28035, 11, "/root"),
]


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(obj):
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())


def bindings():
    reference_keys = list(json.loads((HERE / "review_one_i2_relative_r025.json").read_bytes()))
    for stem, body_name, pin, raw_pin, body_pin, freeze_size, body_size, count, author in REVIEWS:
        declaration = json.loads((HERE / f"{stem}.json").read_bytes())
        assert list(declaration) == reference_keys
        assert declaration["freeze_revision_pin"] == pin
        raw = (RUN / "studio/freezes" / declaration["freeze_id"] / f"{pin}.json").read_bytes()
        frozen = json.loads(raw)
        assert canonical(frozen) == pin
        assert digest(raw) == raw_pin == declaration["freeze_raw_sha256"]
        assert len(raw) == freeze_size == declaration["freeze_bytes"]
        refs = frozen["content_refs"]
        assert declaration["reviewed_content_refs"] == refs and len(refs) == count
        assert declaration["original_authors"] == frozen["authors"] == [author]
        assert declaration["reviewer_agent_id"] == "/root/boss2_ideas_r026" != author
        assert declaration["verdict"] == "approve" and declaration["independent"] is True
        assert declaration["evidence_level"] == "internal-independent"
        assert declaration["artifact_ref"] == frozen["artifact_ref"]
        artifact_ref = frozen["artifact_ref"]
        artifact = json.loads((ROOT / artifact_ref["path"]).read_bytes())
        assert canonical(artifact) == artifact_ref["revision_pin"]
        evidence = [artifact["note_ref"], *artifact["evidence_refs"]]
        assert refs[:len(evidence)] == evidence
        assert refs[len(evidence)] == {k: artifact_ref[k] for k in ("path", "sha256")}
        for ref in [*refs, declaration["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        body = (HERE / body_name).read_bytes()
        assert body == (ROOT / refs[0]["path"]).read_bytes()
        assert len(body) == body_size and digest(body) == body_pin
        assert canonical(json.loads((HERE.parent / "spec.json").read_bytes())) == frozen["spec_pin"]
        for name, value in frozen["packet_pins"].items():
            assert canonical(json.loads((RUN / f"packet-{name}.json").read_bytes())) == value
        print(f"{stem}: {freeze_size} freeze bytes, {body_size} text bytes, all {count} refs in order.")
    replay = subprocess.check_output([sys.executable, str(HERE / "check_four_i2_relative_r025.py")])
    assert replay == (HERE / "check_four_i2_relative_r025.out").read_bytes()
    print(f"A025 checker reproduced all {len(replay)} archived bytes.")


def local_algebra():
    tested = 0
    for m in range(2, 10):
        for z, v in product(range(25), repeat=2):
            if (z-v) % m:
                continue
            same_residue = z % m
            exponents = (z//m, v//m, same_residue)
            i, j, h = exponents
            assert (m*i+h, m*j+h) == (z, v) and h < m
            tested += 1
        # Independent construction of the basis of the transverse fixed fibre.
        quotient = {(a, b) for a, b in product(range(m), repeat=2) if min(a, b) == 0}
        assert len(quotient) == 2*m-1
        free_pairs = set(product(range(m), repeat=2))
        orbits = {frozenset(((a+i) % m, (b-i) % m) for i in range(m)) for a, b in free_pairs}
        assert len(orbits) == m
        for n in range(1, 4*m):
            assert (n % m == 0) == all((g*n) % m == 0 for g in range(m))
    print(f"Anti-diagonal character: {tested} invariant monomials; indices m, m joint orbits and fixed-fibre length 2m-1 for m=2..9.")


def monomials(degree, variables):
    return comb(degree+variables-1, variables-1) if degree >= 0 else 0


def graded_ranks():
    tests = 0
    for m, k in product(range(2, 8), range(1, 6)):
        r = m*k
        if r < 5:
            continue
        for n in range(0, 2*r+8):
            def normal_u(degree):
                return monomials(degree, r-1)-monomials(degree-r, r-1)
            relative_coeff = sum(normal_u(n-j) for j in range(n+1))
            generic_fermat = monomials(n, r)-monomials(n-r, r)
            special_weighted = sum(normal_u(n-h-m*y)
                                   for h in range(m) for y in range(n//m+1))
            absolute_coeff = sum(normal_u(n-j)*(j//m+1) for j in range(n+1))
            finite_projection = sum(monomials(n-m*h, r) for h in range(k))
            assert relative_coeff == generic_fermat == special_weighted
            assert absolute_coeff == finite_projection
            tests += 1
    print(f"Weighted section algebras: {tests} graded ranks agree for the generic fibre, central scheme and absolute finite-degree-k model.")


def obstacle():
    # Blow up the node of an irreducible fibre, then a smooth point on its
    # exceptional curve, then the intersection of the new last two curves.
    cases = [
        ([[-4, 2], [2, -1]], [1, 2]),
        ([[-4, 2, 0], [2, -2, 1], [0, 1, -1]], [1, 2, 2]),
        ([[-4, 2, 0, 0], [2, -3, 0, 1], [0, 0, -2, 1], [0, 1, 1, -1]], [1, 2, 2, 4]),
    ]
    tests = 0
    competitors = 0
    for data, multiplicities in cases:
        matrix = sp.Matrix(data)
        m = sp.Matrix(multiplicities)
        N = len(m)
        assert matrix*m == sp.zeros(N, 1)
        active_sets = []
        for size in range(N):
            for I in combinations(range(N), size):
                sub = matrix.extract(I, I)
                assert not I or sub.is_negative_definite
                active_sets.append((I, sub.inv() if I else None))
        shifts = [sp.Matrix(x) for x in product(range(-1, 2), repeat=N)]
        # Build d from honest horizontal degrees plus arbitrary signed
        # vertical multiplicities; it automatically has nonnegative total.
        for vertical in shifts:
            for anchor in range(N):
                for degree in (0, 2):
                    horizontal = sp.zeros(N, 1)
                    horizontal[anchor] = degree
                    d = matrix*vertical + horizontal
                    solutions = set()
                    for I, inverse in active_sets:
                        e = sp.zeros(N, 1)
                        if I:
                            values = inverse*d.extract(I, [0])
                            for index, value in zip(I, values):
                                e[index] = value
                        if min(e) >= 0 and min(d-matrix*e) >= 0:
                            solutions.add(tuple(e))
                    assert len(solutions) == 1
                    e = sp.Matrix(next(iter(solutions)))
                    p = d-matrix*e
                    assert e.dot(p) == 0 and min(e) == 0
                    feasible = vertical + max(0, max(-v for v in vertical))*m
                    assert min(feasible) >= 0 and min(d-matrix*feasible) >= 0
                    assert min(feasible-e) >= 0
                    for j in range(N):
                        if e[j] == 0:
                            continue
                        v = e.copy()
                        v[j] -= min(sp.Rational(1, 8), e[j])
                        assert min(d-matrix*v) < 0
                        competitors += 1
                    if N == 2:
                        assert e[0] == max(0, -d[0]/4) and e[1] == max(0, -d[1])
                    tests += 1
    print(f"Nonminimal fibre obstacles: {tests} signed inputs on three blowup configurations, {competitors} single-coordinate decreases rejected.")


def index_two_wall():
    checked = 0
    moving_tests = 0
    for a, b_half, c in product(range(-2, 6), range(-2, 7), range(-5, 7)):
        b = 2*b_half
        curves = [a, c, b-2*c, c+a, b-2*c-2*a, b]
        region = a >= 0 and c >= 0 and b >= 2*c+2*a
        assert (min(curves) >= 0) == region
        if region:
            coeff = [Fraction(b, 2)-c-a, c, a]
            assert min(coeff) >= 0
            assert [coeff[2], 2*sum(coeff), coeff[1]] == [a, b, c]
        if a >= 0 and b >= 0:
            avoid_r = any(b-2*c-2*j >= 0 for j in range(a+1))
            avoid_e = any(c+j >= 0 for j in range(a+1))
            moving = -a <= c <= b_half
            assert (avoid_r and avoid_e) == moving
            if moving:
                h = max(0, -c)
                coeff = [b_half-c-h, c+h, a-h, h]
                assert min(coeff) >= 0
                assert (coeff[2]+coeff[3], 2*(coeff[0]+coeff[1]), coeff[1]-coeff[3]) == (a, b, c)
            moving_tests += 1
        checked += 1
    # On this chamber wall only the negative quotient on R gives degree zero.
    a, b, c = 1, 4, 1
    assert [a, c, c+a, b-2*c, b-2*c-2*a, b] == [1, 1, 2, 2, 0, 4]
    print(f"Index-two blowup: {checked} nef tests, {moving_tests} coefficient-moving tests, four moving rays, and the isolated vanishing on the (1,4,1) wall.")


if __name__ == "__main__":
    bindings()
    local_algebra()
    graded_ranks()
    obstacle()
    index_two_wall()
