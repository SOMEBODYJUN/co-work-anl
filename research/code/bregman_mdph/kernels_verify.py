#!/usr/bin/env python3
"""Deterministic 90-digit algebra checks of B/R profiles; not universal proofs."""
from pathlib import Path
import json, random
import mpmath as mp
import sympy as sp
mp.mp.dps=90
M=mp.mpf

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b,t=1): return [x+t*y for x,y in zip(a,b)]
def norm(a): return mp.sqrt(dot(a,a))
def quartic_inv(q):
    s=norm(q)
    if s==0:return [M(0)]*len(q)
    # Positive cubic root, evaluated without cancellation.
    r=2/mp.sqrt(3)*mp.sinh(mp.asinh(3*mp.sqrt(3)*s/2)/3)
    return [r*x/s for x in q]
class Kernel:
    def __init__(self,name,h,grad,inv): self.name,self.h,self.grad,self.inv=name,h,grad,inv
    def D(self,a,b):return self.h(a)-self.h(b)-dot(self.grad(b),add(a,b,-1))
kernels=[
 Kernel('Shannon-orthant',lambda x:sum(t*mp.log(t)-t for t in x),lambda x:[mp.log(t) for t in x],lambda p:[mp.exp(t) for t in p]),
 Kernel('Burg',lambda x:-sum(mp.log(t) for t in x),lambda x:[-1/t for t in x],lambda p:[-1/t for t in p]),
 Kernel('quartic-radial',lambda x:dot(x,x)**2/4+dot(x,x)/2,lambda x:[(1+dot(x,x))*t for t in x],quartic_inv)]
y=[M('1.2'),M('.7')];eta=[M('.12'),M('-.16')];v=[M('.09'),M('-.08')]
S=[[M('.6'),M('1.3')],[M('1.5'),M('.4')],[M('.9'),M('.9')]]
rng=random.Random(20261229)
res={};largest=M(0)
for k in kernels:
    D=k.D;p=k.grad(y)
    def x(t): return k.inv(add(p,eta,t))
    def B(t): return min(D(z,x(t)) for z in S)-D(y,x(t))
    def BA(t): return min(D(z,y)-t*dot(eta,add(z,y,-1)) for z in S)
    def R(t):
        a=add(y,v,t)
        return min(D(a,z) for z in S)-D(a,y)
    def RA(t):return min(D(y,z)-t*dot(add(k.grad(z),p,-1),v) for z in S)
    errs=[];slopes=[];conc=[]
    for i in range(101):
        t=M(i)/100
        errs.extend([abs(B(t)-BA(t)),abs(R(t)-RA(t)),norm(add(k.grad(x(t)),add(p,eta,t),-1))])
    for i in range(100):
        a=M(rng.randrange(1001))/1000;b=M(rng.randrange(1001))/1000;theta=M(rng.randrange(1001))/1000;t=theta*a+(1-theta)*b
        conc.extend([B(t)-theta*B(a)-(1-theta)*B(b),R(t)-theta*R(a)-(1-theta)*R(b)])
    t=M('.73');px=min(S,key=lambda z:D(z,x(t)));py=min(S,key=lambda z:D(z,y))
    slope=-dot(eta,add(px,y,-1));Delta=D(px,y)-D(py,y)
    drift=B(0)-B(t)+t*slope+Delta # exact identity B(0)=B(t)-t B'_-(t)-Delta for unique anchor
    errs.append(abs(drift))
    singleton=S[0]
    def BS(t):return D(singleton,x(t))-D(y,x(t))
    def RS(t):return D(add(y,v,t),singleton)-D(add(y,v,t),y)
    singleton_second=max(abs(mp.diff(BS,M('.37'),2)),abs(mp.diff(RS,M('.37'),2)))
    errs.append(singleton_second)
    # Legendre twin D_h(a,b)=D_h*(grad h(b),grad h(a)) via conjugate evaluation.
    def hc(q):z=k.inv(q);return dot(q,z)-k.h(z)
    def Dc(a,b):return hc(a)-hc(b)-dot(k.inv(b),add(a,b,-1))
    for z in S:errs.append(abs(D(y,z)-Dc(k.grad(z),p)))
    e=max(errs);largest=max(largest,e)
    assert e<M('1e-70'),(k.name,e)
    assert min(conc)>-M('1e-70'),(k.name,min(conc))
    res[k.name]={'identity_max_abs_error':mp.nstr(e,8),'random_Jensen_min_surplus':mp.nstr(min(conc),8),'singleton_second_derivative_max_abs':mp.nstr(singleton_second,8),'finite_set_drift_gap_at_0.73':mp.nstr(Delta,14),'test_points':101,'Jensen_pairs':100}
# Reproduce the user's false primal-line proposal exactly.
t=sp.symbols('t',real=True);u=1+t
bad_entropy=-sp.log(u)+2*sp.log(2)-1
bad_burg=-sp.log(2)+1/u
res['primal_line_counterexamples']={'Shannon_second_at_half':str(sp.diff(bad_entropy,t,2).subs(t,sp.Rational(1,2))),'Burg_second_at_half':str(sp.diff(bad_burg,t,2).subs(t,sp.Rational(1,2)))}
# Shannon simplex, relative affine Legendre coordinates. S fixes first mass to c.
y=[M('.2'),M('.3'),M('.5')];eta=[M('.1'),M('-.2'),M('.25')];c=M('.4')
def soft(t):
    q=[mp.log(z)+t*a for z,a in zip(y,eta)];z=[mp.exp(a) for a in q];return [a/sum(z) for a in z]
def KL(a,b):return sum(x*mp.log(x/z) for x,z in zip(a,b))
def proj(a):return [c]+[(1-c)*a[i]/(1-a[0]) for i in [1,2]]
p0=proj(y)
def simpB(t):z=soft(t);return KL(proj(z),z)-KL(y,z)
def g(t):return KL(y,soft(t))
def conc_curv(t):
    z=soft(t);return (1-c)*z[1]*z[2]/(1-z[0])**2*(eta[1]-eta[2])**2
es=[]
for i in range(31):
    tau=M(i)/30;xt=soft(tau);pt=proj(xt)
    es.append(abs(simpB(tau)-(KL(pt,y)-tau*dot(eta,add(pt,y,-1)))))
    es.append(abs(mp.diff(simpB,tau,2)+conc_curv(tau)))
assert max(es)<M('1e-70')
largest=max(largest,max(es))
pt=proj(soft(1));gap=KL(pt,y)-KL(p0,y)
res['Shannon-simplex']={'identity_max_abs_error':mp.nstr(max(es),8),'drift_gap':mp.nstr(gap,14),'minus_B_second_at_zero':mp.nstr(conc_curv(0),14),'g_second_at_zero':mp.nstr(mp.diff(g,0,2),14),'pointwise_curvature_ratio_at_zero':mp.nstr(conc_curv(0)/mp.diff(g,0,2),14),'caveat':'profile geometry test; not a theorem for MWU/OMWU dynamics'}
# Convex S with Burg kernel: S={1} x (0,infty), P(x)=(1,x2).
k=kernels[1];y=[M('1.2'),M('.8')];eta=[M('.1'),M('-.2')];p=k.grad(y)
def bx(t):return k.inv(add(p,eta,t))
def bp(t):return [M(1),bx(t)[1]]
def burgB(t):return k.D(bp(t),bx(t))-k.D(y,bx(t))
es=[]
for i in range(31):
    tau=M(i)/30;es.append(abs(mp.diff(burgB,tau,2)+eta[1]**2*bx(tau)[1]**2))
assert max(es)<M('1e-70')
largest=max(largest,max(es))
res['Burg-convex-manifold']={'identity_max_abs_error':mp.nstr(max(es),8),'minus_B_second_at_zero':mp.nstr(eta[1]**2*y[1]**2,14),'pointwise_curvature_ratio_at_zero':mp.nstr(eta[1]**2*y[1]**2/sum(a*a*z*z for a,z in zip(eta,y)),14),'positive_dual_domain_right_endpoint':mp.nstr(-p[0]/eta[0],14)}
# Quartic radial kernel and genuinely curved NONCONVEX circle.
k=kernels[2];y=[M('1.2'),M('.4')];eta=[M('.4'),M('1')];p=k.grad(y);radius=M(1)
def xx(t):return k.inv(add(p,eta,t))
def pp(t):q=add(p,eta,t);return [radius*z/norm(q) for z in q]
def QB(t):return k.D(pp(t),xx(t))-k.D(y,xx(t))
def cq(t):q=add(p,eta,t);return radius*(dot(eta,eta)*dot(q,q)-dot(q,eta)**2)/norm(q)**3
es=[]
for i in range(31):
    tau=M(i)/30;es.append(abs(mp.diff(QB,tau,2)+cq(tau)))
assert max(es)<M('1e-70')
largest=max(largest,max(es))
eta_normal=p[:]
def nrB(t):z=k.inv(add(p,eta_normal,t));q=[u/norm(z) for u in z];return k.D(q,z)-k.D(y,z)
normal_second=abs(mp.diff(nrB,M('.3'),2))
assert normal_second<M('1e-70')
res['quartic-curved-circle']={'identity_max_abs_error':mp.nstr(max(es),8),'minus_B_second_at_zero':mp.nstr(cq(0),14),'drift_gap_at_one':mp.nstr(k.D(pp(1),y)-k.D(pp(0),y),14),'normal_direction_second_derivative_abs':mp.nstr(normal_second,8),'caveat':'nonzero curvature is directional; circle alone supplies no positive uniform coefficient'}
# Bregman is not a metric: sqrt(2 D_h) violates triangle, and no normalized
# quadratic ray model is valid for every kernel.
k=kernels[1];a=[M(10)];b=[M(1)];c=[M('.1')]
assert mp.sqrt(k.D(a,c))>mp.sqrt(k.D(a,b))+mp.sqrt(k.D(b,c))
res['Burg-metric-counterexample']={'sqrt_D_10_0.1':mp.nstr(mp.sqrt(k.D(a,c)),14),'sum_sqrt_D_via_1':mp.nstr(mp.sqrt(k.D(a,b))+mp.sqrt(k.D(b,c)),14)}
# Burg dual overrelaxation can leave dom h* even for F(y)=1-1/y.
lamb=M(1);alpha=M('2.5');x=M('.1');y=(1+lamb)*x/(1+lamb*x);w=1-1/y;pplus=-1/x-alpha*lamb*w
assert pplus>0
res['Burg-overrelaxation-domain-failure']={'lambda':str(lamb),'alpha':str(alpha),'x':str(x),'y':mp.nstr(y,15),'next_dual':mp.nstr(pplus,15),'dual_domain':'(-infinity,0)','admissible':False}
res['overall_max_identity_abs_error']=mp.nstr(largest,8)
out=Path(__file__).with_name('kernels_results.json');out.write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(res,indent=2,ensure_ascii=False));print('ALL ASSERTIONS PASSED')
