"""Exact finite certificate for the curvilinear length-91 theorem in I16.

The parameter q only runs to 92 because realized powers then forbid every
nonzero initial charge. An uncharged record includes its largest allowed
exponent. The genus and total-length argument is uniform in n and positions.
"""
from fractions import Fraction as Q


def hilbert(e, cutoff):
    columns = max(0, (cutoff+e-1)//e)
    return columns*cutoff - e*columns*(columns-1)//2


def charged(q, length, s):
    e = max((length-s+1)//2, length-(q-1)*s)
    long = length >= (2*q-3)*s
    ceiling = 0 if long else 2*e+s-length
    gap = max(0, length-(2*q-3)*s)
    cutoff = (q-4)*e + (q-1)*s + ceiling
    rank = min(s,gap) if long and q%2 else 0
    half_fails = q*min(length//2,e) < cutoff
    if long:
        a, b = cutoff//2, (cutoff+1)//2
        # Count allowable low-w inputs in each reciprocal z column.
        if q%2:
            col = (q-3)//2
            assert min(a,b) > (col-1)*e+s-1
            possible = max(0,s-max(0,a-col*e)-max(0,b-col*e))
            assert possible == rank
        else:
            col = (q-4)//2
            assert min(a,b) >= col*e+s
    return length,e,cutoff,rank,half_fails


def local_data(q, maximum):
    for length in range(1,maximum+1):
        uncharged_exponent = min(q//2-1,length)
        yield length,length,uncharged_exponent*length,0,False
        for s in range(1,length//(q-1)+1):
            yield charged(q,length,s)


def curve_row(data, q, t, genus_columns):
    lower = t*(q+2-t)
    margins = []
    bad_margins = []
    for length,e,cutoff,rank,bad in data:
        base = hilbert(e,cutoff//2)+hilbert(e,(cutoff+1)//2)+rank
        correction = min(k*((k-1+2*t)*e-cutoff)
                         for k in range(genus_columns+1))
        margin = (lower-genus_columns*t)*length - (base+correction)
        margins.append(Q(margin,length))
        if bad:
            bad_margins.append((margin,length))
    if min(margins) < 0:
        return False
    # The sum can spend the one positive excess of a bad charged factor, or
    # use the lower bound on n from the presence of such a factor.
    margin = max(min(a for a,_ in bad_margins),
                 min(margins)*min(length for _,length in bad_margins))
    return margin > 2*genus_columns*t


def motion(maximum=91):
    examined = curve_rows = half_rows = 0
    nontrivial = []
    max_class = 0
    for q in range(17,maximum+2):
        data = list(local_data(q,maximum))
        examined += len(data)
        if not any(record[-1] for record in data):
            half_rows += 1
            continue
        d = q+2
        raw = max(Q(hilbert(e,T//2)+hilbert(e,(T+1)//2)+rank,length)
                  for length,e,T,rank,_ in data)
        assert 4*raw <= d*d, (q,'bundle')
        classes = []
        for t in range(1,(d+1)//2+1):
            if raw < t*(d-t):
                continue
            k = next((K for K in range(q//2+2) if curve_row(data,q,t,K)),None)
            assert k is not None, (q,t,'unclosed')
            curve_rows += 1
            classes.append((t,k))
            max_class = max(max_class,t)
        nontrivial.append((q,classes))
    print('Length',maximum,':',examined,'local records,',curve_rows,
          'whole-curve inequalities,',half_rows,'all-half rows.')
    print('Mixed rows',nontrivial[0][0],'through',nontrivial[-1][0],
          'and maximum tested curve class',max_class)
    for q in (17,25,27,35,43):
        print('q',q,'(class, K)',dict(nontrivial).get(q,[]))


def boundary():
    length,e,T,rank,_ = charged(27,92,1)
    v = e+47
    a,b = T//2,(T+1)//2
    upper = hilbert(e,a)+hilbert(e,b)-hilbert(e,a-v)-hilbert(e,b-v)+rank
    assert (length,e,T,rank,v,upper)==(92,66,1544,1,113,2577)
    assert 28*92==2576
    print('First exhibited gap at length 92:',upper,'against',28*92)
    length,e,T,rank,_ = charged(17,400,1)
    a,b = T//2,(T+1)//2
    assert (e,T,rank)==(384,5008,1)
    assert hilbert(e,a)+hilbert(e,b)-hilbert(e,a-584)-hilbert(e,b-584)+rank==7409
    assert 18*400==7200
    q17 = sum(1 for D in range(16,601) for s in range(1,D//16+1))
    for D in range(16,601):
        for s in range(1,D//16+1):
            _,e,T,rank,_=charged(17,D,s)
            P=hilbert(e,T//2)+hilbert(e,(T+1)//2)+rank-5*T+30*e
            if D<=191*s-11:
                assert P<=13*D-11
            if D>=31*s and e>=16*s:
                assert 14*D-P==191*s
            else:
                assert 14*D-P-2*e>8
    assert (191-8+1)//2 == 92
    print('Verified q=17 supplementary identities on',q17,'parameter pairs.')


if __name__ == '__main__':
    motion()
    boundary()
