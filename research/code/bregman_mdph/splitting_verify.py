#!/usr/bin/env python3
"""Independent checks of native convex BDRS S6 and a tilted TP counterexample."""
import mpmath as mp
mp.mp.dps=100
M=mp.mpf
errs=[]
def dot(a,b):return mp.fdot(a,b)
def KL(a,b):return sum(x*mp.log(x/y) for x,y in zip(a,b) if x)
def soft(q):
 e=[mp.exp(x) for x in q];return [x/sum(e) for x in e]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def close(a,b):
 errs.append(abs(a-b));assert errs[-1]<M('1e-80'),(a,b)
a=list(map(M,['.2','-.1','.3']));b=list(map(M,['.1','.4','.5']));G=M('.5');sigma=M(1)
z=list(map(M,['.2','.3','.5']));E0=-mp.log(z[0]+z[1]);sumg=M(0);sumg2=M(0);paid=M(0);mingap=mp.inf
for k in range(1,26):
 gamma=1/mp.sqrt(k);qz=[mp.log(x) for x in z]
 p=soft([x-gamma*v for x,v in zip(qz,b)])
 qq=soft([2*mp.log(v)-u-gamma*w for v,u,w in zip(p,qz,a)])
 zp=soft([u+mp.log(v)-mp.log(w) for u,v,w in zip(qz,qq,p)])
 target=soft([x-gamma*(u+v) for x,u,v in zip(qz,a,b)])
 for x,y in zip(zp,target):close(x,y)
 anchor=[z[0]/(z[0]+z[1]),z[1]/(z[0]+z[1]),M(0)]
 E=-mp.log(z[0]+z[1]);Ep=-mp.log(zp[0]+zp[1]);Gamma=KL(anchor,zp)-Ep
 assert Gamma>-M('1e-80')
 lhs=Ep-E+Gamma+KL(zp,z)
 rhs=-gamma*dot([x+y for x,y in zip(a,b)],sub(zp,anchor));close(lhs,rhs)
 gap=dot([x+y for x,y in zip(a,b)],zp)-M('.3')
 assert lhs<=-gamma*gap+4*gamma**2*G**2/sigma+M('1e-80')
 paid+=Gamma+KL(zp,z);sumg+=gamma;sumg2+=gamma**2;mingap=min(mingap,gap)
 assert mingap<=(E0+4*G**2/sigma*sumg2-paid)/sumg+M('1e-80')
 z=zp
print('BDRS exact dual update and S6: 25 steps passed; best objective gap',mp.nstr(mingap,16))
# Tilted quartic: unique global minimizer positive, three stationary roots.
g=lambda x:(x*x-1)**2-x/8
grad=lambda x:4*x*(x*x-1)-M(1)/8
roots=sorted([mp.findroot(grad,M(s)) for s in ['-1','-.03','1']])
v=M('-.2');gamma=M(1)/8;s=v+gamma*grad(v)
close(s,M('-.119625'));close(v+gamma*grad(v),s)
dfix0=min(abs(s-r) for r in roots);dfix1=min(abs(v-r) for r in roots)
dopt0=abs(s-roots[-1]);dopt1=abs(v-roots[-1]);assert dfix1>dfix0 and dopt1>dopt0
assert g(v)<g(s)
print('tilted TP: s -> s_plus',mp.nstr(s,12),'->',mp.nstr(v,12))
print('distance to stationary set',mp.nstr(dfix0,16),'->',mp.nstr(dfix1,16))
print('distance to unique global minimizer',mp.nstr(dopt0,16),'->',mp.nstr(dopt1,16))
print('objective change',mp.nstr(g(v)-g(s),16))
print('equality checks',len(errs),'max abs error',mp.nstr(max(errs),10))
