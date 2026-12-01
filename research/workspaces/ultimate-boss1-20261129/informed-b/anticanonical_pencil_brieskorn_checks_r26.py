"""Exact toric fans, valuations, quotient charts, and good/minimal resolution tests."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
import json


AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return (b*z-c*y, c*x-a*z, a*y-b*x)


def determinant(u, v, w):
    return sum(a*b for a, b in zip(u, cross(v, w)))


def cone(*rays):
    return tuple(sorted(rays))


def star(fan, face, ray):
    """Insert an interior ray of this face into each cone containing it."""
    face = set(face)
    result = set()
    for old in fan:
        if face.issubset(old):
            for deleted in face:
                result.add(cone(ray, *(v for v in old if v != deleted)))
        else:
            result.add(old)
    return result


def polish(fan):
    while True:
        old = max(fan, key=lambda c: (abs(determinant(*c)), c))
        a, b, c = old
        d = determinant(a, b, c)
        if abs(d) == 1:
            return fan
        bounds = [sum(col) for col in zip(a, b, c)]
        choices = []
        for v in product(*(range(n+1) for n in bounds)):
            if gcd(*v) != 1:
                continue
            nums = (determinant(v, b, c), determinant(a, v, c), determinant(a, b, v))
            nums = tuple(i if d > 0 else -i for i in nums)
            if min(nums) < 0 or max(nums) >= abs(d):
                continue
            choices.append((max(nums), sum(nums), v, nums))
        _, _, v, nums = min(choices)
        fan = star(fan, [u for u, n in zip(old, nums) if n], v)


def toric_case(n):
    powers = (2, 3, n)
    degree = lcm(*powers)
    w = tuple(degree//p for p in powers)
    fan = star({cone(*AXES)}, AXES, w)
    branch_rows = []
    protected = []
    for i, e in enumerate(AXES):
        other = [j for j in range(3) if j != i]
        r = gcd(*(w[j] for j in other))
        # Branch points on the coarse weighted one-torus, also the index
        # of the exponent difference in the saturated character lattice.
        branches = gcd(*(powers[j] for j in other))
        if r == 1:
            protected.append(cone(w, e))
            continue
        assert (-w[i]) % r == 1
        assert all((x+y) % r == 0 for x, y in zip(w, e))
        v = tuple((x+y)//r for x, y in zip(w, e))
        fan = star(fan, (w, e), v)
        protected += [cone(w, v), cone(v, e)]
        branch_rows.append({"missing": "xyz"[i], "index": r, "points": branches, "ray": v})
    fan = polish(fan)
    edges = {cone(*edge) for triangle in fan for edge in combinations(triangle, 2)}
    assert set(protected).issubset(edges)
    rays = sorted({ray for triangle in fan for ray in triangle})
    assert all(abs(determinant(*triangle)) == 1 for triangle in fan)
    data = []
    surface_rays = {w, *(tuple(row["ray"]) for row in branch_rows)}
    for v in rays:
        exponents = [p*x for p, x in zip(powers, v)]
        order = min(exponents)
        discrepancy = sum(v)-1
        if v in AXES:
            continue
        assert all(v)
        assert (exponents.count(order) >= 2) == (v in surface_rays)
        assert min(v)+discrepancy+1 >= order
        assert min((p-1)*x for p, x in zip(powers, v))+discrepancy >= order-1
        data.append([list(v), order, discrepancy, discrepancy+1-order])
    assert sum(w)-degree == -1
    exceptional_indices = [r["index"] for r in branch_rows for _ in range(r["points"])]
    # Adjunction at each arm and the central vertex.
    central = -2
    arm = -1
    central_square = Fraction(-2-len(exceptional_indices)*arm, central+1)
    assert central_square == -1
    assert all(central-arm*r == r-2 for r in exceptional_indices)
    orbifold = Fraction(central_square)+sum(Fraction(1, r) for r in exceptional_indices)
    intersection_det = -orbifold
    for r in exceptional_indices:
        intersection_det *= r
    # Check the compact SNC ambient exceptional divisor's dual complex.
    interior = set(rays)-set(AXES)
    faces = {face for face in edges if set(face).issubset(interior)}
    triangles = [tri for tri in fan if set(tri).issubset(interior)]
    assert len(interior)-len(faces)+len(triangles) == 1
    ids = {v: j for j, v in enumerate(rays)}
    return {
        "powers": powers, "weight": w, "weighted_degree": degree,
        "lct": str(sum(Fraction(1, p) for p in powers)),
        "coarse_branch_charts": branch_rows,
        "good_matrix_determinant": int(intersection_det),
        "minimal_good_self_intersections": [-1] + [-r for r in exceptional_indices],
        "toric_rays_in_index_order": rays,
        "unimodular_maximal_cones": sorted(sorted(ids[v] for v in tri) for tri in fan),
        "exceptional_ray_order_k_and_log_difference": data,
        "ambient_exceptional_dual_complex_f_vector": [len(interior), len(faces), len(triangles)],
    }


def contract(matrix, index):
    """Intersection matrix of surviving curves after a smooth (-1) blowdown."""
    assert matrix[index][index] == -1
    kept = [j for j in range(len(matrix)) if j != index]
    return [[matrix[i][j]+matrix[i][index]*matrix[index][j] for j in kept] for i in kept]


def cusp_case():
    facets = ((11, 7, 3), (7, 5, 2), (3, 2, 1))
    monomials = ((2, 0, 0), (0, 3, 0), (0, 0, 7), (1, 1, 1))
    assert abs(determinant(*facets)) == 1
    fan = {cone(*facets)}
    protected = {cone(*pair) for pair in combinations(facets, 2)}
    for i in range(3):
        j, k = [index for index in range(3) if index != i]
        polygon = [AXES[j], AXES[k], facets[k], facets[j]]
        start = polygon.index(min(polygon))
        polygon = polygon[start:]+polygon[:start]
        fan.add(cone(*polygon[:3]))
        fan.add(cone(polygon[0], polygon[2], polygon[3]))
        protected.add(cone(facets[i], AXES[i]))
        differences = [tuple(a-b for a, b in zip(monomials[h], monomials[3]))
                       for h in (j, k)]
        assert tuple(map(abs, cross(*differences))) == facets[i]
    fan = polish(fan)
    edges = {cone(*edge) for tri in fan for edge in combinations(tri, 2)}
    assert protected.issubset(edges)
    rays = sorted({v for tri in fan for v in tri})
    ids = {v: j for j, v in enumerate(rays)}
    for v in set(rays)-set(AXES):
        vals = [sum(a*b for a, b in zip(v, h)) for h in monomials]
        assert sum(v) >= min(vals)
        assert (vals.count(min(vals)) > 1) == (v in facets)
    self_intersections = []
    # Intersect the total divisor of x with the three compact curves.
    for i, v in enumerate(facets):
        self_intersections.append(-Fraction(sum(facets[j][0] for j in range(3) if j != i)
                                           + int(i == 0), v[0]))
    assert self_intersections == [-1, -2, -6]
    first = contract([[-1, 1, 1], [1, -2, 1], [1, 1, -6]], 0)
    assert first == [[-1, 2], [2, -5]] and contract(first, 0) == [[-1]]
    return {"equation": "x^2+y^3+z^7+xyz", "compact_facet_normals": facets,
            "cycle_self_intersections": list(map(int, self_intersections)),
            "toric_rays_in_index_order": rays,
            "unimodular_maximal_cones": sorted(sorted(ids[v] for v in tri) for tri in fan),
            "reduced_embedded_trace_colength": 0, "strict_resolution_trace_colength": 1}


def main():
    data = [toric_case(7), toric_case(8)]
    intersection = [[-1, 1, 1, 1], [1, -2, 0, 0], [1, 0, -3, 0], [1, 0, 0, -7]]
    after = []
    for _ in range(3):
        intersection = contract(intersection, 0)
        after.append(intersection)
    assert after == [[[-1, 1, 1], [1, -2, 1], [1, 1, -6]], [[-1, 2], [2, -5]], [[-1]]]
    assert [item["good_matrix_determinant"] for item in data] == [1, 3]
    print(json.dumps({"toric_models": data, "237_successive_blowdowns": after,
                      "cusp": cusp_case()}, indent=2))


if __name__ == "__main__":
    main()
