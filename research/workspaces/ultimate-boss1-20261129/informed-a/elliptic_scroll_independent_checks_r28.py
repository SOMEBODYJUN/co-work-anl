"""Independent algebra for B27; no author module or recorded output is imported."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
import json
import sympy as sy


def section_counts(wx, wy, cap):
    # The monic x-quadratic gives basis x^i y^j z^k, 0 <= i < 2.
    return [sum(1 for i in (0, 1) for j in range(k // wy + 1)
                if k - i * wx - j * wy >= 0) for k in range(cap + 1)]


def elliptic_scroll(wx, wy, cap=92):
    weights = (wx, wy, 1, 1, 1)
    n = 2 * wx
    d = Fraction(n, prod(weights))
    assert d.denominator == 1
    d = int(d)
    z, w, v = sy.symbols("z w v")
    # The binary Jacobian radical is the origin in both weighted and
    # ordinary cones. Exhibit explicit ideal combinations over Q.
    e, f = (n-1)*w*v**(n-2), v**(n-1)+n*w**(n-1)
    assert sy.expand(w*f-v*e/(n-1)-n*w**n) == 0
    assert sy.expand((v**(n-1)-n*w**(n-1))*f + n*n*w**(2*n-2)-v**(2*n-2)) == 0
    bad = []
    for size in range(1, 6):
        for support in combinations(range(5), size):
            if gcd(*(weights[i] for i in support)) > 1:
                assert size == 1 and support[0] in (0, 1)
                bad.append(list(support))
    assert n - sum(weights) == -2 and n == wx + wy + 1
    e_counts = section_counts(wx, wy, cap)
    assert all(v == (d*k if k else 1) for k, v in enumerate(e_counts))
    z_counts = [sum(e_counts[:k+1]) for k in range(cap+1)]
    assert all(v == 1+d*k*(k+1)//2 for k, v in enumerate(z_counts))
    lengths = [sum(e_counts[:k]) for k in range(1,cap+1)]
    h2 = [sum(z_counts[1:k]) for k in range(1, cap+1)]
    assert all(v == 1+d*k*(k-1)//2 for k, v in enumerate(lengths, 1))
    assert all(v == k-1+d*(k**3-k)//6 for k,v in enumerate(h2, 1))
    # Chow pushforward via the two evaluations of the relation xi(xi-h)=0.
    xi, h, c = sy.symbols("xi h c")
    c2_y = c + 2*h*(2*xi-h)
    def push(poly):
        return sy.cancel((poly.subs(xi,h)-poly.subs(xi,0))/h)
    divisor = 2*xi+h
    assert sy.expand(push(divisor*(xi-h)**3)) == h**3
    assert sy.expand(push(divisor*(xi-h)*c2_y)) == h*c-2*h**3
    return {"weights":weights, "N":n, "degree_cover":prod(weights), "H_cubed":d,
            "stabilizer_supports":bad, "kernel_max_exponent_at_k_ge2":-3,
            "degree_cap":cap, "strict_trace_colength_at_23": lengths[22],
            "H2_of_P_at_23Z":h2[22], "c2P_Z":12-2*d}


def sum_of_squares(e):
    # On affine generic ruling locations compute only the leading
    # Laurent coefficient at a section. Pair orientations are reversed
    # independently; this checks the sign-free, non-cancelling residue.
    z = sy.Symbol("z")
    points = [sy.Integer(i*i+3*i) for i in range(e)]
    coeff = [sy.Integer(0)]*e
    for i,j in combinations(range(e),2):
        differential = 1/(z-points[i])-1/(z-points[j])
        if (i+j)%2: differential = -differential
        for endpoint in (i,j):
            idx = points[endpoint]
            coeff[endpoint] += sy.cancel((differential*(z-idx))**2).subs(z,idx)
    assert coeff == [e-1]*e
    return [int(k) for k in coeff]


if __name__ == "__main__":
    print(json.dumps({"models":[elliptic_scroll(3,2),elliptic_scroll(2,1)],
                      "residue_square_coefficients":{str(e):sum_of_squares(e) for e in range(2,9)}},
                     indent=2))
