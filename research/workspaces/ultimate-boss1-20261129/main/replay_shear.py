"""Exact matrix check for the (3,2,2) example; no geometric conclusion is inferred by this script."""

def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def sub(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


t1 = [[1, 0, 3], [0, 1, 2], [0, 0, -1]]
t2 = [[1, 3, 0], [0, -1, 0], [0, 2, 1]]
assert mul(t1, t1) == eye(3)
assert mul(t2, t2) == eye(3)
absolute_product = mul(t1, t2)
absolute_nilpotent = sub(absolute_product, eye(3))
assert mul(mul(absolute_nilpotent, absolute_nilpotent), absolute_nilpotent) == [[0] * 3 for _ in range(3)]

# Quotient by the pulled-back base class A. The independent geometric proof
# must establish that this quotient is the actual relative numerical space.
r1 = [[1, 2], [0, -1]]
r2 = [[-1, 0], [2, 1]]
relative_product = mul(r1, r2)
n = sub(relative_product, eye(2))
assert n == [[2, 2], [-2, -2]]
assert mul(n, n) == [[0, 0], [0, 0]]
assert mul([[1, 1]], relative_product) == [[1, 1]]
assert mul(relative_product, [[1], [-1]]) == [[1], [-1]]

print("absolute product:", absolute_product)
print("relative product:", relative_product)
print("relative N=M-I:", n)
print("N^2=0, (1,1)M=(1,1), M(1,-1)^t=(1,-1)^t")
print("Hence, for every integer k, M^k=I+kN and (x,y) maps to (x+2k(x+y),y-2k(x+y)).")
print("This verifies only the matrix identities; cone geometry and the group identification require their separate proofs.")
