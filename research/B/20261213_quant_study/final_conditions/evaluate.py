"""Count displaced places and sharp ranges under incompletely specified skip reasons."""
import csv,itertools,sys
from collections import Counter
from pathlib import Path
from derive import D,read,write
from screen import search

def data(name):
    with (D/'inputs'/name).open() as f:return list(csv.DictReader(f))

def coverage(s,removed):
    k=s.count('R')
    return ''.join(c for c in s if c not in removed)[:k].count('R')

def score(s):
    k=s.count('R')
    assert k>0 and set(s)<=set('RECAHGU?')
    # A G block means at least one CET4 failure, rank unspecified.
    # Use monotonicity: lower bound at a singleton G, upper at all possible skips.
    low=[s] if 'G' not in s else [s[:i]+'E'+s[i+1:] for i,c in enumerate(s) if c=='G']
    base=coverage(s,'')
    other=coverage(s,'CAH')
    joint=coverage(s,'ECAH')
    r=dict(n=k,gaps=len(s)-k,strict_E=s.count('E'),course=s.count('C'),action=s.count('A'),
           channel=s.count('H'),general=s.count('G'),unresolved=sum(s.count(c) for c in 'U?'),
           base=base,only_E=coverage(s,'E'),only_action=coverage(s,'A'),
           other=other,joint=joint,add_E=joint-other,interaction=joint-other-coverage(s,'E')+base,
           E_count_min=s.count('E')+int('G' in s),E_count_max=sum(s.count(c) for c in 'EGU?'),
           E_gain_min=min(coverage(t,'ECAH') for t in low)-other,
           E_gain_group=coverage(s,'ECAHG')-other,E_gain_max=k-other)
    assert r['E_gain_min']<=r['E_gain_group']<=r['E_gain_max']
    return r

def ranks(out):
    rows=data('rank_inputs.csv')
    summary=[]
    detailed=[]
    for k in ['sw27','sw26','sw25','km22']:
        for which in ['all','art','rest']:
            selected=[r for r in rows if r['key']==k and (which=='all' or int(r['art'])==int(which=='art'))]
            agg=Counter()
            n=0
            for r in selected:
                if r['omitted']:continue
                n+=1
                result=score(r['sequence'])
                assert result['n']==int(r['listed'])
                agg.update(result)
                if which=='all':detailed.append(dict(key=k,first=r['first'],**result))
            if n:
                summary.append(dict(key=k,scope=which,groups=n,excluded=sum(int(r['listed']) for r in selected if r['omitted']),**agg))
    write(out/'rank_scores.csv',summary)
    write(out/'rank_groups.csv',detailed)

def language(out):
    cells=data('language_inputs.csv')
    scores=[]
    for key,status in itertools.product(['sh26','sh27'],['listed','reserve']):
        totals=Counter()
        for r in cells:
            if (r['key'],r['status'])!=(key,status):continue
            c6=r['c6']
            a,b=int(c6 in ('425-499','500+')),int(r['c4_550'])
            alt=max(a,b)
            inc=int(r['ielts']=='6')
            n=int(r['n'])
            flags=dict(n=1,c6_500=int(c6=='500+'),c6_425=a,c4_550=b,either=alt,
                        add_c4=alt-a,unknown6=int(c6=='?'),max_either=max(alt,int(c6=='?')),
                        if_A_IELTS=max(inc,alt),if_A_max=max(alt,inc,int(c6=='?')),
                        known_loss_500=alt-int(c6=='500+'))
            totals.update({k:n*v for k,v in flags.items()})
        scores.append(dict(key=key,status=status,**totals))
    write(out/'language.csv',scores)

def main(out):
    docs,ids=search(out)
    anchors=[]
    for r in read('thread.psv'):
        s=r['source']
        d=docs[s]
        for part in r['quote'].split('~'):
            t=d['text']
            assert t.count(part)==1,(s,part)
            start=t.index(part)
            anchors.append(dict(source=s,family=ids[s]['family'],sha=d['sha'],role=r['role'],
                                start=start,end=start+len(part),quote=part))
    write(out/'anchors.csv',anchors)
    ranks(out)
    language(out)
if __name__=='__main__':main(Path(sys.argv[1]))
