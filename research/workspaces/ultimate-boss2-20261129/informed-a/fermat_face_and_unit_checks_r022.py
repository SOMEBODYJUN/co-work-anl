"""Check the face cube identity, a fixed octic obstruction, and both A022 review bindings."""

from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RUN = ROOT / "research/runs/ultimate-boss2-20261129/studio"
REVIEW_FILES = (
    ("review_fermat_face_actual_group_r022", 9),
    ("review_fermat_original_base_twist_r022", 12),
)


def digest(data):
    return sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def verify_bindings():
    for stem, expected_count in REVIEW_FILES:
        review = read_json(HERE / (stem + ".json"))
        pin = review["freeze_revision_pin"]
        freeze_path = RUN / "freezes" / review["freeze_id"] / (pin + ".json")
        freeze_bytes = freeze_path.read_bytes()
        freeze = json.loads(freeze_bytes)
        canonical = json.dumps(freeze, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":")).encode()
        assert digest(canonical) == pin
        assert digest(freeze_bytes) == review["freeze_raw_sha256"]
        assert len(freeze_bytes) == review["freeze_bytes"]
        assert review["reviewer_agent_id"] == "/root/boss2_ideas_r022"
        assert review["reviewer_agent_id"] not in freeze["authors"]
        assert review["original_authors"] == freeze["authors"]
        assert review["independent"] is True
        assert review["verdict"] == "approve"
        assert review["evidence_level"] == "internal-independent"
        assert review["artifact_ref"] == freeze["artifact_ref"]
        assert review["reviewed_content_refs"] == freeze["content_refs"]
        assert len(freeze["content_refs"]) == expected_count
        for ref in [*freeze["content_refs"], review["report_ref"]]:
            assert digest((ROOT / ref["path"]).read_bytes()) == ref["sha256"]
        print(f"{stem}: freeze, report and {expected_count} ordered content records verified")


def pencil(x, y, z):
    return sp.Matrix([[x + y + z, y], [y, y + z]])


def center(x, y, z):
    return sp.Matrix([x - 2*y + z, 2*x + y - z])


def face_point(x, y, parameter):
    return center(x, y, 0) + pencil(x, y, 0) * parameter


def cube_weights(parameter):
    s, t = parameter
    return {
        (0, 0): (1-s)*(1-t),
        (0, 1): (1-s)*t,
        (1, 0): s*(1-t),
        (1, 1): s*t,
    }


def combine_generators(x, y, weights):
    total = sp.zeros(2, 1)
    for (i, j), coefficient in weights.items():
        vertex = sp.Matrix([i, j])
        total += coefficient * (x*face_point(1, 0, vertex) + y*face_point(0, 1, vertex))
    return total


def verify_face():
    x, y, z, s, t = sp.symbols("x y z s t")
    parameter = sp.Matrix([s, t])
    determinant = sp.factor(pencil(x, y, 0).det())
    assert determinant == x*y
    assert pencil(0, 0, 0).rank() == 0
    assert pencil(0, 3, 0).rank() == pencil(2, 0, 0).rank() == 1
    assert pencil(2, 3, 0).rank() == 2
    assert pencil(0, 0, 1) == sp.eye(2)

    weights = cube_weights(parameter)
    assert sp.expand(sum(weights.values())) == 1
    difference = face_point(x, y, parameter) - combine_generators(x, y, weights)
    assert difference.applyfunc(sp.expand) == sp.zeros(2, 1)
    print("Face z=0: determinant x*y; ranks at vertex, two edges and interior = 0, 1, 1, 2")
    print("Two-generator/four-vertex cube reconstruction verified as a polynomial identity")

    base_points = [(0, 0), (0, sp.sqrt(3)), (sp.sqrt(2), 0), (sp.sqrt(2), sp.sqrt(3))]
    old = sp.Matrix([8 + sp.sqrt(2)/3, -5 + sp.sqrt(3)/6])
    shift = old.applyfunc(sp.floor)
    assert shift == sp.Matrix([8, -5])
    small = old - shift
    weights = cube_weights(small)
    assert all(value.is_positive for value in weights.values())
    for a, b in base_points:
        reduced = face_point(a, b, old) - pencil(a, b, 0)*shift
        assert (reduced - combine_generators(a, b, weights)).applyfunc(sp.expand) == sp.zeros(2, 1)
    print("Exact irrational parameters passed at all four rank strata; translation = (8, -5)")


def order_at_zero(function, variable):
    numer, denom = sp.fraction(sp.cancel(function))
    def minimal_exponent(polynomial):
        return min(exponent for (exponent,), _ in sp.Poly(polynomial, variable).terms())
    return minimal_exponent(numer) - minimal_exponent(denom)


def verify_octic():
    t = sp.symbols("t", nonzero=True)
    s = t + 1/t
    old = sp.factor(t*s)
    new = sp.factor(old.subs(t, 1/t))
    assert sp.cancel(new/old) == t**-2
    assert sp.factor(sp.diff(old, t).subs(t, sp.I)) != 0
    assert sp.factor(sp.diff(old, t).subs(t, -sp.I)) != 0
    assert old.subs(t, sp.I) == old.subs(t, -sp.I) == 0
    assert order_at_zero(old, t) == 0 and order_at_zero(new, t) == -2

    coords = sp.symbols("z0:8")
    a = sp.symbols("a", nonzero=True)
    form = sum(z**8 for z in coords[:7]) + a*coords[7]**8
    hessian_det = sp.hessian(form, coords).det()
    assert hessian_det == 56**8 * a * sp.prod(z**6 for z in coords)
    old_residues = [0]*7 + [order_at_zero(old, t) % 8]
    new_residues = [0]*7 + [order_at_zero(new, t) % 8]
    for scalar_order in range(8):
        shifted = sorted((v + scalar_order) % 8 for v in old_residues)
        assert shifted != sorted(new_residues)
    print("Octic Hessian = 56^8 * a * product z_i^6")
    print(f"At t=0 the eighth-power order residues are {old_residues} and {new_residues}")
    print("All eight scalar classes of orders fail the monomial equivalence test")

    def action(n):
        return (-n - 2) % 8
    assert all(action(action(n)) == n for n in range(8))
    assert {0, action(0)} == {0, 6}
    swap = sp.Matrix([[0, 1], [1, 0]])
    assert swap * sp.Matrix([1, 0]) == sp.Matrix([0, 1])
    print("Unit action j -> -j-2 mod 8 has identity orbit {0, 6}; polarization degrees are exchanged")


if __name__ == "__main__":
    verify_bindings()
    verify_face()
    verify_octic()
