"""Exact face enumeration for the eight signed-cube facet normals."""
from fractions import Fraction
from itertools import combinations, permutations, product


RAYS = tuple(product((-1, 1), repeat=3))
PLUS = (1, 1, 1)
MINUS = (-1, -1, -1)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def det(rows):
    a, b, c = rows
    return (a[0] * (b[1]*c[2] - b[2]*c[1])
            - a[1] * (b[0]*c[2] - b[2]*c[0])
            + a[2] * (b[0]*c[1] - b[1]*c[0]))


def vertices(offsets):
    result = {}
    for triple in combinations(RAYS, 3):
        determinant = det(triple)
        if not determinant:
            continue
        rhs = [-offsets[v] for v in triple]
        point = []
        for col in range(3):
            matrix = [list(v) for v in triple]
            for row in range(3):
                matrix[row][col] = rhs[row]
            point.append(Fraction(det(matrix), determinant))
        if all(dot(v, point) >= -offsets[v] for v in RAYS):
            result[tuple(point)] = frozenset(v for v in RAYS if dot(v, point) == -offsets[v])
    return result


def cube_face(index, sign):
    return frozenset(v for v in RAYS if v[index] == sign)


def residual(offsets, index, sign):
    j, k = [i for i in range(3) if i != index]
    return sum(v[j] * v[k] * offsets[v] for v in cube_face(index, sign))


def label(v):
    return ''.join('+' if x == 1 else '-' for x in v)


def test():
    a = {v: 4 + 2*(v == PLUS) for v in RAYS}
    b = {v: a[tuple(-x for x in v)] for v in RAYS}
    symmetric = {v: 4 + 2*(v in (PLUS, MINUS)) for v in RAYS}
    x_vertices = vertices(a)
    y_vertices = vertices(symmetric)
    x_cones = set(x_vertices.values())
    y_cones = set(y_vertices.values())
    assert len(x_cones) == 9 and len(y_cones) == 12
    assert all(p.denominator == 1 for point in x_vertices for p in point)
    assert all(p.denominator == 1 for point in y_vertices for p in point)
    assert set.union(*(set(c) for c in x_cones)) == set(RAYS)
    assert all(any(c <= sigma for sigma in x_cones) for c in y_cones)
    assert all(frozenset(tuple(-u for u in ray) for ray in c) in y_cones for c in y_cones)
    for t in range(3):
        assert cube_face(t, -1) in x_cones
        assert sum(c <= cube_face(t, 1) for c in x_cones) == 2
    print('X lattice vertices and incident inward rays')
    for p, cone in sorted(x_vertices.items()):
        print(tuple(map(int, p)), ' '.join(sorted(map(label, cone))))
    print('small symmetric refinement: all', len(y_cones), 'maximal cones are triangles')
    print('square circuit values on the three unresolved negative faces')
    print('original', [residual(a, i, -1) for i in range(3)])
    print('reflected', [residual(b, i, -1) for i in range(3)])
    print('torus hypersurface critical values F(±1,±1,±1):',
          sorted(20 + 2 * dot(s, (1, 2, 4)) for s in RAYS))
    assert all(residual(a, i, -1) == 0 and residual(b, i, -1) == 2 for i in range(3))
    assert 0 not in {20 + 2 * dot(s, (1, 2, 4)) for s in RAYS}
    permitted = []
    for sign in RAYS:
        for perm in permutations(range(3)):
            if any((1,2,4)[j]**2 != (1,2,4)[perm[j]]**2 for j in range(3)):
                continue
            def action(v):
                return tuple(sign[i]*v[perm[i]] for i in range(3))
            preserves_fan = all(frozenset(action(v) for v in c) in x_cones for c in x_cones)
            permitted.append((label(sign), preserves_fan))
    print('coefficient-preserving sign symmetries, regular on X')
    print(permitted)
    assert sum(regular for _, regular in permitted) == 1


if __name__ == '__main__':
    test()
