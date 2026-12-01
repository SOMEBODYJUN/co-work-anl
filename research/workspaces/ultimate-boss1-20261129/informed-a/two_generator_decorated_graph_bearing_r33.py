"""Frozen replay and separate enumeration using subgroups of a decorated product."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
RECEIPT = HERE.parent / "records/two_generator_diagonal_quotient_character_targets_v1_freeze_receipt.json"
ZERO = (0,)
FULL = (0, 1, 2, 3)
SPACES = (ZERO, (0, 1), (0, 2), (0, 3), FULL)
IDENTITY = FULL
GL = tuple((0,) + perm for perm in permutations((1, 2, 3)))


def digest(data):
    return sha256(data).hexdigest()


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def frozen():
    receipt = json.loads(RECEIPT.read_bytes())
    raw = (ROOT / receipt["path"]).read_bytes()
    freeze = json.loads(raw)
    assert digest(raw) == receipt["sha256"]
    assert digest(canon(freeze)) == receipt["revision_pin"]
    refs = freeze["content_refs"]
    total = 0
    for entry in refs:
        data = (ROOT / entry["path"]).read_bytes()
        assert digest(data) == entry["sha256"]
        total += len(data)
    replays = {}
    for i, j in ((3, 4), (20, 21), (31, 32), (42, 43), (44, 45), (53, 54), (65, 66)):
        code = ROOT / refs[i - 1]["path"]
        proc = subprocess.run([sys.executable, "-B", str(code)], cwd=code.parent, capture_output=True, check=True)
        assert not proc.stderr and proc.stdout == (ROOT / refs[j - 1]["path"]).read_bytes()
        replays[code.name] = digest(proc.stdout)
    return {"semantic": digest(canon(freeze)), "raw": digest(raw), "ordered_refs": len(refs),
            "ordered_bytes": total, "replayed": replays}


def coset(x, space):
    return min(x ^ k for k in space)


@lru_cache(None)
def symbols(space):
    return tuple(sorted({coset(x, space) for x in FULL}))


def graph(flag, decorated):
    a, b = flag
    return frozenset((x & int(decorated), coset(x, a), coset(x, b)) for x in FULL)


@lru_cache(None)
def maps(space, target):
    src = symbols(space)
    dst = symbols(target)
    if len(src) != len(dst):
        return ()
    return tuple(dict(zip(src, (0,) + p)) for p in permutations(dst[1:]))


def isomorphic(left, right, base, decorated, allowed):
    target = graph(right, decorated)
    for p, q in product(maps(left[0], right[0]), maps(left[1], right[1])):
        image = frozenset((s, p[x], q[y]) for s, x, y in graph(left, decorated))
        if image != target:
            continue
        # A common map of the fixed projected base, tested on each source
        # point before discarding the quotient origins.
        if any(all(coset(p[coset(x, left[0])], base[0]) == coset(h[x], base[0])
                   and coset(q[coset(x, left[1])], base[1]) == coset(h[x], base[1])
                   for x in FULL) for h in allowed):
            return True
    return False


def count(base, decorated, allowed):
    flags = [p for p in product(SPACES, repeat=2) if all(set(a) <= set(b) for a, b in zip(p, base))]
    representatives = []
    for flag in flags:
        if not any(isomorphic(flag, rep, base, decorated, allowed) for rep in representatives):
            representatives.append(flag)
    return len(representatives)


def enumeration():
    rows = Counter()
    for base in product(SPACES, repeat=2):
        ranks = sorted(len(space).bit_length() - 1 for space in base)
        for decorated in (False, True):
            actual = count(base, decorated, (IDENTITY,))
            if ranks[1] <= 1:
                expected = (ranks[0] + 1) * (ranks[1] + 1)
            elif ranks == [0, 2]:
                expected = 5
            elif ranks == [1, 2]:
                expected = 10 if decorated and (0, 2) not in base else 8
            else:
                expected = 17 if decorated else 10
            assert actual == expected
            rows[str((tuple(ranks), decorated, actual))] += 1
    all_groups = [(IDENTITY,), GL,
                  tuple(h for h in GL if h == IDENTITY or not any(h[i] == i for i in FULL[1:]))]
    all_groups.extend(tuple(h for h in GL if h[i] == i) for i in FULL[1:])
    finite = {}
    for group in all_groups:
        label = ",".join("".join(map(str, h[1:])) for h in group)
        for decorated in (False, True):
            actual = count((FULL, ZERO), decorated, group)
            restricted = [h for h in group if not decorated or all((h[i] ^ i) & 1 == 0 for i in FULL)]
            expected = 2 + len({tuple(sorted({h[x] for h in restricted})) for x in FULL[1:]})
            assert expected == actual
            finite[f"{label}/{int(decorated)}"] = actual
    return {"fixed_rows": dict(sorted(rows.items())), "finite_base_comparisons": finite}


if __name__ == "__main__":
    print(json.dumps({"freeze": frozen(), "decorated_quotient_subgroups": enumeration()}, indent=2))
