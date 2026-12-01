"""Main's different-author finite checks for independent24.

No import of the author's program. Enumerate actual monomials in the two
valuation lower sets, and derive the surface capacities from ordinary
dimensions and intersection-forced factors. The geometric proofs are in
the companion full review; these computations certify only their arithmetic.
"""

from itertools import product
from math import ceil


def possible_flags(d):
    found = []
    for k in range(1, d):
        l = d - 1 - 2*k
        if l < 1:
            continue
        for m in product((3, 4), repeat=k+l):
            if any(m[i] < m[i+1] for i in range(len(m)-1)):
                continue
            if sum(m) != 2*d-1:
                continue
            partial = 0
            for i, value in enumerate(m[:-1], 1):
                partial += value
                ancestor = 1+2*min(i, k)+max(i-k, 0)
                if partial > 2*ancestor-2:
                    break
            else:
                found.append((k, l, m))
    return found


ORDINARY = {
    (False, 1): (6, 5, 3, 0),
    (False, 2): (16, 15, 13, 10, 6, 1, 0),
    (True, 1): (6, 5, 3, 1, 0),
    (True, 2): (16, 15, 13, 10, 7, 3, 1, 0),
}


def capacity(p, q, on_line, degree):
    b = ORDINARY[on_line, degree]
    total = 0
    for j, (before, after) in enumerate(zip(b, b[1:])):
        dimension = before-after
        if on_line:
            forced = max(0, ceil((j-degree)/2))
            limit = j-forced
            if j == 3*degree:
                limit = degree
        else:
            limit = 1 if degree == 2 and j == 5 else j
        assert dimension <= limit+1
        total += sum(p*j+(q-p)*v
                     for v in range(limit-dimension+1, limit+1))
    return total


def linear_lower(p, q, last):
    levels = []
    for i in range(1, last+1):
        central = {(a, b) for a in range(i) for b in range(i)
                   if p*a+q*b < i}
        needed = {(a, b) for a in range(i) for b in range(i)
                  if p*a+q*b < i-1}
        assert needed <= {(0, 0), (1, 0), (0, 1), (2, 0)}
        levels.append(7-len(central))
    return levels


def simultaneous_monomials(k, l):
    j4 = k+1-l
    d0, d1 = 2*k+j4, 3*k+l+1
    # Exponent triples in one original regular coordinate ring. Sets, rather
    # than separate colength sums, prevent counting the overlap twice.
    chosen = {(i, j, 0) for i in range(d1) for j in range(d1//k+1)
              if i+k*j < d1}
    chosen |= {(i, j, m) for i in range(d0)
               for j in range(d0//k+1) for m in range(1, d0//k+1)
               if i+k*(j+m) < d0}
    assert len(chosen) >= 10*k+l+7
    if j4 == 0:
        a = 4*k+2
        stronger = {(i, j, m) for i in range(a)
                    for j in range(a//k+1) for m in range(a//(2*k+1)+1)
                    if i+k*j+(2*k+1)*m < a}
        if k >= 2:
            assert len(stronger) == 13*k+13
        return max(len(chosen), len(stronger))
    return len(chosen)


def run():
    for d in (7, 8, 9, 10):
        print('direct flags', d, possible_flags(d))
    for p, q, d, last in ((2,4,7,7), (2,5,8,7),
                           (3,4,8,8), (3,5,9,9)):
        low = linear_lower(p, q, last)
        required = 44*(1+ceil(sum(low)/7))-25
        caps = []
        for on_line in (False, True):
            a, b = (capacity(p, q, on_line, m) for m in (1, 2))
            caps.append((a, b, a+b+6*d))
        assert all(c[2] < required for c in caps)
        print('surface', (p,q,d), low, required, caps)
    allowed = []
    for k in range(1, 21):
        for l in range(1, k+2):
            ceiling = 201 if l == k+1 else 196
            if simultaneous_monomials(k, l) <= ceiling:
                allowed.append((1+2*k+l, k, l))
    assert max(allowed) == (52, 17, 17)
    assert max(k for _, k, _ in allowed) == 18
    print('direct monomial maximum', max(allowed),
          'largest point count', max(k for _, k, _ in allowed))


if __name__ == '__main__':
    run()
