"""Main's independent original-column algebra for the entire frozen I37 scope.

Uses only earlier Main hull tools. The full report supplies all valuation and
quantifier arguments; no I38 conclusion or independent checker is imported.
"""
import json
import sympy as s
from sympy.polys.rings import ring
import k3_changed_central_root_checks_r35 as M

u,w,z,c=s.symbols('u w z c')
R,t,J,K,N=ring('t,J,K,N',s.QQ)
one=s.Integer(1)
same=M.same

def original(value):
 y=w-9*u/4-value;h=z-1;x=4*h*y-3*u*u
 a=3*h*x-2*u*y;b=9*u*x-8*y*y
 hp=[b,a,x,y,u,h,one]
 moving=b+27*x/2+(54-16*value)*y-36*value*u+8*value**2*h
 return hp,s.expand(moving)

def cut(q,cap):return R.from_dict({mon:a for mon,a in q.items() if mon[0]<cap})
def layer(q,n):return R.from_dict({(0,*mon[1:]):a for mon,a in q.items() if mon[0]==n})
def compose(q,normal,cap):
 result=R.zero
 if not q:return result
 for j in reversed(range(q.degree(N)+1)):
  term=R.from_dict({(*mon[:3],0):a for mon,a in q.items() if mon[3]==j})
  result=cut(result*normal+term,cap)
 return result
def evaluate(q,U,V,Z,cap):
 poly=s.Poly(s.expand(q),u,w,z,domain=s.QQ)
 mx=[max((mon[i] for mon in poly.monoms()),default=0) for i in range(3)]
 powers=[]
 for val,degree in zip([U,V,Z],mx):
  seq=[R.one]
  for _ in range(degree):seq.append(cut(seq[-1]*val,cap))
  powers.append(seq)
 ans=R.zero
 for (i,j,k),a in poly.terms():
  ans+=s.QQ.from_sympy(a)*cut(cut(powers[0][i]*powers[1][j],cap)*powers[2][k],cap)
 return cut(ans,cap)
def stationary(Q,cap):
 # Coefficient-by-coefficient Hensel solve using the constant Hessian2.
 derivative=Q.diff(N);normal=R.zero
 assert layer(derivative.diff(N),0)==2
 for n in range(1,cap):
  residue=layer(compose(derivative,normal,cap),n)
  normal=cut(normal-t**n*residue/2,cap)
 assert not compose(derivative,normal,cap)
 return normal,compose(Q,normal,cap)

def make_Q(value,G2,G3,U,V,Z,cap,first=0):
 hp,m=original(value);b,a,x,y,f,h,ss=hp
 nn=evaluate(z,U,V,Z,cap);mm=evaluate(m,U,V,Z,cap);bb=evaluate(b,U,V,Z,cap)
 return cut(nn*nn+t*cut((mm+t*bb)**2,cap)+first*t*nn+
            t*t*evaluate(G2,U,V,Z,cap)+t**3*evaluate(G3,U,V,Z,cap),cap)

def all_columns(products,lists):
 hp,m=original(c);b,a,x,y,f,h,ss=hp
 same(m.subs(z,0),-8*w*w-27*u**3)
 same(b.subs(z,0),-8*c*c+16*c*w+s.Rational(81,2)*u*u-8*w*w-27*u**3)
 cols=[[s.expand(products[k].subs(M.fields(hp),simultaneous=True)) for k in ls] for ls in lists]
 for q in cols[1]:
  q0=s.Poly(q.subs(z,0),u,w)
  assert q0.total_degree()<=3 and q0.degree(w)<=1 and s.degree(q,z)<=3
 assert all(s.degree(q,z)<=4 for q in cols[2])
 same(s.diff((2*b*m).subs(z,0),w,2).subs({u:0,w:0})/2,128*c*c)
 ranks=[]
 for value in [0,s.Rational(27,8),s.Rational(5,7)]:
  def jet(q,ops):
   q=q.subs(c,value)
   return [s.diff(q,*d).subs({u:0,w:0,z:0}) if d else q.subs({u:0,w:0,z:0}) for d in ops]
  j2=s.Matrix([jet(q,[(),(u,),(w,),(z,)]) for q in cols[1]]).T
  j3=s.Matrix([jet(q,[(),(u,)]) for q in cols[2]]).T
  assert j2.rank()==4 and j3.rank()==2
  ranks.append([str(value),4,2])
 # On the degenerating c=0 stratum solve actual linear jets before extracting P.
 hp0,m0=original(0);b0=hp0[0]
 g2vars=s.symbols('a0:13');g3vars=s.symbols('b0:19')
 G2=sum(v*q.subs(c,0) for v,q in zip(g2vars,cols[1]));G3=sum(v*q.subs(c,0) for v,q in zip(g3vars,cols[2]))
 H2=s.expand(2*b0*m0+G2);H3=s.expand(b0*b0+G3);origin={u:0,w:0,z:0}
 ops2=[(),(u,),(w,),(z,),(u,u),(u,w)];ops3=[(),(u,),(w,)]
 eq=[s.diff(H2,*d).subs(origin) if d else H2.subs(origin) for d in ops2]
 eq += [s.diff(H3,*d).subs(origin) if d else H3.subs(origin) for d in ops3]
 variables=(*g2vars,*g3vars);matrix,rhs=s.linear_eq_to_matrix(eq,variables)
 solution=s.linsolve((matrix,rhs),variables);assert solution!=s.EmptySet
 mapping=dict(zip(variables,next(iter(solution))))
 H2=s.expand(H2.subs(mapping,simultaneous=True));H3=s.expand(H3.subs(mapping,simultaneous=True))
 def homogeneous(q,degree):
  return s.expand(sum(a*u**i*w**j for (i,j),a in s.Poly(q.subs(z,0),u,w).terms() if i+j==degree))
 P=s.expand(64*w**4+homogeneous(H2,3)+homogeneous(H3,2))
 allowed={(0,4),(3,0),(2,1),(2,0),(1,1),(0,2)}
 assert set(s.Poly(P,u,w).monoms()).issubset(allowed)
 same(s.Poly(P,u,w).coeff_monomial(w**4),64)
 same(homogeneous(H2,4).subs(w,0))
 normal3=s.expand(s.diff(H3,z).subs(origin)+s.diff(H2,z,u).subs(origin)*u+s.diff(H2,z,w).subs(origin)*w)
 residual=s.expand(homogeneous(H3,3).subs(w,0)-normal3.subs(w,0)**2/4)
 g=s.diff(H3,z).subs(origin);ell=s.diff(H2,z,u).subs(origin)
 d=s.Poly(homogeneous(H3,3).subs(w,0),u).nth(3)
 same(residual,d*u**3-(g+ell*u)**2/4)
 return {'all13_restrictions_degree_bounds':[3,1],'normal_degree_bounds':[3,4],
         'fixed_half_H2_ww':'128*c^2','original_26_space_jet_ranks':ranks,
         'degenerate_linear_constraint_rank':int(matrix.rank()),
         'degenerate_quartic_allowed_monomials':[list(q) for q in sorted(allowed)],
         'actual_degenerate_axis_stationary_identity':True}

def full_triple_and_axis_tests():
 U,V,aa,bb,A,B,C,lam,mu=s.symbols('U V alpha beta A B C lambda mu')
 P=64*V**4+aa*U**3+bb*U*U*V+A*U*U+B*U*V+C*V*V
 # Once the radial argument forces mu=0 and lambda!=0, all remaining
 # multiplicity-three equations are these exact coefficients.
 constrained=P.subs({aa:0,A:0})
 pv=s.diff(constrained,V).subs({U:lam,V:0});puv=s.diff(constrained,U,V).subs({U:lam,V:0})
 same(puv*lam-pv,bb*lam*lam)
 same(s.diff(constrained,V,2).subs({U:lam,V:0}),2*C)
 d,g,l=s.symbols('d g l');r=d*U**3-(g+l*U)**2/4
 same(s.discriminant(r,U),-d*g**3*(27*d*g+l**3)/16)
 same(r.subs(d,-l**3/(27*g)),-(l*U+3*g)**2*(4*l*U+3*g)/(108*g))
 return {'all_nonzero_triple_offsets_force_fourth_power':True,
         'actual_residual_discriminant_and_double_factor':True}

def named_values(hp,products,lists,values,index):
 return s.expand(sum(s.Rational(v)*products[k].subs(M.fields(hp),simultaneous=True)
                     for k,v in values.items()))

def sharp_and_next(products,lists):
 old=s.Rational(27,8);hp,m=original(old);b,a,x,y,f,h,ss=hp
 g2={'44':s.Rational(-43597845,64),'45':s.Rational(132210679,32),'46':s.Rational(132210679,32),
     '55':s.Rational(-99025173,8),'56':s.Rational(-99025173,8),'14':s.Rational(1614735,16),
     '15':s.Rational(4896693,16),'25':s.Rational(14690079,16),'k':s.Rational(1620567,4)}
 g3={'04':s.Rational(-8397,4),'05':s.Rational(-83554367,2916),'06':s.Rational(-133746049,5832),
     '11':s.Rational(5697,2),'12':s.Rational(56889,4),'13':s.Rational(52677,2),'15':s.Rational(6561,16)}
 G2=named_values(hp,products,lists,g2,1);G3=named_values(hp,products,lists,g3,2)
 H2=s.expand(2*b*m+G2);H3=s.expand(b*b+G3);at0={u:0,w:0,z:0}
 assert all(s.diff(H2,v).subs(at0)==0 for v in [u,w,z]) and H2.subs(at0)==0
 assert H3.subs(at0)==s.diff(H3,u).subs(at0)==0 and s.diff(H3,z).subs(at0)==1
 Q=make_Q(old,G2,G3,t+t*t*J,t**3*K,N,14)
 normal,value=stationary(Q,14)
 assert not cut(normal,4) and not cut(value,8)
 target=-J*J/4-s.QQ(1614735,8)*J*K+s.QQ(204196545,128)*J+1458*K*K+s.QQ(186381,2)*K-s.QQ(41734345685024385,16384)
 assert layer(value,8)==target
 discriminant=target.diff(K)**2-4*1458*target
 assert discriminant and not discriminant.diff(K)
 # The actual c=0 fourth-power-axis example, with its double residual root.
 hp0,m0=original(0);b0,a0,x0,y0,f0,h0,s0=hp0
 GG2=-(h0+s0)*f0;GG3=(h0+s0)*s0+(a0+3*x0)**2
 Q0=make_Q(0,GG2,GG3,t+t*t*J,t**3*K,N,8)
 _,value0=stationary(Q0,8);assert not cut(value0,7) and layer(value0,7)==s.QQ(405,2)
 # The expressly unpaid I37 successor is tested only to its claimed layers.
 L=x+4*old*h;AA=a-12*y-2*old*f-24*old*(h+ss)
 next2=ss*ss+(h+ss)**2;next3=(h+ss)*ss-59049*f*f+AA*L
 QQ=make_Q(old,next2,next3,t*J,t*K,N-t,7,first=2)
 _,vv=stationary(QQ,7)
 assert not cut(vv,5) and layer(vv,5)==64*K**4-3888*J*K*K
 sixth=layer(vv,6)
 assert all(mon[0]==mon[3]==0 for mon in sixth)
 assert sixth.get((0,0,0,0),s.QQ.zero)==-s.QQ(1,4)
 raw=s.expand((z*z+t.as_expr()*((m+t.as_expr()*b)**2+2*z)+t.as_expr()**2*next2+t.as_expr()**3*next3).subs({u:0,w:0,z:-t.as_expr()}))
 same(raw)
 original_q=z*z+t.as_expr()*((m+t.as_expr()*b)**2+2*z)+t.as_expr()**2*next2+t.as_expr()**3*next3
 same(s.diff(original_q,z).subs({u:0,w:0,z:-t.as_expr()}),-t.as_expr()**3)
 return {'sharp_actual_normal_checked_through_t':13,'sharp_first_value_degree':8,
         'sharp_first_value':str(target),'sharp_nonsquare':True,'c0_double_axis_first_value_degree':7,
         'c0_double_axis_first_value':'405/2','changed_first_jet_weight_five':str(layer(vv,5)),
         'changed_first_jet_triple_next_value':'-1/4','new_member_original_section_derivative':'-t^3'}

def main():
 dims,products,lists,_,_=M.setup();assert dims==[6,13,19]
 general=all_columns(products,lists)
 residual=full_triple_and_axis_tests();examples=sharp_and_next(products,lists)
 print(json.dumps({'original_dimensions':dims,'general':general,'residual':residual,'examples':examples,
                   'scope':'Independent Main algebra for exact I37; full quantified jet/normal and centre arguments in the report. No I38 result, no compact realization, parent OPEN.'},indent=2))

if __name__=='__main__':main()
