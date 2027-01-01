"""Direct and inverse checks for the formulas added to the study text."""
import sympy as S
x,y=symbols=S.symbols('x y',real=True)
t,c,k,r=S.symbols('t c k r',positive=True)
i=S.I
def check(name,lhs,rhs):
    err=S.trigsimp(S.simplify(lhs-rhs))
    if err!=0: err=S.simplify(err.rewrite(S.exp))
    assert err==0,(name,err)
    print(name,' | ',lhs,' = ',rhs)
L=2*S.pi*r-S.pi*k*r**3/3
A=S.integrate(L,(r,0,r))
check("45 area to length",A.diff(r),L)
check("45 recover curvature",12*(S.pi*r**2-A)/(S.pi*r**4),k)
check("45 tractrix",S.diff(S.sech(t),t)**2+S.diff(t-S.tanh(t),t)**2,S.tanh(t)**2)
X=S.tanh(t)/c
Y=S.sech(t)/c
check("46 circle",X**2+Y**2,c**-2)
check("46 geodesic 1",X.diff(t,2)-2*X.diff(t)*Y.diff(t)/Y,0)
check("46 geodesic 2",Y.diff(t,2)+(X.diff(t)**2-Y.diff(t)**2)/Y,0)
check("46 ds^2",(1/t)**2,1/t**2)
for e in [1/t,1/t**2]:
    print('46 cutoff integral',e,S.integrate(e,(t,r,1)))
F=lambda z:(z-i)/(z+i)
G=lambda w:i*(1+w)/(1-w)
z=x+i*y
check("46 Cayley inverse",G(F(z)),z)
check("46 Cayley forward",F(G(z)),z)
sq=lambda a:a*S.conjugate(a)
check("46 metric pullback",4*sq(F(z).diff(x))/(1-sq(F(z)))**2,1/y**2)
check("46 boundary 0",F(0),-1)
check("46 interior i",F(i),0)
check("46 boundary i infinity",S.limit(F(i*t),t,S.oo),1)
