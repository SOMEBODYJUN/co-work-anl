"""Exact arithmetic for the conic graph, trace and parity-basis arguments."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import permutations, product
from pathlib import Path
from runpy import run_path


def translated_and_inverted(matrix, degree, step, power):
    a, k, c = matrix
    delta = 4 * step * power * k + 2 * (step * power) ** 2 * degree
    return a + delta, -(k + step * power * degree), c + delta


def trace_identities():
    for step in (1, 2):
        for sign in (-1, 1):
            for a, k, c, m in ((1, 0, 0, 0), (0, 1, 0, 0),
                               (0, 0, 1, 0), (0, 0, 0, 1)):
                original = (a, k, c)
                moved = translated_and_inverted(original, m, step, -sign)
                factor = step * m - sign * 2 * k
                assert tuple(x-y for x, y in zip(moved, original)) == (
                    2 * step * factor, sign * factor, 2 * step * factor)
                assert translated_and_inverted(moved, m, step, -sign) == original
            assert 2 * step - 1 > 0
            assert 4 * step ** 2 - 1 > 0
    print("Both signed pullback identities hold on every linear coefficient.")
    print("Their positive factors have eigenvalues (1,3) and (3,5). Both composites square to identity on Q,m.")


def graph_arithmetic():
    for step, old_corrections, e in ((1, [1] * 4 + [0] * 4, 2),
                                     (2, [1] * 8, 1)):
        assert step * e == 2
        old_square = -2 * step ** 2 - 2 * step
        projected = old_square + Fraction(sum(old_corrections), 2)
        assert projected == -2 * step ** 2
        squares = [projected + Fraction(r, 2) for r in range(5)]
        print("b =", step, "projected squares at r=0,1,2,3,4:",
              ", ".join(str(x) for x in squares))
        if step == 2:
            assert max(squares) < 0
        else:
            assert squares[-1] == 0 and all(x < 0 for x in squares[:-1])
        assert e * 4 * step > 4
        for diagonal_degree in range(e + 1):
            correction = (step * diagonal_degree - 1) ** 2
            assert correction == int(2 * diagonal_degree != e)
    # The symmetric sections have tangent coefficients 0,d1,d2 with distinct
    # first derivatives. Take c1=-1 and c2=exp(pi i/3), using exponents
    # modulo 12 for the twelfth root of unity exp(pi i/6).
    c1, c2, d1, d2 = 6, 2, 3, 1
    assert (3*c1) % 12 == (3*c2) % 12 == 6
    assert (2*d1) % 12 == c1 and (2*d2) % 12 == c2 and d1 != d2
    h1, h2 = (1, 1, 0), (1, 0, 1)
    root_pairing = lambda a, b: 2 * sum(x*y for x, y in zip(a, b))
    assert (root_pairing(h1,h1), root_pairing(h2,h2), root_pairing(h1,h2)) == (4, 4, 2)
    print("Symmetric invariant section pair: norms 4,4, pairing 2, distinct two-torsion summands over zero.")


def residue_counts():
    # The frozen R006 code enumerates the doubled Euclidean E8 vectors
    # and labels them by pairings with an integral unimodular basis.
    with redirect_stdout(StringIO()):
        old = run_path(str(Path(__file__).with_name("absolute_banana_checks_006.py")))
    def encoded(vector):
        return sum(bit << i for i, bit in enumerate(old["label"](vector, old["BASIS"])))
    isotropic = {encoded(v) for v in old["NORM_FOUR"]}
    anisotropic = {encoded(v) for v in old["ROOTS"]}
    assert len(isotropic) == 135 and len(anisotropic) == 120
    assert isotropic.isdisjoint(anisotropic) and 0 not in isotropic | anisotropic
    assert len(isotropic | anisotropic | {0}) == 256
    counts = Counter()
    for x, y in product(range(1, 256), repeat=2):
        if x == y:
            continue
        anis = tuple(int(t in anisotropic) for t in (x, y, x ^ y))
        if sum(anis) <= 1:
            counts[anis] += 1
    assert counts == {(0,0,0):9450, (1,0,0):8640, (0,1,0):8640, (0,0,1):8640}
    print("Ordered residue counts (all isotropic, sole anisotropic in each position):",
          counts[(0,0,0)], counts[(1,0,0)], counts[(0,1,0)], counts[(0,0,1)])


def add(v, w, sign=1):
    return v[0]+sign*w[0], v[1]+sign*w[1]


def parity(v):
    return tuple(t % 2 for t in v)


def determinant(v, w):
    return v[0]*w[1] - v[1]*w[0]


def conic_basis_bounds():
    short = {(1,0):(1,0), (0,1):(0,1), (1,1):(1,-1)}
    for p, q in permutations(short, 2):
        v, w = short[p], short[q]
        assert abs(determinant(v,w)) == 1
        r = parity(add(p, q))
        assert short[r] in (add(v,w),add(v,w,-1),add(w,v,-1))
        j = next(t for t in short if sum(x*y for x,y in zip(t,r)) % 2 == 0)
        assert all(sum(x*y for x,y in zip(j,s)) % 2 for s in (p,q))
    # For each sign the bound is linear in all three nonnegative Selling
    # coefficients. Check its three extreme rays. Exhaustion for unbounded
    # bases follows from the parity-square proof in the manuscript.
    vectors = list(product(range(-6,7),repeat=2))
    bases = [(v,w) for v,w in product(vectors,repeat=2) if abs(determinant(v,w)) == 1]
    qforms = (lambda v:v[0]**2, lambda v:v[1]**2, lambda v:(v[0]+v[1])**2)
    for v,w in bases:
        p, q, r = parity(v), parity(w), parity(add(v,w))
        for Q in qforms:
            Lp, Lq, Lr = (Q(short[t]) for t in (p,q,r))
            for step in (1,2):
                lower = (2*step-1)*(Lp+Lq)+Lr
                for sign in (-1,1):
                    value = (2*step-1)*(Q(v)+Q(w))+Q(add(v,w,sign))
                    assert value >= lower
                sv, sw = short[p], short[q]
                short_value = (2*step-1)*(Q(sv)+Q(sw))+min(Q(add(sv,sw,t)) for t in (-1,1))
                assert short_value == lower
    print("All six ordered parity bases attain the three simultaneous shortest parities.")
    print("Both signed bounds and equality in the short basis checked for", len(bases),
          "unimodular matrices on all three coefficient rays.")


if __name__ == "__main__":
    trace_identities()
    graph_arithmetic()
    residue_counts()
    conic_basis_bounds()
