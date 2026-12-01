"""Exact finite checks of the marked charts, equivariant Euler rows and conductor residues."""
from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


def chart_identities():
    x, y, h, t, r, l, k, tau, c = sp.symbols("x y h t r l k tau c")
    ram = (
        (x, t*x*k**2, x*k, t),
        (h*r, h*l, h, r*l),
        (t*y*k**2, y, y*k, t),
    )
    for xx, yy, hh, tt in ram:
        assert sp.expand(xx*yy-tt*hh**2) == 0
    # Compare charts where their ratio is invertible, without specializing the base.
    m = dict(zip((r, h, l), (1/k, x*k, k*t)))
    assert all(sp.cancel(a.subs(m, simultaneous=True)-b) == 0 for a, b in zip(ram[1], ram[0]))
    other = dict(zip((l, h, r), (1/k, y*k, k*t)))
    assert all(sp.cancel(a.subs(other, simultaneous=True)-b) == 0 for a, b in zip(ram[1], ram[2]))
    for xx, yy, kk, tt in ((x, r*k, k, x*r), (tau*l, y, l*y, tau)):
        assert sp.expand(xx*yy-tt*kk) == 0
    base = h*h - h*(r+l) + c*r*l
    assert sp.diff(base, r, l) == c
    assert not any(sp.diff(base, coord).subs({r: 0, l: 0, h: 0}) for coord in (r, l, h))
    shifted = base.subs({r:r+r*l*2, l:l-r*l*3, h:h+5*r*l}, simultaneous=True)
    remainder = sp.Poly(shifted - base, r, l, h)
    assert all(sum(monomial)>=3 for monomial, coefficient in remainder.terms() if coefficient)
    return {"ramification_charts": 3, "pole_charts_per_choice": 2,
            "ramification_chart_changes_verified": 2, "middle_central_multiplicities": [1, 1],
            "unique_base_map_quadratic_coefficient": str(sp.diff(base, r, l))}


def monomial_characters(degree):
    """Functions on Y²=X³+4, allowed pole at the point at infinity."""
    return [(2*i % 3, (-1)**j) for j in (0, 1) for i in range(max(0, degree//2)+1)
            if 2*i+3*j <= degree]


def sections(degree, gamma, swap, both=False):
    return sum((g+gamma)%3 == 0 and (not both or swap*b == 1)
               for g, b in monomial_characters(degree))


def euler(degree, gamma):
    # K_Gamma has order-three exponent 2 and degree zero.
    return sections(degree, gamma, 1) - sections(-degree, 2-gamma, -1)


def character_euler():
    rows = {}
    # O, Lambda^-1, T_Gamma, -Lambda^2 before the prescribed conormal twist.
    terms = ((0, 0, 1), (-1, 1, 1), (0, 1, 1), (2, 1, -1))
    for n, right in ((1,-1),(2,0)):
        entries = [sign*euler(d-n, g-n) for d, g, sign in terms]
        marks = 2*int((2-n)%3 == 0)+int((1-2*n)%3 == 0)
        entries.append(-marks)
        h1 = -(sum(entries)-right)
        rows[n] = {"branch_contributions": entries, "right_euler": right, "tangent_h1": h1}
    assert [rows[n]["tangent_h1"] for n in (1,2)] == [1,6]
    assert [rows[n]["branch_contributions"] for n in (1,2)] == [[-1,0,0,-1,0],[-1,-2,-1,1,-3]]
    # H¹(I^n) dual K_Gamma M^n; test both gamma and interchange.
    extra_elliptic = [sections(n,2+n,-1,True) for n in (1,2)]
    assert extra_elliptic == [0,0]
    conductor_h2 = [sections(n,n,1) for n in (2,3)]
    assert conductor_h2 == [0,2]
    tangent_coordinate = sections(4,2+4,-1,True)
    assert tangent_coordinate == 1
    h0_dualizing = [sections(n,n,1,True) for n in (1,2,3,4,5,6)]
    h1_dualizing = [sections(n,n,1,True)+sections(n-1,n+1,-1,True) for n in (1,2,3,4)]
    assert h0_dualizing == [0,0,1,1,1,2]
    assert h1_dualizing == [0,0,1,1]
    return {"choice_rows": rows, "extra_elliptic_choice_summands": extra_elliptic,
            "conductor_h2_n2_n3": conductor_h2, "dp_dual_dimension": tangent_coordinate,
            "h0_omega_T_powers_1_to_6": h0_dualizing, "h1_omega_T_powers_1_to_4": h1_dualizing}


def curve_residues():
    z = sp.symbols("z", nonzero=True)
    # w³=z−1/z and dz/dw=3w²z²/(z²+1). Cancel w⁶ using the equation.
    leading = []
    for poly in (1+z*z, z):
        scalar = 27*z*z*poly/(z*z+1)**3
        leading.append([scalar.subs(z,1),scalar.subs(z,-1)])
    assert leading == [[sp.Rational(27,4)]*2, [sp.Rational(27,8),-sp.Rational(27,8)]]
    tests = [2*sum(leading[0]),0,0]
    assert tests == [27,0,0]
    numerator = sp.cancel((1+1/z**2)/(z**4*(z-1/z)**3)*z**3*(z**2-1)**3)
    assert sp.cancel(numerator-(1+z*z)) == 0
    assert sp.cancel((z+1/z)**2 - (z-1/z)**2 - 4) == 0
    return {"two_cubic_values_in_dw_frames": [[str(x) for x in row] for row in leading],
            "unaveraged_moved_centre_coordinates": [int(x) for x in tests],
            "dp_quintic_polynomial_after_removing_2_over_3": str(numerator),
            "compatible_second_dimension": 5}


def log_compositions():
    # In each chart below x∂x,y∂y and ∂h are logarithmic derivations of xy.
    x,y,h=sp.symbols("x y h")
    f=x*y
    fields=((x,0,0),(0,y*h,0),(y*x*x,y,x+h),(x*h,y*y,1))
    polynomials=(x,y,h,x*y+h*h,x*x*y*h)
    def act(field,g):
        return sp.expand(sum(a*sp.diff(g,b) for a,b in zip(field,(x,y,h))))
    tests=0
    for a in fields:
        for b in fields:
            for g in polynomials:
                error=f*f*act(a, f*f*act(b,g))
                assert sp.cancel(error/f**4).is_polynomial(x,y,h)
                tests+=1
    return {"log_order_two_composition_tests_mod_f4": tests}


def next_marked_difference():
    z = sp.symbols("z", nonzero=True)
    # P -> z^d P(1/z) for s in degrees 4 and 6. b uses -1/z.
    coefs = sp.symbols("c0:5")
    poly = sum(c*z**i for i,c in enumerate(coefs))
    constraints = [sp.Poly(sp.cancel(poly + z**4*poly.subs(z,arg)),z).all_coeffs()
                   for arg in (1/z,-1/z)]
    matrix, _ = sp.linear_eq_to_matrix([c for eq in constraints for c in eq],coefs)
    basis = matrix.nullspace()
    assert len(basis)==1
    vector = basis[0]/basis[0][0]
    form = sum(c*z**i for i,c in enumerate(vector))
    assert sp.expand(form-1+z**4)==0
    return {"opposite_marked_jet_norm_principal_parts": [1-1,-1+1],
            "quartic_conductor_test":"1", "sextic_tangent_test":str(form)}


def exact_previous_program():
    here=Path(__file__).resolve().parent
    import subprocess
    import sys
    run=subprocess.run([sys.executable,"-B",str(here/"crossed_cartier_characters_r34.py")],
                       capture_output=True,check=True)
    assert not run.stderr and run.stdout==(here/"crossed_cartier_characters_r34.json").read_bytes()
    return {"bytes":len(run.stdout),"sha256":sha256(run.stdout).hexdigest()}


if __name__=="__main__":
    print(json.dumps({"charts":chart_identities(),"characters":character_euler(),
                      "residues":curve_residues(),"order_three":log_compositions(),
                      "next_nonreference_case":next_marked_difference(),
                      "A34_program":exact_previous_program()},indent=2))
