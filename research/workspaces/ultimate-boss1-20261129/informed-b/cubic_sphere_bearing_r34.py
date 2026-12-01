"""Independent signed differentials on the quotient sphere; replay the exact A32 frozen evidence."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[4]
RUN = Path("research/workspaces/ultimate-boss1-20261129")
z = sp.symbols("z")


def sha(data):
    return sha256(data).hexdigest()


def signed(order, degree, sign):
    """Coefficients of rational differentials f(z)(dz)^degree, after both sign twists."""
    pole = degree * (order - 1) // order
    high = 4 * pole - 2 * degree
    basis = []
    for j in range(high // 2 + 1):
        if (j + degree) % 2:
            continue
        numerator = z**j + sign * (-1)**pole * z**(high - j)
        if numerator != 0:
            basis.append(numerator / (z**4 - 1)**pole)
    return basis


def jacobian_rank(degrees, jacobian, order, sign):
    columns = []
    for k, partials in zip(degrees, jacobian, strict=True):
        for basis in signed(order, k-1, sign):
            col = [sp.cancel(basis * df) for df in partials]
            columns.append([value.subs(z, j) for value in col for j in range(2, 9)])
    return len(columns), sp.Matrix(columns).rank()


def main():
    receipt = json.loads((ROOT / RUN / "records/fourfold_marked_cubic_norm_first_neighbourhood_v1_freeze_receipt.json").read_bytes())
    frozen = (ROOT / receipt["path"]).read_bytes()
    assert sha(frozen) == receipt["sha256"] == "75c2c8cb7acc86ce8b26db0a496bab0994989b3872a8e2fcbc320d43372ed501"
    f = json.loads(frozen)
    assert sha(json.dumps(f, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()) == receipt["revision_pin"]
    lengths = []
    for ref in f["content_refs"]:
        data = (ROOT/ref["path"]).read_bytes()
        assert sha(data) == ref["sha256"]
        lengths.append(len(data))
    assert len(lengths) == 96 and sum(lengths) == 1035001
    a = ROOT/RUN/"informed-a"
    replay = subprocess.run([sys.executable, "-B", str(a/"marked_cubic_residue_and_norm_checks_r32.py")], check=True, capture_output=True)
    assert replay.stdout == (a/"marked_cubic_residue_and_norm_checks_r32.json").read_bytes()
    assert replay.stdout == (ROOT/RUN/"records/marked_cubic_residue_and_norm_checks_r32_root_output.json").read_bytes()
    assert not replay.stderr
    # Write F=(z^2-1)/(z^2+1); suppress a factor (2/m)^degree from every differential.
    F = (z**2 - 1)/(z**2 + 1)
    v = 2*z/(z**2 + 1)
    def coefficient(degree, tpower, vsheet, order):
        assert (degree + tpower) % order == 0
        return sp.cancel(v**vsheet * F**((degree+tpower)//order) / (z**2-1)**degree)
    U = coefficient(3, 0, 1, 3)
    V = coefficient(4, 2, 0, 3)
    W = coefficient(6, 0, 0, 3) + coefficient(6, 6, 0, 3)
    assert sp.cancel(W**2 - U**4 - 4*V**3) == 0
    third = [jacobian_rank([3,4,6], [(-4*U**3,),(-12*V**2,),(2*W,)],3,s) for s in [1,-1]]
    u,p,a,b = [coefficient(*x,5) for x in [(3,2,1),(4,6,0),(5,0,1),(5,10,1)]]
    assert sp.cancel(u**3-p*(a-b)) == sp.cancel(a*b-u**2*p) == 0
    fifth = [jacobian_rank([3,4,5,5],
                           [(3*u**2,-2*u*p), (b-a,-u**2),(-p,b),(p,a)],
                           5,s) for s in [1,-1]]
    assert third == [(1,1),(2,2)] and fifth == [(3,3),(5,5)]
    for d in range(61):
        hilbert = sum(1 for i in range(d//3+1) for j in range(d//4+1)
                      for l in (0,1) if 3*i+4*j+6*l == d)
        assert len(signed(3,d,1)) == hilbert
        assert len(signed(3,d,-1)) == (len(signed(3,d-2,1)) if d >= 2 else 0)
    for order in range(5,100,2):
        for d in range(1,6):
            assert d*(order-1)//order == d-1
    return {"freeze_raw":sha(frozen), "ordered_refs":len(lengths), "ordered_bytes":sum(lengths),
            "frozen_replay_bytes":len(replay.stdout), "frozen_replay_sha256":sha(replay.stdout),
            "base_coordinate":"z; rational k-differentials, twists by (-1)^k",
            "third_relation_unknowns_and_certified_ranks":third, "fifth_relations_unknowns_and_certified_ranks":fifth,
            "independent_hilbert_comparison_degrees":[0,60], "signed_allowance_orders_checked":[5,99,2]}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
