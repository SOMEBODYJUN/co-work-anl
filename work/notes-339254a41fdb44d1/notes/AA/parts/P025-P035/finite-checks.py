"""AA 页 25–28，正向枚举与候选反查。"""
from itertools import permutations, combinations
from math import gcd

def test_sylow(N,p,expected):
    candidates = [i for i in range(1,N+1) if N%i==0 and i%p==1]
    m=N
    while m%p==0: m//=p
    inverse=[i for i in range(1,m+1,p) if m%i==0]
    assert candidates==expected==inverse
    print(f"order {N}, p {p}, possible Sylow counts {candidates}")
for N,p,counts in [(15,3,[1]),(15,5,[1]),(20,5,[1]),(30,3,[1,10]),(30,5,[1,6]),(36,3,[1,4]),(48,2,[1,3]),(255,17,[1]),(255,3,[1,85]),(255,5,[1,51]),(160,2,[1,5])]:
    test_sylow(N,p,counts)
for N,h,want in [(48,16,[8]),(36,9,[3]),(160,32,[8,16])]:
    D=[d for d in range(1,h) if h%d==0 and h*h<=N*d]
    assert D==want
    for d in D: assert h*h//d<=N and h*h//(h*h//d)==d
    print(N,h,D)
def product(x,y): return tuple(x[j] for j in y)
for n in [3,4]:
    group=list(permutations(range(n)))
    cycles={}
    for x in group:
        C={group[0]}
        y=x
        while y not in C:
            C.add(y)
            y=product(x,y)
        cycles.setdefault(len(C),set()).add(frozenset(C))
    print("cyclic subgroups",n, {k:len(v) for k,v in cycles.items()})
    assert len(cycles[3])=={3:1,4:4}[n]
    if n==3: assert len(cycles[2])==3
    else:
        pairs=[frozenset(X) for X in combinations(range(4),2) if 0 in X]
        subgroups=[frozenset(x for x in group if frozenset(x[i] for i in p) in (p,set(range(4))-p)) for p in pairs]
        assert len(set(subgroups))==3 and all(len(H)==8 and all(product(x,y) in H for x in H for y in H) for H in subgroups)
        print("S4 partitions, subgroup orders",list(map(len,subgroups)))
print(1+4*6+2*10,4*51,2*85,4*51+2*85)
assert 1+4*6+2*10>30 and 4*51+2*85>255
assert gcd(15,16)==1
