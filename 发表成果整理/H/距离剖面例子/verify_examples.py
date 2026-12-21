#!/usr/bin/env python3
"""Exact algebra for five fixed examples; finite runs supplement the proofs."""
import json
import platform
from pathlib import Path
import sympy as s

R = s.Rational
I = s.eye(2)
t, a = s.symbols('t a', real=True)
u, n, p = s.symbols('u n p', real=True)
report = {'environment': {'python': platform.python_version(), 'sympy': s.__version__},
          'method': 'Exact rational/symbolic identities; displayed decimals evaluated at 40 digits.',
          'examples': {}}

def zero(x):
    if isinstance(x, s.MatrixBase):
        assert all(s.simplify(z) == 0 for z in x), x
    else:
        assert s.simplify(x) == 0, x

def display(x):
    return {'exact': str(s.factor(x)), 'decimal': str(s.N(x, 40))}

def projector(M, B):
    return B * (B.T*M*B).inv() * B.T*M

def profile(M, B, y, v):
    P = projector(M, B)
    D = (v.T*M*v)[0]
    z = y+t*v
    H = s.factor((z.T*M*(s.eye(M.rows)-P)*z)[0]/D-t*t)
    return H, s.factor(-s.diff(H,t,2)/2), s.factor(s.diff(H,t).subs(t,1))

def identity(H, kappa, m):
    zero(H.subs(t,1-a)+(1-a)**2 - (H.subs(t,1)+1-a*(2+m-a*(1-kappa))))

# 1: exact curved boundary derivative and a failing relaxed edge.
H = 5-2*s.sqrt(4+t*t)
k = -s.diff(H,t,2)/2
zero(k-4/(4+t*t)**R(3,2))
zero(k.subs(t,R(3,2))-R(32,125))
zero(s.diff(k,t)+12*t/(4+t*t)**R(5,2))
m = s.diff(H,t).subs(t,1)
kb, alpha = R(32,125), R(5,2)
zero(2-alpha*(1-kb)-R(7,50))
gap = H.subs(t,1)-alpha*m-kb*alpha**2-H.subs(t,1-alpha)
assert gap > 0
report['examples']['1_disk'] = {
    'H': str(H), 'curvature': str(k), 'segment': ['-3/2','3/2'],
    'kappa_lower': display(kb), 'm': display(m),
    'alpha': display(alpha), 'support_inequality_slack': display(gap),
    'input_distance': display(s.sqrt(5)-1), 'output_distance': display(R(3,2)),
    'positive_kappa_alone_does_not_contract': True}

# 2: genuinely alternating metrics, with cross-metric distance decay.
F = s.Matrix([[0,1],[0,1]])
vm = {}
updates = []
for b in (s.Integer(1),s.Integer(3)):
    M = s.diag(1,b)
    T = (M+F).inv()*M
    y = s.Matrix([0,n]); v = M.inv()*F*y
    H,k,m = profile(M,s.Matrix([1,0]),y,v)
    zero(H-b*(b+2*t-t*t)/(b+1));zero(m)
    identity(H,k,m)
    U = s.simplify(-2*I+3*T);updates.append(U)
    vm[str(b)]={'H':str(H),'kappa':display(k),'m':display(m),
                'same_metric_alpha_upper':display(2/(1-k)),
                'same_metric_distance_ratio':display(abs((b-2)/(b+1)))}
U2 = updates[1]*updates[0]
zero(U2-s.Matrix([[1,-R(3,8)],[0,-R(1,8)]]))
zero(s.Matrix([[1,-R(1,3)]])*U2-s.Matrix([[1,-R(1,3)]]))
cycle=(1-a/2)*(1-a/4)
zero(cycle-((a-3)**2/8-R(1,8)))
zero((cycle-1)-a*(a-6)/8)
runs=0
for j in range(-5,6):
 for l in range(-5,6):
    x=s.Matrix([j,l])
    for iteration in range(12):
        b=s.Integer(1 if iteration%2==0 else 3)
        bp=s.Integer(3 if iteration%2==0 else 1)
        M=s.diag(1,b);T=(M+F).inv()*M
        y=T*x;v=x-y;xp=x-3*v
        zero(b*(xp[1])**2 - (b*((b-2)/(b+1))**2)*(x[1])**2)
        if v != s.zeros(2,1):
            hh,kk,mm=profile(M,s.Matrix([1,0]),y,v)
            zero(bp*xp[1]**2 - bp/b*((b-2)/(b+1))**2*(b*x[1]**2))
            zero(b*xp[1]**2-b*x[1]**2+3*(2-3*(1-kk))*(v.T*M*v)[0])
        x=xp;runs+=1
report['examples']['2_variable_metric']={
    'metrics':vm,'two_step_matrix':str(U2),'two_step_distance_ratio':display(R(1,8)),
    'cross_metric_ratios':[display(s.sqrt(3)/2),display(1/(4*s.sqrt(3)))],
    'point_limit':'(u0-n0/3,0)','exact_trajectory_steps_checked':runs,
    'note':'Common same-step strict decrease range0<alpha<4; exact two-period convergence range0<alpha<6.'}

# 3: actual proximal ALM; invariant plane reached after one relaxed step.
M=s.diag(2,1,1)
F=s.Matrix([[0,-1,0],[-1,R(3,2),1],[0,-1,0]])
B=s.Matrix([1,0,1]);P=projector(M,B);Q=s.simplify(M-M*P)
T=(M+F).inv()*M; U=-2*s.eye(3)+3*T
W=s.Matrix([[-1,0,1]]); E=s.Matrix([[0,1,0]])
zero((W+E/2)*U)
zero(s.Matrix([[2,0,-1]])*U-s.Matrix([[2,0,-1]]))
y=s.Matrix([u,n,u-n/2]);v=M.inv()*F*y
H,k,m=profile(M,B,y,v)
zero(v-s.Matrix([-n/2,n,-n]))
zero(H-(7+14*t-8*t*t)/15);zero(k-R(8,15));zero(m+R(2,15))
identity(H,k,m)
zero(2*(1+m/2)/(1-k)-4)
zero((U*y).T*Q*(U*y)-(y.T*Q*y)/4)
zero(U*s.Matrix([0,2,-1])-s.Matrix([R(3,2),-1,2]))
bad=s.Matrix([0,1,1]);rat=((U*bad).T*Q*(U*bad))[0]/(bad.T*Q*bad)[0]
zero(rat-R(14,5))
Hinner=s.Matrix([[2,-1],[-1,R(7,2)]])
assert Hinner[0,0]>0 and Hinner.det()==6
report['examples']['3_proximal_ALM']={
    'F':str(F),'M':str(M),'subproblem_Hessian':str(Hinner),'invariant_plane':'p-u=-n/2',
    'H_on_plane':str(H),'kappa':display(k),'m':display(m),
    'kappa0_upper':display(2+m),'curvature_upper':display(4),
    'alpha3_ratio_after_first_step':display(R(1,2)),
    'first_step_expansion_counterexample_squared_ratio':display(rat),
    'point_limit':'(2u0-p0,0,2u0-p0)'}

# 4: actual CP sequential update, and distinction between the two anchors.
M=s.Matrix([[1,-R(1,2)],[-R(1,2),1]])
F=s.Matrix([[-R(1,4),R(1,2)],[-R(1,2),1]])
B=s.Matrix([1,R(1,2)]);P=projector(M,B);Q=s.simplify(M-M*P)
T=(M+F).inv()*M
zero(T-s.Matrix([[R(4,3),-R(2,3)],[R(5,12),R(1,6)]]))
zero(P-s.Matrix([[1,0],[R(1,2),0]]))
y=s.Matrix([u,p]);v=M.inv()*F*y
H,k,m=profile(M,B,y,v)
zero(H-(3+6*t-4*t*t)/7);zero(k-R(4,7));zero(m+R(2,7));identity(H,k,m)
U=-2*I+3*T
zero(U.T*Q*U-Q/4)
r=s.Matrix([[-R(1,2),1]]);h=s.Matrix([R(4,3),R(5,3)])
zero(r*h-s.ones(1,1));zero(T-(I-h*r/2))
zero(F*s.Matrix([u,u/2+1])-s.Matrix([R(1,2),1]))
eta_fixed=(F*s.Matrix([u,u/2+1])).dot(s.Matrix([u,u/2+1]))
zero(eta_fixed-(u+1))
report['examples']['4_PDHG']={
    'M_eigenvalues':[display(R(1,2)),display(R(3,2))],
    'primal_step_times_dual_step_times_Knorm_squared':display(R(1,4)),
    'proximal_subproblem_second_derivatives':['3/4','2'],
    'H':str(H),'kappa':display(k),'eta_in':display(m/2),
    'eta_out':display(s.diff(H,t).subs(t,0)/2),
    'kappa0_upper':display(2+m),'curvature_upper':display(4),
    'alpha3_distance_ratio':display(R(1,2)),
    'classical_two_sided_saddle_exists':False,'fixed_anchor_global_eta':'No finite bound',
    'point_limit':'x0-(p0-u0/2)*(4/3,5/3)'}

# 5: two actual noncommuting, nonmonotone operators and their PSD lift.
A1=s.Matrix([[-1,1],[-1,3]]);A2=s.Matrix([[0,3],[1,-3]])
J1=(I+A1).inv();J2=(I+A2).inv();T=I-J1+J2*(2*J1-I)
zero(T-s.Matrix([[1,-R(2,5)],[0,R(4,5)]]))
assert A1*A2 != A2*A1
F=T.inv()-I;y=s.Matrix([u,n]);v=F*y
H,k,m=profile(I,s.Matrix([1,0]),y,v)
zero(H-(16+8*t-4*t*t)/5);zero(k-R(4,5));zero(m);identity(H,k,m)
U=-2*I+3*T;Q=s.diag(0,1)
zero(U.T*Q*U-4*Q/25)
Qlift=I.row_join(-I);Plift=Qlift.T*Qlift
G=A1.row_join(I).col_join((-I).row_join(A2.inv()))
TL=(Plift+G).inv()*Plift
zero(Qlift*TL-T*Qlift)
kernel=s.Matrix([1,0,1,0])
zero((-2*s.eye(4)+3*TL)*kernel+2*kernel)
W=s.Matrix([[1,-2],[-2,5]])
Hnew,knew,mnew=profile(W,s.Matrix([1,0]),y,v)
zero(knew);zero(mnew-8)
report['examples']['5_DRS']={
    'A1':str(A1),'A2':str(A2),'J1':str(J1),'J2':str(J2),'T':str(T),
    'H':str(H),'kappa':display(k),'m':display(m),
    'kappa0_upper':display(2),'curvature_upper':display(10),
    'alpha3_distance_and_shadow_residual_ratio':display(R(2,5)),
    'fixed_point_limit':'(s0-2n0,0)','original_solution_limit':'(4*(s0-2n0),s0-2n0)',
    'PSD_lift_rank':Plift.rank(),'PSD_lift_dimension':4,'kernel_update_factor':-2,
    'alternate_metric':str(W),'alternate_metric_kappa':display(knew),
    'alternate_metric_eta_in':display(mnew/2)}

report['all_checks_passed']=True
out=Path(__file__).with_name('verification_results.json')
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_checks_passed':True,'examples':5,'exact_trajectory_steps':runs,'output':str(out)},ensure_ascii=False))
