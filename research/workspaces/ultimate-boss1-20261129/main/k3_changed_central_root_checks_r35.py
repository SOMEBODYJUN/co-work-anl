"""Main's independent algebra for I35; imports only Main's earlier hull tools.

Retain every original jet column, actual critical value, and unmodified seven
and twenty-two sections. Finite rank checks supplement the uniform pole proof.
"""
from collections import Counter
import json
import sympy as s
import k3_singular_hyperplane_root_checks_r28 as H
import k3_second_x5_root_checks_r34 as P

t=s.Symbol('t');B,X,N,u,v,z,Z=s.symbols('B X N u v z Z')
ONE=s.Integer(1)
coords=P.z

def cut(q,n):
 p=s.Poly(s.expand(q),t)
 return s.expand(sum(p.nth(j)*t**j for j in range(n)))
def coeff(q,n):return s.Poly(s.expand(q),t).nth(n)
def same(q,r=0):assert s.cancel(q-r)==0,s.factor(q-r)
def fields(hp):return dict(zip(coords,hp))
def compose_cut(q,var,val,n):
 p=s.Poly(q,var);out=s.Integer(0)
 for j in reversed(range(p.degree()+1)):
  out=cut(out*val+p.nth(j),n)
 return out

def setup():
 systems,dims=H.make_systems();products,lists=P.named_systems(systems)
 c={str(j)+k:s.Symbol('c'+str(j)+k) for j,ls in enumerate(lists,1) for k in ls}
 g={j:sum(c[str(j)+k]*products[k] for k in ls) for j,ls in enumerate(lists,1)}
 return dims,products,lists,c,g

def infinity(c,g):
 f=t**3*(2*B*N+3*X**3)/6*sum((t*t*B*X/6)**j for j in range(3))
 hp=[t*B,ONE,t*X,(t*B*f+3*t*t*X*X)/4,f,t*t*N,0]
 hp[-1]=3*hp[2]*hp[5]-2*hp[3]*hp[4]
 sub=fields(hp);zero={c[k]:0 for k in ['311','312','313','214','215']}
 actual={j:s.expand(q.subs(sub,simultaneous=True).subs(zero)) for j,q in g.items()}
 q=cut((hp[5]+hp[6])**2+t*(hp[5]+t*hp[0])**2+sum(t**j*actual[j] for j in g),8)
 assert all(coeff(q,k)==0 for k in range(4))
 S=s.expand(q/t**4);same(coeff(S,0),N*N)
 ell=(3*c['216']+c['225'])*X+c['315'];L=2*B+ell;AA=1+c['155']+6*X
 PP=9*c['2k']*X**4/16+c['314']*X**3/2
 M0=c['145']*X**3/2+3*c['235']*X**2/4+(3*c['316']+c['325'])*X
 M1=M0+B*(3*c['2k']*X/8+c['305']+c['314']/3)
 RR=c['144']*X**6/4-3*c['216']*X**5/4+9*c['333']*X**4/16+c['304']*B*X**3/2
 same(coeff(S,1),B*B+L*N+AA*N*N)
 same(coeff(S,2).subs(N,0),PP);same(s.diff(coeff(S,2),N).subs(N,0),M1)
 same(coeff(S,3).subs(N,0),RR)
 phi=-t*L/2+t*t*(AA*L-M1)/2
 same(compose_cut(s.diff(S,N),N,phi,3))
 critical=-compose_cut(S,N,phi,4)/t
 same(coeff(critical,0),-B*B);same(coeff(critical,1),L*L/4-PP)
 same(coeff(critical,2),-RR+M1*L/2-AA*L*L/4)
 axis=[0,ONE,t*X,3*t*t*X*X/4,t**3*X**3/2,t*t*N,3*t**3*X*N-3*t**5*X**5/4]
 ab,aa,ax,ay,af,ah,ass=axis
 aq=s.expand(((ah+ass)**2+t*ah*ah+sum(t**j*q.subs(fields(axis),simultaneous=True) for j,q in g.items())).subs(zero)/t**4)
 ap=s.Poly(aq,N);assert ap.degree()==2
 a0,p0,c0=[ap.nth(j) for j in [2,1,0]]
 degrees=[int(s.degree(q,t)) for q in [a0,p0,c0]];assert degrees==[5,7,9]
 same(a0.subs(t,0),1);assert max(2*degrees[1],degrees[0]+degrees[2])<=14
 zero1={c['315']:0,c['225']:-3*c['216'],c['2k']:0,c['314']:0}
 same((ell*ell/4-PP).subs(zero1))
 d2=coeff(critical,2).subs(B,0).subs(zero1)
 same(d2,-X**4*(c['144']*X*X/4-3*c['216']*X/4+9*c['333']/16))
 zero2={**zero1,c['144']:0,c['216']:0,c['225']:0,c['333']:0}
 ac=aq.subs(zero2);p=s.Poly(ac,N);a2,b2,c2=[p.nth(j) for j in [2,1,0]]
 assert coeff(b2,0)==coeff(b2,1)==0
 d3=-coeff(c2,4)+coeff(b2,2)**2/4
 same(d3,M0*M0/4-c['244']*X**6/4+3*c['316']*X**5/4)
 dz={c[k]:0 for k in c};ac,pc,cc=[q.subs(dz) for q in [a0,p0,c0]]
 same((pc*pc-4*ac*cc)/(4*t*ac),-9*t**6*X**10/(16*((1+3*t*X)**2+t)))
 return {'all33_first_critical_layers':True,'exact_axis_degrees':degrees,'critical_numerator_degree_bound':14,
         'first_three_axis_identities':True,'reducible_control_only':True,'uniform_B_hessian_at_t0':-2}

def exterior(c,g,products,lists):
 hp=[0,0,0,v,u,z-1,ONE];hp[2]=4*(z-1)*v-3*u*u;hp[1]=3*(z-1)*hp[2]-2*u*v;hp[0]=9*u*hp[2]-8*v*v
 assert all(s.expand(q)==0 for q in P.M.hull(hp))
 sub=fields(hp);gs={j:s.expand(q.subs(sub,simultaneous=True)) for j,q in g.items()}
 pp1=s.expand((z-1)**2+gs[1]);d1=pp1.subs(z,0)
 same(d1,c['144']*u*u+(c['146']-c['145'])*u+1+c['155']-c['156']+c['166'])
 d1zero={c['144']:0,c['146']:c['145'],c['156']:1+c['155']+c['166']}
 lam=c['145']*u+c['166']-1-c['155']
 same(pp1.subs(d1zero),z*(lam+(1+c['155'])*z))
 p2=s.expand(2*hp[0]*(z-1)+gs[2]);p20=p2.subs(z,0)
 pv=s.Poly(p20,v);assert pv.degree()==2;same(pv.nth(2),16)
 E,F=pv.nth(1),pv.nth(0);E0=E.subs({c['214']:0,c['215']:0});F0=F.subs({c['214']:0,c['215']:0})
 same(E0,12*c['216']+4*c['225']-c['235']+c['236']+(72-2*c['216']-9*c['2k']/2)*u)
 same(F0,(54-27*c['2k']/8)*u**3+(9*c['216']+3*c['225']+c['244'])*u*u+(c['246']-c['245'])*u+c['255']-c['256']+c['266'])
 same(E-E0,c['214']*(12*u-2*u*u)-c['215']*(12-2*u))
 same(F-F0,9*c['214']*u**3-9*c['215']*u*u)
 Delta=lam*lam-4*p20;sqrt=8*s.I*v-E/(4*s.I)
 same(Delta-sqrt*sqrt,lam*lam-4*F+E*E/16)
 assert s.degree(E,u)<=2 and s.degree(F,u)<=3
 central=[q.subs(z,0) for q in hp]
 lr=H.coefficient_matrix(central,(u,v))[0].rank()
 qr=H.coefficient_matrix([central[i]*central[j] for i,j in H.quad_pairs],(u,v))[0].rank();assert [lr,qr]==[6,16]
 m,n,k=s.symbols('m n k');b0=central[0]
 same(s.Poly(b0,v).nth(2),-8)
 bounds=[]
 for graph,cap in [(m*u+n,4),(k*u*u+m*u+n,6)]:
  values=[s.expand(products[key].subs(fields(central),simultaneous=True).subs(v,graph)) for key in lists[2]]
  bound=max(s.degree(q,u) for q in values if q!=0);assert bound<=cap
  bounds.append(int(bound))
 same(s.Poly(b0.subs(v,m*u+n),u).nth(3),-27)
 same(s.Poly(b0.subs(v,k*u*u+m*u+n),u).nth(4),-8*k*k)
 assert max(s.degree(q.subs(z,0),v) for q in [q.subs(sub,simultaneous=True) for q in [products[key] for key in lists[2]]])==2
 return hp,{'central_section_ranks':[lr,qr],'all38_exterior_coefficients':True,'fixed_v2':16,
            'all19_G3_graph_degree_bounds':bounds,'simple_graph_C_top':729,'quadratic_graph_C_top':'64*k^4',
            'square_test':str(s.factor(Delta-sqrt*sqrt))}

def sparse_orders(expressions,cutoff,variables):
 vectors=[];domain=s.QQ_I
 for q in expressions:
  p=s.Poly(cut(q,cutoff),t,*variables)
  vectors.append({m:domain.from_sympy(c) for m,c in p.terms() if c})
 pivots={}
 for shift in range(cutoff):
  for old in vectors:
   col={(m[0]+shift,*m[1:]):c for m,c in old.items() if m[0]+shift<cutoff}
   while col:
    lead=min(col);value=col[lead]
    if lead not in pivots:
     pivots[lead]={m:c/value for m,c in col.items()};break
    for m,c in pivots[lead].items():
     val=col.get(m,domain.zero)-value*c
     if val:col[m]=val
     else:col.pop(m,None)
 counts=Counter(m[0] for m in pivots);assert counts[cutoff-1]==len(expressions)
 ans=[];prev=0
 for j in range(cutoff):
  assert counts[j]>=prev;ans.extend([j]*(counts[j]-prev));prev=counts[j]
 assert len(ans)==len(expressions) and sum(ans)==cutoff*len(expressions)-len(pivots)
 return ans

def paired_maps(hp):
 pairs=[q for q in P.PAIRS if q not in [(2,2),(2,3),(2,4),(3,4),(2,6),(6,6)]];assert len(pairs)==22
 out=[]
 for branch in ['nonsplit','plus','minus']:
  if branch=='nonsplit':
   zz=t*Z;lim=2;mult=1;variables=(u,v,Z)
  else:
   r=(4 if branch=='plus' else -4)*s.I*v
   b,a,x,y,f,h,ss=hp;p3=(a+b)*h+f*f+2*h*h+ss*ss+b*b
   b0=b.subs(z,0);b1=s.diff(b,z);p30=p3.subs(z,0);p31=s.diff(p3,z).subs(z,0)
   q2=s.cancel(-b0-p30/(2*r))
   q3=s.cancel(-(q2*q2+2*b0*q2+2*b1*r*r+p31*r)/(2*r))
   zz=t*r+t*t*q2+t**3*q3;lim=4;mult=v**3;variables=(u,v)
   strict=z*z+16*t*t*v*v+2*t*t*b*z+t**3*p3
   same(compose_cut(strict,z,zz,5))
  lin=[compose_cut(q,z,zz,lim) for q in hp]
  quad=[cut(lin[i]*lin[j],lim) for i,j in pairs]
  ll=sparse_orders([s.cancel(mult*q) for q in lin],lim,variables)
  qq=sparse_orders([s.cancel(mult*q) for q in quad],lim,variables)
  target=[1,6] if branch=='nonsplit' else [2,13]
  assert [sum(ll),sum(qq)]==target
  out.append({'branch':branch,'linear_orders':ll,'quadratic_orders':qq,'full_final_block':True,'lengths':target})
 return out

def restored_line(c,g):
 a0,AA,F=s.symbols('a0 AA F');aa=a0+t*AA;xx=t*X;ff=t*t*F
 inv=sum((-t*AA/a0)**j for j in range(5))/a0
 yy=(ff+3*xx*xx)*inv/4;hh=3*aa*ff-2*xx*yy;ss=9*xx*ff-8*yy*yy
 hp=[ONE,aa,xx,yy,ff,hh,ss]
 q=cut((hh+ss)**2+t*(hh+t)**2+sum(t**j*p.subs(fields(hp),simultaneous=True) for j,p in g.items()),5)
 same(coeff(q,3),1+c['311']*a0*a0)
 same(coeff(q,4),9*a0*a0*F*F+(6*a0+c['214']*a0+3*c['215']*a0*a0)*F+c['312']*a0*X+2*c['311']*a0*AA)
 return {'all38_finite_simple_centres':True,'nonzero_residue_derivative':'2*c311*a0'}

def main():
 dims,products,lists,c,g=setup();print(json.dumps({'phase':'original_kernels','dimensions':dims}),flush=True)
 inf=infinity(c,g);print(json.dumps({'phase':'uniform_stationary_value_and_axis'}),flush=True)
 hp,ext=exterior(c,g,products,lists);line=restored_line(c,g)
 print(json.dumps({'phase':'all38_exterior_and_restored_line'}),flush=True)
 maps=paired_maps(hp)
 print(json.dumps({'kernel_dimensions':dims,'infinity':inf,'exterior':ext,'restored_line':line,'original_paired_maps':maps,
 'scope':'Independent algebra supports the full original-field volume, divisor-pole and saturation arguments in Main bearing. No later I36 result is used and the unrestricted parent remains OPEN.'},indent=2))

if __name__=='__main__':main()
