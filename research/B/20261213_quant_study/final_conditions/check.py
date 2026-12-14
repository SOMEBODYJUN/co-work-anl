"""Second algorithm. Enumerate possible eligibility maps, compare each rank group."""
import csv, itertools, sys
from pathlib import Path
from collections import Counter
from screen import D

def rows(p):
    with p.open() as f:return list(csv.DictReader(f))

def verify(out):
    inputs=rows(D/'inputs/rank_inputs.csv')
    scored=rows(out/'rank_groups.csv')
    stats=Counter()
    for r in inputs:
        if r['omitted']:continue
        s=r['sequence']
        k=int(r['listed'])
        winners=[j for j,v in enumerate(s,1) if v=='R']
        assert len(winners)==k
        def mask(chars):return sum(1<<(j-1) for j,v in enumerate(s,1) if v in chars)
        # Count a listed seat if its position, minus earlier exclusions, fits in k.
        def matches(m):return sum(j-(m&((1<<j)-1)).bit_count()<=k for j in winners)
        other=mask('ACH')
        certain=mask('E')
        maybe=mask('GU?')
        g=mask('G')
        delta=set()
        baseline=matches(other)
        sub=maybe
        while True:
            if not g or g&sub:
                delta.add(matches(other|certain|sub)-baseline)
                stats['worlds']+=1
            if not sub:break
            sub=(sub-1)&maybe
        line,=[l for l in scored if (r['key'],r['first'])==(l['key'],l['first'])]
        for key,val in dict(base=matches(0),only_E=matches(certain),only_action=matches(mask('A')),
                            other=baseline,joint=matches(other|certain),E_gain_min=min(delta),
                            E_gain_max=max(delta)).items():
            assert int(line[key])==val,(r,key)
        stats['groups']+=1
    # Direct three-way truth tables on the masked score bins.
    for row in rows(out/'language.csv'):
        options=[]
        for c in rows(D/'inputs/language_inputs.csv'):
            if c['status']!=row['status'] or c['key']!=row['key']:continue
            a=[0,1] if c['c6']=='?' else [int(c['c6']!='<425')]
            b=int(c['c4_550'])
            english=int(c['ielts']=='6')
            options.extend([[(v,v|b,v|b|english) for v in a]]*int(c['n']))
        vals=[list(map(sum,zip(*choice))) for choice in itertools.product(*options)]
        assert all(a==b for a,b,c in vals)
        assert min(b for a,b,c in vals)==int(row['either'])
        assert max(b for a,b,c in vals)==int(row['max_either'])
        assert max(c for a,b,c in vals)==int(row['if_A_max'])
        stats['profiles']+=len(options)
    print(dict(stats))
if __name__=='__main__':verify(Path(sys.argv[1]))
