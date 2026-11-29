"""Unequal row/column weight cuts for the whole exact Serre curve.

All lengths, ranks, genera and deficits are integers. The two cuts and the two
numbers of charged columns may differ. The old checker is used only for its
already proved local record and elementary weighted monomial count.
"""
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import runpy

previous = runpy.run_path(str(Path(__file__).with_name('round016-curve-check.py')))
hilbert = previous['hilbert']
charged = previous['charged']


def records(q, maximum):
    for D in range(1,maximum+1):
        yield D,D,min(q//2-1,D)*D,0,False
        for s in range(1,D//(q-1)+1):
            _,e,T,_,bad = charged(q,D,s)
            yield D,e,T,s if D>(2*q-3)*s else 0,bad


def rank(q,e,T,s,a):
    if s == 0:
        return 0
    b = T-a
    first = max(0,(a-s)//e+1)
    last = min(q-3,q-3-((b-s)//e+1))
    return sum(max(0,s-max(0,a-i*e)-max(0,b-(q-3-i)*e))
               for i in range(first,last+1))


@lru_cache(None)
def local(q,t,e,T,s):
    cap = q+3
    best = [None]*(cap+1)
    cuts = {0,T//2}
    for offset in (0,max(1,s)):
        for i in (1,2):
            cuts.add(min(T//2,i*e+offset))
    for a in cuts:
        b = T-a
        score = hilbert(e,a)+hilbert(e,b)+rank(q,e,T,s,a)
        best[0] = score if best[0] is None else min(best[0],score)
        i = j = 0
        for m in range(1,cap+1):
            x,y = (i+t)*e-a,(j+t)*e-b
            if x <= y:
                i += 1
            else:
                j += 1
            score += min(0,x,y)
            best[m] = score if best[m] is None else min(best[m],score)
    return best


def verify(maximum=95):
    row_count = record_count = half_rows = 0
    for q in range(17,maximum+2):
        data = list(records(q,maximum))
        record_count += len(data)
        exceptional = [D for D,e,T,s,bad in data if bad]
        if not exceptional:
            half_rows += 1
            continue
        d = q+2
        raw = max(Fraction(hilbert(e,T//2)+hilbert(e,(T+1)//2)
                           +rank(q,e,T,s,T//2),D) for D,e,T,s,bad in data)
        assert 4*raw <= d*d
        for t in range(1,(d+1)//2+1):
            target = t*(d-t)
            if raw < target:
                continue
            costs = [(D,local(q,t,e,T,s),bad) for D,e,T,s,bad in data]
            for K in range(q+4):
                margins = [((2*target-K*t)*D-2*c[K],D,bad) for D,c,bad in costs]
                if any(m<0 for m,D,bad in margins):
                    continue
                spend_one = min(m for m,D,bad in margins if bad) > 2*K*t
                spend_all = all(m*min(exceptional)>2*K*t*D for m,D,bad in margins)
                if spend_one or spend_all:
                    break
            else:
                raise AssertionError((q,t,'whole-curve budget'))
            row_count += 1
    assert (record_count,row_count,half_rows)==(12482,120,51)
    print(maximum, 'maximum local length;',record_count,'records;',row_count,
          'whole-curve rows;',half_rows,'simultaneous half-cluster rows.')


def fixed_curve(q,D,v):
    _,e,T,_,_ = charged(q,D,1)
    return min((hilbert(e,a)+hilbert(e,T-a)-hilbert(e,a-v)-hilbert(e,T-a-v)
                +rank(q,e,T,1,a),a) for a in range(T//2+1))


if __name__ == '__main__':
    verify()
    assert fixed_curve(27,92,113) == (2557,67)
    assert fixed_curve(26,96,120) == (2592,72) and 27*96==2592
    assert fixed_curve(17,400,584) == (7224,385)
    print('Old length-92 stress 2557 < 2576; first exhibited boundary 2592 = 2592.')
    print('Unbounded degree-19 stress 7224 > 7200. All weight cuts were tested there.')
