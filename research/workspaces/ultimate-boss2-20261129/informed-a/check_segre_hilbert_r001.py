"""Check intersection degrees against exact hypersurface section counts."""

from math import comb


def section_count(base_dimension, fibre_dimension, equation_degree, twist, m):
    return sum(
        comb(fibre_dimension + j - 1, j)
        * comb(base_dimension + twist * m + j, base_dimension)
        for j in range(m - equation_degree + 1, m + 1)
    )


def hilbert_degree(base_dimension, fibre_dimension, equation_degree, twist):
    dimension = base_dimension + fibre_dimension - 1
    values = [
        section_count(base_dimension, fibre_dimension, equation_degree, twist, m)
        for m in range(equation_degree, equation_degree + dimension + 1)
    ]
    for _ in range(dimension):
        values = [right - left for left, right in zip(values, values[1:])]
    return values[0]


def main():
    print("k  r  dimension  mu_minus  mu_wall  mu_plus  ratio")
    for k, r in [(5, 5), (6, 5), (8, 5), (10, 7)]:
        dimension = k + r - 1
        equation_degree = r + 1
        minus = hilbert_degree(r - 1, k + 1, equation_degree, 1)
        plus = hilbert_degree(k, r, equation_degree, 1)
        wall = hilbert_degree(r - 1, k + 1, equation_degree, 0)
        assert wall == hilbert_degree(k, r, equation_degree, 0)
        assert wall == equation_degree * comb(dimension, k)
        assert minus == wall * 2 ** (r - 1)
        assert plus == wall * 2**k
        assert plus == minus * 2 ** (k + 1 - r)
        print(k, r, dimension, minus, wall, plus, plus // minus, sep="  ")


if __name__ == "__main__":
    main()
