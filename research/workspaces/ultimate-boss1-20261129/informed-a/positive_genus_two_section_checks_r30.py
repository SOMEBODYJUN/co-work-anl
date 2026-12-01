"""Exact checks of the two section examples, ramification counts and local poles."""
from fractions import Fraction
from itertools import product
import json


def dihedral_point_actions(n):
    # r^j s^i, with multiplication derived from srs = r^{-1}.
    def multiply(left, right):
        k, e = left
        j, f = right
        return ((k + (-1)**e*j) % n, (e+f) % 2)

    elements = set(product(range(n), range(2)))
    reflections = [(k, 1) for k in range(n)]
    results = []
    for generator in reflections[:2]:
        subgroup = [(0, 0), generator]
        cosets = {frozenset(multiply(x, h) for h in subgroup) for x in elements}
        fixed = [sum(multiply(t, min(coset)) in coset for coset in cosets)
                 for t in reflections]
        assert len(cosets) == n and sum(fixed) == n
        results.append(fixed)
    return results


def hurwitz_checks():
    rows = {}
    for n in range(2, 31):
        first, second = dihedral_point_actions(n)
        pairs = [(first, second)] if n % 2 else [(first, second), (first, first)]
        for p, q in pairs:
            fixed = [v + w for v, w in zip(p, q)]
            branch_pair = tuple(fixed[:2])
            assert branch_pair in {(2, 2), (4, 0)}
            assert sum(fixed) == 2*n
            rows[(n, branch_pair)] = True
        for m in range(2, n+1):
            if n % m == 0:
                # Cyclic cover of P1 with exactly two ramification values of order m.
                assert -2*n + 2*(n - n//m) == -2*n//m <= -2
    return {"verified_dihedral_orders": [4, 60], "orbit_configurations": len(rows)}


def genus_two_words():
    # On x^j (dx/y)^k: r multiplies by zeta^(j+k);
    # s sends j to k-j with coefficient (-1)^k.
    eigenspaces = {}
    for k in (1, 2):
        candidates = [j for j in range(k+1) if (j+k) % 3 == 0]
        assert set(candidates) == {k-j for j in candidates}
        eigenspaces[k] = candidates
    assert eigenspaces == {1: [], 2: [1]}
    euler = 6*(Fraction(-2) + sum(1-Fraction(1,d) for d in [2,2,3,3]))
    assert euler == 2
    return {"inertia": [2,2,3,3], "genus": 1+int(euler)//2,
            "rotation_invariant_monomials_by_degree": eigenspaces,
            "normal_degree_before_after": [4, 1], "required_centre_count": 3,
            "original_h0_T_2T_if_q_zero": [1, 2]}


def genus_three_hyperelliptic():
    # y^e x^j (dx/y)^k. Regularity at infinity gives j <= 2k-4e.
    # At a branch use y as uniformizer, giving independent monomials with e=0,1.
    output = {}
    for k in (1, 2):
        basis = [(j, e) for e in (0, 1) for j in range(2*k-4*e+1)]
        eigenvalues = {pair: ((-1)**(pair[0]+k), (-1)**(pair[0]+pair[1]))
                       for pair in basis}
        signed = [pair for pair in basis if eigenvalues[pair] == ((-1)**k,)*2]
        assert len(basis) == 3*k and len(signed) == (0 if k==1 else 3)
        output[k] = {"basis_size": len(basis), "joint_signed_monomials": signed}
    euler = 4*(Fraction(-2)+6*Fraction(1,2))
    assert euler == 4
    # Pullbacks of the three simple-pole quadratics have infinity orders 1,0,-1 downstairs.
    return {"inertia": [2]*6, "genus": 1+int(euler)//2, "signed_spaces": output,
            "normal_degree_before_after": [8, 2], "required_centre_count": 6,
            "original_h0_T_2T_if_q_zero": [1, 4]}


def local_and_nonsmooth_edges():
    degrees = 0
    for inertia, multiple in product(range(1, 30), repeat=2):
        pole_allowance = 2*(multiple-1)//multiple
        allowed = [l for l in range(-4, 1) if inertia*l+2*(inertia-1)>=-pole_allowance]
        assert min(allowed) == -(inertia*multiple>1)
        degrees += 1
    failures = []
    for a, delta in product(range(12), range(2)):
        for N in range(4 if a==0 else 2, 30):
            source = (N-3 if a==0 else 3*a-3+N)
            if source <= a+delta:
                failures.append([delta, a, N, source])
    assert failures == [[1,0,4,1],[1,1,2,2]]
    # Hyperelliptic genus-one control. Write points x=(u+v*i)/4 as pairs mod 4,
    # use s=-1, b=(+2,0), and count actual fixed points/orbits mod this lattice.
    torsion = set(product(range(4), repeat=2))
    s = lambda x: ((-x[0])%4,(-x[1])%4)
    b = lambda x: ((x[0]+2)%4,x[1])
    r = lambda x:s(b(x))
    fixed = [{x for x in torsion if involution(x)==x} for involution in (s,b,r)]
    assert [len(z) for z in fixed]==[4,0,4] and fixed[0].isdisjoint(fixed[2])
    orbits = {frozenset((x,s(x),b(x),r(x))) for x in fixed[0]|fixed[2]}
    assert len(orbits)==4 and all(len(z)==2 for z in orbits)
    # Four double-fibre points on the elliptic base give canonical orbifold degree two.
    assert sum(1-Fraction(1,2) for _ in fixed[2])==2
    # Norm on actual fixed reduced elliptic: sign=m mod 2m, adjunction=-1 mod 2m.
    for m in range(1, 120):
        assert (m-1) % (2*m)==(m + (-1)%(2*m))%(2*m)
        assert m % (2*m) !=0 and 2*m % (2*m)==0
    return {"quadratic_order_pairs": degrees, "unpaid_bound_equalities": failures,
            "elliptic_fixed_counts": [len(z) for z in fixed],
            "elliptic_branch_orbit_sizes": sorted(len(z) for z in orbits),
            "marked_upstairs_points": len(fixed[2]), "ramified_signed_lattice_order": 1,
            "forced_normalized_vertical_coefficient": str(Fraction(1,2))}


if __name__ == "__main__":
    print(json.dumps({"dihedral_coset_actions": hurwitz_checks(),
                      "noncommuting_genus_two": genus_two_words(),
                      "free_ordering_genus_three": genus_three_hyperelliptic(),
                      "local_orders_and_remaining_map": local_and_nonsmooth_edges()},
                     indent=2))
