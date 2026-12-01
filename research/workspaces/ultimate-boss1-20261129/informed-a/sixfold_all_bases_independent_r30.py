"""Different-author checks: actual section characters, reflection group, relative curve tests."""
import json
from itertools import product
from math import comb, gcd


def multiply(p, q):
    a, b, c, d = p
    r, s, t, v = q
    return (a*r+b*t, a*s+b*v, c*r+d*t, c*s+d*v)


def det(p):
    return p[0]*p[3]-p[1]*p[2]


def additive_group_test():
    identity = (1,0,0,1)
    minus = (-1,0,0,-1)
    vertical_zero = (1,0,0,-1)
    vertical_half = (1,1,0,-1)
    circular = (-1,0,2,1)
    mirrors = (vertical_zero, vertical_half, circular)
    assert all(multiply(g,g)==identity and det(g)==-1 for g in mirrors)
    upper = multiply(vertical_zero, vertical_half)
    lower = multiply(minus, multiply(vertical_zero, circular))
    right_angle = multiply(vertical_half, circular)
    assert upper==(1,1,0,1) and lower==(1,0,2,1)
    assert multiply(right_angle,right_angle)==minus
    count, longest=0,0
    for mat in product(range(-9,10), repeat=4):
        if abs(det(mat))!=1 or mat[0]%2!=1 or mat[2]%2:
            continue
        g=mat
        steps=0
        # Left row operations in <upper shear, lower double shear>. Nearest remainder,
        # followed by a usual Euclidean step, reduces the odd first coordinate strictly.
        while g[2]:
            r, _, c, _ = g
            k=min((c//(2*r),c//(2*r)+1),key=lambda h:abs(c-2*r*h))
            g=multiply((1,0,-2*k,1),g)
            assert abs(g[2])<abs(r)
            if g[2]:
                r, _, c, _ = g
                k=min((r//c,r//c+1),key=lambda h:abs(r-c*h))
                g=multiply((1,-k,0,1),g)
                assert abs(g[0])<abs(r)
            steps+=1
        r,b,_,d=g
        assert abs(r)==abs(d)==1
        g=multiply((1,-b*d,0,1),g)
        assert g in (identity,minus,vertical_zero,tuple(-x for x in vertical_zero))
        count+=1
        longest=max(longest,steps)
    # Interior uniqueness on three ray contributions, from exact lengths of eligible columns.
    # For ray (2,1,1), norm of (r,c) is r^2+(r+c)^2; first norm is two.
    for r,c in product(range(-24,25), repeat=2):
        if r%2==1 and c%2==0 and gcd(r,c)==1:
            delta=(r*r-1,c*c,r*r+(r+c)*(r+c)-2)
            assert min(delta)>=0
            assert (delta==(0,0,0))==(c==0)
    return {"mirror_matrices":mirrors,"parabolic_generators":(upper,lower),
            "right_angle_product_squared":multiply(right_angle,right_angle),
            "integral_matrices_reduced":count,"maximum_two_step_passes":longest,
            "hyperbolic_triangle_angles_in_pi_units":["0","0","1/2"],
            "extended_modular_area_index":3}


def fourfold_elliptic_sections():
    rows = []
    for n in range(1,11):
        # The smooth quartic double-cover monic relation reduces each monomial to x^0 or x^1.
        def monomial_count(remaining):
            if remaining<0:
                return 0
            return sum(1 for i in range(remaining+1)
                       for j in range(remaining-i+1)
                       for k in range(remaining-i-j+1))
        plus,minus=monomial_count(n),monomial_count(n-2)
        assert plus==comb(n+3,3) and minus==(comb(n+1,3) if n>=2 else 0)
        d=2  # degree downstairs on E/<epsilon>; its pullback has degree 2d.
        invariant_even=2*d*n*plus
        invariant_odd=d*n*(plus+minus)
        difference=invariant_even-invariant_odd
        assert difference==d*n*(n+1)**2
        rows.append({"m":n,"quartic_plus":plus,"quartic_minus":minus,
                     "elliptic_even_target":invariant_even,"elliptic_odd_target":invariant_odd,
                     "odd_with_order_three_kernel_twist":invariant_odd if n%3==0 else 0})
    return rows


def contracted_curve_table():
    # q is a moving conic; z is an ample test curve in the small exceptional surface,
    # rescaled positively to H-degree one. Point/finite/conic/small contraction tests
    # are annihilators of the true nef support, in coordinates (H,xi).
    supports={"U":(1,1),"V":(1,0),"W":(0,1),"point":(0,0)}
    curves=((0,2),(1,0))
    zero=lambda form,curve: sum(x*y for x,y in zip(form,curve))==0
    rows={}
    for f0,base_line in supports.items():
        admissible=[f for f,line in supports.items()
                    if all(not zero(line,curve) or zero(base_line,curve) for curve in curves)]
        weak=["U","U+","W"] if zero(base_line,curves[1]) else ["U"]
        rank=sum(zero(base_line,q) for q in curves)
        rows[f0]={"fourfold_rank":rank,"regular":admissible,"weak":weak,
                  "regular_target_counts":[len(admissible)*c for c in (1,2,4)]}
    assert rows["W"]["regular_target_counts"]==[2,4,8]
    assert rows["point"]["regular_target_counts"]==[4,8,16]
    # A relative kernel direction has degree Q on the actual primitive column (b,-a).
    slopes=0
    for a,b in product(range(-14,15),repeat=2):
        if gcd(a,b)!=1:
            continue
        k=(b,-a)
        q1=(a*a,a*b,b*b)
        q2=(1,0,1)
        evaluation=lambda q:q[0]*k[0]**2+2*q[1]*k[0]*k[1]+q[2]*k[1]**2
        assert evaluation(q1)==0 and evaluation(q2)>0
        slopes+=1
    return {"bases":rows,"primitive_kernel_degrees_checked":slopes}


if __name__=="__main__":
    print(json.dumps({"actual_degree_twists_and_characters":fourfold_elliptic_sections(),
                      "mirror_and_euclidean_check":additive_group_test(),
                      "contracted_curves":contracted_curve_table()},indent=2))
