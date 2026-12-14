"""Recheck the two selection locks, original evidence and all exact decision loss bounds."""
from collections import Counter, defaultdict
from datetime import date
from fractions import Fraction as Q
from itertools import product
import argparse
import csv
import json
import re
import tempfile
from pathlib import Path

from filter import ROOT, HERE, WAIT, screen, dataset, checksum, write
from follow import NEW, OTHERS, expand


def load(path, sep=','):
    with path.open(encoding='utf-8-sig', newline='') as fh:
        rows=list(csv.DictReader(fh,delimiter=sep))
    assert all(None not in r and all(r.values()) for r in rows)
    return rows


def verify_lock(tmp):
    for folder,fn in (('locked',screen),('expansion',expand)):
        fn(tmp/folder)
        actual={p.name:checksum(p) for p in (tmp/folder).iterdir()}
        assert actual=={p.name:checksum(p) for p in (HERE/folder).iterdir()},folder


def read(out):
    docs,ids,hashes,prior,marked=dataset()
    A=[r['source'] for r in load(HERE/'locked/leads.csv') if r['excluded']=='0']
    B=load(HERE/'expansion/expansion.csv')
    frames={'A':A,'B':[r['source'] for r in B]}
    reasons={}
    for r in load(HERE/'review.psv','|'):
        for n in r['source_numbers'].split():
            key=(r['frame'],int(n))
            assert key not in reasons
            reasons[key]=r['disposition']
    search=[]
    for name,sources in frames.items():
        for n,s in enumerate(sources):
            fam=ids[s]['family']
            assert fam not in marked
            pat=WAIT if name=='A' else (NEW if B[n]['lane']=='1' else OTHERS)
            hits=list(pat.finditer(docs[s]['text']))
            assert hits
            search.append(dict(frame=name,n=n,source=s,thread=docs[s]['thread_id'],family=fam,
                               sha=docs[s]['sha'],in_other_B=int(fam in prior),
                               hit_offsets=' '.join(f'{h.start()}-{h.end()}' for h in hits),
                               disposition=reasons.pop((name,n))))
    assert not reasons
    write(out/'screening.csv',search)
    spans=[]
    def locate(key,s,role,pieces):
        d=docs[s]
        for q in pieces.replace('\\n','\n').split('~'):
            assert q and d['text'].count(q)==1,(s,key,q)
            a=d['text'].index(q)
            spans.append(dict(id=key,source=s,thread=d['thread_id'],sha=d['sha'],family=ids[s]['family'],
                              role=role,field='text',start=a,stop=a+len(q),quote=q))
    cases=load(HERE/'cases.psv','|')
    assert len({r['id'] for r in cases})==len(cases)
    for r in cases:
        s=A[int(r['n'])]
        f=ids[s]['family']
        d=docs[s]
        r.update(source=s,family=f,in_other_B=int(f in prior),kind=d['kind'],source_sha=d['sha'],
                 thread=d['thread_id'],thread_year=docs[d['thread_id']]['year'])
        for role in ('read_at_wait','read_after'):
            locate(r['id'],s,role,r.pop(role))
        # The decision consumes ONLY the following rank, timing, personal assurance.
        assert r['rank'] in ('1','4','9','high','about3','unknown','20plus','gap1')
        assert r['timing'] in ('direct','context')
        assert r['encouraged'] in ('0','1')
        exact=r['rank'].isdigit() and int(r['rank'])<=3
        r['signal']=int(exact or r['encouraged']=='1')
        r['known_time']=int(r['signal'] and r['timing']=='direct')
        r['include_approx']=int(r['signal'] or r['rank']=='about3')
        r['approx_known_time']=int(r['include_approx'] and r['timing']=='direct')
        r['also_high']=int(r['include_approx'] or r['rank']=='high')
    for r in load(HERE/'contrasts.psv','|'):
        assert docs[r['source']]['thread_id'] in {docs[s]['thread_id'] for a in frames.values() for s in a}
        locate(r['id'],r['source'],'contrast',r['anchors'])
    write(out/'cases.csv',cases)
    write(out/'anchors.csv',spans)
    hashes={str(p.relative_to(ROOT)):checksum(p) for p in
            [HERE/f for f in ['cases.psv','contrasts.psv','review.psv','evaluate.py','locked/frame.json',
                             'expansion/expansion.json','expansion/expansion.csv','locked/selected.csv']]}
    hashes.update({str(p.relative_to(ROOT)):checksum(p) for p in (HERE/'locked').glob('*.csv')})
    (out/'sources.json').write_text(json.dumps(dict(sha256=hashes,anchors=len(spans),held_sources=len(search)),
                                               sort_keys=True,indent=2)+'\n')
    return cases


def support(value,evidence):
    if value=='?' or (value in ('y','n') and evidence=='direct'):
        return (0,1)
    assert value in ('y','n','0','1')
    return (int(value in ('1','y')),)


def weights(rows,unit):
    freq=Counter(r['family'] for r in rows)
    result=[Q(1,len(rows)) if unit=='event' else Q(1,len(freq)*freq[r['family']]) for r in rows]
    assert sum(result)==1
    return result


def loss(y,p,c):
    return c if p>y else int(y>p)


def decisions(rows,evidence,unit,scope,policies):
    w=weights(rows,unit)
    choices=[support(r['opening'],evidence) for r in rows]
    # Exact enumeration of all unknown completions. Score every rule in the same world.
    outcomes=list(product(*choices))
    mass=[sum(v*t for v,t in zip(w,y)) for y in outcomes]
    for c in [1,2,5]:
        bets={policy:[int(policy=='yes') if policy in ('no','yes') else r[policy] for r in rows]
              for policy in policies}
        costs={k:[sum(v*loss(t,p,c) for v,t,p in zip(w,y,pred)) for y in outcomes]
               for k,pred in bets.items()}
        for policy,pred in bets.items():
            result=dict(scope=scope,evidence=evidence,weight=unit,rows=len(rows),
                        families=len({r['family'] for r in rows}),worlds=len(outcomes),
                        realized_low=min(mass),realized_high=max(mass),c=c,policy=policy,
                        positives=sum(pred),loss_low=min(costs[policy]),loss_high=max(costs[policy]))
            for baseline in ('no','yes'):
                paired=[b-t for b,t in zip(costs[baseline],costs[policy])]
                # Independent row decomposition checks extrema and the pairing of unknowns.
                parts=[[v*(loss(y,b,c)-loss(y,p,c)) for y in possible]
                       for possible,v,p,b in zip(choices,w,pred,bets[baseline])]
                for fn in (min,max):
                    assert sum(fn(x) for x in parts)==fn(paired)
                result['vs_'+baseline+'_low']=min(paired)
                result['vs_'+baseline+'_high']=max(paired)
            yield result


def deletion(rows):
    for remove in sorted({r['family'] for r in rows}):
        sample=[r for r in rows if r['family']!=remove]
        for evidence,policy in product(('direct','context'),('signal','include_approx','known_time')):
            w=weights(sample,'family')
            for c in (1,2,5):
                result=dict(without=remove,evidence=evidence,policy=policy,c=c)
                for baseline in (0,1):
                    parts=[[v*(loss(y,baseline,c)-loss(y,r[policy],c)) for y in support(r['opening'],evidence)]
                           for r,v in zip(sample,w)]
                    for fn in (min,max):
                        result['vs_'+str(baseline)+'_'+fn.__name__]=sum(fn(x) for x in parts)
                yield result


def dual(rows):
    sample=[r for r in rows if r['overlap']!='-']
    for evidence in ('direct','context'):
        joint=[]
        for r in sample:
            values=[v for v in product(*(support(r[k],evidence) for k in ('opening','overlap','formal')))
                    if v[0]>=v[1]>=v[2]]
            assert values
            joint.append(values)
        # These are outer bounds because old opportunity expiry dates are not observed.
        for unit in ('event','family'):
            w=weights(sample,unit)
            metrics=defaultdict(list)
            for state in product(*joint):
                P,H,F=[sum(z*t for z,t in zip(w,col)) for col in zip(*state)]
                for name,val in [('opening',P),('overlap',H),('formal',F),
                                 ('opened_no_overlap',P-H),('overlap_no_formal',H-F)]:
                    metrics[name].append(val)
            for k,v in metrics.items():
                yield dict(evidence=evidence,metric=k,unit=unit,n=len(sample),worlds=len(v),
                           ids=' '.join(r['id'] for r in sample),low=min(v),high=max(v))


def dates(out):
    # Relative calendar days only. No inference of the hour of either announcement.
    spans=load(out/'anchors.csv')
    def select(key,needle):
        quotes=[r['quote'] for r in spans if r['id']==key and needle in r['quote']]
        assert len(quotes)==1
        return quotes[0]
    def sep_day(phrase,key):
        m=re.search(r'9月(\d+)号',select(key,phrase))
        return date(2000,9,int(m[1]))
    a,b=sep_day('出的通知','W04'),sep_day('候补成功','W04')
    wait=(b-a).days
    rows=[]
    for d in (0,1,7,14,17,18,19,21,30):
        rows.append(dict(id='W04',elapsed_calendar_days=wait,backup_days=d,
                         strictly_earlier=int(wait<d),same_date_or_earlier=int(wait<=d),
                         actual_backup_expiry='unknown'))
    write(out/'days.csv',rows)
    # K11 reports three slots and a lock for 48 h. K12 adds a claim about early release.
    # No measured deadline or processing time for the specific K11 episode.
    assert '三个志愿' in select('K11','48h') and '48小时' in select('K12','自动解锁')
    rows=[]
    for used,d,b in product([2,3],[0,1,12,24,47,48,49,72],[0,1]):
        worlds=[0] if used<3 else range(49)
        slots=3-used
        result=[g+b<=d for g in worlds]
        rows.append(dict(used=used,free=slots,deadline_h=d,processing_h=b,
                         no_early_unlock=int(result[-1]),possible_low=int(min(result)),
                         possible_high=int(max(result)),latest_unlock_h=min(d-b,48) if d>=b else '-'))
    write(out/'slot_scenarios.csv',rows)


def run(out):
    out.mkdir(exist_ok=False,parents=True)
    with tempfile.TemporaryDirectory(dir=out) as scratch:
        verify_lock(Path(scratch))
    allrows=read(out)
    core=[r for r in allrows if r['group']=='main']
    panels={'main':core,'outside_other_B':[r for r in core if not r['in_other_B']],
            'plus_unclear_stage':core+[r for r in allrows if r['group']=='uncertain'],
            'entry':[r for r in allrows if r['group']=='entry'],
            'home':[r for r in allrows if r['group']=='home']}
    policies=['no','yes','signal','known_time','include_approx','approx_known_time','also_high']
    write(out/"panels.csv",[dict(scope=name,rows=len(sample),families=len({r["family"] for r in sample})) for name,sample in panels.items()])
    rows=[]
    for name,sample in panels.items():
        if not sample:
            continue
        for mode,unit in product(('context','direct'),('event','family')):
            rows.extend(decisions(sample,mode,unit,name,policies if name=='main' else policies[:3]))
    write(out/'bounds.csv',rows)
    write(out/'leave_family.csv',list(deletion(core)))
    write(out/'overlap.csv',list(dual(core)))
    dates(out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    run(parser.parse_args().out)
