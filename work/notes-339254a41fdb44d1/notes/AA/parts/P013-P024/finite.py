from itertools import permutations, product,combinations
from math import lcm
def comp(*fs):
    x=tuple(range(1,9))
    for f in reversed(fs): x=tuple(f[i-1] for i in x)
    return x
def perm(s):
    x=list(range(1,9))
    for segment in s.split():
        a=[int(i) for i in segment]
        for i,j in zip(a,a[1:]+a[:1]): x[i-1]=j
    return tuple(x)
def cycles(x):
    y=set(range(1,9)); s=''
    while y:
        i=min(y); c=''
        while i in y:
            y.remove(i); c+=str(i); i=x[i-1]
        if len(c)>1:s+='('+c+')'
    return s or 'e'
def inv(x):
    return tuple(x.index(i)+1 for i in range(1,9))
def comm(b,g): return comp(b,g,inv(b),inv(g))
def even(p):
    return not sum(a>b for a,b in combinations(p,2))%2
def cosets(m,n,gens):
    G=set(product(range(m),range(n)));N={(0,0)}
    for i,j in gens:
        N={((a+i*k)%m,(b+j*k)%n) for a,b in N for k in range(lcm(m,n))}
    C={frozenset(((a+i)%m,(b+j)%n) for i,j in N) for a,b in G}
    assert len(set.union(*map(set,C)))==len(N)*len(C)==len(G)
    def order(a,b):return next(k for k in range(1,lcm(m,n)+1) if ((a*k)%m,(b*k)%n) in N)
    print((m,n),gens,'|N|',len(N),'#cosets',len(C),'orders',sorted(order(*min(c)) for c in C),'o(2,1)',order(2,1))
if __name__=='__main__':
    print('P14-16')
    cosets(4,2,[(0,1)])
    A4={p+(5,6,7,8) for p in permutations(range(1,5)) if even(p)}
    H6=[S for S in combinations(A4,6) if set(comp(x,y) for x in S for y in S)==set(S)]
    squares={comp(x,x) for x in A4}
    print('A4',len(A4),'|squares|',len(squares),'subgroups of order 6',len(H6))
    assert all(comp(inv(c),inv(c))==c for c in squares)
    cosets(4,6,[(0,2)]); cosets(4,6,[(2,3)]);cosets(4,6,[(2,0),(0,3)])
    for gf,bf in [('12345','345'),('123456 78','345'),('1234 56','234'),('123 456','124'),('12 34 56 78','135'),('12 34','135')]:
        g,b=map(perm,(gf,bf)); t=comm(b,g)
        assert comp(t,g,b)==comp(b,g)
        print('g,b',cycles(g),cycles(b),'comm',cycles(t),'g b^-1 g^-1',cycles(comp(g,inv(b),inv(g))))
    print('as written m>5',cycles(comp(perm('345'),perm('415'))),'corrected',cycles(comp(perm('345'),perm('465'))))
