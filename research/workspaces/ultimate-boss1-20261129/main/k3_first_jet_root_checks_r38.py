"""Main reconstruction of I38 from original columns and earlier Main algebra.

The quantified contact and geometric arguments are in the full review. No
independent-line program or later I39 result is imported here.
"""
import json
import sympy as s
import k3_moving_cusp_root_checks_r37 as M

R,t,J,K,N=M.R,M.t,M.J,M.K,M.N
u,w,z=M.u,M.w,M.z
same=M.same

def columns(value,products,lists):
    hp,_=M.original(value)
    return [[s.expand(products[k].subs(M.M.fields(hp),simultaneous=True))
             for k in tags] for tags in lists]

def membership(q,cols):
    polys=[s.Poly(s.expand(a),u,w,z) for a in [q,*cols]]
    support=sorted(set().union(*(set(a.monoms()) for a in polys)))
    mat=s.Matrix([[a.coeff_monomial(mon) for a in polys[1:]] for mon in support])
    rhs=s.Matrix([polys[0].coeff_monomial(mon) for mon in support])
    values,free=mat.gauss_jordan_solve(rhs)
    assert not free.rows
    same(sum(v*a for v,a in zip(values,cols)),q)
    return [str(v) for v in values]

def coefficient_image(products,lists):
    cc=s.Rational(27,8)
    hp,m=M.original(cc);b,a,x,y,f,h,ss=hp
    col=columns(cc,products,lists)
    modes=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(3,0,0),(2,1,0)]
    names=['44','45','55','56','14','15','25','k']
    mat=s.Matrix([[s.Poly(col[1][lists[1].index(key)],u,w,z).coeff_monomial(mon)
                   for key in names] for mon in modes])
    assert mat.det()==54
    for q in col[1]:
        p=s.Poly(q.subs(z,0),u,w)
        assert p.total_degree()<=3 and p.degree(w)<=1
    for i,p in enumerate([ss,f,w,z]):
        for q in [ss,f,w,z][i:]:membership(p*q,col[2])
    tt,rr,theta,d3,ZZ=s.symbols('tt r theta d3 ZZ')
    delta=theta*(tt**2*(ZZ-tt)**2+tt**3*((ZZ-tt)+rr*(ZZ-tt)**2))
    value=s.expand(delta.subs(ZZ,rr*tt**2))
    der=s.expand(s.diff(delta,ZZ).subs(ZZ,rr*tt**2))
    assert all(value.coeff(tt,k)==0 for k in range(6))
    same(value.coeff(tt,6),-theta*rr**2)
    same(der.coeff(tt,3),-theta)
    same(value.coeff(tt,6)-((d3+der.coeff(tt,3))**2-d3**2)/4,
         theta*(d3/2-rr**2)-theta**2/4)
    return {'original_G2_interpolation_determinant':54,
            'G3_all_ten_spatial_quadratic_jets':True,
            'actual_fixed_r_and_P_next_value_perturbation':'theta*(d3/2-r^2)-theta^2/4'}

def true_value(cc,gamma,G2,G3,U,V,cap):
    Q=M.make_Q(cc,G2,G3,U,V,N-gamma*t,cap,first=2*gamma)
    normal,value=M.stationary(Q,cap)
    return normal,value

def examples(products,lists):
    cc=s.Rational(27,8)
    hp,m=M.original(cc);b,a,x,y,f,h,ss=hp
    AA=a-12*y-2*cc*f-24*cc*z;DD=x+4*y+4*cc*z;LL=x+4*cc*h
    table=[(1+z*z,z-59049*f*f+AA*LL,6,-R.one/4),
           (s.Integer(1),-59049*f*f+AA*LL,7,-s.QQ(729,2)*J+162*K),
           (s.Integer(1),-59049*f*f+AA*DD,8,
            -3888*J*K*K-s.QQ(31377280473,64)*J*J-s.QQ(729,2)*J+162*K)]
    col=columns(cc,products,lists);out=[]
    for g2,g3,d,expected in table:
        basis=[membership(q,cs) for q,cs in [(g2,col[1]),(g3,col[2])]]
        _,value=true_value(cc,s.Integer(1),g2,g3,t*J,t*K,7)
        assert not M.cut(value,5) and M.layer(value,5)==64*K**4-3888*J*K*K
        _,next_value=true_value(cc,s.Integer(1),g2,g3,t*t*J,t*t*K,d+1)
        assert not M.cut(next_value,d) and M.layer(next_value,d)==expected
        out.append({'first_original_order':d,'true_leading_value':str(expected),
                    'basis_coefficients':basis})
    tt,j,k,nu,mu,alpha,beta,rvv=s.symbols('tt j k nu mu alpha beta rvv')
    X=tt*j;Y=tt*nu+tt**2*k
    C=alpha*X**3+beta*X*X*Y-3888*X*Y*Y+256*mu*Y**3
    expr=s.Poly(tt**5*(64*Y**4+C)+tt**6*rvv*Y**2/2,tt,k)
    same(expr.coeff_monomial(tt**10*k*k),-3888*j+768*mu*nu+rvv/2)
    return {'three_actual_simultaneous_flags':out,
            'unequal_last_row_K2':'-3888*J+768*mu*nu+Rvv/2'}

def exceptional(products,lists):
    cc=-s.Rational(27,8);gamma=-s.Rational(1,3);mu=-s.Rational(9,4)
    hp,m=M.original(cc);b,a,x,y,f,h,ss=hp
    AA=a-12*y-2*cc*f-24*cc*z;DD=x+4*y+4*cc*z;HH=w+s.Rational(27,4)*z
    theta=-s.Rational(531441,8)
    g2=gamma**2+theta*z*z
    g3=(648*w*w+8748*w*z+s.Rational(59049,4)*z*z+gamma*theta*z
        -729*AA*f-s.Rational(8019,2)*DD*f-s.Rational(6561,2)*DD*z+486*DD*HH
        -54*AA*AA-702*AA*DD-s.Rational(9207,4)*DD*DD)
    col=columns(cc,products,lists)
    basis=[membership(q,cs) for q,cs in [(g2,col[1]),(g3,col[2])]]
    _,val=true_value(cc,gamma,g2,g3,t*J,t*K,9)
    assert not M.cut(val,5)
    layers={i:s.expand(M.layer(val,i).as_expr()) for i in range(5,9)}
    U,V=J.as_expr(),K.as_expr()
    same(layers[5],64*(V-mu)**4)
    same(layers[6].subs(V,mu));same(s.diff(layers[6],V).subs(V,mu))
    axis=s.factor(layers[7].subs(V,mu))
    same(axis,243*(U-1)**3*(U+2)*(3*U**2-2))
    quad=s.expand(s.diff(layers[6],V,2).subs({V:mu,U:1})*V*V/2+
                  s.diff(layers[7],V).subs({V:mu,U:1})*V+
                  layers[8].subs({V:mu,U:1}))
    wanted=648*V*V-3402*V-s.Rational(111962841705,256)
    same(quad,wanted);disc=s.discriminant(quad,V);assert disc!=0
    _,moving=true_value(cc,gamma,g2,g3,t+t*t*J,mu*t+t*t*K,9)
    assert not M.cut(moving,8)
    same(M.layer(moving,8).as_expr(),wanted)
    def quadratic(q):
        return s.expand(M.layer(M.evaluate(q,t*J,t*K,-gamma*t,3),2).as_expr().subs(V,mu))
    A2,D2=quadratic(AA),quadratic(DD)
    same(A2,s.Rational(27,2)*U*U+s.Rational(45,2)*U+s.Rational(45,2))
    same(D2,-3*(U*U+U+1))
    det=s.Matrix([[s.Poly(q,U).nth(i) for q in [U*A2,A2/3,U*D2,D2/3]]
                  for i in range(4)]).det();assert det==81
    # AH,DH have weight-three jets with derivative in V equal to A2,D2
    # because H_1=V+9/4 vanishes on the axis.
    slope=s.Matrix([[s.diff(q,U,k).subs(U,1) for q in [A2,D2]] for k in range(2)]).det()
    assert slope==-81
    jets=s.Matrix([[s.diff(q,U,k).subs(U,1) for q in [A2*A2,A2*D2,D2*D2]]
                   for k in range(3)]).det();assert jets==-1062882
    return {'basis_coefficients':basis,'P':str(layers[5]),'axis_R_and_Rv_identically_zero':True,
            'axis_I':str(axis),'next_quadratic':str(quad),'quadratic_discriminant':str(disc),
            'residual_coefficient_determinant':int(det),'slope_jet_determinant':int(slope),
            'I_twojet_determinant':int(jets),'moving_original_chart_checked':True}

def two_parameters():
    cc,gamma=s.symbols('c gamma');hp,m=M.original(cc)
    B=s.expand((hp[0]-gamma*s.diff(m,z)).subs(z,0))
    q={u:0,w:0}
    B0=s.factor(B.subs(q));Bu=s.factor(s.diff(B,u).subs(q));Bw=s.factor(s.diff(B,w).subs(q))
    same(B0,54*gamma*cc-8*(1+gamma)*cc*cc)
    same(Bu,gamma*(36*cc+s.Rational(243,2)));same(Bw,16*cc-54*gamma)
    sols=s.solve([B0,Bu],(cc,gamma));assert set(sols)=={(0,0),(-s.Rational(27,8),-s.Rational(1,3))}
    return {'B0':str(B0),'Bu':str(Bu),'Bw':str(Bw),'simultaneous_zeros':[[str(x) for x in a] for a in sols]}

def singular_last_flag(products,lists):
    cc=s.Rational(27,8);hp,m=M.original(cc);b=hp[0]
    col=columns(cc,products,lists)
    entries=[[(z*z,0),(m*m+2*z,1),(2*b*m,2),(b*b,3)]]
    entries.extend([[(q,2)] for q in col[1]])
    entries.extend([[(q,3)] for q in col[2]])
    tests=[(1,1,6,False),(1,1,3,True),(2,3,10,False),(2,3,5,True)]
    raw=[]
    for terms in entries:
        row=[]
        for iu,iw,cap,derivative in tests:
            q=R.zero
            for poly,degree in terms:
                pp=s.diff(poly,z) if derivative else poly
                q+=t**degree*M.evaluate(pp,t**iu*J,t**iw*K,-t,cap)
            row.append(M.cut(q,cap))
        raw.append(row)
    raw[0][0]-=t**5*(64*K**4-3888*J*K*K)
    support=[sorted(set().union(*(set(row[j].keys()) for row in raw))) for j in range(4)]
    mat=s.Matrix([[row[j].get(mon,0) for row in raw]
                  for j in range(4) for mon in support[j]])
    A,rhs=mat[:,1:],-mat[:,0]
    assert A.to_DM().rank()==A.row_join(rhs).to_DM().rank()==30
    solution=next(iter(s.linsolve((A,rhs))))
    positions=[lists[1].index('15')]+[len(lists[1])+lists[2].index(k) for k in ['11','12','15']]
    assert all(solution[j]==0 for j in positions)
    return {'rank':30,'augmented_rank':30,'forced_zero_columns':['G2[15]','G3[11]','G3[12]','G3[15]'],
            'interpretation':'The strong algebraic last-flag family is singular at the original boundary point on every fibre.'}

def main():
    dims,products,lists,_,_=M.M.setup();assert dims==[6,13,19]
    print(json.dumps({'original_dimensions':dims,'coefficient_image':coefficient_image(products,lists),
                      'flags':examples(products,lists),'exceptional':exceptional(products,lists),
                      'two_parameters':two_parameters(),
                      'strong_last_flag':singular_last_flag(products,lists),
                      'scope':'Exact frozen I38 only; full quantified contact proof and geometric certificates are audited in the report. No I39 results imported.'},indent=2))

if __name__=='__main__':main()
