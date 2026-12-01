"""Reproduce numerical algebra and face checks for A027, including exact review pins."""

from functools import lru_cache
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
AUTHOR = "/root/boss2_ideas_r027"
CASES = (
    ("review_halphen_original_line_r027", "halphen_fermat_original_line_r026.md",
     "58a4abf45439949787a54f02a479d8582b1acf1f8aada5c2cd064275939aa316",
     "4122945a8e2bb5fe35814e16b5311679f6a2cea47d2add2fc46cf5a0c026f393",
     "4319926874295bdfa4c785adf4aee3495d5f5a37f843ca6f93074270158fc5c0",
     "/root/boss2_ideas_r026", 3625, 45612, 13),
    ("review_relative_projective_geography_r027",
     "../main/original_projective_base_geography_from_effective_algebras_r033.md",
     "72efcc6daff1eb954291ebb03a9035193a0d05b1a78f2360909b14705b715dea",
     "801a0019692215ec8f02411fff4d728bf2330b51804ad88a99b6f9fb559deee8",
     "341640c7f203d8866b2a2ad6967ff44563ca33e22ef3a10dba1364b9e1272dfb",
     "/root", 3640, 28154, 13),
)


def digest(data):
    return sha256(data).hexdigest()


def canonical(value):
    return digest(json.dumps(value, sort_keys=True, ensure_ascii=False,
                             separators=(",", ":")).encode())


def review_checks():
    for stem, maintained, pin, raw_pin, body_pin, author, size, body_size, count in CASES:
        declaration = json.loads((HERE / (stem + ".json")).read_bytes())
        assert declaration["freeze_revision_pin"] == pin
        raw = (RUN / "studio/freezes" / declaration["freeze_id"] / (pin + ".json")).read_bytes()
        freeze = json.loads(raw)
        assert len(raw) == size == declaration["freeze_bytes"]
        assert digest(raw) == raw_pin == declaration["freeze_raw_sha256"]
        assert canonical(freeze) == pin
        refs = freeze["content_refs"]
        assert len(refs) == count and declaration["reviewed_content_refs"] == refs
        assert declaration["original_authors"] == freeze["authors"] == [author]
        assert declaration["reviewer_agent_id"] == AUTHOR != author
        assert declaration["verdict"] == "approve" and declaration["independent"] is True
        assert declaration["evidence_level"] == "internal-independent"
        artifact_ref = freeze["artifact_ref"]
        assert artifact_ref == declaration["artifact_ref"]
        artifact = json.loads((ROOT / artifact_ref["path"]).read_bytes())
        assert canonical(artifact) == artifact_ref["revision_pin"]
        ordered_evidence = [artifact["note_ref"], *artifact["evidence_refs"]]
        assert refs[:len(ordered_evidence)] == ordered_evidence
        assert refs[len(ordered_evidence)] == {k: artifact_ref[k] for k in ("path", "sha256")}
        for ref in [*refs, declaration["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        body = (HERE / maintained).read_bytes()
        assert body == (ROOT / refs[0]["path"]).read_bytes()
        assert len(body) == body_size and digest(body) == body_pin
        assert canonical(json.loads((HERE.parent / "spec.json").read_bytes())) == freeze["spec_pin"]
        for key, packet_pin in freeze["packet_pins"].items():
            assert canonical(json.loads((RUN / ("packet-" + key + ".json")).read_bytes())) == packet_pin
        print(f"{stem}: {size} freeze bytes, {body_size} manuscript bytes, {count} ordered refs.")

    b025 = (HERE.parent / "informed-b/review_finite_effective_algebras_no_picard_equality_r025.json").read_bytes()
    decl = json.loads(b025)
    bound = RUN / "studio/reviews" / decl["review_id"] / (canonical(decl) + ".json")
    assert bound.read_bytes() == b025
    assert digest(b025) == "f4de1664ade160cf36f00a60a12ca960ae46b6b966fea7207ead5e15a946fc39"
    assert canonical(decl) == "794d646680fadd82f1bcb9d78be295921a1c2cb9b1db3d867479cbec9e8a4384"
    replay = subprocess.check_output([sys.executable, str(HERE / "check_halphen_original_line_r026.py")])
    assert replay == (HERE / "check_halphen_original_line_r026.out").read_bytes()
    print(f"Separate B025 binding verified; A026 checker reproduced all {len(replay)} archived bytes.")


def weight_semigroup():
    # Two ordinary variables suffice here to exercise distinct ordinary factors.
    # Exponent order is x0, x1, u0, u1, z.
    units = [(i, 2-i, 1, 0, 0) for i in range(3)]
    units += [(i, 2-i, 0, 1, 0) for i in range(3)]
    units += [(i, 4-i, 0, 0, 1) for i in range(5)]
    positive = [(0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 1)]
    positive += [(i, 2-i, 0, 0, 1) for i in range(3)]

    @lru_cache(None)
    def generated(exponents, allow_positive):
        if not any(exponents):
            return True
        choices = units + positive if allow_positive else units
        for generator in choices:
            remainder = tuple(e-g for e, g in zip(exponents, generator))
            if min(remainder) >= 0 and generated(remainder, allow_positive):
                return True
        return False

    checked = 0
    for e in product(range(7), range(7), range(4), range(4), range(4)):
        a, b, c, d, z = e
        w = a+b-2*c-2*d-4*z
        assert generated(e, False) == (w == 0)
        assert generated(e, True) == (w <= 0 and w % 2 == 0)
        checked += 1
    for a, b in product(range(20), repeat=2):
        if (a+b) % 2 == 0:
            xy = a % 2
            assert (2*(a//2)+xy, 2*(b//2)+xy) == (a, b)
            assert (a == b == 0) or max(a, b) >= 2 or a == b == 1
    print(f"Vertex weight algebra: {checked} exponent vectors, both invariant and flip semigroups; transverse sign invariants checked through exponent 19.")


def chamber_fan():
    rays = {"A0": (0, 1, 0), "A1": (0, 1, 1), "H": (1, 0, 0),
            "J": (1, 0, -1), "M": (1, 1, 0)}
    chambers = [("M", "A0", "A1"), ("M", "A1", "H"),
                ("M", "J", "A0"), ("M", "H", "J")]
    matrices = [sp.Matrix.hstack(*(sp.Matrix(rays[name]) for name in ch)) for ch in chambers]
    assert all(abs(matrix.det()) == 1 for matrix in matrices)
    grid = 0
    for a, d, c in product(range(-2, 11), range(-2, 11), range(-12, 13)):
        delta = a+c-d
        in_p = a >= 0 and d >= 0 and -a <= c <= d
        parameters = [(a, -delta, c), (d-c, c, delta),
                      (a+c, -c, -delta), (d, delta, -c)]
        tests = [(c >= 0 and delta <= 0), (c >= 0 and delta >= 0),
                 (c <= 0 and delta <= 0), (c <= 0 and delta >= 0)]
        for matrix, values, sign_test in zip(matrices, parameters, tests):
            assert tuple(matrix * sp.Matrix(values)) == (a, d, c)
            assert (min(values) >= 0) == (in_p and sign_test)
        grid += 1
    faces = {frozenset(part) for ch in chambers for n in range(4) for part in combinations(ch, n)}
    counts = [sum(len(face) == n for face in faces) for n in range(4)]
    generic = {"birational": 0, "surface": 0, "Fermat": 0, "base": 0}
    for face in faces:
        a = sum(rays[x][0] for x in face)
        d = sum(rays[x][1] for x in face)
        key = ("birational" if d else "Fermat") if a else ("surface" if d else "base")
        generic[key] += 1
    assert counts == [1, 5, 8, 4]
    assert list(generic.values()) == [11, 3, 3, 1]
    print(f"Four unimodular nef cones: {grid} complete grid tests; face counts {counts}; target counts {list(generic.values())}.")


def axis_rings():
    count = 0
    for r in (6, 8, 10, 12, 14):
        def monomials(n, variables):
            return comb(n+variables-1, variables-1) if n >= 0 else 0

        def normal_ordinary(n):
            return monomials(n, r-1)-monomials(n-r, r-1)

        for n in range(2*r+7):
            # H: u1 monic, w^2 monic; compare to the generic hypersurface
            # and the reduced central J cone, all in the complete grading.
            weighted = sum(normal_ordinary(n-e-2*j) for e in (0, 1) for j in range(n//2+1))
            usual = monomials(n, r)-monomials(n-r, r)
            nodal_j = sum(normal_ordinary(n-j) for j in range(n+1))
            assert weighted == usual == nodal_j
            for j in range(n+1):
                for point in range(-r-2, r+3):
                    assert (2*point+j >= 0) == (point >= -(j//2))
                    assert (point >= 0 and 2*point-j >= 0) == (point >= (j+1)//2)
                    assert (point >= 0 and 2*point+n-j >= 0) == (point >= 0)
            count += 1
    x, y, e, b, z = sp.symbols("x y e b z")
    assert sp.expand((e*b)**2-e**3-e**2*(b**2-e)) == 0
    assert sp.expand(((e*b)**2-e**3).subs(e, b**2-z)-z*(b**2-z)**2) == 0
    assert sp.expand((x*e)*(y*e)-x*y*e**2) == 0
    assert sp.expand((y*e)**2-(x*e)**3-e**2*(y**2-e*x**3)) == 0
    print(f"Two Stein axis rings: {count} independent generic/central Hilbert ranks plus coefficient valuations; nodal and cuspidal base substitutions agree.")


if __name__ == "__main__":
    review_checks()
    weight_semigroup()
    chamber_fan()
    axis_rings()
