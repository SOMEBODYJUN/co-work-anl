"""Replay the 27-label equality restrictions and all central true-integer bounds."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import combinations, product
from math import gcd
from pathlib import Path
from runpy import run_path


def frozen(name):
    with redirect_stdout(StringIO()):
        return run_path(str(Path(__file__).with_name(name)))


def rational_independence(rows):
    """All decisions are exact. A good finite-field minor is a fast certificate."""
    prime = 1009
    basis = {}
    for vector in rows:
        row = list(vector)
        for pivot, previous in sorted(basis.items()):
            coefficient = row[pivot] % prime
            if coefficient:
                row = [(x - coefficient*y) % prime for x, y in zip(row, previous)]
        pivot = next((j for j, x in enumerate(row) if x % prime), None)
        if pivot is not None:
            inverse = pow(row[pivot] % prime, -1, prime)
            basis[pivot] = [(x*inverse) % prime for x in row]
    if len(basis) == len(rows):
        return True
    # Bad characteristic or a genuine dependence: distinguish over the integers.
    basis = {}
    for vector in rows:
        row = list(vector)
        for pivot, previous in sorted(basis.items()):
            coefficient = row[pivot]
            if coefficient:
                row = [previous[pivot]*x - coefficient*y for x, y in zip(row, previous)]
                factor = gcd(*row)
                if factor:
                    row = [x//factor for x in row]
        pivot = next((j for j, x in enumerate(row) if x), None)
        if pivot is None:
            return False
        basis[pivot] = row
    return True


def markings():
    old = frozen('shallow_flop_checks_008.py')
    simplices = [sorted(group) for group in old['tt']]
    by_gradient = []
    divisor_rows = []
    for i, (simplex, h) in enumerate(zip(simplices, old['hh'])):
        # The old t is doubled. The following vector is 6 times (t_actual - h/3).
        centered = [tuple(3*x - 2*y for x, y in zip(t, h)) for t in simplex]
        groups = defaultdict(list)
        for mask in range(512):
            selected = [v for j, v in enumerate(centered) if mask >> j & 1]
            grad = tuple(sum(v[k] for v in selected) for k in range(8))
            groups[grad].append(mask)
        by_gradient.append(groups)
        # The omitted constant coordinate is a linear combination of these
        # coordinates throughout the common facet. The first three entries
        # are the mutually independent row-matrix directions.
        divisor_rows.append([
            tuple(int(k == i) for k in range(3))
            + (t if i != 1 else (0,)*8)
            + (t if i != 0 else (0,)*8) for t in simplex
        ])

    blocks = set()
    for u, first in by_gradient[0].items():
        for v, second in by_gradient[1].items():
            total = tuple(a+b for a, b in zip(u, v))
            for group in product(first, second, by_gradient[2].get(total, ())):
                if sum(mask.bit_count() for mask in group) != 9:
                    continue
                parts = [[], []]
                for mask, vectors in zip(group, divisor_rows):
                    for j, row in enumerate(vectors):
                        parts[(mask >> j) & 1].append(row)
                if all(rational_independence(part) for part in parts):
                    blocks.add(group)

    def count_type(group):
        return tuple(sorted(m.bit_count() for m in group))
    histogram = Counter(map(count_type, blocks))
    expected = {(0,0,9):3, (0,3,6):162, (1,1,7):81, (2,2,5):81, (3,3,3):165}
    assert histogram == expected and len(blocks) == 492
    print("Nine-label blocks by sorted source-color counts:", sorted(histogram.items()))

    partitions = Counter()
    prescribed_third = 0
    for a, b in combinations(sorted(blocks), 2):
        if any(i & j for i, j in zip(a, b)):
            continue
        c = tuple(511 ^ (i | j) for i, j in zip(a, b))
        if c in blocks and b < c:
            partitions[tuple(sorted(count_type(k) for k in (a,b,c)))] += 1
            prescribed_third += int((0,0,511) in (a,b,c))
    assert sum(partitions.values()) == 488 and prescribed_third == 28
    assert [partitions[(k,)*3] for k in sorted(expected)] == [1,54,108,108,136]
    assert partitions[((0,0,9),(0,3,6),(0,3,6))] == 81
    print("All-three-of-one-type partitions in that order: 1, 54, 108, 108, 136.")
    print("The mixed type contributes 81 further partitions; total 488.")
    print("Exactly 28 of the 488 contain the prescribed entire third color.")


def arithmetic():
    data = frozen('absolute_banana_checks_006.py')
    norm_min = {tuple([0]*8): 0}
    for name, length in [('ROOTS', 2), ('NORM_FOUR', 4)]:
        for t in data[name]:
            label = data['label'](t, data['BASIS'])
            norm_min[label] = min(length, norm_min.get(label, length))
    assert len(norm_min) == 256
    corrections = Counter(2-Fraction(q,2) for q in norm_min.values())
    assert corrections == {2:1, 1:120, 0:135}
    print("Opposite diagonal pair: nonnegative residual F-coefficients 2, 1, 0")
    print("for 1, 120, 135 half-lattice classes, respectively.")
    assert 18+2*9 == 36
    assert Fraction(39*30, 17*3) == Fraction(390,17) < 23
    assert (36*30)//17 == 63 and 25*39 > 27*36
    assert 486//27 == 18 and 216//3 == 72 and 18//6+72//12 == 9
    assert (6*6-3*3)**8 == 282429536481
    data_for_word = (
        tuple(Fraction(k,3) for k in (2,1,1,1,1,0,0,0)),
        tuple(Fraction(k,3) for k in (-2,1,-1,0,0,1,1,0)),
    )
    z = ((1,0,0,0,0,0,0,0), tuple(Fraction(k,4) for k in (3,-1,1,1,1,1,1,1)))
    def triangular(pair):
        return (*pair, tuple(a+b for a,b in zip(*pair)))
    distances = [sum((a-b)**2 for a,b in zip(u,v))
                 for u,v in zip(triangular(data_for_word),triangular(z))]
    assert distances == [Fraction(5,9),Fraction(26,9),Fraction(73,18)]
    m = 4*(Fraction(9,2)*sum(distances)+3)
    assert m == 147 and 36+8*(2*m-18) == 2244 and 8*(2*4) == 64
    print("The explicit pairing-three involution has m(P) = 147, T(h*P) = 2244, T(h*F) = 64.")
    print("Central trace 36; next possible multiple 39; sufficient integer n = 23.")
    print("Equality-pencil trace at most 63; 25*39 > 27*36 on the inner polytope.")
    print("H^0(P/3) has dimension 9; at most 282429536481 normalized slot residues.")


if __name__ == '__main__':
    arithmetic()
    markings()
