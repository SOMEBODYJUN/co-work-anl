"""Review B33 from pure period subgroups and the common quadratic splitting field."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]
RUN = ROOT / 'research/workspaces/ultimate-boss1-20261129'
PLANE = frozenset(range(4))
ZERO = frozenset({0})
LINES = tuple(frozenset({0, x}) for x in (1, 2, 3))
SUBSPACES = (ZERO, *LINES, PLANE)
SOURCE_CHARACTER_KERNEL = LINES[1]


def target_signature(first, second, keep_fibre):
    ranks = (2 - (len(first).bit_length() - 1), 2 - (len(second).bit_length() - 1))
    # The first entry is an actual elliptic 2-period, the second a coset of the old kernel.
    graph = {(x if 1 not in first else 0, tuple(sorted(x ^ z for z in second))) for x in PLANE}
    second_zero = tuple(sorted(second))
    pure_first = frozenset(d for d, y in graph if y == second_zero)
    pure_second = frozenset(y for d, y in graph if d == 0)
    intersection_order = len(graph) // (len(pure_first) * len(pure_second))
    kernel = frozenset(x for x in PLANE if (x == 0 or 1 in first) and x in second)
    fibre = ('original' if kernel <= SOURCE_CHARACTER_KERNEL else 'involution-quotient') if keep_fibre else 'point'
    if intersection_order > 1:
        # The complementary integral period forces rational block derivatives to be integral.
        # The unsaturated first periods themselves, including which zero coset they occupy,
        # are labels fixed by every homomorphism, since End^0(E1)=Q.
        return ranks, intersection_order, tuple(sorted(pure_first)), fibre
    # With no mixed graph all standardized first-only Albaneses have the same period lattice.
    return ranks, 1, (), fibre


def census():
    absolute = {}
    relative = {}
    for keep in (True, False):
        name = 'nonpoint' if keep else 'point'
        signatures = {target_signature(a, b, keep) for a, b in product(SUBSPACES, repeat=2)}
        counts = Counter(sig[0] for sig in signatures)
        absolute[name] = [[counts[i, j] for j in range(3)] for i in range(3)]
        counts_by_base = {}
        for u, v in product(SUBSPACES, repeat=2):
            flags = [(a, b) for a, b in product(SUBSPACES, repeat=2) if a <= u and b <= v]
            counts_by_base[f'{max(u) if len(u) != 4 else 4},{max(v) if len(v) != 4 else 4}'] = len(
                {target_signature(a, b, keep) for a, b in flags})
        relative[name] = counts_by_base
    assert absolute['nonpoint'] == [[1, 2, 1], [2, 5, 2], [1, 3, 1]]
    assert absolute['point'] == [[1, 1, 1], [1, 4, 2], [1, 3, 1]]
    assert 3 * sum(map(sum, absolute['nonpoint'])) + sum(map(sum, absolute['point'])) == 69
    return {'absolute_rank_counts': absolute, 'all_connected_base_counts': relative}


def integral_descent():
    # Divide through by four on the whole integral matrix space. Classes modulo four suffice.
    invariant = descending = 0
    for a, b, c, p, q, r in product(range(4), repeat=6):
        if any(n % 2 for n in (a, b, p, q, r)):
            continue
        invariant += 1
        first_commutator = -1 if a == 2 else 1
        second_commutator = 1  # same real elliptic half-period, distinct factor coordinates
        descending += (first_commutator * second_commutator == 1)
    assert (4**6 // invariant, 4**6 // descending) == (32, 64)
    return {'invariant_lattice_index': 32, 'descent_lattice_index': 64,
            'characters_per_genuinely_descended_line': 4}


def finite_fields():
    points = list(product(range(2), repeat=2))
    first = {p for p in points if p[0] == 0}
    second = {p for p in points if p[1] == 0}
    deck = set()
    for swap, a, b in product(range(2), repeat=3):
        deck.add(tuple(points.index(((p[swap] ^ a), (p[1 - swap] ^ b))) for p in points))
    assert len(deck) == 8 and first & second == {(0, 0)}
    assert {(y, x) for x, y in first} == second != first
    assert all(tuple(g[h[i]] for i in range(4)) in deck for g, h in product(deck, repeat=2))
    return {'compositum_degree_over_stein': 4, 'compositum_degree_over_finite_base': 8,
            'coordinate_swap_exchanges_two_distinct_quadratic_subfields': True}


def frozen_evidence():
    receipt = json.loads((RUN / 'records/two_period_first_block_gluing_fractional_targets_v1_freeze_receipt.json').read_bytes())
    data = (ROOT / receipt['path']).read_bytes()
    assert sha256(data).hexdigest() == receipt['sha256']
    refs = json.loads(data)['content_refs']
    nbytes = 0
    checked = []
    for ref in refs:
        path = ROOT / ref['path']
        blob = path.read_bytes()
        nbytes += len(blob)
        assert sha256(blob).hexdigest() == ref['sha256']
        if path.suffix == '.py':
            result = subprocess.run([sys.executable, str(path)], cwd=ROOT, capture_output=True, check=True)
            assert not result.stderr and result.stdout == path.with_suffix('.json').read_bytes()
            checked.append([path.name, sha256(result.stdout).hexdigest()])
    assert (len(refs), nbytes, len(checked)) == (96, 1234149, 8)
    return {'ordered_refs': len(refs), 'bytes': nbytes, 'complete_byte_identical_replays': checked}


if __name__ == '__main__':
    print(json.dumps({'pure_periods': census(), 'integral_ns': integral_descent(),
                      'finite_field': finite_fields(), 'frozen_evidence': frozen_evidence()}, indent=2))
