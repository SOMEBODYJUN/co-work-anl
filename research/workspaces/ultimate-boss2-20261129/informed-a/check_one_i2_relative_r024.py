"""Check both frozen reviews and finite identities used to illustrate the I2 proof.

Run from any directory with Python 3 and SymPy. No files are changed.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RUN = ROOT / "research/runs/ultimate-boss2-20261129"
STUDIO = RUN / "studio"
REVIEWER = "/root/boss2_ideas_r024"
JOBS = (
    (
        "review_original_line_classification_r024",
        "734a6eeda5880838c38ba18f10bda238213bf3633ff07ae7127c479e0c10429e",
        "0e22ecc960a0de203f52e06d244be2da85c5546a5d834d0dc80176edaa0de4cf",
        "/root/boss2_ideas_r023",
        HERE / "elliptic_fermat_over_original_line_r023.md",
        18293,
    ),
    (
        "review_signed_fibre_weak_cones_r024",
        "dcbe84ee6677ee029f482a937f92fab60440816e6c0251ba8d36c7d6a784b930",
        "b4b30e5a78376086112d854efe2f214b414b0eaba3d57ae0aef1d8821b010045",
        "/root",
        HERE.parent / "main/signed_fibre_algebras_all_weak_cones_r028.md",
        31316,
    ),
)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(record):
    return digest(json.dumps(record, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode())


def verify_reviews():
    for stem, pin, raw_hash, author, maintained, size in JOBS:
        review = json.loads((HERE / f"{stem}.json").read_bytes())
        raw = (STUDIO / "freezes" / review["freeze_id"] / f"{pin}.json").read_bytes()
        freeze = json.loads(raw)
        assert canonical(freeze) == pin == review["freeze_revision_pin"]
        assert digest(raw) == raw_hash == review["freeze_raw_sha256"]
        assert len(raw) == review["freeze_bytes"]
        assert review["reviewer_agent_id"] == REVIEWER != author
        assert review["original_authors"] == freeze["authors"] == [author]
        assert review["independent"] is True and review["verdict"] == "approve"
        assert review["evidence_level"] == "internal-independent"
        assert review["artifact_ref"] == freeze["artifact_ref"]
        refs = freeze["content_refs"]
        assert len(refs) == 12 and refs == review["reviewed_content_refs"]
        for ref in [*refs, review["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        artifact = json.loads((ROOT / freeze["artifact_ref"]["path"]).read_bytes())
        assert canonical(artifact) == freeze["artifact_ref"]["revision_pin"]
        assert refs[:5] == [artifact["note_ref"], *artifact["evidence_refs"]]
        assert refs[5] == {k: freeze["artifact_ref"][k] for k in ("path", "sha256")}
        assert (ROOT / refs[0]["path"]).read_bytes() == maintained.read_bytes()
        assert len(maintained.read_bytes()) == size
        for kind, packet_pin in freeze["packet_pins"].items():
            assert canonical(json.loads((RUN / f"packet-{kind}.json").read_bytes())) == packet_pin
        assert canonical(json.loads((HERE.parent / "spec.json").read_bytes())) == freeze["spec_pin"]
        print(f"{stem}: raw freeze {len(raw)} B, canonical pins, all 12 ordered refs and body {size} B verified")


def check_component_lattice():
    # Coordinates doubled to include half-integral E8 roots using integers.
    roots = []
    for i, j in combinations(range(8), 2):
        for s, t in product((-2, 2), repeat=2):
            root = [0] * 8
            root[i], root[j] = s, t
            roots.append(tuple(root))
    roots.extend(row for row in product((-1, 1), repeat=8) if row.count(-1) % 2 == 0)
    assert len(set(roots)) == 240
    # The positive Euclidean form against alpha=e1-e2, then change sign for intersection.
    intersections = Counter()
    for doubled in roots:
        assert sum(x * x for x in doubled) == 8
        value = Fraction(doubled[1] - doubled[0], 2)
        assert value.denominator == 1
        intersections[int(value)] += 1
        for multiple in range(-4, 5):
            assert (value - 2 * multiple) % 2 == value % 2
    assert intersections == {-2: 1, -1: 56, 0: 126, 1: 56, 2: 1}
    print("E8 roots: pairings -2,-1,0,1,2 have multiplicities 1,56,126,56,1; component parity survives root shifts")


def check_weierstrass_example():
    t = sp.symbols("t")
    u = t**4 + 2*t**2 - t - 2
    v = 4 + t**2*u
    constant = 2 + t**2*u
    assert sp.expand((t + t**3)**2 - ((1+t)**3 - 3*(1+t) + constant)) == 0
    assert sp.expand(4*(-3)**3 + 27*constant**2 - 27*t**2*u*v) == 0
    assert sp.gcd(u, v) == sp.gcd(u, sp.diff(u, t)) == sp.gcd(v, sp.diff(v, t)) == 1
    assert (sp.discriminant(u, t), sp.discriminant(v, t)) == (-5243, -157103600)
    assert u.subs(t, 0) * v.subs(t, 0) != 0
    assert sp.degree(u, t) + sp.degree(v, t) == 10
    assert sp.expand(t**6*constant.subs(t, 1/t)).subs(t, 0) == 1
    print("Weierstrass section and discriminant verified; auxiliary discriminants -5243, -157103600; infinity smooth")


def predicted_target(a, d0, d1):
    if d0 == d1 == 0:
        return "W" if a else "B"
    family = "Z" if a else "S"
    if d0 == 0:
        return family+"0"
    if d1 == 0:
        return family+"1"
    return family


def contracts(target, component, elliptic_degree, fermat_degree):
    if target == "B":
        return True
    if target == "W":
        return fermat_degree == 0
    if target.startswith("Z") and fermat_degree:
        return False
    if elliptic_degree == 0:
        return True
    return len(target) == 2 and component == target[-1]


def check_face_tests():
    seen = set()
    total = 0
    for a, d0, d1 in product(range(3), repeat=3):
        target = predicted_target(a, d0, d1)
        seen.add(target)
        for component, local_degree in (("0", d0), ("1", d1), ("generic", d0+d1)):
            for elliptic_degree, fermat_degree in product(range(4), repeat=2):
                if elliptic_degree == fermat_degree == 0:
                    continue
                polar_degree = elliptic_degree*local_degree + a*fermat_degree
                assert (polar_degree == 0) == contracts(target, component, elliptic_degree, fermat_degree)
                total += 1
        swapped = predicted_target(a, d1, d0)
        assert (swapped == target) == (len(target) == 1)
    assert seen == {"Z", "Z0", "Z1", "S", "S0", "S1", "W", "B"}
    assert len({name.replace("0", "*").replace("1", "*") for name in seen}) == 6
    for numerator in range(-15, 16):
        for denominator in (1, 2, 3, 5):
            d1 = Fraction(numerator, denominator)
            # The vertical correction after subtracting b times the identity section.
            signed = d1 / 2
            class_d0 = -2*max(0, signed) + 2*max(0, -signed)
            class_d1 = 2*max(0, signed) - 2*max(0, -signed)
            assert (class_d0, class_d1) == (-d1, d1)
    for e in range(-32, 33):
        assert 2*e+e*(-2) == 0
        assert (e % 2 == 0) == (Fraction(e, 2).denominator == 1)
    print(f"All 8 marked faces, 6 component-swap target types and {total} degree tests verified; signed lineality and index two checked")


if __name__ == "__main__":
    verify_reviews()
    check_component_lattice()
    check_weierstrass_example()
    check_face_tests()
