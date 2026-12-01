"""Exact finite checks for the K,J projections and the repeated-elliptic successor."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json

T = tuple(product(range(2),repeat=2))
FLAGS = "SCABO"
PAIRS = tuple(product(FLAGS,repeat=2))
I = ((1,0),(0,1))
K = ((0,1),(1,0))
J = ((0,1),(0,0))
SHEAR = ((1,1),(0,-1))
RANK = {"S":2,"C":1,"A":1,"B":1,"O":0}


def identity(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))


def mv(matrix, vector):
    return tuple(sum(a*b for a,b in zip(row,vector)) for row in matrix)


def inverse(matrix):
    if not matrix:
        return ()
    if len(matrix)==1:
        return ((1/Fraction(matrix[0][0]),),)
    (a,b),(c,d)=matrix
    det=a*d-b*c
    return ((Fraction(d,det),Fraction(-b,det)),(Fraction(-c,det),Fraction(a,det)))


def old_row(block,flag):
    if flag=="S":
        return I
    if flag=="O":
        return ()
    if block==0:
        return {"C":((1,1),),"A":((1,0),),"B":((0,1),)}[flag]
    return {"C":((0,1),),"A":((1,0),),"B":((1,1),)}[flag]


def zero_mark(mark):
    return not any(x for block in mark for word in block for x in word)


def mark_word(pair,h):
    return tuple(tuple(tuple(x%2 for x in mv(old_row(i,f),col)) for col in (h,mv(op,h)))
                 for i,(f,op) in enumerate(zip(pair,(K,J))))


class Periods:
    def __init__(self,pair):
        self.pair=pair
        self.ranks=tuple(RANK[f] for f in pair)
        self.decorations={}
        for h in T:
            self.decorations.setdefault(mark_word(pair,h),set()).add(h[0])
        self.kernel=[h for h in T if zero_mark(mark_word(pair,h))]
        self.lost=any(a for a,b in self.kernel)
        self.generators=[(mark_word(pair,h),h[0]) for h in ((1,0),(0,1))]
        for i,n in enumerate(self.ranks):
            for j,k in product(range(2),range(n)):
                double=tuple(tuple(tuple(2*int((s,t,u)==(i,j,k)) for u in range(r))
                                   for t in range(2)) for s,r in enumerate(self.ranks))
                self.generators.append((double,0))

    def contains(self,word,sign,test_character):
        if any(x!=int(x) for block in word for col in block for x in col):
            return False
        binary=tuple(tuple(tuple(int(x)%2 for x in col) for col in block) for block in word)
        labels=self.decorations.get(binary,set())
        return bool(labels) and (not test_character or sign in labels)

    def pure_index(self,i):
        return sum(zero_mark((w[1-i],)) for w in self.decorations)


def column_test(src,dst,derivative,with_fibre):
    if src.ranks!=dst.ranks or (with_fibre and src.lost!=dst.lost):
        return False
    for word,character in src.generators:
        transformed=tuple(tuple(mv(p,col) for col in block) for p,block in zip(derivative,word))
        if not dst.contains(transformed,character,with_fibre and not src.lost):
            return False
    return True


def changes(n):
    if n==0:
        return [()]
    if n==1:
        return [((1,),),((-1,),)]
    return [((a,b),(c,d)) for a,b,c,d in product(range(2),repeat=4) if (a*d-b*c)%2]+[SHEAR,((-1,0),(0,-1))]


def witnesses(src,dst,with_fibre):
    if src.ranks!=dst.ranks:
        return []
    answer=[]
    for p in product(*(changes(n) for n in src.ranks)):
        if column_test(src,dst,p,with_fibre) and column_test(dst,src,tuple(map(inverse,p)),with_fibre):
            answer.append(p)
    return answer


def partition(objects,relation):
    todo=set(objects)
    groups=[]
    while todo:
        f=min(todo)
        group=[g for g in sorted(todo) if relation(f,g)]
        assert f in group
        todo.difference_update(group)
        groups.append(group)
    return groups


def qualifies(f,base):
    return f=="S" or f==base or base=="O"


def over_connected(src,dst,base,p):
    for i,(f,g,h) in enumerate(zip(src,dst,base)):
        old=identity(RANK[h]) if f==h else old_row(i,h) if f=="S" else ()
        new=identity(RANK[h]) if g==h else old_row(i,h) if g=="S" else ()
        for j in range(RANK[f]):
            e=identity(RANK[f])[j]
            if mv(new,mv(p[i],e))!=mv(old,e):
                return False
    return True


def census():
    models={f:Periods(f) for f in PAIRS}
    out={}
    for with_fibre in (False,True):
        cache={(f,g):witnesses(a,b,with_fibre) for f,a in models.items() for g,b in models.items()}
        groups=partition(PAIRS,lambda f,g:cache[f,g])
        distinct={tuple("".join(f) for f in group) for group in groups if len(group)>1}
        assert distinct==(set() if with_fibre else {("AO","BO"),("OA","OB")})
        grid=[[sum(models[group[0]].ranks==(i,j) for group in groups) for j in range(3)] for i in range(3)]
        fixed={}
        for base in PAIRS:
            regular=[f for f in PAIRS if all(qualifies(a,b) for a,b in zip(f,base))]
            low=partition(regular,lambda f,g:any(over_connected(f,g,base,p) for p in cache[f,g]))
            high=partition(regular,lambda f,g:cache[f,g])
            assert low==high
            expected=len(regular)-2*int(not with_fibre and base==("O","O"))
            assert len(low)==expected
            fixed["".join(base)]=expected
        out["nonpoint" if with_fibre else "point"]={"rank_counts":grid,"absolute":len(groups),
            "distinct_mergers":sorted(distinct),"refinements_over_any_finite_tail":fixed}
    assert sum(m.lost for m in models.values())==3
    pure_indices=set()
    for f,a in models.items():
        for g,b in models.items():
            if a.ranks!=b.ranks:
                continue
            for i,n in enumerate(a.ranks):
                if n==1:
                    left,right=a.pure_index(i),b.pure_index(i)
                    pure_indices.add((left,right))
                    trials=[q for q in (Fraction(1,2),Fraction(1),Fraction(2)) if q*q==Fraction(left,right)]
                    assert trials in ([],[1])
                elif n==2:
                    assert all(not any(w[i][1]) for w in a.decorations if not any(w[i][0]))
    periods={}
    for f,m in models.items():
        i,j=(m.pure_index(a) for a in range(2))
        periods["".join(f)]={"label_kernel":m.kernel,"code_order":len(m.decorations),
            "pure_indices":[i,j],"intersection_order":len(m.decorations)//(i*j),"lost":m.lost}
    cc=models["C","C"]
    assert all(next(iter(chars))==(word[0][0][0]^word[1][0][0]) for word,chars in cc.decorations.items())
    for side,op in [(0,K),(1,SHEAR)]:
        f=("S","O") if side==0 else ("O","S")
        p=(op,()) if side==0 else ((),op)
        assert column_test(models[f],models[f],p,False) and not column_test(models[f],models[f],p,True)
        assert inverse(op)==op
    return {"absolute_and_fixed":out,"actual_periods":periods,"pure_index_pairs":sorted(pure_indices),
            "total_regular":3*out["nonpoint"]["absolute"]+out["point"]["absolute"]}


def alternating(x,y,mats):
    return sum(a*(x[4*k+i]*y[4*k+j+2]-x[4*k+i+2]*y[4*k+j])
               for k,mat in enumerate(mats) for i,row in enumerate(mat) for j,a in enumerate(row))


def original_lines():
    ea=(1,0,0,1,1,0,0,0)
    eb=(0,1,1,0,0,1,1,0)
    old=tuple(tuple(2*int(i==j) for j in range(8)) for i in range(8))
    invariant=descended=negative=0
    for a,b,c,d,e,f in product(range(4),repeat=6):
        mats=(((a,b),(b,c)),((d,e),(e,f)))
        integral=all(alternating(g,l,mats)%4==0 for g in (ea,eb) for l in old)
        assert integral==all(x%2==0 for x in (a,b,c,d,e,f))
        assert alternating(ea,eb,mats)==a-c+d
        if integral:
            invariant+=1
            if (a-c+d)%4==0:
                descended+=1
                negative+=(a-c)%4==2
    assert (invariant,descended,negative)==(64,32,16)
    power_tests=0
    for f in PAIRS:
        m=Periods(f)
        for d,g,e,n in product((1,2,3,4),T,(0,1),range(1,25)):
            char=lambda h:(g[0]*h[0]+g[1]*h[1])%2
            order=1+int(any(char(h) for h in m.kernel))
            rhs=n%d==0 and all(((n//d)*char(h)+e*h[0])%2==0 for h in m.kernel)
            if e==0:
                assert rhs==(n%(d*order)==0)
            if n%d==0:
                # The required sign must be constant on every actual projected word.
                vals={}
                for h in T:
                    vals.setdefault(mark_word(f,h),set()).add(((n//d)*char(h)+e*h[0])%2)
                assert rhs==all(len(v)==1 for v in vals.values())
            power_tests+=1
    return {"invariants_mod_four":invariant,"descents_mod_four":descended,"index":4096//descended,
            "negative_commutator_descents":negative,"twist_degree_sign_checks":power_tests}


def residue_prime_checks():
    # Squareclasses represented by parity of two independent formal residues, e.g. s,t in C(s,t).
    rows={}
    for x,y in product(range(4),repeat=2):
        subgroup={(sum((x>>i&1)*h[i] for i in range(2))%2,
                   sum((y>>i&1)*h[i] for i in range(2))%2) for h in T}
        cosets=partition(T,lambda h,g:(h[0]^g[0],h[1]^g[1]) in subgroup)
        assert len(cosets)*len(subgroup)==4
        rows[f"{x},{y}"]={"residue_degree":len(subgroup),"number_of_primes":len(cosets),
                          "individual_sign_orbits":cosets}
    return rows


def tail_fields_and_odd_sections():
    # The two involutions on E_1^2 preserve t_1(T); swap induces K on T, minus identity induces I.
    orders={}
    for name,act in (("swap",K),("inversion",I)):
        group=tuple(product(T,(0,1)))
        def compose(x,y):
            h,c=x
            l,e=y
            image=mv(act,l) if c else l
            return ((h[0]^image[0],h[1]^image[1]),c^e)
        counts={}
        for x in group:
            value=((0,0),0)
            order=0
            while True:
                value=compose(value,x)
                order+=1
                if value==((0,0),0):
                    break
                assert order<9
            counts[order]=counts.get(order,0)+1
        orders[name]=counts
    assert orders=={"swap":{1:1,2:5,4:2},"inversion":{1:1,2:7}}
    # On one sign/exchange module each nonidentity old lift has trace zero.
    # In the tensor of two, normalized joint lifts act honestly; compute
    # the four traces directly on the product of the two binary bases.
    traces={}
    for a,b in T:
        trace=0
        for i,j in T:
            new=(i^b,j^b)
            if new==(i,j):
                trace+=(-1)**(a*(i+j))
        traces[a,b]=trace
    multiplicities=[sum((-1)**(c[0]*h[0]+c[1]*h[1])*value for h,value in traces.items())//4 for c in T]
    assert multiplicities==[1,1,1,1]
    return {"degree_eight_automorphism_orders":orders,"negative_joint_odd_multiplicities":multiplicities}


def successor():
    # Index points in the common multiplicity space of E^4 as four-bit vectors.
    u1,u2,v1,v2=5,10,2,5
    def dot(a,b):
        return (a&b).bit_count()%2
    def lin(cols,h):
        return (cols[0] if h[0] else 0)^(cols[1] if h[1] else 0)
    def word(q,h):
        return (dot(q,lin((u1,u2),h)),dot(q,lin((v1,v2),h)))
    counts={}
    for q in range(1,16):
        graph={}
        for a,b in T:
            graph.setdefault(word(q,(a,b)),set()).add(a)
        count=len(graph); lost=any(len(signs)==2 for signs in graph.values())
        period="old or full" if count in (1,4) else str(sorted(graph))
        signed=(count,tuple(sorted(graph)),("lost" if lost else str(sorted((w,next(iter(c))) for w,c in graph.items()))))
        counts[q]=(period,signed)
    assert len(set(row[0] for row in counts.values()))==4
    assert len(set(row[1] for row in counts.values()))==7
    # Every GL4(F2) image of a basis, using coordinate columns.
    fixed=0
    for a in range(1,16):
        for b in set(range(1,16))-{a}:
            ab={0,a,b,a^b}
            for c in set(range(16))-ab:
                abc=ab|{x^c for x in ab}
                for d in set(range(16))-abc:
                    def p(h):
                        return (a if h&1 else 0)^(b if h&2 else 0)^(c if h&4 else 0)^(d if h&8 else 0)
                    image={(p(lin((u1,u2),h)),p(lin((v1,v2),h))) for h in T}
                    original={(lin((u1,u2),h),lin((v1,v2),h)) for h in T}
                    if image==original:
                        assert (p(u1),p(u2),p(v1))==(u1,u2,v1)
                        fixed+=1
    assert fixed==8
    entries=list(combinations_with_replacement(range(4),2))
    admissible=[]
    def mv_word(bits,w):
        return sum((sum(bits[entries.index(tuple(sorted((i,j))))]*((w>>j)&1) for j in range(4))%2)<<i
                   for i in range(4))
    for bits in product(range(2),repeat=len(entries)):
        if all(not mv_word(bits,w) for w in (u1,u2,v1)):
            admissible.append(bits)
    assert len(admissible)==2
    def form(bits,u,v):
        return sum(bits[entries.index(tuple(sorted((i,j))))]*((u>>i)&1)*((v>>j)&1)
                   for i,j in product(range(4),repeat=2))
    index_four=0
    for base in admissible:
        for lift in product(range(2),repeat=10):
            bits=tuple(a+2*b for a,b in zip(base,lift))
            if (form(bits,u1,v2)-form(bits,v1,u2))%4==0:
                index_four+=1
    assert 4**10//index_four==1024
    return {"quotient_covectors":{str(q):v for q,v in counts.items()},"rank_one_point_targets":4,
            "rank_one_nonpoint_targets":7,"full_origin_residues":fixed,"mixed_cartier_lattice_index":1024,
            "integral_one_radical_direction":u1,"genuinely_fractional_point_map":"old to full = 1/2, full to old = 2"}


if __name__=="__main__":
    print(json.dumps({"original_periods":census(),"joint_lines":original_lines(),
                      "individual_dvr_examples":residue_prime_checks(),"tails_and_odd_sections":tail_fields_and_odd_sections(),
                      "same_elliptic_successor":successor()},indent=2))
