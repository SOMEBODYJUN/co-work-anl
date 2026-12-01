"""Independent local conic, Kummer-character and crossed cubic differential calculations for A33."""
import json
import sympy as sp


def conic():
    a, b, c, d, x, y, h = sp.symbols("a b c d x y h")
    quad = x*x - d + h*(a*h+b+c*x)
    homogeneous = x*x-d*y*y+h*(a*h+b*y+c*x)
    twice_matrix = sp.hessian(homogeneous, (h,y,x))
    det4 = sp.factor(twice_matrix.det()/2)
    assert sp.expand(det4 - (-4*a*d-b*b+c*c*d)) == 0
    assert det4.subs(d,0) == -b*b
    assert sp.diff(quad,h).subs({x:0,h:0}) == b
    return {"four_times_determinant":str(det4),"on_branch":str(det4.subs(d,0)),
            "normal_component_on_branch":"b"}


def substitutions():
    z,y = sp.symbols("z y")
    rhs=(z*z-1)**2*(z*z+1)
    for transform in (1/z,-1/z):
        assert sp.factor(rhs.subs(z,transform)-rhs/z**6)==0
    eig = sp.factor(((y/z)/(-1/z+sp.I))/(y/(z+sp.I)))
    assert eig==-sp.I
    # zeta_6 times (-i) equals zeta_12^(-1).
    assert (2+9)%12==11
    crossed=(z*z-1)/z
    assert sp.factor(crossed.subs(z,1/z)+crossed)==0
    assert sp.factor(crossed.subs(z,-1/z)-crossed)==0
    # Pullbacks of (t-1)/t^j (dz/z)^6 to the ORIGINAL cubic curve.
    t=((z*z-1)/(z*z+1))**2
    rows={}
    for j in (1,2):
        coefficient=sp.factor((t-1)/t**j/z**6)
        # ord_z of the differential coefficient. At infinity dz^6 contributes -12.
        def order_at(expr,point):
            num,den=[sp.Poly(part,z,extension=sp.I) for part in sp.fraction(sp.cancel(expr))]
            def multiplicity(poly):
                order=0
                while poly.eval(point)==0:
                    poly=sp.div(poly,sp.Poly(z-point,z),extension=True)[0]
                    order+=1
                return order
            return multiplicity(num)-multiplicity(den)
        num,den=[sp.Poly(part,z) for part in sp.fraction(coefficient)]
        orders=[order_at(coefficient,a) for a in (1,-1,sp.I,-sp.I,0)]
        orders.append(den.degree()-num.degree()-12)
        upstairs=[m*n+6*(m-1) for n,m in zip(orders,(3,3,1,1,3,3))]
        rows[str(j)]=upstairs
    assert rows=={"1":[6,6,0,0,0,0],"2":[0,0,2,2,0,0]}
    assert all(min(pair)==0 for pair in zip(*rows.values()))
    return {"sixth_root_b_eigenvalue_before_gamma":str(eig),
            "crossed_6K_orders_at_1_minus1_i_minusi_0_infinity":rows}


def vertical():
    # In the six-triple model average-positive degree permits at most two
    # unit reduced components. Try all allocations directly, independently
    # of the sequential argument concentrating both units in the r orbit.
    lists=[]
    for i in range(6):
        for j in range(i,6):
            c=[0]*6
            c[i]+=1
            c[j]+=1
            lists.append(tuple(c))
    from itertools import product
    feasible=[]
    for m in product(range(3),repeat=6):
        if (m[0]+m[1]-2)%3 or (m[4]+m[5]-2)%3:
            continue
        for c in lists:
            # theta fixes s marks and exchanges b and r pairs.
            pm=(m[0],m[1],m[3],m[2],m[5],m[4])
            if all((x+y+n-z)%3==0 for x,y,n,z in zip(m,pm,c,(4,4,0,0,0,0))):
                feasible.append((m,c))
    assert not feasible
    return {"vertical_discriminant_allocations":len(lists),"survivors":len(feasible)}


if __name__=="__main__":
    print(json.dumps({"discriminant":conic(),"kummer":substitutions(),"six_triples":vertical()},indent=2))
