"""Direct and inverse checks for the formulas added to the study text."""
import sympy as S
x,y=S.symbols('x y',real=True)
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

a=S.symbols("a",positive=True)
check('47 parallel circles',a*a-((1-a)**2+1),2*(a-1))
check('47 polar area cutoff',S.integrate(S.sinh(t),(t,0,r)),S.cosh(r)-1)
rho,th=S.symbols('rho theta',positive=True)
h=S.sinh(rho)
H=S.Matrix([h*S.cos(th), h*S.sin(th), S.cosh(rho)])
metric=S.diag(1,1,-1)
dot=lambda u,v:(u.T*metric*v)[0,0]
check("48 upper sheet",dot(H,H),-1)
for j,u in enumerate((rho,th)):
    for k,v in enumerate((rho,th)):
        check(f"48 metric {j}{k}",dot(H.diff(u),H.diff(v)),(1,h*h)[j] if j==k else 0)
check("48 curvature",-h.diff(rho,2)/h,-1)
q=x*x+y*y
W=S.Matrix([2*x,2*y,1+q])/(1-q)
check("48 inverse sheet",dot(W,W),-1)
for j,u in enumerate((x,y)):
    check(f"48 forward after inverse {j}",W[j]/(1+W[2]),u)
    for k,v in enumerate((x,y)):
        check(f"48 conformal pullback {j}{k}",dot(W.diff(u),W.diff(v)),4/(1-q)**2 if j==k else 0)
for j in range(3):
    rad=(t-1)/(1+t)
    num=(2*x/(1+t),2*y/(1+t),1+rad)[j]
    check(f'48 inverse after forward {j}',num/(1-rad),(x,y,t)[j])
s,c0=S.sin(t),S.cos(t)
p=S.Matrix([c0,s,0])
v=p.diff(t)
P=S.eye(3)-p*p.T
check("49 ambient derivative",v.diff(t).dot(p),-1)
check("49 tangent derivative",(P*v.diff(t)).norm()**2,0)
check("49 projection idempotent",(P*P-P).applyfunc(S.simplify).norm()**2,0)
check("50 polar rotating basis",p.diff(t).dot(v),1)
rot=S.Matrix([[c0,-s],[s,c0]])
J=S.Matrix([[0,-1],[1,0]])
for j,z in enumerate(rot.T.diff(t)+J*rot.T):
    check(f"50 parallel polar coordinates {j}",z,0)
for j,z in enumerate(rot*rot.T-S.eye(2)):
    check(f"51 inverse and isometry {j}",z,0)
check("51 vertical unit speed",S.exp(t).diff(t)/S.exp(t),1)
check("51 vertical parallel velocity",S.exp(t).diff(t,2)-S.exp(t).diff(t)**2/S.exp(t),0)
E=S.eye(3)
u,v,w=[E[:,j] for j in range(3)]
# Rotation in span(f,g) by pi/2
def transport(f,g):
    return E-f*f.T-g*g.T+g*f.T-f*g.T
M=transport(w,u)*transport(v,w)*transport(u,v)
check("52 first endpoint",(transport(u,v)*v+u).norm(),0)
check("52 third endpoint",(M*v-w).norm(),0)
check("52 quarter turn",v.dot(M*v),0)
check("52 reverse loop",(M.T*M-E).norm(),0)
check("52 signed area of spherical octant",S.integrate(S.sin(th),(th,0,S.pi/2))*S.pi/2,S.pi/2)
check("52 angular curvature",-S.cos(th).diff(th)/S.sin(th),1)
