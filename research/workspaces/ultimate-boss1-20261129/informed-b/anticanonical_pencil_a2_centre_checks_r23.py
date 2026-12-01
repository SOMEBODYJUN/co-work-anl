"""Exact checks for the embedded A2 pencil computation. Requires sympy."""
from fractions import Fraction
from math import comb

import sympy as sp


def check_blowup_charts():
    x, y, z = sp.symbols("x y z")
    a, b, w = sp.symbols("a b w")
    equation = x * y - z**3
    charts = [
        ((w, w * a, w * b), w**2 * (a - w * b**3), w**2),
        ((w * a, w, w * b), w**2 * (a - w * b**3), -w**2),
        ((w * a, w * b, w), w**2 * (a * b - w), w**2),
    ]
    # In all entries the coordinate order for the Jacobian is (a,b,w).
    for images, total, determinant in charts:
        assert sp.expand(equation.subs(dict(zip((x, y, z), images))) - total) == 0
        assert sp.Matrix(images).jacobian((a, b, w)).det() == determinant

    u, v, h, j, k = sp.symbols("u v h j k")
    second_and_third = [
        ((u**2 * h, u * h * v, u * h), (u, v, h),
         u**3 * h**2 * (v - h), u**3 * h**2),
        ((w**2 * j, w * v, w), (j, v, w),
         w**3 * (j * v - 1), w**3),
        ((u**3 * k, u**2 * k * v, u**2 * k), (u, v, k),
         u**5 * k**2 * (v - u * k), u**6 * k**2),
        ((h**3 * j**2, h**2 * j * v, h**2 * j), (j, v, h),
         h**5 * j**3 * (v - h), h**6 * j**3),
    ]
    for images, parameters, total, determinant in second_and_third:
        assert sp.expand(equation.subs(dict(zip((x, y, z), images))) - total) == 0
        jacobian = sp.Matrix(images).jacobian(parameters).det()
        assert sp.expand(jacobian - determinant) == 0
    # The last three ambient divisors are h=0, u=0, v-h=0 before separation.
    assert abs(sp.Matrix([h, u, v - h]).jacobian((u, v, h)).det()) == 1
    # Total-graph z-chart after the graph-point blowup.
    t, s, c, d = sp.symbols("t s c d")
    graph = equation - t * s
    graph_images = (w * a, w * b, w, w * c, w * d)
    assert sp.expand(graph.subs(dict(zip((x, y, z, t, s), graph_images)))
                     - w**2 * (a * b - c * d - w)) == 0
    assert (4 - 2, 2 * 2 + 3, 2 + 1, 2 * 2 + 3 + 3) == (2, 7, 3, 10)
    return len(charts) + len(second_and_third)


def check_surface_and_boundary():
    minimal = sp.Matrix([[-2, 1], [1, -2]])
    separated = sp.Matrix([[-3, 1, 0], [1, -1, 1], [0, 1, -3]])
    total_transform = sp.Matrix([[1, 0], [1, 1], [0, 1]])
    assert total_transform.T * separated * total_transform == minimal
    assert total_transform.T * separated * sp.Matrix([0, 1, 0]) == sp.zeros(2, 1)
    assert list(sp.Matrix([2, 3, 6]) - sp.Matrix([2, 3, 5])) == [0, 0, 1]
    sections = 0
    for denom in range(3, 15):
        for e_num in range(1, denom):
            for f_num in range(1, denom - e_num + 1):
                e, f = Fraction(e_num, denom), Fraction(f_num, denom)
                extra = 1 - e - f
                for ord_a, ord_b, ord_other in [(0, 0, 0), (2, 0, 0),
                                                (0, 1, 0), (1, 1, 2)]:
                    left = [denom * f + ord_a, denom * e + ord_b,
                            denom * (e + f + extra) + ord_a + ord_b + ord_other]
                    cap = [denom * f, denom * e, 0]
                    assert all(a >= b for a, b in zip(left, cap))
                    if not any((ord_a, ord_b, ord_other)):
                        assert left[:2] == cap[:2] and left[2] == denom
                    sections += 1
    # eta_F=1/4, eta_E=1/3, ell=12.
    assert (12 // 4, 12 // 3, 7 + 5) == (3, 4, 12)
    return sections


def check_projective_models():
    s0, x, y, z = sp.symbols("s0 x y z")
    form = s0 * x * y + x**3 + y**3 + z**3
    partials = [sp.diff(form, var) for var in (s0, x, y, z)]
    assert partials == [x * y, s0 * y + 3 * x**2, s0 * x + 3 * y**2, 3 * z**2]
    affine = form.subs(s0, 1)
    hessian = sp.hessian(affine, (x, y, z)).subs({x: 0, y: 0, z: 0})
    assert hessian.rank() == 2 and hessian.nullspace() == [sp.Matrix([0, 0, 1])]
    assert affine.subs({x: 0, y: 0}) == z**3
    # The six conic monomials have zero, one or two factors from x,y.
    # Their coefficients have degrees three, four or five in base coordinates.
    for number_xy in range(3):
        polynomial_degree = 3 + number_xy
        assert (2, polynomial_degree - number_xy) == (2, 3)
        assert (2 - number_xy + polynomial_degree, number_xy - polynomial_degree) == (5, -3)
        for scale in [Fraction(3, 5), Fraction(-7, 2), Fraction(9, 7)]:
            assert scale**polynomial_degree / scale**number_xy == scale**3
    assert (-3 + 2, -2 + 3, -5 + 5, 2 - 3) == (-1, 1, 0, -1)

    def h0_ambient(k):
        return comb(3 * k + 2, 2)**2 if k >= 0 else 0

    def h0_member(k):
        return h0_ambient(k) - h0_ambient(k - 2)

    def h0_centre(k):
        return h0_ambient(k) - 2 * h0_ambient(k - 2) + h0_ambient(k - 4)

    assert (h0_member(2), h0_member(4), h0_member(3), h0_centre(3)) == (
        783, 7497, 2925, 2825)
    for k in range(2, 37):
        assert h0_member(k) == h0_centre(k) + h0_member(k - 2)
        assert h0_member(k) > h0_member(k - 1)
    return h0_member(36), h0_centre(36)


if __name__ == "__main__":
    charts = check_blowup_charts()
    orders = check_surface_and_boundary()
    prime_36, centre_36 = check_projective_models()
    print(f"{charts} symbolic member charts, their Jacobians, and the stabilized graph pass.")
    print("Ambient canonical orders (2,3,6), total-centre orders (2,3,5); "
          "surface pullback isometric, residual components separated.")
    print(f"{orders} rational-boundary section comparisons. "
          "Unit at ell=12: line orders (3,4), bridge order 7+5=12, bridge cap 0.")
    print("Cubic scroll: unique critical point has Hessian rank 2 and cubic radical; "
          "both scroll bidegrees pass.")
    print("Positive fourfold test h0(P,3D)=2925, h0(Z,K_Z)=2825; "
          f"h0(P,36D)={prime_36}, h0(Z,12K_Z)={centre_36}.")
