"""Independent pure-period, character and integral-lattice audit of the fixed B34 object."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]
RUN = ROOT / "research/workspaces/ultimate-boss1-20261129"
PLANE = frozenset(range(4))
FLAGS = (frozenset([0]), *(frozenset([0, n]) for n in (1, 2, 3)), PLANE)
CHI_KERNEL = frozenset((0, 2))


def coset(vector, kernel):
    return min(vector ^ k for k in kernel)


def target(first, second, retain):
    """Characterize gluing by pure periods, intersection and the labelled residual code."""
    projected = {}
    for t in PLANE:
        a, b = t & 1, t >> 1
        left = (coset(a, first), coset(b, first))
        right = (coset(a ^ (2 * b), second), coset(b, second))
        projected[t] = (left, right)
    left_kernel, right_kernel = (frozenset(h for h, row in projected.items() if row[i] == (0, 0))
                                 for i in range(2))
    joint = left_kernel & right_kernel
    intersection_order = (4 * len(joint)) // (len(left_kernel) * len(right_kernel))
    fibre = ("fibre" if joint <= CHI_KERNEL else "quotient") if retain else "point"
    ranks = tuple(3 - len(k).bit_length() for k in (first, second))
    if intersection_order > 1:
        # First period coefficients distinguish the labels. Record which of the named
        # second-block coordinate vectors vanish (including their sum) in the quotient.
        right_type = tuple(v in second for v in (1, 2, 3))
        return ranks, fibre, intersection_order, right_type
    if ranks[1] == 1:
        period_set = {x[1] for x in projected.values()}
        if retain and joint <= CHI_KERNEL:
            parity_zero = {x[1] for h, x in projected.items() if h in CHI_KERNEL}
            # Normalize the unique nonzero coset to 1 on each period direction.
            char = tuple(sorted(tuple(bool(u) for u in y) for y in parity_zero))
        else:
            char = ()
        return ranks, fibre, len(period_set), char
    return ranks, fibre, intersection_order


def flag_rows():
    result = {}
    for retain in (True, False):
        marked = {(a, b): target(a, b, retain) for a, b in product(FLAGS, repeat=2)}
        parts = set(marked.values())
        counts = Counter(p[0] for p in parts)
        grid = [[counts[i, j] for j in range(3)] for i in range(3)]
        expect = [[1, 3, 1], [2, 6, 2], [1, 3, 1]] if retain else [[1, 2, 1], [1, 5, 2], [1, 3, 1]]
        assert grid == expect
        base = [[len({v for (a, b), v in marked.items() if a <= k and b <= l})
                 for l in FLAGS] for k in FLAGS]
        result["nonpoint" if retain else "point"] = {"rank_rows": grid, "all_base_rows": base, "total": len(parts)}
    assert 3 * result["nonpoint"]["total"] + result["point"]["total"] == 77
    return result


def alternating_indices():
    """Use an integral basis of the full quotient lattice instead of a commutator lookup."""
    identity = tuple(tuple(int(i == j) for j in range(8)) for i in range(8))
    h1 = (1, 0, 0, 0, 1, 0, 0, 0)
    h2 = (0, 0, 1, 0, 0, 1, 1, 0)
    periods = [h1, h2, *(tuple(2*x for x in identity[i]) for i in (1, 3, 4, 5, 6, 7))]
    def coefficient(x, y):
        out = []
        for k in (0, 4):
            out.extend((x[k]*y[k+2]-y[k]*x[k+2],
                        x[k]*y[k+3]-y[k]*x[k+3]+x[k+1]*y[k+2]-y[k+1]*x[k+2],
                        x[k+1]*y[k+3]-y[k+1]*x[k+3]))
        return out
    equations = {tuple(n % 4 for n in coefficient(x, y)) for x, y in product(periods, repeat=2)}
    allowed = []
    for v in product(range(4), repeat=6):
        integral = all(sum(x*y for x, y in zip(v, row)) % 4 == 0 for row in equations)
        a, b, c, d, e, f = v
        assert integral == (all(n % 2 == 0 for n in (a, b, d, e, f)) and (a+d) % 4 == 0)
        if integral:
            allowed.append(v)
    negative = sum(v[0] == v[3] == 2 for v in allowed)
    assert (4096 // len(allowed), negative) == (64, 32)
    return {"basis_rank": len(periods), "index": 4096//len(allowed), "both_negative": negative}


def finite_fields():
    def closure(action):
        pts = tuple(product(range(2), repeat=2))
        kernel = {p for p in pts if p[0] == 0}
        conjugate = {p for p in pts if action(p)[0] == 0}
        assert kernel != conjugate and kernel & conjugate == {(0, 0)}
        maps = {tuple(pts.index(tuple(t ^ u for t, u in zip((action(p) if r else p), v))) for p in pts)
                for r, v in product(range(2), pts)}
        assert all(tuple(g[h[j]] for j in range(4)) in maps for g, h in product(maps, repeat=2))
        return len(maps)
    result = [closure(lambda p: (p[0] ^ p[1], p[1])), closure(lambda p: (p[1], p[0]))]
    assert result == [8, 8]
    return {"degrees_over_two_finite_bases": result}


def frozen_evidence():
    receipt = json.loads((RUN / "records/joint_theta_descent_projected_character_fields_v1_freeze_receipt.json").read_bytes())
    blob = (ROOT / receipt["path"]).read_bytes()
    assert sha256(blob).hexdigest() == receipt["sha256"] and Path(receipt["path"]).stem == receipt["revision_pin"]
    records = json.loads(blob)["content_refs"]
    sizes, replays = [], []
    for ref in records:
        path = ROOT / ref["path"]
        data = path.read_bytes()
        assert sha256(data).hexdigest() == ref["sha256"]
        sizes.append(len(data))
        if path.suffix == ".py":
            run = subprocess.run([sys.executable, "-B", str(path)], cwd=ROOT, capture_output=True, check=True)
            assert not run.stderr and run.stdout == path.with_suffix(".json").read_bytes()
            replays.append([path.name, len(run.stdout), sha256(run.stdout).hexdigest()])
    assert (len(records), sum(sizes), len(replays)) == (115, 1567192, 9)
    return {"ordered_refs": len(records), "ordered_bytes": sum(sizes), "replays": replays}


if __name__ == "__main__":
    print(json.dumps({"independent_period_census": flag_rows(), "quotient_basis": alternating_indices(),
                      "two_field_composita": finite_fields(), "frozen_evidence": frozen_evidence()}, indent=2))
