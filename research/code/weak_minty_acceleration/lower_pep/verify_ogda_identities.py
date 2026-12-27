"""Check the scalar components of the vector potential identities exactly.

Run from repository root. Requires SymPy, tested with 1.14.0.
After summation over coordinates, M, H, and T are the nonnegative slacks
of WMVI, Lipschitz at the zero, and Lipschitz at successive queries.
No scalar sign is presumed for these individual components.
"""
import sympy as sp


def check(name, expression):
    remainder = sp.cancel(expression)
    assert remainder == 0, (name, remainder)
    print(name, "remainder", remainder)


def main():
    a, tau, w, g, h, r = sp.symbols("a tau w g h r", real=True)
    u, D = a - tau, 1 - a**2
    z, e = w + a*h, a*(g-h)
    M, H = g*(w + tau*g), w**2 - g**2

    def consecutive_slack(step):
        return (step*g + e)**2 - (r-g)**2

    t = u*(1-a)/(1+a)
    P, P_next = z**2 + a*(g-h)**2, (z-t*g)**2 + a*(r-g)**2
    check("U1_descent", P - P_next - t*u*g**2
          - D/a*(e-t*a*g/(1-a))**2 - 2*t*M - a*consecutive_slack(t))

    s = u*D/(D+2*u*a)
    b = u*a/(D+2*u*a)
    V = (1-b)*z**2 + b*(g-h)**2 - s*a*h**2
    V_next = (1-b)*(z-s*g)**2 + b*(r-g)**2 - s*a*g**2
    check("U2_descent", V - V_next - s*u*g**2
          - 2*(1-b)*s*M - b*consecutive_slack(s))
    check("U2_completion", V - (a*h + (1-b)*w - b*g/a)**2
          - b*u/a*g**2 - b*(1-b)*H - 2*b*(1-b)/a*M)

    A = 1 + D/(u*a)
    check("U2_scaled_completion", (A+1)*a**2*V/b
          - ((A+1)*a**2*h + A*a*w-g)**2
          - A*a**2*H - 2*A*a*M - (2*a*u+D)*g**2)

    # First step for G(y)=y, y_0=z_0=1, g_{-1}=0, g_0=1.
    # An earlier proposed formula for z_1 omitted -a*(g_0-g_{-1}).
    case = {a: sp.Rational(2, 3), tau: 0}
    actual, proposed = (1-s).subs(case), (1+a-s).subs(case)
    assert actual == sp.Rational(29, 39) and proposed == sp.Rational(55, 39)
    print("U2_old_formula_counterexample", actual, "!=", proposed)


if __name__ == "__main__":
    main()
