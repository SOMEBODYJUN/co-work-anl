"""教材中的一般推导见 study-notes.md。此处仅作符号回代与有限反例。"""
import sympy as S
from pathlib import Path
import hashlib
for line in Path('crops.tsv').read_text().splitlines():
    fields=line.split('\t')
    assert hashlib.sha256(Path(fields[0]).read_bytes()).hexdigest()==fields[-1]
print('crop digests verified',len(Path('crops.tsv').read_text().splitlines()))
# 31–32 取 e_1=(1,u), e_2=(0,1) 是 r=(u,u²/2+v) 的坐标导数。
u,v=S.symbols('u v',real=True)
r=S.Matrix([u,u*u/2+v])
coords=[u,v]
E=r.jacobian(coords)
G=E.T*E
A=lambda k,i,j:E[:,k].dot(E[:,i].diff(coords[j]))
for k in range(2):
    for i in range(2):
        for j in range(2):
            value=(G[i,k].diff(coords[j])+G[j,k].diff(coords[i])-G[i,j].diff(coords[k]))/2
            assert value==A(k,i,j)
a=S.Matrix([A(k,0,0) for k in range(2)])
rotated=S.Matrix([A(0,0,k) for k in range(2)])
assert (E*G.inv()*a-E[:,0].diff(u)).applyfunc(S.simplify)==S.zeros(2,1)
assert (E*G.inv()*rotated-E[:,0].diff(u)).subs(u,0)!=S.zeros(2,1)
print('Gram',G,'A_k11',a.T,'A_11k',rotated.T,'C =',S.simplify(G.inv()*a).T)
# 32 直接选余项的边界问题
x=S.Symbol('x')
h=S.Integer(1)
eta=x**2*(1-x)**2
assert h.subs(x,0)!=0 and eta.subs(x,0)==eta.subs(x,1)==0
assert S.integrate(h*eta,(x,0,1))==S.Rational(1,30)
print('endpoint H=1, allowed eta=x^2(1-x)^2, integral=',S.integrate(h*eta,(x,0,1)))
# 33–36
G=S.Matrix([[2,1],[1,3]])
B=S.Matrix([[3,1],[1,2]])
L=G.inv()*B
R=B*G.inv()
D=L*G.inv()
assert L!=R and L.T==R and G*D*G==B and G*L==R*G==B
print('G=',G,'B=',B,'left=',L,'right=',R,'double=',D)
q1,q2=B[:,0],B[:,1]
P1,P2=L[:,0],L[:,1]
mixed=P2*q1.T-P1*q2.T # β=1,γ=2
lower=G*mixed
assert mixed[0,0]!=0 and lower[0,0]==0 and lower.T==-lower
assert lower[0,1]==-B.det() and -lower[0,1]/G.det()==L.det()
assert P2.dot(q1)==P1.dot(q2)
print('R_12 mixed=',mixed,'G times it=',lower,'R_1212=',lower[0,1],'det(G^-1 B)=',L.det())
# 34 极小图形
X,Y,p,q,t=S.symbols('X Y p q t',real=True)
W=S.sqrt(1+X**2+Y**2)
div=S.diff(X/W,X)*p+S.diff(X/W,Y)*q+S.diff(Y/W,X)*q+S.diff(Y/W,Y)*t
numer=(1+Y**2)*p-2*X*Y*q+(1+X**2)*t
assert S.simplify(W**3*div-numer)==0
wrong=(1+Y)**2*X-2*X*Y*q+(1+X**2)*q
atplane={X:1,Y:0,p:0,q:0,t:0}
assert wrong.subs(atplane)==1 and numer.subs(atplane)==0
print('plane u=x, original numerator=',wrong.subs(atplane),'corrected=',numer.subs(atplane))
# 36 平面极坐标
t=S.symbols('t',real=True)
radius=S.sqrt(1+t*t)
angle=S.atan(t)
assert S.simplify(radius.diff(t,2)-radius*angle.diff(t)**2)==0
assert S.simplify(angle.diff(t,2)+2*radius.diff(t)/radius*angle.diff(t))==0
assert radius.diff(t,2).subs(t,0)==1
print('Cartesian (1,t), polar radial second derivative at 0=',radius.diff(t,2).subs(t,0))
# 37 空间与力
m1,m2,a=2,3,5
assert S.Rational(a*m1,m1)==S.Rational(a*m2,m2)
assert S.Rational(a,m1)!=S.Rational(a,m2)
metric=S.diag(-1,1,1,1)
world=S.Matrix([5,3,4,0])
assert (world.T*metric*world)[0]==0
assert S.sqrt(sum(z*z for z in world[1:]))/world[0]==1
print('null vector=',world.T,'interval=',(world.T*metric*world)[0],'speed=1')
# 37 取可逆基解矩阵 U 验证不交换例和反例。
s=S.symbols('s',real=True)
U=S.Matrix([[1+t*s,t],[s,1]])
A=U.diff(t)*U.inv()
B=U.diff(s)*U.inv()
assert A*B!=B*A
compat=lambda A,B:(A.diff(s)-B.diff(t)+A*B-B*A).applyfunc(S.simplify)
assert compat(A,B)==S.zeros(2)
assert U.diff(t)==(A*U).applyfunc(S.simplify) and U.diff(s)==(B*U).applyfunc(S.simplify)
A0=S.diag(s,0)
B0=S.zeros(2)
Y=S.Matrix([0,1])
assert A0*Y==B0*Y==S.zeros(2,1) and compat(A0,B0)!=S.zeros(2)
print('fundamental U=',U,'compat=',compat(A,B),'counterexample with Y=(0,1) gives',compat(A0,B0))
