#!/usr/bin/env python3
"""Native dual-relaxed Bregman PPA, static triangular graph, 90 digits."""
from pathlib import Path
import json, mpmath as mp
mp.mp.dps=90
M=mp.mpf
b=M('.2');lam=M(1);alpha=M(3);r=1-alpha*lam/(1+lam);delta=M('.2')
def dot(x,y):return sum(a*c for a,c in zip(x,y))
def invquartic(q):
 s=mp.sqrt(dot(q,q))
 if not s:return [M(0)]*len(q)
 t=2/mp.sqrt(3)*mp.sinh(mp.asinh(3*mp.sqrt(3)*s/2)/3)
 return [t*a/s for a in q]
def hc(q):x=invquartic(q);return dot(q,x)-dot(x,x)**2/4-dot(x,x)/2
models={};identities=[]
for name in ['Burg','quartic']:
 if name=='Burg':
  # Static domain |p1+1|<=.2, c=p2-b p1 in [-1.2,-.9].
  q=[M('-.85'),M('-1.1')+b*M('-.85')]
  def inv(p):return [-1/z for z in p]
  def grad(x):return [-1/z for z in x]
  def op(x):a=1-1/x[0];return [a,b*a]
  def Q(p):return -p[0]-1-mp.log(-p[0])
  def D(a,x):return sum(u/z-1-mp.log(u/z) for u,z in zip(a,x))
  qfactor=r*r*((1+delta)/(1-delta))**2
  tangent_min=M(1)/(M('1.2')+b*M('1.2'))
  normal_max=M(1)/(1-delta)
  tangent_max=M(1)/(M('.9')+b*M('.8'))
  kappa=b*b*tangent_min**2/(normal_max**2+b*b*tangent_max**2)
 else:
  # Static box |p1|<=.2, c=p2-b p1 in [1,1.2].
  q=[M('.2'),M('1.1')+b*M('.2')]
  inv=invquartic
  def grad(x):return [(1+dot(x,x))*a for a in x]
  def op(x):a=grad(x)[0];return [a,b*a]
  def Q(p):return hc(p)-hc([M(0),p[1]])
  def D(a,x):return dot(a,a)**2/4+dot(a,a)/2-dot(x,x)**2/4-dot(x,x)/2-dot(grad(x),[u-v for u,v in zip(a,x)])
  q2max=M('1.2')+b*delta
  rmax=mp.sqrt(dot(invquartic([delta,q2max]),invquartic([delta,q2max])))
  mstar=1/(1+3*rmax*rmax)
  qfactor=r*r/mstar
  zmax=invquartic([M(0),q2max])[1]
  kappa=b*b/((1+b*b)*(1+3*zmax*zmax))
 c=q[1]-b*q[0];ratios=[];row=[];q0=Q(q)
 for i in range(25):
  x=inv(q)
  if name=='Burg':qy1=(q[0]-lam)/(1+lam);qy=[qy1,q[1]-lam*b*(1+qy1)]
  else:qy1=q[0]/(1+lam);qy=[qy1,q[1]-lam*b*qy1]
  y=inv(qy);w=op(y)
  identities.extend(abs(q[j]-qy[j]-lam*w[j]) for j in [0,1])
  qp=[q[j]-alpha*lam*w[j] for j in [0,1]]
  identities.append(abs(qp[1]-b*qp[0]-c))
  if name=='Burg':
   assert all(a<0 for a in qp);assert abs(qp[0]+1)<=delta
   z=lambda p:p[0]+1
  else:
   assert abs(qp[0])<=delta;z=lambda p:p[0]
  identities.append(abs(z(qp)-r*z(q)))
  ratio=Q(qp)/Q(q);assert ratio<qfactor
  ratios.append(ratio)
  if i in [0,1,4,9,24]:row.append({'iteration':i+1,'distance_ratio_from_initial':mp.nstr(Q(qp)/q0,16)})
  q=qp
 assert qfactor<1 and kappa>0
 models[name]={'lambda':str(lam),'alpha':str(alpha),'dual_normal_factor':str(r),'static_distance_factor_upper_bound':mp.nstr(qfactor,16),'static_profile_kappa_lower_bound':mp.nstr(kappa,16),'max_observed_one_step_distance_ratio':mp.nstr(max(ratios),16),'trajectory':row,'scope':'native Bregman PPA graph; local invariant box; triangular dual model; no worldwide novelty claim'}
err=max(identities);assert err<M('1e-70')
models['max_resolvent_identity_error']=mp.nstr(err,8)
p=Path(__file__).with_name('models_results.json');p.write_text(json.dumps(models,indent=2)+'\n');print(json.dumps(models,indent=2));print('ALL ASSERTIONS PASSED')
