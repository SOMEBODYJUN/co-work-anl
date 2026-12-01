"""Main's independent symbolic supplement to the full I34 bearing.

Only Main's independent hull reconstruction is imported. Reconstruct the
actual original jet kernels, both parameter-uniform relation determinants,
the generic central-divisor ranks and the last discriminant coefficient.
"""
import json
from itertools import combinations_with_replacement
import sympy as s
import k3_singular_hyperplane_root_checks_r28 as H
import k3_displaced_normal_root_checks_r32 as D
import k3_mobius_root_checks_r33 as M

t,A,X,F=M.t,M.A,M.X,M.F
z=M.z
b,a,x,y,f,h,ss=z
d,v=s.symbols('d v')
ONE=s.Integer(1)
PAIRS=list(combinations_with_replacement(range(7),2))

def uniform_x5(systems,vectors,hp,free,q4,zero):
 vv=s.Integer(0) if zero else v
 forms=[b,a,x,vv*(vv*t*b-d*f)-4*d*y,vv*t*b-d*f,-d*ss/9+vv*t*x,h-3*t*(vv*a-b)/d]
 fixed=ss**2+t**2*(2*b*h+(d-6)*a*f+d*vv*a*h/3)+t**3*(b*b-vv*vv*a*a)
 root=(vv-1/A)/d;slope=d*A*(1+vv*A)
 selected='00 01 11 04 03 34 33 02 12 24 23 35 45 22 25 55 36 46 06 26 56 66'.split()
 if zero:selected[selected.index('06')]='16'
 change=s.Matrix(forms).jacobian(z);det=s.factor(change.det())
 assert det!=0 and not det.has(t)
 B=s.symbols('B0:7');inv=change.inv()*s.Matrix(B)
 missing=[p for p in PAIRS if ''.join(map(str,p)) not in selected]
 def row(q):
  p=s.Poly(s.expand(q),B)
  return [p.coeff_monomial(B[i]*B[j]) for i,j in missing]
 rel=s.Matrix([row(q) for q in M.hull(inv)])
 cof=s.Matrix([s.factor((-1)**(5+i)*rel[:,[j for j in range(6) if j!=i]].det()) for i in range(6)])
 def delta(q):return s.factor((s.Matrix(row(q)).T*cof)[0])
 sub=dict(zip(z,inv));fd=delta(fixed.subs(sub,simultaneous=True))
 expected=243/d**5 if zero else -243*v/d**5
 assert s.cancel(fd-expected*t*t)==0
 products=[inv[i]*inv[j] for i,j in H.quad_pairs]
 corrections=[t**j*sum(vectors[k,c]*products[k] for k in range(23)) for c,(j,_) in enumerate(systems)]
 null_deltas=s.Matrix(1,38,[delta(q) for q in corrections])*free
 assert all(s.rem(s.cancel(q),t**3,t)==0 for q in null_deltas)
 chosen=[tuple(map(int,p)) for p in selected]
 assert sum(M.weights[i]+M.weights[j] for i,j in chosen)==46
 unitpair=(1,4) if zero else (1,6)
 unit=cof[missing.index(unitpair)]
 assert unit!=0 and not unit.has(t)
 graph=s.expand(fixed.subs(dict(zip(z,hp)),simultaneous=True))
 assert s.cancel(M.coeff(graph,3)-slope*(F-root))==0
 first=s.cancel(-M.coeff(graph,4).subs(F,root)/slope)
 q=s.Symbol('first_actual_graph_correction')
 moved=[s.expand(form.subs(dict(zip(z,hp)),simultaneous=True).subs(F,root+t*q)) for form in forms]
 residues=[s.cancel(M.coeff(form,w)) for form,w in zip(moved,M.weights)]
 assert all(all(s.cancel(M.coeff(form,k))==0 for k in range(w)) for form,w in zip(moved,M.weights))
 Y=1/A;G=(vv-Y)**2*Y**2/(18*d);S=Y*X+G
 assert all(s.cancel(g-r)==0 for g,r in zip(residues[:6],[1,A,X,Y*Y,Y,S]))
 multiplier=s.diff(residues[6],q);assert s.cancel(multiplier-3*A)==0
 V=s.cancel(residues[6].subs(q,first));C=-243*Y*(Y-vv)**2/(d**3*(Y+vv))
 assert s.cancel(s.Poly(V,X).nth(2)-C)==0
 extra=[s.cancel(-multiplier*p.subs(F,root)/slope) for p in q4]
 assert all(s.Poly(p,X).degree()<=1 for p in extra)
 if zero:
  rem=s.cancel(V+243*S*S/d**3)
  assert s.Poly(rem,X).degree()<=1
  bound=max(M.pole_order(s.Poly(p,X).nth(1)) for p in [rem,*extra])
  assert bound<=2
  pole=s.factor((-243/d**3)*s.Poly(G.subs(A,1/s.Symbol('Y')),s.Symbol('Y')).nth(4))
  assert pole==-s.Rational(27,2)/d**4
  rankdet=None
 else:
  Yvar=s.Symbol('Y');Cy=-243*Yvar*(Yvar-v)**2/(d**3*(Yvar+v))
  rankdet=M.rational_rank([1,Yvar,Yvar**2,Yvar**2*Cy,Yvar*Cy,Cy],Yvar)
  assert s.factor(s.limit((Yvar+v)*Cy,Yvar,-v))==972*v**3/d**3
  bound=None;pole=None
 return {'case':'v=0' if zero else 'v!=0','basis_determinant':str(det),
         'missing_products':[''.join(map(str,p)) for p in missing],
         'five_hull_relation_cofactors':[str(c) for c in cof],
         'fixed_relation_determinant_over_t2':str(expected),
         'all32_free_determinants_start_at_t3':True,
         'true_F1_residue_coefficient':str(s.factor(C)),
         'all32_free_V_terms_have_X_degree_at_most1':True,
         'six_quadratic_coefficients_determinant':rankdet,
         'residual_linear_pole_bound':bound,'extra_linear_fourth_pole_coefficient':str(pole),
         'selected_weight':46,'relation_index':2,'complete_lengths':[7,44]}

def named_systems(systems):
 E=[p for p in PAIRS if p not in [(2,2),(2,3),(2,4),(3,4),(2,6)]]
 assert len(E)==23
 prods={''.join(map(str,p)):z[p[0]]*z[p[1]] for p in E}
 prods['k']=y*y+b*ss/8
 lists=[['44','45','46','55','56','66'],
        ['44','45','46','55','56','66','14','15','16','25','k','35','36'],
        [key for key in prods if key not in ['00','01','02','03','k']]]
 orig=dict(zip(z,H.hyperplanes))
 for j,keys in enumerate(lists,1):
  claimed=[s.expand(prods[key].subs(orig,simultaneous=True)) for key in keys]
  actual=[q for jj,q in systems if jj==j]
  mat,_=H.coefficient_matrix(claimed+actual,(H.a,H.x,H.y))
  assert mat.rank()==len(keys)==[6,13,19][j-1]
  assert all(all(sum(m)>=5-j for m,c in s.Poly(q,H.a,H.x,H.y).terms() if c) for q in claimed)
 return prods,lists

def central_divisor(systems,prods,lists):
 u,w,zeta,Z=s.symbols('u w zeta Z')
 xx=(2*w*zeta+3*u**3)/(6-u*zeta);yy=(xx*zeta+3*u*u)/4
 bb=3*w*u-2*xx*yy
 hp=[bb,w,xx,yy,u,ONE,zeta]
 assert all(s.cancel(q)==0 for q in M.hull(hp))
 hp0=[s.expand(q.subs(zeta,0)) for q in hp]
 assert H.coefficient_matrix(hp0,(u,w))[0].rank()==6
 quad0=[hp0[i]*hp0[j] for i,j in H.quad_pairs]
 assert H.coefficient_matrix(quad0,(u,w))[0].rank()==16
 c={str(j)+key:s.Symbol('c'+str(j)+key) for j,keys in enumerate(lists,1) for key in keys}
 G={j:sum(c[str(j)+key]*prods[key] for key in keys) for j,keys in enumerate(lists,1)}
 actual=dict(zip(z,hp));zero=dict(zip(z,hp0))
 alpha,beta,Lf,Lh,Ls=s.symbols('alpha beta Lf Lh Ls')
 R2=2*b*(alpha*f+beta*h)+G[2]
 r20=s.expand(R2.subs(zero,simultaneous=True))
 P4=c['255']+c['245']*u+(c['244']+3*c['235']/4)*u*u+c['225']*u**3/2+9*c['2k']*u**4/16
 D1=6*alpha*u*u+(6*beta+c['214'])*u+c['215']
 assert s.expand(r20-w*D1+3*u**5*(alpha*u+beta)/2-P4)==0
 p4_columns=[s.diff(P4,c[str(2)+key]) for key in lists[1]]
 assert H.coefficient_matrix(p4_columns,(u,))[0].rank()==5
 lam=Lf*u+Lh
 Delta=s.expand(lam*lam-4*r20)
 assert s.expand(s.diff(Delta,w)+4*D1)==0
 degree5=s.Poly(Delta.subs({alpha:0,c['214']:-6*beta,c['215']:0}),u).nth(5)
 assert degree5==6*beta
 gamma=s.Symbol('gamma')
 R2last=2*gamma*b*ss+G[2].subs({c['214']:0,c['215']:0})
 R2z=s.cancel(s.diff(R2last.subs(actual,simultaneous=True),zeta).subs(zeta,0))
 assert s.Poly(R2z,w).degree()<=1
 g30=s.expand(G[3].subs(zero,simultaneous=True))
 assert s.expand(s.Poly(g30,w).nth(2)-c['311'])==0
 assert s.expand(s.Poly(bb.subs(zeta,0)**2+g30,w).nth(2)-(9*u*u+c['311']))==0
 # Compute every original column through t^1 in the assigned nonsplit field.
 hp1=[q.subs(zeta,0)+t*Z*s.diff(q,zeta).subs(zeta,0) for q in hp]
 linear=[s.expand(q) for q in hp1]
 quadratic=[M.coeff(q,0)+t*M.coeff(q,1) for i,j in H.quad_pairs if (i,j)!=(6,6) for q in [hp1[i]*hp1[j]]]
 ranks=[]
 for arr,N in [(linear,7),(quadratic,22)]:
  r0=H.coefficient_matrix([M.coeff(q,0) for q in arr],(u,w,Z))[0].rank()
  r1=H.coefficient_matrix(arr+[t*M.coeff(q,0) for q in arr],(t,u,w,Z))[0].rank()
  assert r1==r0+N
  ranks.append({'rank':N,'rank_mod_t':r0,'rank_mod_t2':r1,'length':N-r0})
 return {'h1_chart_five_relations':True,'central_linear_rank':6,'central_quadratic_rank':16,
         'full_second_coefficient_D1':str(D1),'full_P4':str(P4),'P4_rank':5,
         'odd_degree5_discriminant_coefficient':str(degree5),
         'last_square_discriminant_stationary_w2_coefficient':str(9*u*u+c['311']),
         'actual_full_original_first_order_maps':ranks,
         'scope':'Nonsquare/linear-w, odd-degree-five, split quartic and zero-discriminant geometry is proved in the bearing report; these identities retain every original kernel column.'}

def smooth_assigned():
 aa,xx,yy=H.a,H.x,H.y
 def q(hp):
  b,a,x,y,f,h,ss=hp
  return s.expand(2*ss*ss+3*(b+a)*h+b*b-a*a+f*f+2*h*h)
 hp=H.hyperplanes
 for coords in [hp,list(reversed(hp))]:
  assert all(s.expand(r)==0 for r in M.hull(coords))
  poly=q(coords);eq=[poly,*[s.diff(poly,k) for k in (aa,xx,yy)]]
  assert list(s.groebner(eq,aa,xx,yy,modulus=7,order='grevlex',method='f5b'))==[1]
 U,V=s.symbols('U V');bb=3*V*U-3*U**5/4
 poly=q([bb,V,U**3/2,3*U*U/4,U,ONE,0])
 eq=[s.Poly(k,U,V).clear_denoms(convert=True)[1].as_expr() for k in [bb,poly,s.diff(poly,U),s.diff(poly,V)]]
 assert list(s.groebner(eq,U,V,modulus=7,order='grevlex'))==[1]
 assert q([0,1,0,0,0,0,0])==-1
 return {'prime':7,'three_jacobian_unit_ideals':True,'remaining_point_section_value':-1}

def changed_central(prods,lists):
 aa,xx,yy=H.a,H.x,H.y
 W=s.expand(H.hyperplanes[5]+H.hyperplanes[6]);zero={aa:0,xx:0,yy:0}
 Hess=s.hessian(W,(xx,yy)).subs(zero);assert Hess.det()==-4
 tested=s.expand(W.subs({xx:6*aa**2,yy:-54*aa**3}))
 assert s.Poly(tested,aa).nth(5)==-324
 B,XX,HH=s.symbols('B XX HH')
 bb,xxx,hhh=t*B,t*XX,t*t*HH
 ff=t**3*(2*B*HH+3*XX**3)*(s.Rational(1,6)+t*t*B*XX/36)
 yyy=(bb*ff+3*xxx*xxx)/4;sss=3*xxx*hhh-2*yyy*ff
 hp=[bb,ONE,xxx,yyy,ff,hhh,sss];sub=dict(zip(z,hp))
 fixed=s.expand((sss+hhh)**2+t*(hhh+t*bb)**2)
 original={str(j)+key:s.expand(t**j*prods[key].subs(sub,simultaneous=True)) for j,keys in enumerate(lists,1) for key in keys}
 tables={k:{tag:M.coeff(q,k) for tag,q in original.items() if M.coeff(q,k)!=0} for k in [3,4]}
 assert tables[3]=={'311':1}
 assert tables[4]=={'215':HH,'312':XX}
 third={tag:s.expand(M.coeff(q,5).subs(HH,0)) for tag,q in original.items() if M.coeff(q,5).subs(HH,0)!=0}
 assert third=={'214':XX**3/2,'313':3*XX**2/4}
 assert M.coeff(fixed,4)==HH*HH
 assert M.coeff(fixed,5).subs(HH,0)==B*B
 return {'central_transverse_hessian_determinant':-4,'critical_value_leading':-324,
         'all38_original_infinity_layers_verified':True,
         'remaining33_double_root':'H2^2','first_stationary_coefficient':'B^2',
         'scope':'Only the next unproved stratum in I34; no I35 or subsequent results are imported.'}

def main():
 systems,dims,vectors,hp,free,q4=M.setup()
 print(json.dumps({'phase':'independent_original38_and_null32'}),flush=True)
 cases=[]
 for zero in [False,True]:
  cases.append(uniform_x5(systems,vectors,hp,free,q4,zero))
  print(json.dumps({'phase':'uniform_v0' if zero else 'uniform_v_nonzero'}),flush=True)
 prods,lists=named_systems(systems)
 centre=central_divisor(systems,prods,lists)
 print(json.dumps({'phase':'all_original_central_coefficients_and_maps'}),flush=True)
 smooth=smooth_assigned()
 print(json.dumps({'phase':'assigned_projective_smooth_fibre'}),flush=True)
 print(json.dumps({'kernel_dimensions':dims,'second_X5_families':cases,'central_divisor':centre,
                   'smooth_assigned_pencil':smooth,'changed_central_next_stratum':changed_central(prods,lists),
                   'scope':'Independent exact symbolic checks. The complete original-field valuations, saturation and geometric argument are in Main full bearing report. No unrestricted MKC theorem is claimed.'},indent=2))

if __name__=='__main__':main()
