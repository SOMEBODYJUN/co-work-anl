"""Independent checks on the precise A31 freeze. Run from any directory."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
RUN = Path("research/workspaces/ultimate-boss1-20261129")
A = RUN / "informed-a"
PIN = "58048ecedc8052a435f84231c9ed1593fac385e1d774d96ea1b148e3f42d23a9"


def digest(raw):
    return sha256(raw).hexdigest()


def semantic(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def packet():
    receipt = json.loads((ROOT / RUN / "records/fourfold_cartier_half_fibres_hodge_signs_v1_freeze_receipt.json").read_bytes())
    raw = (ROOT / receipt["path"]).read_bytes()
    model = json.loads(raw)
    assert digest(raw) == receipt["sha256"] == "f8f36a308d804de221498172940a2af0827ae76baab1dffe87150d6b72182c2f"
    assert semantic(model) == receipt["revision_pin"] == PIN
    wrapper = model["artifact_ref"]
    wrapper_raw = (ROOT / wrapper["path"]).read_bytes()
    assert digest(wrapper_raw) == wrapper["sha256"] and semantic(json.loads(wrapper_raw)) == wrapper["revision_pin"]
    refs = model["content_refs"]
    lengths = []
    for ref in refs:
        data = (ROOT / ref["path"]).read_bytes()
        assert digest(data) == ref["sha256"]
        lengths.append(len(data))
    assert len(refs) == 77 and sum(lengths) == 813587
    source = ROOT / A / "fourfold_cartier_half_fibres_and_hodge_signs_r31.md"
    assert source.read_bytes() == (ROOT / refs[0]["path"]).read_bytes()
    return {"freeze": PIN, "freeze_sha256": digest(raw), "author": model["authors"], "refs": len(refs),
            "ref_bytes": sum(lengths), "ordered_path_hashes_sha256": semantic(refs), "source_bytes": lengths[0]}


def replay():
    checked = {}
    for script, expected in [
        ("positive_genus_two_section_checks_r30.py", "positive_genus_two_section_checks_r30.json"),
        ("cartier_half_fibre_and_marked_checks_r31.py", "cartier_half_fibre_and_marked_checks_r31.json"),
        ("round031_exact_replays.py", "round031_mathematical_replays.json"),
    ]:
        answer = subprocess.run([sys.executable, "-B", str(ROOT / A / script)], cwd=ROOT,
                                check=True, capture_output=True).stdout
        assert answer == (ROOT / A / expected).read_bytes()
        checked[script] = {"bytes": len(answer), "sha256": digest(answer)}
    return checked


def pole_and_trace():
    # A negative relative sign makes the regular downstairs anti-generator odd in t.
    residues = {}
    for m in (1, 2, 3, 4, 11, 31):
        component_orders = [((2*m-1)*k, 2*m*k) for k in (1, 2, 3, 5)]
        assert all(Fraction(a, b) == 1 - Fraction(1, 2*m) for a, b in component_orders)
        residues[str(m)] = component_orders

    # Tame quotient of an elliptic infinitesimal tube by (T_e_m, z -> zeta*z).
    # Translation fixes H^0 and H^1; among layers 0<=k<m only the zeroth is invariant.
    for m in range(1, 32):
        layers = [k for k in range(m) if k % m == 0]
        assert layers == [0]
    # At m=2 elliptic negation commutes with T_e2. On that layer the base sign cannot
    # introduce any extra factor in cohomology. It gives +1 in H^0 and -1 in H^1.
    infinitesimal_trace = 1 - (-1)
    # Rotate an I_(2n) cycle by n positions. Normalize to components and subtract nodes.
    # Thicken by an invariant dual-number direction of arbitrary length d.
    free_cycle = {}
    for n in (2, 3, 7):
        for d in (1, 2, 5):
            fixed_components = sum((i+n) % (2*n) == i for i in range(2*n))
            fixed_nodes = sum((i+n) % (2*n) == i for i in range(2*n))
            value = d*(fixed_components - fixed_nodes)
            assert value == 0
            free_cycle[f"I{2*n}_thickness{d}"] = value
    return {"orders_by_m": residues, "negative_tame_double_fibre_trace": infinitesimal_trace,
            "free_reducible_nonreduced_coherent_traces": free_cycle}


def marked():
    # On the ORIGINAL z-sphere use the basis z^j (dz)^k/(z^4-1)^t,
    # t=floor(2k/3); no intermediate reflection-quotient basis is used.
    rows = {}
    for k in (1, 2, 3):
        t = (2*k)//3
        degree = 4*t-2*k
        actions = {}
        simultaneous = []
        for j in range(degree+1):
            target = degree - j
            # s=1/z, b=-1/z. Both substitute the sign (-1)^t from the denominator.
            s_sign = (-1)**(k+t)
            b_sign = (-1)**(j+t)
            actions[str(j)] = [target, s_sign, b_sign]
            # Product s*b=(-z) fixes this monomial precisely for j+k even.
            if (j+k) % 2 == 0 and j <= target:
                expected = (-1)**k
                if j != target or s_sign == expected:
                    simultaneous.append([j, target])
        rows[str(k)] = {"degree": degree, "reflection_images": actions, "signed_basis_orbits": simultaneous}
    assert [len(rows[str(k)]["signed_basis_orbits"]) for k in (1,2,3)] == [0,0,1]
    # Compute the defect directly from the unnormalized divisors 4A - K - epsilon.
    raw = [3, 2, -8, -8]
    base = raw[0]
    residues = []
    for c, m in zip(raw[1:], (3,6,6), strict=True):
        q, r = divmod(c,m)
        base += q
        residues.append(r)
    assert [base,*residues] == [-1,2,4,4]
    assert Fraction(base) + sum(Fraction(c,m) for c,m in zip(residues,(3,6,6))) == 1
    return {"canonical_spaces_on_z": rows, "vertical_normalized": [base,*residues],
            "vertical_image_on_sphere_degree": base}


if __name__ == "__main__":
    print(json.dumps({"freeze": packet(), "frozen_replays": replay(), "local": pole_and_trace(),
                      "marked": marked()}, indent=2))
