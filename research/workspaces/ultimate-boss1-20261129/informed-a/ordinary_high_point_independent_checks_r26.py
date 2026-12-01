"""Independent finite checks of the ordinary-point review. Python 3, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb


def exponent_layers(maximum):
    layers = []
    for degree in range(maximum+1):
        layer = []
        for word in combinations_with_replacement(range(3),degree):
            layer.append(tuple(word.count(i) for i in range(3)))
        layers.append(layer)
    return layers


def local_trace():
    layers = exponent_layers(24)
    for r in range(4,23):
        k = r-3
        q = set(sum(layers[:k], []))
        plane_layers = [len(layers[j-3]) for j in range(3,r)]
        assert sum(plane_layers) == len(q) == comb(r-1,3)
        # Rank of multiplication by x in the full quotient and the dual.
        image = {(i+1,j,l) for i,j,l in q if (i+1,j,l) in q}
        dual_image = {(i-1,j,l) for i,j,l in q if i>0}
        assert len(image) == len(dual_image) == (comb(k+1,3) if k>1 else 0)
        for a in layers[r]:
            for j in range(3):
                if a[j]:
                    derivative = tuple(n-(j==i) for i,n in enumerate(a))
                    assert derivative not in q
        genus = (r-1)*(r-2)//2
        for base in range(genus,genus+8):
            admissible = [e for e in range(1,8) if 2*genus-2-e*(2*base-2)>=0]
            assert admissible == ([1] if base==genus else [])
    assert len([a for a in layers[6] if max(a)<=2]) == 1
    assert not [a for a in layers[7] if max(a)<=2]
    print("trace degrees 4..22; quotient lengths and nilpotent dual ranks",
          [(r,comb(r-1,3),comb(r-2,3)) for r in (4,5,6,8)])
    print("all normal derivative monomials map to zero;",
          "ruling genus/degree equality only, 36 seventh-degree terms")


def scroll():
    # i,j count the two O(1) fibre generators, w supplies the complement.
    for k in range(1,66):
        for base_degree,answer in ((-2*k,0),(-k,k+1)):
            bidegrees = Counter(i+j+base_degree for i in range(k+1)
                                for j in range(k+1-i))
            ambient = sum(m*comb(l+3,3) for l,m in bidegrees.items() if l>=0)
            kernels = [i+j+base_degree-4 for i in range(k-1) for j in range(k-1-i)]
            assert all(deg<0 for deg in kernels)
            assert ambient==answer
    print("scroll 65 degrees: anti-canonical positive pieces zero; binary pencil k+1")


def projective_control():
    # Two diagonal product gradings; first and second copies of the degree-nine
    # regular sequence successively take finite differences of the series.
    vals = []
    for n in range(91):
        a = sum(n+1-i for i in range(n+1))
        vals.append(a*a)
    def cut(sequence):
        return [value-(sequence[i-9] if i>=9 else 0) for i,value in enumerate(sequence)]
    prim, surf = cut(vals), cut(cut(vals))
    assert [(prim[n],surf[n]) for n in (9,15,30,90)] == [
        (3024,3023),(17712,16928),(182007,126279),(5942187,1657179)]
    for k,expect in ((9,(5942022,1657049)),(12,(5941823,1656935))):
        monomials = [a for a in product(range(k), repeat=3) if sum(a)<k]
        surface_basis = [a for a in monomials if a[0]<4]
        assert (prim[90]-len(monomials),surf[90]-len(surface_basis)) == expect
    equality = []
    for a in range(1,502):
        n = next(n for n in range(9*a+2) if 10*n>=9*a)
        payment = Fraction(5*n,3*a)
        assert payment >= Fraction(3,2)
        if payment==Fraction(3,2):
            equality.append(a)
    assert equality == list(range(10,501,10))
    print("canonical/bicanonical surface",surf[15],surf[30],
          "filtered ambient/surface",(5942022,1657049),(5941823,1656935))
    print("ambient threshold equality iff 10 divides a; degree-six corrected orders",
          tuple(j-9 for j in (0,9,12)))


if __name__ == "__main__":
    local_trace()
    scroll()
    projective_control()
