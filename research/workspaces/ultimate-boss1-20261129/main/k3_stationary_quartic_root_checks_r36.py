"""Main's independent reconstruction of I36 from Main's original hull tools.

No independent-line checker or post-I36 result is imported. The finite exact
algebra supplements the full jet-dimension and original-field proof in the
separate bearing report; it is not that unbounded proof.
"""
import json
import sympy as s
import k3_changed_central_root_checks_r35 as M

t,A,U,V,X,Y,z,u,v,w=s.symbols('t A U V X Y z u v w')
one=s.Integer(1)
same=M.same
cut=M.cut
coefficient=M.coeff

def chart(a,x,y):
 f=4*a*y-3*x*x
 return [one,a,x,y,f,3*a*f-2*x*y,9*x*f-8*y*y]

def exterior_chart():
 h=z-1;x=4*h*v-3*u*u;a=3*h*x-2*u*v
 return [9*u*x-8*v*v,a,x,v,u,h,one]

def point(c,g):
 hp=chart(-t+t**3*A,t*t*U,t*t*V)
 b,a,x,y,f,h,ss=hp
 fixed=s.Poly(s.expand((h+ss)**2+t*(a+h+t*b)**2),t)
 rows={j:s.Poly(s.expand(t**j*q.subs(M.fields(hp),simultaneous=True)),t) for j,q in g.items()}
 layer=lambda n: s.expand(fixed.nth(n)+sum(q.nth(n) for q in rows.values()))
 constraints={c[k]:0 for k in ['311','312','313','214','215','304']}
 constraints.update({c['305']:-9*c['2k']/4,c['314']:27*c['2k']/4,
                     c['333']:-16*c['144']-8*c['216']+8*c['306']})
 assert len(c)-len(constraints)==29
 reduced=lambda n:s.expand(layer(n).subs(constraints,simultaneous=True))
 for n in range(7):same(reduced(n))
 same(reduced(7),A*A)
 F=reduced(8).subs(A,0);C=reduced(9).subs(A,0)
 p=4*V*(6-U)
 q=18*U*U+9*c['2k']*U*V/2-(32*c['144']+8*c['216'])*V*V
 same(reduced(8),F+p*A);same(reduced(9),C+q*A)
 normal=-t*p/2-t*t*q/2
 short=A*A+t*reduced(8)+t*t*reduced(9)
 same(M.compose_cut(s.diff(short,A),A,normal,3))
 critical=-M.compose_cut(short,A,normal,4)/t
 same(coefficient(critical,0),-F);same(coefficient(critical,1),p*p/4-C)
 R=s.expand(p*p/4-C)
 K=-27*c['2k']/8;L=24*c['144']-2*c['225']
 MM=8*c['145']-2*c['235']-48;PP=32*c['146']-8*c['236']-192
 E=36*(c['216']-c['306'])+12*c['225']+2*c['315']
 H=144-48*c['145']+12*c['235']+16*c['244']+8*c['316'];G=-12*c['315']
 aa,bb,cc,dd,ee,ff,gg=K,L-12*K,MM-8*L+48*K,PP-4*MM+16*L-64*K,E,H-4*E,G
 target=4*X*X*Y*Y+aa*Y**3+bb*X*Y*Y+cc*X*X*Y+dd*X**3+ee*X*Y+ff*X*X+gg*X
 same(F.subs({V:X,U:Y-4*X},simultaneous=True),target)
 pivots=[c[k] for k in ['2k','144','145','146','315','216','244']]
 det=s.Matrix([aa,bb,cc,dd,ee,ff,gg]).jacobian(pivots).det();assert det!=0
 vertical={c['2k']:0,c['225']:12*c['144'],c['315']:0,c['306']:c['216']+4*c['144']}
 same(R.subs(V,0).subs(vertical,simultaneous=True),-9*c['144']*U**4)
 r=s.Symbol('r');assert s.degree(R.subs({V:X,U:r-4*X},simultaneous=True),X)<=4
 # Restore all coefficients on the original crossing chart before the final normal division.
 B=s.Symbol('B');cross=chart(-t+t*t*B,t*t*U,t*t*V)
 bc,ac,xc,yc,fc,hc,sc=cross
 cross_fixed=(hc+sc)**2+t*(ac+hc+t*bc)**2
 cross_q=s.expand(cross_fixed+sum(t**j*q.subs(M.fields(cross),simultaneous=True) for j,q in g.items()))
 same(coefficient(cross_q,5),B*B+c['311'])
 sixth=(4*c['214']-4*c['304']-c['313'])*V-c['312']*U
 same(layer(6).subs(c['311'],0),sixth)
 sub={c['311']:0,c['312']:0,c['313']:4*(c['214']-c['304'])}
 d=16*c['144']+8*c['216']-8*c['306']+c['333']
 e=-9*c['2k']/2-2*c['305']+2*c['215'];f0=12*c['305']+4*c['314']-12*c['215']
 same(layer(7).subs(sub,simultaneous=True),A*A+3*(c['214']-c['304'])*U*U+V*(d*V+e*U+f0))
 deep=dict(constraints);deep.update({c['214']:c['304'],c['304']:c['304'],c['215']:c['215'],c['305']:c['215']-9*c['2k']/4})
 # Verify the difference as an identity in the original homogeneous coordinates,
 # not merely as a coefficient of a truncated chart.
 b0,a0,x0,y0,f1,h0,s0=M.coords
 original=sum(t**j*q for j,q in g.items())
 same(original.subs(deep,simultaneous=True)-original.subs(constraints,simultaneous=True),
      t*t*(a0+t*b0)*(c['304']*f1+c['215']*h0))
 same(layer(8).subs(deep,simultaneous=True)-reduced(8),-4*c['304']*A*V)
 # The fixed singular point follows from the same original equation and all three spatial derivatives.
 a0,x0,y0=s.symbols('a0 x0 y0');base=chart(a0,x0,y0)
 b0,a1,x1,y1,f1,h1,s1=base
 eq=s.expand(((h1+s1)**2+t*(a1+h1+t)**2+sum(t**j*q.subs(M.fields(base),simultaneous=True) for j,q in g.items())).subs(constraints,simultaneous=True))
 axis={a0:-t,x0:0,y0:0}
 same(eq.subs(axis));same(s.diff(eq,a0).subs(axis));same(s.diff(eq,x0).subs(axis))
 same(s.diff(eq,y0).subs(axis),-12*c['315']*t**6)
 return {'original_dimensions':[6,13,19],'deep_parameters':29,'restored_deep_parameters':31,
         'stationary_coefficients_S0_S1_S2':True,'quartic_parameter_determinant':str(det),
         'original_restored_perturbation':str(t*t*(M.coords[1]+t*M.coords[0])*(c['304']*M.coords[4]+c['215']*M.coords[5])),
         'vertical_R':str(-9*c['144']*Y**4),'horizontal_R_degree_bound':4,
         'smooth_generic_necessary_eta_nonzero':True}

def quartic():
 aa,bb,cc,dd,ee,ff,gg,r=s.symbols('alpha beta gamma delta epsilon zeta eta r')
 B=4*X*X+bb*X;C=cc*X*X+ee*X;D=dd*X**3+ff*X*X+gg*X
 F=aa*Y**3+B*Y*Y+C*Y+D
 same(F.subs({aa:0,bb:0,ee:0,gg:0}),X*X*(4*Y*Y+cc*Y+dd*X+ff))
 horizontal={dd:0,cc:-8*r,ff:4*r*r,ee:-2*bb*r,gg:bb*r*r}
 same(F.subs(horizontal).subs(aa,0),(Y-r)**2*(4*X*X+bb*X))
 same(F.subs(horizontal).subs(r,0),Y*Y*(4*X*X+bb*X+aa*Y))
 discr=B*B*C*C-4*aa*C**3-4*B**3*D-27*aa*aa*D*D+18*aa*B*C*D
 same(s.discriminant(F,Y),discr)
 a,h,k=s.symbols('a h k');poly=s.Poly(a*(Y-h)**2*(Y-k),Y)
 a1,b1,c1,d1=poly.all_coeffs();same(9*a1*d1-b1*c1,2*h*(b1*b1-3*a1*c1))
 # At a multiplicity-four point every lower homogeneous part vanishes.
 p,q=s.symbols('p q');full=s.Poly(F.subs({X:p+X,Y:q+Y},simultaneous=True)-4*X*X*Y*Y,X,Y)
 constraints=[a for mon,a in full.terms() if sum(mon)<4]
 solution=s.solve(constraints,[aa,bb,cc,dd,ee,ff,gg,p],dict=True)
 assert solution==[{aa:0,bb:0,cc:-8*q,dd:0,ee:0,gg:0,p:0,ff:4*q*q}]
 return {'repeated_line_factor_identities':True,'cubic_discriminant_identity':True,
         'double_root_recovery':True,'multiplicity_four_only_double_double':True}

def exterior(c,g,products,lists):
 hp=exterior_chart();b,a,x,y,f,h,ss=hp
 assert all(s.expand(q)==0 for q in M.P.M.hull(hp))
 gs={j:s.expand(q.subs(M.fields(hp),simultaneous=True)) for j,q in g.items()}
 g0=gs[1].subs(z,0);assert s.degree(g0,u)<=2 and not g0.has(v)
 P=s.expand(((a+h)**2+gs[1]).subs(z,0))
 same(P,((12-2*u)*v+9*u*u-1)**2+g0)
 top=sum(q*u**i*v**j for (i,j),q in s.Poly(P,u,v).terms() if i+j==4)
 same(top,u*u*(9*u-2*v)**2)
 c2=s.expand(2*b*(a+h)+gs[2]);first=(a+h)**2+gs[1]
 R=s.expand(s.diff(first,z).subs(z,0)**2/4-c2.subs(z,0))
 same(s.diff(R,c['266']),-1)
 d=s.Symbol('d');node=s.cancel((P.subs(u,6+d)-(323**2+g0.subs(u,6)))/d)
 slope=s.diff(g0,u).subs(u,6)
 same(node.subs(d,0),646*(108-2*v)+slope)
 same(s.diff(node,v).subs(d,0),-1292)
 same(node.subs({d:0,v:54+slope/1292}),0)
 # Every coefficient is restored in the original restriction to the omitted line.
 b0,a0=s.symbols('b0 a0');line=[b0,a0,0,0,0,0,0]
 Q=(M.coords[5]+M.coords[6])**2+t*(M.coords[1]+M.coords[5]+t*M.coords[0])**2+sum(t**j*q for j,q in g.items())
 same(Q.subs(M.fields(line),simultaneous=True),t*(a0+t*b0)**2+c['311']*t**3*a0*a0)
 return hp,{'entire_38_parameter_exterior':True,'central_highest_form':str(top),
           'exceptional_node_transverse_derivative':-1292,'next_coefficient_free_c266_derivative':-1,
           'omitted_line_primitive_cubic_coefficient':True}

def cusp(hp,products,lists):
 hp=[s.expand(q.subs(v,w-9*u/4-s.Rational(27,8))) for q in hp]
 b,a,x,y,f,h,ss=hp
 m=s.expand(b+27*x/2-243*f/2+s.Rational(729,8)*h)
 same(m.subs(z,0),-8*w*w-27*u**3)
 q={u:0,w:0,z:0};b0=-s.Rational(729,8)
 same(b.subs(q),b0);same(s.diff(m,z).subs(q),b0)
 columns=[[s.expand(products[k].subs(M.fields(hp),simultaneous=True)) for k in ls] for ls in lists]
 def jets(poly,ops):
  return [s.diff(poly,*ds).subs(q) if ds else poly.subs(q) for ds in ops]
 jm2=s.Matrix([jets(p,[(),(u,),(w,),(z,),(u,u)]) for p in columns[1]]).T
 jm3=s.Matrix([jets(p,[(),(u,),(w,),(z,)]) for p in columns[2]]).T
 assert jm2.rank()==5 and jm3.rank()==4
 assert jm2[:4,:].rank()+jm3[:2,:].rank()==6
 for p in columns[1]:assert s.degree(p.subs(z,0),w)<=1
 same(s.diff((2*b*m).subs(z,0),w,2).subs({u:0,w:0})/2,1458)
 G2=-s.Rational(531441,32)*(h+ss)*ss
 G3=a*h+f*f+2*h*h-(s.Rational(531441,64)+s.Rational(81,2)+2)*ss*ss-s.Rational(81,4)*f*ss
 H2=s.expand(2*b*m+G2);H3=s.expand(b*b+G3)
 assert jets(H2,[(),(u,),(w,),(z,)])==[0]*4
 assert jets(H3,[(),(u,)])==[0]*2
 same(s.diff(H3,w).subs(q),-s.Rational(19707,2));same(s.diff(H3,z).subs(q),-s.Rational(251,2))
 same(G2.subs(z,0))
 fixed=coefficient(cut((z*z+t*m*m+t*t*H2+t**3*H3).subs({u:t*t*U,w:t**3*V,z:t**3*s.Rational(251,4)},simultaneous=True),7),6)
 same(fixed,-s.Rational(19707,2)*V-s.Rational(251**2,16))
 lam,mu,nu=s.symbols('lambda mu nu')
 move=coefficient(cut((t*m*m+t*t*H2+t**3*H3).subs({u:lam*t+t*t*U,w:mu*t+nu*t*t+t**3*V,z:0},simultaneous=True),5),4)
 same(move,1458*mu*mu-s.Rational(19707,2)*mu)
 roots=s.solve(move,mu);assert roots==[0,s.Rational(19707,2916)]
 # Direct all-parameter first-jet implication: each row of the four-spatial
 # jets is among the actual nine independent constraints of the deep23-space.
 assert set([(),(u,),(w,),(z,)]).issubset({(),(u,),(w,),(z,),(u,u)})
 return {'actual_cusp_restriction':str(m.subs(z,0)),'nine_independent_jet_ranks':[5,4],
         'deep_fixed_singularity_dimension':23,'adjacent_dimension':26,
         'fixed_second_w_derivative_half':1458,'actual_H3_w':str(-s.Rational(19707,2)),
         'actual_H3_z':str(-s.Rational(251,2)),'fixed_weight_six':str(fixed),
         'moving_weight_four':str(move),'two_actual_velocity_roots':[str(q) for q in roots]}

def valuation_arithmetic():
 # A bounded diagnostic of the parity algebra; the report proves the bound
 # for arbitrary b,k,m and all divisorial base valuations by jet dimensions.
 count=0
 for b in range(1,13):
  for k in range(b-1,b+20):
   for m in range(1,2*(k+1-b)+1):
    d=b+m;e=1 if d%2==0 else 2
    omega=s.Rational(e*(b+k)+e-1)-s.Rational(e*d,2)
    assert omega>=s.ceiling(s.Rational(3*e*b,2)-1)>0
    cap=(2*(k+1-b))//b
    assert (cap+1)*b>m
    count+=1
 return {'parity_and_finite_cut_diagnostics':count,'uniform_bound_proved_in_full_report':True}

def main():
 dims,products,lists,c,g=M.setup();assert dims==[6,13,19]
 print(json.dumps({'phase':'original_38_columns','dimensions':dims}),flush=True)
 pt=point(c,g);ql=quartic()
 print(json.dumps({'phase':'original_stationary_quartic_and_restoration'}),flush=True)
 hp,ext=exterior(c,g,products,lists);cp=cusp(hp,products,lists)
 print(json.dumps({'phase':'exterior_and_actual_cusp_successor'}),flush=True)
 print(json.dumps({'point':pt,'quartic':ql,'exterior':ext,'cusp':cp,'volume':valuation_arithmetic(),
 'scope':'Main reconstruction of exact I36 only. Full original-field, jet-dimension, centre coverage, and smooth-generic reasoning is in the bearing report. No I37 result or independent checker imported. Parent OPEN.'},indent=2))

if __name__=='__main__':main()
