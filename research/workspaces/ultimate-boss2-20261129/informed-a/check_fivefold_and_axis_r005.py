"""Verify the two frozen manifests, replay their finite check, and test the quotient characters."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys


REPO = Path(__file__).resolve().parents[4]
RUN = Path("research/runs/ultimate-boss2-20261129/studio/freezes")
WORK = Path("research/workspaces/ultimate-boss2-20261129/independent")
FREEZES = [
    ("MKC-B2-ALBANESE-POLARIZATION-DESCENT-R004-V1",
     "d38c1dc90ad03704302249553d1c40c9faddc9473453f2d354f55df55d8dbd1b",
     "7b41b8c48abb98d369148f7ce1e563cc23eefd9f52e503da2ed753787b5e52c8"),
    ("MKC-B2-ELLIPTIC-FOURFOLD-DOMAINS-R004-V1",
     "4102141e09020fe22c99c9d139d338e4281188c5d6f4c78b8208ca31f46ffcd1",
     "c2cb3f7c598a4bd35129187f6c216a948dee89a0eae50c7af8d7706bb2b3adf1"),
]


def digest(data):
    return sha256(data).hexdigest()


def check_manifests():
    for name, revision, expected in FREEZES:
        raw = (REPO / RUN / name / (revision + ".json")).read_bytes()
        assert digest(raw) == expected
        record = json.loads(raw)
        assert record["authors"] == ["/root/boss2_independent_r004"]
        refs = record["content_refs"]
        assert len(refs) == 11
        for i, ref in enumerate(refs, 1):
            actual = digest((REPO / ref["path"]).read_bytes())
            assert actual == ref["sha256"], ref["path"]
            print(f"{name}[{i}] {actual}")
        print(f"{name} manifest {expected}")


def replay_fivefold():
    result = subprocess.run([sys.executable, "-B", str(REPO / WORK / "elliptic_fourfold_product_004.py")],
                            capture_output=True, check=True)
    expected = (REPO / WORK / "elliptic_fourfold_product_004.out").read_bytes()
    assert result.stdout == expected and not result.stderr
    print(result.stdout.decode(), end="")
    print("Exact stdout replay", digest(expected))


def compose(first, second):
    signs1, shifts1 = first
    signs2, shifts2 = second
    return (tuple(a * b for a, b in zip(signs1, signs2)),
            tuple((a + s * b) % 2 for a, s, b in zip(shifts1, signs1, shifts2)))


def check_quotient_characters():
    identity = ((1, 1, 1), (0, 0, 0))
    g1 = ((1, -1, -1), (1, 0, 0))
    g2 = ((-1, 1, -1), (0, 1, 1))
    group = {identity, g1, g2, compose(g1, g2)}
    assert compose(g1, g2) == compose(g2, g1)
    assert len(group) == 4 and all(compose(g, g) == identity for g in group)
    for signs, shifts in group - {identity}:
        assert any(sign == shift == 1 for sign, shift in zip(signs, shifts))
        assert signs[0] * signs[1] * signs[2] == 1
    dimensions = []
    for degree in (1, 2):
        dim = sum(all(product_sign(signs, indices) == 1 for signs, _ in group)
                  for indices in combinations(range(3), degree))
        dimensions.append(dim)
    assert dimensions == [0, 0]
    fiber_signs = g2[0][1:]
    assert fiber_signs.count(1) == fiber_signs.count(-1) == 1
    print("Threefold quotient: order 4, three fixed-point-free involutions, top character +1")
    print("Invariant dimensions in degrees (1,2): (0,0); fibre H1 characters: (+1,-1)")


def product_sign(signs, indices):
    result = 1
    for i in indices:
        result *= signs[i]
    return result


if __name__ == "__main__":
    check_manifests()
    replay_fivefold()
    check_quotient_characters()
