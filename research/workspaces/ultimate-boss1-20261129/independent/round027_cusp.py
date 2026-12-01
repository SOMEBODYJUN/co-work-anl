"""Exact doubled-cusp and competing-valuation calculations for round 027.

Run with Python and SymPy. The sparse DVR elimination is reused unchanged
from the pinned independent round026 checker. No filesystem writes are needed.
"""

from itertools import combinations_with_replacement

from sympy import Matrix, Rational, discriminant, factor, gcd, symbols

from round026_coupled import P, U, all_matrix_rows, slice_t, split_u, t, trunc, v, w


def monomials(degree):
    return [(j-b, b) for j in range(degree+1) for b in range(j+1)]


def anchor_orders(k, degree):
    d = 2*k+2
    if degree == 1:
        rows = [(a,b,0) for a,b in monomials(2)]+[(0,0,1)]
    else:
        rows = ([(a,b,0) for a,b in monomials(4)]+[(5,0,0)]
                +[(a,b,1) for a,b in monomials(2)])
    return tuple(sorted(k*a+(k+1)*b+d*o for a,b,o in rows))


def surface_check():
    a,x,y,r = symbols('a x y r')
    X4 = 4*a*y-3*x**2
    X5 = 3*a*X4-2*x*y
    X6 = 9*x*X4-8*y**2
    s = a+X5
    assert (s-a*(1-9*x**2)-(12*a**2-2*x)*y).expand() == 0
    # On the finite chart, s=s_y=0 gives x=6a^2 and these simple roots.
    roots = s.subs(x,6*a**2).expand()
    assert (roots-a*(1-324*a**4)).expand() == 0
    assert gcd(roots,roots.diff(a)) == 1
    # Reverse chart is identical. On X0=X6=0, X3=1 use X2=x != 0.
    boundary = 81*x**4+64
    assert gcd(boundary,boundary.diff(x)) == 1
    # Rational parametrization on B, r=X3/X2.  The complement is finite.
    xx = -24*r**2/(81+64*r**4)
    aa = -Rational(16,27)*xx*r**3
    yy = r*xx
    sub = {a:aa,x:xx,y:yy}
    assert s.subs(sub).cancel() == X6.subs(sub).cancel() == 0
    assert (X5.subs(sub)/r**5).cancel().subs(r,0) != 0
    return xx, aa


def quadratic_pairs():
    # All 28 products modulo the five hull quadrics and (X1+X5)^2.
    pairs = list(combinations_with_replacement(range(7),2))
    equations = [{(0,4):1,(1,3):-4,(2,2):3}, {(0,5):1,(1,4):-3,(2,3):2},
                 {(0,6):1,(2,4):-9,(3,3):8}, {(1,6):1,(2,5):-3,(3,4):2},
                 {(2,6):1,(3,5):-4,(4,4):3}, {(1,1):1,(1,5):2,(5,5):1}]
    basis = Matrix([[eq.get(p,0) for p in pairs] for eq in equations])
    pivots = basis.rref()[1]
    assert len(pivots) == 6
    return [p for j,p in enumerate(pairs) if j not in pivots]


def cubic(k,cut):
    d = 2*k+2
    x,y,r = t**k*v,t**(k+1)*w,t**d*U
    # Invert the actual ambient coordinate r=X1+X5.
    a = P.zero
    while True:
        new = trunc(r+2*x*y+9*a*x**2-12*a**2*y,cut)
        if a == new:
            break
        a = new
    X4 = trunc(4*a*y-3*x**2,cut)
    X5 = trunc(3*a*X4-2*x*y,cut)
    X6 = trunc(9*x*X4-8*y**2,cut)
    assert a+X5 == r
    B = X6+r
    coefficients = [r**2,B**2,B*X4+X5**2,X4*X5]
    equation = trunc(sum(t**j*c for j,c in enumerate(coefficients)),cut)
    return [P.one,a,x,y,X4,X5,X6], equation


def reduction_layers(equation,start,cut):
    # In every retained section U^3 would first occur at 3d > cut-1.
    # The coefficient of U^2 in Q/t^(2d) is a unit, with constant one.
    assert min(m[0] for m in equation) == start
    layers = [slice_t(equation,e) for e in range(start,cut)]
    assert all(m[3] <= 2 for layer in layers for m in layer)
    assert split_u(layers[0],2) == P.one
    reduced = []
    for i,layer in enumerate(layers):
        row = -(layer-split_u(layer,2)*U**2)
        for j in range(1,i+1):
            row -= split_u(layers[j],2)*reduced[i-j]
        reduced.append(row)
    return reduced


def matrices(k):
    d = 2*k+2
    order1,order2 = (anchor_orders(k,j) for j in (1,2))
    cut = max(order2)+1
    sections,Q = cubic(k,cut)
    reduced = reduction_layers(Q,2*d,cut)
    products = [trunc(sections[i]*sections[j],cut) for i,j in quadratic_pairs()]
    outputs = [all_matrix_rows(sections,max(order1)+1,2*d,reduced),
               all_matrix_rows(products,cut,2*d,reduced)]
    assert outputs[0] == (order1,sum(order1))
    if k >= 4:
        assert outputs[1] == (order2,sum(order2))
    expected = 3*v**2*U - 28*v**2*w**2-6*v**3*w
    if k == 2:
        expected -= 81*v**5
    assert reduced[0] == expected
    if k == 12:
        assert any(reduced[1:])
        assert [x[1] for x in outputs] == [126,816]
    return outputs


def normalization_and_competitors():
    k = 12
    # Coefficient of t^1: its restriction to the cusp has order at least 10.
    first = [(a,b) for a,b in monomials(12) if 1+k*a+(k+1)*b >= 51]
    assert min(2*a+3*b for a,b in first) == 10
    for h in range(1,k):
        limit = 4*h+4
        possible = []
        for a,b in monomials(limit//h):
            for i in range(limit+1-h*(a+b)-b):
                if i+k*(a+b)+b < 51:
                    continue
                if i == 0 and b == 0 and a < 6:
                    continue
                possible.append(i+h*(a+b)+b)
        assert min(possible) == (6 if h == 1 else 4*h+3)
    # All terms of tau=(1,2,3)-weight at most ten are on this finite list.
    low = [(i,a,b) for a,b in monomials(5)
           for i in range(11-2*(a+b)-b) if (i,a,b) != (0,5,0)]
    for k in range(2,81):
        for l in range(1,k+1):
            target = 4*k+2*l+1
            if k > l:
                assert max(i+k*(a+b)+l*b for i,a,b in low) < target
            if l >= 2:
                assert max(i+k*(a+b)+(l-1)*b+a//2 for i,a,b in low) < target
    T,W = symbols('T W')
    G = Rational(9,4)*T**2-28*W**2-6*T*W
    assert discriminant(G,W) == 288*T**2
    assert discriminant(G-81*T**3,W) == 288*T**2-9072*T**3
    print('nonzero cusp restriction has degree and order 10')
    print('distinct smaller flags: h=1 exact 6; h=2,...,11 lower bounds',
          [4*h+3 for h in range(2,12)])
    print('critical residue divided by T^2:',factor(G))


def next_plane_curve():
    # Smooth conic YZ=X^2, four smooth frame points, tangent Y=0 at p.
    # Its union with that tangent line is a reduced tacnodal anticanonical B.
    x,y = symbols('x y')
    assert ((y*(y-x**2))**2).expand() == y**4-2*x**2*y**3+x**4*y**2
    assert sum((0,1,2,2,3,4,4)) == 16


def singular_support_trial():
    # Same global hull with s=X6, at the shifted ambient first point.
    a,x,y = -t+t**5*U,t**2*v,t**3*w
    X4 = 4*a*y-3*x**2
    X5 = 3*a*X4-2*x*y
    X6 = 9*x*X4-8*y**2
    eq = X6**2+t*(a+t)**2+t*X4*X6+t**2*X4*X5+t**3*x*X6
    assert min(m[0] for m in eq) == 11
    residue = U**2-slice_t(eq,11)
    assert residue.degree(U) == 0 and residue.degree(w) == 3
    assert split_u(slice_t(eq,11),2) == P.one
    sections = [P.one,x,y,X4+4*t*y,a+t,X5+3*t*X4,X6]
    values = tuple(min(m[0] for m in s) for s in sections)
    assert values == (0,2,3,4,5,5,6)
    residues = [slice_t(s,i) for s,i in zip(sections,values)]
    powers = sorted(set().union(*(f.keys() for f in residues)))
    rank = Matrix([[int(f.get(m,0)) for m in powers] for f in residues]).rank()
    assert rank == 7 and sum(values) == 25
    print('singular hyperplane perturbation: cubic residual degree in W =',
          residue.degree(w),'linear orders =',values,'length =',sum(values))


if __name__ == '__main__':
    print('cuspidal section normalized by X3/X2:',surface_check())
    normalization_and_competitors()
    for k in (2,12):
        print('global cubic, k =',k,'full exponents and lengths:',matrices(k))
    next_plane_curve()
    singular_support_trial()
