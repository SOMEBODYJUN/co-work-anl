"""Independent exact arithmetic for the B23 reconstruction, using Python and SymPy."""

from collections import Counter
from itertools import combinations, product
import json

import sympy as sp

Q = sp.Rational


def require_zero(expression):
    assert sp.cancel(expression) == 0


def symbolic_checks():
    p, b, q, k, g11, g12, g22 = sp.symbols("p b q k g11 g12 g22")
    a, d, twist = p+b, q+b, k+p+q+b
    square1 = -a*a + 2*a*twist - g11
    square2 = -d*d - g22
    mixed = -a*d + d*twist - g12
    total = (
        3*(d*square1 + a*square2)
        - 3*b*(square1 + 2*mixed + square2)
        - 3*b*b*(a+d) + 12*b**3
    )
    det = p*q-b*b
    height = k - (q*g11-2*b*g12+p*g22)/(2*det)
    offset = (p+q-b)/2 + (p-b)*(q-b)*b/(2*det)
    require_zero(total-6*det*(height+offset))
    t, loss = q-b*b/p, b*(1-b/p)
    require_zero(2*offset-p-t+loss**2/t)
    radius = 3*loss/(8*t)
    first = p+t*(1-2*radius/3+radius**2)
    second = p-loss+t*(1+radius)**2
    require_zero(first-second)
    require_zero(offset-first/2-loss*(1-Q(73,16)*loss/t)/8)
    n, r, order, negdeg, j = sp.symbols("n r order negdeg j")
    h1 = sp.summation(j*(n*negdeg-j), (j, 1, r))
    lead = sp.expand(h1.subs(r,n*order)).coeff(n,3)
    require_zero(6*lead-3*negdeg*order**2+2*order**3)
    return ["original cubic", "offset", "balanced bounds", "half gap", "jet coefficient"]


def root_coordinates():
    axes = [sp.eye(8).col(i) for i in range(8)]
    branch = sp.Matrix([-1,-1,-1,1,1,1,1,-1])/2
    simple = [branch] + [axes[i]-axes[i+1] for i in range(6)] + [axes[6]+axes[7]]
    basis = sp.Matrix.hstack(*simple)
    assert abs(basis.det()) == 1
    integral = [
        e*axes[i]+f*axes[j] for i,j in combinations(range(8),2)
        for e,f in product((-1,1), repeat=2)
    ]
    halves = [sp.Matrix(signs)/2 for signs in product((-1,1),repeat=8) if signs.count(-1)%2==0]
    roots = integral+halves
    assert len(roots)==240
    dominant = [v for v in roots if min(basis.T*v)>=0]
    assert len(dominant)==1
    highest = basis.inv()*dominant[0]
    corners = [basis.T.inv().col(i)/highest[i] for i in range(8)]
    radii = [v.dot(v) for v in corners]
    assert list(highest)==[3,2,4,6,5,4,3,2]
    assert radii==list(map(Q, ["8/9","1","7/8","5/6","4/5","3/4","2/3","1/2"]))
    return basis, {"root_count":len(roots),"marks":list(highest),"alcove_squared_radii":radii}


def clipped_simplex():
    # Enumerate all rank-eight active systems, independently of clipping edges.
    axes = [sp.eye(8).row(i) for i in range(8)]
    constraints = [(axes[0],1)] + [(axes[i+1]-axes[i],0) for i in range(7)]
    constraints += [(-axes[7],0), (sum(axes[1:7],sp.zeros(1,8)),3)]
    vertices = set()
    for selected in combinations(constraints,8):
        matrix = sp.Matrix.vstack(*(row for row,limit in selected))
        if matrix.det()==0:
            continue
        point = matrix.inv()*sp.Matrix([limit for row,limit in selected])
        if all((row*point)[0]<=limit for row,limit in constraints):
            vertices.add(tuple(point))
    values = Counter(sum(a*a for a in v)+3-4*v[0] for v in vertices)
    assert len(vertices)==21 and max(values)==3
    return {"active_systems":45, "vertices":len(vertices),
            "maximum":max(values), "maximizers":values[max(values)],
            "value_multiplicities":{str(k):v for k,v in sorted(values.items())}}


def binary_minimum():
    def form(x,y):
        return 2*x[0]*y[0]+x[0]*y[1]+x[1]*y[0]+3*x[1]*y[1]

    candidates = []
    for a,b,c,d in product(range(-2,3),repeat=4):
        if abs(a*d-b*c)!=1 or a*a+b*b+c*c+d*d>=9:
            continue
        v,w = (a,c),(b,d)
        candidates.append((5*form(v,v)+4*form(w,w)-4*form(v,w),[a,b,c,d]))
    cost = min(c[0] for c in candidates)
    assert cost==18
    return {"tested":len(candidates), "minimum_times_8":cost,
            "minimizers":[word for value,word in candidates if value==cost]}


def uniform_margins():
    ratios = []
    for p,b,q in product([Q(31,16),Q(33,16)], [Q(15,16),Q(17,16)], [Q(47,16),Q(49,16)]):
        ratios.append(b*(p-b)/(p*q-b*b))
    ratio = max(ratios)
    loss_min = Q(105,248)
    half_gap = loss_min*(1-Q(73,16)*ratio)/8
    s, mesh = Q(1,1200), Q(1,2**48)
    eta = s**3/72
    # Differentiate the three explicitly displayed pieces of the original cubic.
    d1 = 6*(6*20+50)
    d2 = 3*(4*36+8*5*6*3)
    d3 = 3*(125+125+350)
    assert [d1,d2,d3]==[1020,2592,1800]
    remaining_degree = half_gap-s-57*2*mesh
    remaining_volume = s**3/2-(6000+171*s*s)*2*mesh
    assert remaining_degree>0 and remaining_volume>0
    p,b,q = map(Q,(2,1,3))
    t,loss = q-b*b/p,b*(1-b/p)
    bound = p+t-loss/4+9*loss**2/(64*t)
    assert bound==Q(2809,640) and Q(11,5)-bound/2==Q(7,1280)
    assert ratio==Q(136,631) and half_gap==Q(2205,2503808)
    assert half_gap-s>Q(1,25000) and Q(87,16)<6
    return {"max_ratio":ratio,"box_half_gap":half_gap, "central_radius_squared_bound":bound,
            "central_half_gap":Q(11,5)-bound/2,"eta":eta, "volume_floor":s**3/2,
            "gradient_parts":[d1,d2,d3],"remaining_degree_after_mesh":remaining_degree,
            "remaining_volume_after_mesh":remaining_volume}


def six_points(euclidean_simple):
    unit = [sp.eye(10).col(i) for i in range(10)]
    H,O = unit[0],unit[9]
    fibre = 3*H-sum(unit[1:],sp.zeros(10,1))
    J = sp.diag(1,*([-1]*9))

    def intersection(u,v):
        return (u.T*J*v)[0]

    def project(v):
        degree = intersection(fibre,v)
        return v-degree*O-(degree+intersection(O,v))*fibre

    A = unit[1]+unit[2]+unit[3]
    N = H-unit[4]
    marked = sp.Matrix.hstack(H-A,*(unit[i]-unit[i+1] for i in range(1,8)))
    assert euclidean_simple.T*euclidean_simple == -marked.T*J*marked

    def e8(v):
        return euclidean_simple.T.inv()*(-marked.T*J*project(v))

    m1,m2,r = e8(A),e8(A)+e8(N)/2,e8(unit[5]-unit[6])
    pairs = [(e8(unit[i]),e8(unit[j])) for i,j in product((1,2,3),repeat=2) if i!=j]
    directions = [[u for u,v in pairs], [v for u,v in pairs], [u+v for u,v in pairs]]
    fibres = [sorted(Counter(map(tuple,coord)).values()) for coord in directions]
    assert fibres==[[2,2,2]]*3
    assert all(max(u.dot(u),v.dot(v))<16 for u,v in pairs)
    C1,C2 = 2*A+2*fibre-N, 2*N
    s1,s2 = e8(C1)/4,e8(C2)/4
    assert [s1.dot(s1),s1.dot(s2),s2.dot(s2)]==[Q(7,4),1,1]
    T = sp.Symbol("T")
    left,right,k = m1-T*r, m2-3*T*r, 2+3*T
    inv = k-(3*left.dot(left)-2*left.dot(right)+2*right.dot(right))/10
    actual_degree = 4*k+26-left.dot(e8(C1))-right.dot(e8(C2))
    original = sp.expand(30*inv+66)
    require_zero(inv+Q(12,5)-3*T*(1-T))
    require_zero(actual_degree-12*T)
    for u,v in pairs:
        ell = k-left.dot(u)-right.dot(v)+u.dot(u)+u.dot(v)+Q(3,2)*v.dot(v)
        require_zero(ell+1-3*T)
    negdeg=1-3*T
    full=sp.expand(original+6*negdeg**3)
    require_zero(full-(36*T+72*T**2-162*T**3))
    rows = []
    for at,order in [(Q(1,100),Q(19,20)),(Q(1,25),Q(17,20))]:
        buffered = (original+6*(3*negdeg*order**2-2*order**3)).subs(T,at)
        step = Q(1,10**7)
        assert buffered>(6000+6*3*57)*step and negdeg.subs(T,at)-57*step>order
        assert min(1-4*step/3-order,2-4*step-2*order)>0
        assert left.subs(T,at).dot(left.subs(T,at))<16
        assert right.subs(T,at).dot(right.subs(T,at))<25 and k.subs(T,at)<3
        rows.append({"parameter":at, "height":inv.subs(T,at),"named_degree":12*at,
                     "cube":original.subs(T,at),"six_full":full.subs(T,at),
                     "buffered":buffered,"order":order})
    assert rows[0]["cube"]+5==Q(-109,1000)
    return {"occupancies":fibres,"slope_gram":[s1.dot(s1),s1.dot(s2),s2.dot(s2)],
            "endpoints":rows}


def main():
    simple, roots = root_coordinates()
    checks = {"symbolic":symbolic_checks(), "root_system":roots, "half_simplex":clipped_simplex(),
              "binary":binary_minimum(),"box":uniform_margins(),"six":six_points(simple)}
    print(json.dumps(checks,indent=2,sort_keys=True,default=str))


if __name__=="__main__":
    main()

