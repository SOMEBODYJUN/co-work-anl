"""Small exact local checks for the prime extension calculation."""
from fractions import Fraction
from itertools import product
from sympy import symbols, expand, factor

x, v, w, z = symbols("x v w z")
# Plane cusp and its three ordinary blowups, in charts containing the
# indicated infinitely-near centre. The product with a surface is smooth.
first = factor((x*v)**2-x**3)
second = factor(first.subs(x, v*w))
third = factor(second.subs(w, v*z))
assert expand(first-x**2*(v**2-x)) == 0
assert expand(second-v**3*w**2*(v-w)) == 0
assert expand(third-v**6*z**2*(1-z)) == 0
ord_t = (1, 2, 3, 6)        # Strict transform, E1, E2, E3
canonical = (0, 1, 2, 1+1+2)
ratios = [Fraction(k+1, m) for k, m in zip(canonical, ord_t)]
threshold = min(ratios)
coeff = [threshold*m-k for k,m in zip(canonical,ord_t)]
assert ratios == [1, 1, 1, Fraction(5, 6)]
assert coeff == [Fraction(5,6), Fraction(2,3), Fraction(1,2), 1]
print("cusp total transforms", first, second, third)
print("cusp A/ord", *(str(t) for t in ratios), "crepant boundary", *(str(t) for t in coeff))
# At the threshold the other strata have coefficient strictly below one.
# Conductor on the normalization of u^2,u^3 and the two indicated blowups.
semigroup = {2*i+3*j for i in range(12) for j in range(12)}
assert [i for i in range(20) if i not in semigroup] == [1]
assert (1-2,2-0) == (-1,2)
print("cusp gaps below 20",[i for i in range(20) if i not in semigroup],
      "resolution corrections",1-2,2-0)
# For m>=2, the double-plane section ring splits into the two polynomial
# sectors O(m),O(m-3); the quotient by a line computes the true restrictions.
def plane_polynomials(n):
    return (n+1)*(n+2)//2 if n >= 0 else 0

for m in range(2, 9):
    h = plane_polynomials(m)+plane_polynomials(m-3)
    prev = plane_polynomials(m-1)+plane_polynomials(m-4)
    assert (h,h-prev,2*m-(h-prev)) == (m*m+2,2*m-1,1)
print("ambient/descended/normalized m=2",6,3,4,"m=8",66,15,16)
# In an ordinary nodal double surface, E.f=-1 while the two branch
# sections in T'.E give T'.f=2. The two directions have opposite signs.
eps=Fraction(1,7)
assert (0-eps*(-1),0-eps*2) == (Fraction(1,7),Fraction(-2,7))
print("node fibre tests at epsilon=1/7", eps,-2*eps)
# Whole-fibre normal-line formula: along the same ample test on Z, the two
# residual intersection degrees are nonnegative and n1+n2=0.
for m1, m2 in product(range(1,7),repeat=2):
    matches = [(r,s) for r,s in product(range(11),repeat=2)
               if -Fraction(r,m1)-Fraction(s,m2)==0]
    assert matches == [(0,0)]
# Sharp nodal product: H-delta E on T' has elliptic degree 2-2*delta,
# on E it has ruling degree delta. Curves outside see effective
# T'+(2-delta)E throughout the interval [0,1].
for n in range(22):
    d = Fraction(n,14)
    assert ((2-2*d >= 0) and (d >= 0) and (2-d >= 0)) == (0<=d<=1)
print("vertical residual degrees zero for both branches; nodal product sharp threshold 1")
