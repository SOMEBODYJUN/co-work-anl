"""Check the A023 review bindings and finite illustrations of the generic-fibre formulas."""

from hashlib import sha256
from itertools import permutations
import json
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
STUDIO = ROOT / "research/runs/ultimate-boss2-20261129/studio"
REVIEWER = "/root/boss2_ideas_r023"
REVIEWS = (
    (
        "review_fermat_class_cox_dream_r023",
        "fermat_class_groups_cox_rings_and_dream_models_r026.md",
        "f7a48b9cee76d81b1df7512a9cd2bba3dfd3035a18b11e39c41d6eabb9d1cd23",
        "bf6237480fe33687db65de2715179d636cecea4ac1e37d2059044ca73fcb3444",
        29389,
    ),
    (
        "review_fermat_movable_thresholds_r023",
        "fermat_movable_thresholds_and_elliptic_base_r027.md",
        "aef6ab4995f1c614d9f44238cd07fcb09935c62c5ca2ae150df57b592de7d7af",
        "115316908c4fa94b250439759376a4d97b08c2b1e69b6dc3852a7245dc70dad1",
        26973,
    ),
)


def digest(data):
    return sha256(data).hexdigest()


def canonical_pin(record):
    return digest(json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def verify_reviews():
    for stem, manuscript, pin, raw_sha, expected_size in REVIEWS:
        review = json.loads((HERE / f"{stem}.json").read_bytes())
        path = STUDIO / "freezes" / review["freeze_id"] / f"{pin}.json"
        raw = path.read_bytes()
        freeze = json.loads(raw)
        assert canonical_pin(freeze) == pin == review["freeze_revision_pin"]
        assert digest(raw) == raw_sha == review["freeze_raw_sha256"]
        assert len(raw) == review["freeze_bytes"]
        assert review["reviewer_agent_id"] == REVIEWER
        assert review["original_authors"] == freeze["authors"] == ["/root"]
        assert REVIEWER not in freeze["authors"] and review["independent"] is True
        assert review["verdict"] == "approve" and review["evidence_level"] == "internal-independent"
        assert review["artifact_ref"] == freeze["artifact_ref"]
        assert review["reviewed_content_refs"] == freeze["content_refs"]
        assert len(freeze["content_refs"]) == 10
        for ref in [*freeze["content_refs"], review["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        artifact = json.loads((ROOT / freeze["artifact_ref"]["path"]).read_bytes())
        assert canonical_pin(artifact) == freeze["artifact_ref"]["revision_pin"]
        assert artifact["note_ref"] == freeze["content_refs"][0]
        text = (HERE.parent / "main" / manuscript).read_bytes()
        assert len(text) == expected_size
        assert text == (ROOT / artifact["note_ref"]["path"]).read_bytes()
        print(f"{stem}: canonical freeze/artifact pins, 10 ordered refs, raw report and {len(text)} body bytes verified")


def monomials(degree, variables):
    """Number of monomials of a given total degree in a polynomial ring."""
    return comb(degree + variables - 1, variables - 1) if degree >= 0 else 0


def hypersurface_sections(r, degree):
    return monomials(degree, r) - monomials(degree - r, r)


def difference(values, order):
    for _ in range(order):
        values = [right - left for left, right in zip(values, values[1:])]
    assert len(values) == 1
    return values[0]


def verify_generic_growth():
    checked_degrees = 0
    checked_polynomials = 0
    for r in range(5, 13):
        for degree in range(3 * r + 1):
            # Fix the v-exponent and exclude u_1 exponents at least r.
            fixed_counts = [
                monomials(degree - j, r - 1) - monomials(degree - j - r, r - 1)
                for j in range(degree + 1)
            ]
            assert min(fixed_counts) > 0
            assert sum(fixed_counts) == hypersurface_sections(r, degree)
            checked_degrees += 1
        for a in range(4):
            for b in range(4):
                # At b=0 use the trivial degree-zero twist, the largest possible h^0.
                section_counts = [
                    (m * b if b else 1) * hypersurface_sections(r, m * a)
                    for m in range(r + 1, 2 * r + 1)
                ]
                assert difference(section_counts, r - 1) == r * (r - 1) * a ** (r - 2) * b
                checked_polynomials += 1
    print(f"Generic monic Hilbert functions: {checked_degrees} degrees verified for r=5,...,12")
    print(f"Top intersection and both nonbig axes: {checked_polynomials} exact leading differences verified")


def verify_coefficient_permutations():
    for r in range(5, 9):
        valuations = [0] * (r - 1) + [1]
        survivors = 0
        for perm in permutations(range(r)):
            shifts = {(valuations[j] - valuations[i]) % r for i, j in enumerate(perm)}
            allowed = len(shifts) == 1
            assert allowed == (perm[-1] == r - 1)
            if allowed:
                assert shifts == {0}
                survivors += 1
        assert survivors == factorial(r - 1)
        print(f"r={r}: {survivors} of {factorial(r)} permutations preserve the coefficient valuation multiset with indexed scalar shift")


if __name__ == "__main__":
    verify_reviews()
    verify_generic_growth()
    verify_coefficient_permutations()
