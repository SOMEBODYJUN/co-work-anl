"""SPL-2 v1. Exact polynomial and Sturm checks with SymPy, no numerical root solver."""
from platform import python_version
import sympy as sp

g = sp.Symbol("gamma")
R = sp.Rational
I = sp.eye(2)
A = sp.diag(2, R(1, 2))
B = sp.Matrix([[2, R(624, 313)], [R(624, 313), R(1, 2)]])
U = sp.Matrix([[2, R(312, 313)], [0, R(25, 313)]])
k = R(9, 8)*(1 + R(104, 25)**2)
d = 195938 + 489845*g - 582814*g**2
D = (g+2)*(2*g+1)*d
assert sp.expand(195938*(I+g*B).det() - d) == 0
assert sp.expand(4*97969*(I+g*B).det()*(I+g*A).det() - D) == 0

# The product order follows from (I+g B) x_next = (I+g B)x + y - x.
W = 2*k*g*U*(I+g*B).inv()*(I+g*A).inv()*U.T
S = ((W + W.T)/2).applyfunc(sp.cancel)
assert S.subs(g, 1) == I
assert S[0, 0].subs(g, R(1, 2)) == R(102969, 5000)
N = 934*g**2 - 317*g - 626
assert sp.cancel(625*D**2*S.det()) == sp.expand(-10602614961*g**2*N*(2186*g**2+2813*g+626))
P = sp.Poly(sp.cancel(625*D**2*(2*I - S).det()), g)
assert P.all_coeffs() == [
    3396721585960000, -104811739418655080, -213503744076374564,
    238304988149998930, 392093975268047653, -98609447424962990,
    -181025534272084964, -35692379427968360, 383916998440000,
]


def isolate(poly, cells, name):
    """All roots in (0,+infinity), using rational arithmetic throughout."""
    p = sp.Poly(poly, g, domain="QQ")
    assert p.gcd(p.diff()).degree() == 0 and p.eval(0)
    chain = [p, p.diff()]
    while chain[-1].degree() > 0:
        chain.append(-chain[-2].rem(chain[-1]))

    def variations(x):
        values = [polynomial.LC() if x == sp.oo else polynomial.eval(x)
                  for polynomial in chain]
        signs = [sp.sign(v) for v in values if v]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    v0, vinf = variations(0), variations(sp.oo)
    assert v0 - vinf == len(cells)
    print(name, "Sturm variations at 0 and infinity", v0, vinf)
    for i, j in enumerate(cells):
        left, right = R(j, 10**8), R(j+1, 10**8)
        assert p.eval(left) * p.eval(right) < 0
        lv, rv = variations(left), variations(right)
        assert lv == v0 - i and rv == lv - 1
        print("  cell", j, "variations", lv, rv)


if __name__ == "__main__":
    print("Python", python_version(), "SymPy", sp.__version__)
    isolate(d, [113633886], "d")
    isolate(N, [100578257], "N")
    isolate(P, [1022335, 99370403, 106552659, 3270952753], "P")
    print("gamma=1/2 signed sx ratio", 1-S[0, 0].subs(g, R(1, 2)))
    print("gamma=1 symmetric part", S.subs(g, 1))
