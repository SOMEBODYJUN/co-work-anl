"""Exact double-coset and congruence certificates for the actual I022 operator."""
from collections import deque
from hashlib import sha256
from itertools import product
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
lines = (HERE/"actual_operator_022.out").read_bytes()
assert sha256(lines).hexdigest() == "5755391c981c2d755cc798c9ad06e2dc3b922e887b0fa74d385dc2233da67cf4"
text = lines.decode().splitlines()
ops = []
for title in ("U = pullback, y to x","V = U^-1 = pushforward, x to y"):
    i = text.index(title)+1
    ops.append(sp.Matrix([[int(x) for x in row.split()] for row in text[i:i+20]]))
U, V = ops
I = sp.eye(20)
deg = sp.Matrix([3,1,1,1,1,1,1,1])
G = deg*deg.T-sp.diag(1,-1,-1,-1,-1,-1,-1,-1)
Ginv = G.inv()
assert U*V == I == V*U and G.det() == 1


def check_moments():
    p, r, s = sp.symbols("P R S")
    b = p+r+s
    disc = p*s-r**2
    for name, op in zip(("U","V"),ops):
        ell = p*op[0,:]+2*r*op[1,:]+s*op[2,:]
        mass = ell[19]
        assert sp.expand(mass-24*b) == 0
        numerators = [-Ginv*ell[0,j:j+8].T for j in (3,11)]
        desired = 335*b**2+3*disc
        identities = [(0,0,2*ell[0],2),(0,1,ell[1],-1),(1,1,2*ell[2],2)]
        for i, j, coeff, sign in identities:
            residue = sp.Poly(mass*coeff - (numerators[i].T*G*numerators[j])[0] - sign*desired,p,r,s)
            assert residue.is_zero
        norms = [[(op[i,j:j+8]*Ginv*op[i,j:j+8].T)[0] for j in (3,11)] for i in range(3)]
        assert max(sum(norms,[])) < 900
        print(name,"mass 24(P+R+S), 3 identities in all six quadratic coefficients, squared norms",norms)
    beta6 = sp.Matrix([[1,-4,-5,6,7,7,7,0,0,0,0,9,4,4,4,0,0,0,0,0]])
    trace = I[0,:]+I[2,:]
    assert beta6*(U-I)==6*trace
    beta_slots = sp.Matrix.vstack(beta6[:,3:11],beta6[:,11:19])
    assert beta_slots.rank()==2
    print("beta translation slot minor",beta_slots[:,[0,1]].det())


def congruence():
    P = sp.Matrix.hstack(I[:,4]+I[:,5]+I[:,6], I[:,7]+I[:,8],
                         I[:,12]+I[:,13]+I[:,14], I[:,15]+I[:,16], I[:,19])
    reduce3 = lambda mat: mat.applyfunc(lambda v:v%3)
    induced = []
    for name, op in zip(("U","V"),ops):
        h = reduce3((op*P)[[4,7,12,15,19],:])
        assert reduce3(op*P-P*h) == sp.zeros(20,5)
        assert all(x%4 == 0 for x in op*I[:,19]+I[:,19])
        induced.append(h)
        print(name,"on the 5-dimensional F3-space",h.tolist())
    assert reduce3(induced[0]*induced[1])==sp.eye(5)
    # Invertible 8-by-8 G and the two independent height vectors give all four bottom shears.
    HH=[induced[0],sp.eye(5)[[2,3,0,1,4],:],sp.diag(-1,-1,1,1,1)]
    v=sp.eye(5)
    v[2,0]=v[3,1]=1
    HH.append(v)
    for j in range(4):
        v=sp.eye(5); v[4,j]=1
        HH.append(v)
    F=(0,0,0,0,1)
    seen={F}; todo=deque([F])
    while todo:
        x=sp.Matrix(todo.popleft())
        for mat in HH:
            y=tuple(int(z%3) for z in mat*x)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    assert seen==set(product(range(3),repeat=5))-{(0,)*5}
    print("Exact reduction mod 3 of the G-orbit of F:",len(seen),"of 243 residue vectors")


def conics():
    e = [sp.eye(8)[:,i] for i in range(8)]
    h1 = e[1]+e[2]-e[3]-e[4]
    h2 = e[1]+e[2]-e[3]-e[5]
    z=[h1/2,h2/2]
    assert [(h1.T*G*h1)[0],(h1.T*G*h2)[0],(h2.T*G*h2)[0]] == [4,3,4]
    n=sp.symbols("n",integer=True)
    Q=sp.Matrix([[32*n*n,8*n],[8*n,32*n*n]])
    lam=[sum((Q[i,j]*z[j] for j in range(2)),sp.zeros(8,1)) for i in range(2)]
    sq=sum(Q[i,j]*(z[i].T*G*z[j])[0] for i,j in product(range(2),repeat=2))/2
    d=1+6*n
    assert sp.expand(d-sq)==1-32*n*n
    D=sp.Matrix([Q[0,0],Q[0,1],Q[1,1],*lam[0],*lam[1],d])
    assert all(sp.Poly(v,n).get_domain().is_ZZ for v in D)
    assert D.subs(n,0)==I[:,19]
    assert Q.det()==1024*n**4-64*n**2
    for residue in (0,1,2):
        v=D.subs(n,residue)
        assert all((w-i)%3==0 for w,i in zip(v,I[:,19])) == (residue==0)
        assert all(w%3==0 for w in v[:3,0]) == (residue==0)
    c=sp.Rational(335,576)
    margin=48*(1-32*n*n+c*(64*n*n-8*n))-64*n*n
    assert sp.expand(margin-(34+(n-1)*(560*n-110))/3)==0
    print("Conic heights 4,3,4; d_n=1+6n; centered constant 1-32n^2.",
          "The determinant is 1024n^4-64n^2.")
    print("Universal complete-block trace margin for |n|>=1: [34+(|n|-1)(560|n|-110)]/3.")
    print("F_n fails the full-word old-fiber congruence for n=1,2 modulo 3.")


if __name__ == "__main__":
    check_moments()
    congruence()
    conics()
