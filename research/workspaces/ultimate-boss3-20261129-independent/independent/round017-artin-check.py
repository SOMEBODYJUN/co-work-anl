"""Exact two-chart obstruction tests on (z^2,w^4) and cubic Newton faces.

All unknown common jets in each required weight layer are independent. The
lower overlap and the shifted homogeneous calculations use the same inverse
series with a different grading. Run with Python and SymPy beside I16.
"""
from collections import defaultdict
from pathlib import Path
import runpy
import sympy as sp

prior = runpy.run_path(str(Path(__file__).with_name('round016-artin-check.py')))
partitions, inverse_scalar = prior['partitions'], prior['inverse_scalar']


def low(gap, through, **specific):
    """The (2,1)-weighted window above 12-4*j, with the socle set to one."""
    values = dict(specific, b12=0, b13=1)
    floor = lambda j: 12 - 4*j

    def regular(prefix, lower, cap):
        result = {}
        for i in range(cap//2+1):
            for j in range(cap-2*i+1):
                if 2*i+j >= lower:
                    name = f'{prefix}{i}{j}'
                    result[i,j] = values.get(name, sp.Symbol(name))
        return {ij:v for ij,v in result.items() if v != 0}

    data = {2:regular('b', 4, 4+gap)}
    forbidden = {}
    for order in range(3, through+1):
        diff = defaultdict(int)
        for parts in partitions(order-1, order-2):
            term = {(0,0): inverse_scalar(order, parts)}
            cap = gap
            for h in parts:
                cap += floor(h+1)
                new = defaultdict(int)
                for (i,j),v in term.items():
                    for (k,l),u in data[h+1].items():
                        if 2*(i+k)+j+l <= cap:
                            new[i+k,j+l] += v*u
                term = new
            bidegree = 1-len(parts)
            for (i,j),v in term.items():
                diff[i+2*bidegree,j+4*bidegree] += v
        fpart = regular('c' if order == 3 else f'k{order}_', 0, floor(order)+gap)
        for (i,j),v in diff.items():
            if i < 0 and j < 0:
                forbidden[order,i,j] = sp.expand(v)
            elif i < 0:
                fpart[i,j] = -sp.expand(v)
        data[order] = fpart
    return forbidden


def face(a, b, z_weight, quadratic_weight, initial, common, through):
    """Write each homogeneous numerator as w^W times a Laurent poly in z/w^e."""
    p_weight = a*z_weight+b
    data = {2:initial}
    forbidden = {}
    for order in range(3,through+1):
        weight = p_weight-(order-1)*(p_weight-quadratic_weight)
        diff = defaultdict(int)
        for parts in partitions(order-1,order-2):
            term = {a*(1-len(parts)): inverse_scalar(order, parts)}
            for h in parts:
                new = defaultdict(int)
                for i,v in term.items():
                    for k,u in data[h+1].items():
                        new[i+k] += v*u
                term = new
            for i,v in term.items():
                diff[i] += v
        fpart = dict(common.get(order,{}))
        for i,v in diff.items():
            if i < 0 and z_weight*i > weight:
                forbidden[order,i] = sp.expand(v)
            elif i < 0:
                fpart[i] = -sp.expand(v)
        data[order] = fpart
    return forbidden


def equal(a,b):
    assert sp.expand(a-b) == 0


def unit_ideal(eqs, variables):
    basis = sp.groebner(list(eqs), *variables, domain=sp.QQ, order='grevlex')
    assert [p.as_expr() for p in basis.polys] == [1], basis


def check():
    A,G,X,Y,C,L,Z,H = sp.symbols('b20 b04 b21 b05 c00 c01 b30 c10')
    equations = low(2,5)
    U = 2*G*X+2*A*Y-L
    equal(equations[4,-1,-1],5*(2*A*G-C))
    equal(equations[5,-2,-2].subs(C,2*A*G),-3*(U**2-4*A*G))
    equal(equations[5,-1,-4].subs(C,2*A*G),-12*A*U)
    left = low(3,6,b20=1,b04=0,c00=0,c01=2*Y)
    equal(left[5,-1,-3]/(-2)-3*left[6,-1,-7]/56,-2)

    right = low(3,5,b20=0,b04=1,c00=0,c01=2*X)
    equal(right[5,-2,-1],12*(X+2*Z-H))
    right = low(4,6,b20=0,b04=1,c00=0,c01=2*X,c10=X+2*Z)
    equal(right[6,-2,-4],-7*X**2)
    equal(right[5,-1,-2].subs(X,0),12*Z)

    y,u,v = sp.symbols('y u v')
    for normalized_x in (0,1):
        equations = face(2,4,2,5,{0:y,1:1,2:normalized_x},
                         {3:{0:u,1:v}},7)
        unit_ideal(equations.values(),(y,u,v))

    a,b,c,x,y,z,k = sp.symbols('a b c x y z k')
    equations = face(2,4,1,4,{0:1,1:1,2:a,3:b,4:c},
                     {3:{0:x,1:y,2:z},4:{0:k}},7)
    U,V,W = sp.symbols('U V W')
    reduced = {ij:sp.expand(val.subs({x:U+2*a,y:V+2*b,z:W+2*c}))
               for ij,val in equations.items()}
    for key,var in [((5,-1),k),((6,-3),V),((7,-5),U),((6,-2),W)]:
        p = sp.Poly(reduced.pop(key),var)
        assert p.degree()==1 and p.LC().is_Rational and p.LC()!=0
        solution = -p.TC()/p.LC()
        if var==U:
            equal(solution,sp.Rational(19,20))
        reduced = {ij:sp.factor(val.subs(var,solution)) for ij,val in reduced.items()}
    unit_ideal(reduced.values(),(a,b,c))

    # A genuine local sixth with nonzero socle. The reverse cubic bijects all
    # lower normalized charts after truncating its inverse to degree five.
    r,t = sp.symbols('r t')
    def inverse_coefficient(j):
        return sp.expand(sp.series((1-t+r*t*t)**(-j),t,0,j).removeO()).coeff(t,j-1)/j
    p6,p7 = inverse_coefficient(6),inverse_coefficient(7)
    equal(p6,14*(2*r**2-6*r+3))
    assert sp.resultant(p6,p7,r) != 0

    # A cubic Newton face may be reversed to put a nonzero inner coefficient
    # in the first slot; a constant time rescaling then makes that slot one.
    equations = face(3,3,1,3,{0:a,1:1,2:b,3:c},{3:{0:x}},5)
    unit_ideal(equations.values(),(a,b,c,x))
    print('All (2,4) coefficient branches fail by order seven; a sixth exists locally.')
    print('Both mixed coefficients on the cubic Newton face vanish by order five.')


if __name__ == '__main__':
    check()
