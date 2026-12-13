"""Dated option comparisons, deterministic Python 3.10+ using the frozen B source and state readers."""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'backup_transfer'
sys.path.insert(0, str(OLD))
from measure import ROOT, OPTIONS, checksum, locate, possible, read, write
from frame import PREVIOUS, corpus

BASE = '0c4d415adc728bdeb8d62484256dd284ae814533'
LABELS = ('positive', 'overlap', 'formal_pair')
# Reproducible leads after exploratory searches. None of these lexical tests assign a state.
PATH = re.compile('保研|推免|预推|夏令营|优营|九推')
HIT = re.compile('offer|保底|优营|候补|留名额', re.I)
CLOCK = re.compile('截止录取|点.{0,5}推免系统确认|半小时内确定|双选.{0,10}签|系统上确认了offer|'
                   '被鸽了|结营前做出选择|要鸽我|放弃预录取|失效|作废|到期', re.I)
COMMENTS = re.compile('拒了|拒绝了|拒掉|到期|承诺|截止|我.{0,6}(?:放弃|等到|候补)|[拟待]录取')


def materialize():
    docs, ids, hashes, prior = corpus()
    old = set()

    def load(path):
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        with path.open(newline='', encoding='utf8') as f:
            return list(csv.DictReader(f))

    for p in [OPTIONS / name for name in PREVIOUS] + [
            OLD / path / 'selected.csv' for path in ['locked','expansion','extra_lock','target_lock']]:
        old.update(r['family'] for r in load(p))
    assert len(old)==144
    existing = {r['pair']: r for r in load(OPTIONS/'results/alternatives.csv')}
    legacy = load(OLD/'outcomes/same_basis.csv')
    for p in [HERE/'run.py',HERE/'check.py', OLD/'frame.py',OLD/'measure.py',OLD/'extend.py',OPTIONS/'retrieve.py',
              OPTIONS/'evaluate.py',OPTIONS/'extension/estimate.py',OPTIONS/'extension/frame.py']:
        hashes[str(p.relative_to(ROOT))] = checksum(p)
    spans, tables = [], {}
    selected = {}
    for name in ('actions','evidence','clock'):
        path = HERE / (name+'.psv')
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        rows = read(path)
        assert len(rows)==len({r['key'] for r in rows})
        for r in rows:
            s = r['source_id']
            d = docs[s]
            family = ids[s]['family']
            selected[family] = family in old
            r.update(family=family, source_sha=d['sha'], kind=d['kind'], thread=d['thread_id'],
                     thread_year=docs[d['thread_id']]['year'], old_options=int(family in old))
            if name=='actions':
                assert family not in old
                assert r['panel'] in ('main','probe','deadline','contrast')
                assert r['observed'] in ('continue','release')
                assert r['aim'] in ('Y','y','-')
                assert r['panel']!='main' or all((r[k]=='-')==(r['observed']=='release') for k in LABELS)
                for mode in ('direct','context'):
                    r[mode] = ' '.join(possible(r['signal'],r['ack'],mode=='direct'))
            if name=='evidence' and family in old:
                ident = {'B_OLD':'B1','G_OLD':'G1'}.get(r['key'],r['key'])
                assert existing[ident]['source_id']==s
            src = dict(source_id=s,source_sha=d['sha'],family=family)
            spans.extend(locate(docs,src,name+'_'+r['key'],r.pop('anchors')))
        tables[name]=rows
    actions = {r['key']: r for r in tables['actions']}
    for r in tables['evidence']:
        if r['link']!='-':
            assert all(actions[k]['family']==r['family'] for k in r['link'].split())
    links={r['key']:r['link'].split() for r in tables['evidence']}
    assert all(r['pledge']=='?' or r['key'] in links[r['pledge']] for r in actions.values())
    assert all(int(existing[r['key']]['minutes_after'])==delta(r) for r in tables['clock'] if r['old_options'])
    leads, inventory = [], []
    for s,d in sorted(docs.items()):
        f = ids[s]['family']
        a = docs[d['thread_id']]
        t = d['text']
        if f in selected:
            inventory.append(dict(source_id=s,source_sha=d['sha'],family=f,kind=d['kind'],thread=d['thread_id'],
                                  old_options=int(f in old),other_B=' '.join(sorted(prior.get(f,()))),
                                  chars=len(t)))
        if f in old or not PATH.search(a['title'] + a['text']):
            continue
        if d['kind']=='article' and HIT.search(t):
            m = CLOCK.search(t)
        elif d['kind']=='comment':
            m = COMMENTS.search(t)
        else:
            m = None
        if m:
            leads.append(dict(source_id=s,family=f,kind=d['kind'],source_sha=d['sha'],match=m.group(),
                              start=m.start(),family_read=int(f in selected)))
    assert {f for f,v in selected.items() if not v} == {r['family'] for r in leads if r['family_read']}
    tables.update(inventory=inventory, leads=leads, spans=spans)
    return tables,hashes,legacy


def delta(r):
    def minutes(t):
        if ':' not in t:
            return int(t)
        h,m=map(int,t.split(':'))
        return h*60+m
    return minutes(r['end'])-minutes(r['start'])


def clock_grid(clock):
    for r in clock:
        gap = delta(r)
        if r['reference']!='deadline':
            yield dict(key=r['key'],relative_min=gap,extension='-',buffer='-',room='-',strict_before='-',
                       personal_result='-',qualification=r['reference'])
            continue
        for advance,buffer in product((0,14,15,30,60,90,91,120,121,150),(0,5,15)):
            room=advance-gap-buffer
            yes = int(room>0)
            yield dict(key=r['key'],relative_min=gap,extension=advance,buffer=buffer,room=room,
                       strict_before=yes,personal_result=yes if r['event_kind'] in ('personal_phone','public_result') else '-',
                       qualification=r['event_kind'])


def worlds(r, mode):
    def allows(flag,bit):
        assert flag in ('Y','N','y','n','?')
        return flag=='?' or (mode=='direct' and flag.islower()) or bit==int(flag.upper()=='Y')
    states = [u for u in ((0,0,0),(1,0,0),(1,1,0),(1,1,1))
              if all(allows(r[k],b) for k,b in zip(LABELS,u,strict=True))]
    assert states, r['key']
    return states


def weights(pool,unit):
    fam = Counter(r['family'] for r in pool)
    return [Q(1) if unit=='action' else Q(1,len(fam)*fam[r['family']]) for r in pool]


def joint_bounds(pool,mode,scope,dropped=''):
    """Enumerate admissible within-family worlds, including common document constraints."""
    fams=sorted({r['family'] for r in pool})
    for unit in ('action','family'):
        mass=weights(pool,unit)
        by_family=defaultdict(list)
        for r,w in zip(pool,mass,strict=True):
            by_family[r['family']].append((r,w))
        for scenario,blocked in [('ignore_pledges',()),('honour_explicit',('U25',)),
                                 ('also_signed',('U25','U26')),('also_reported',('U25','U26','P17'))]:
            answer=dict(scope=scope,dropped=dropped,mode=mode,weight=unit,n=len(pool),families=len(fams),
                        scenario=scenario,assignments=1)
            labels=LABELS+('unblocked_overlap','positive_without_overlap','overlap_without_formal',
                           'overlap_blocked','dual_and_unblocked')
            for k in labels:
                answer[k+'_lo']=answer[k+'_hi']=Q(0)
            for f,rows in by_family.items():
                values=[]
                for z in product(*(worlds(r,mode) for r,w in rows)):
                    one=[Q(0)]*len(labels)
                    for (p,h,a),(r,w) in zip(z,rows,strict=True):
                        free = int(r['pledge'] not in blocked)
                        contributions=(p,h,a,h*free,p-h,h-a,h*(1-free),a*free)
                        one=[v+w*m for v,m in zip(one,contributions,strict=True)]
                    values.append(one)
                answer['assignments'] *= len(values)
                for k,col in zip(labels,zip(*values),strict=True):
                    answer[k+'_lo']+=min(col)
                    answer[k+'_hi']+=max(col)
            yield answer


def compare(pool,scope,mode,omitted=''):
    """Observed release agreement. No unobserved alternative's payoff is assigned."""
    views=[]
    for r in pool:
        s,a=map(int,r[mode].split()[0])
        # A documented goal exception is an exploratory heuristic, not a prospective label.
        views.append(dict(key=r['key'],family=r['family'],observed=int(r['observed']=='release'),
                          ever=1,signal=s,ack=a,aim_direct=s*int(r['aim']!='Y'),
                          aim_context=s*int(r['aim']=='-'),chosen=r['chosen']))
    for unit in ('action','family'):
        w=weights(views,unit)
        for rule in ('ever','signal','ack','aim_direct','aim_context'):
            def total(pred):
                return sum(m*int(pred(r)) for r,m in zip(views,w,strict=True))
            excess=total(lambda r:r[rule] and not r['observed'])
            missed=total(lambda r:r['observed'] and not r[rule])
            yield dict(scope=scope,mode=mode,omitted=omitted,n=len(pool),families=len({r['family'] for r in views}),
                       weight=unit,rule=rule,agree=sum(w)-excess-missed,stop_vs_continued=excess,
                       continue_vs_stopped=missed,
                       stop_vs_chosen=total(lambda r:r[rule] and r['chosen']=='target'),
                       changed_vs_signal=total(lambda r:r[rule]!=r['signal']),
                       wrong_keys=' '.join(r['key'] for r in views if r[rule]!=r['observed']))


def same_basis(main,legacy):
    # Even an oracle assigning a single binary action per block has these errors.
    for r in legacy:
        left,right=r['released'].split(),r['continued'].split()
        yield dict(scope='legacy_'+r['sample'],family=r['family'],basis=r['basis'],
                   release=' '.join(left),keep=' '.join(right),ties=len(left)*len(right),
                   unavoidable=min(len(left),len(right)),n=len(left)+len(right))
    for scope in ('new','new_exam_only','new_direct'):
        groups=defaultdict(list)
        for r in main:
            if scope=='new_exam_only' and r['activity']!='exam':
                continue
            if scope=='new_direct' and r['signal']!='Y':
                continue
            groups[r['family'],r['basis'],r['direct' if scope=='new_direct' else 'context']].append(r)
        for (f,b,states),g in sorted(groups.items()):
            left=[r['key'] for r in g if r['observed']=='release']
            right=[r['key'] for r in g if r['observed']=='continue']
            yield dict(scope=scope,family=f,basis=b,release=' '.join(left),keep=' '.join(right),
                       ties=len(left)*len(right),unavoidable=min(len(left),len(right)),n=len(g))


def main(out):
    tables, hashes, legacy=materialize()
    panel=[r for r in tables['actions'] if r['panel']=='main']
    assert len(panel)==14 and len({r['family'] for r in panel})==6
    modes=('direct','context')
    bounds,diagnostic=[],[]
    families=sorted({r['family'] for r in panel})
    for mode in modes:
        for omitted in ['']+families:
            rows=[r for r in panel if r['family']!=omitted]
            subgroups={'main':rows}
            if not omitted:
                subgroups.update(exams=[r for r in rows if r['activity']=='exam'],
                                 signal_explicit=[r for r in rows if r['signal']=='Y'],
                                 deadline=[r for r in tables['actions'] if r['panel']=='deadline'],
                                 contrast=[r for r in tables['actions'] if r['panel']=='contrast'],
                                 probe=[r for r in tables['actions'] if r['panel']=='probe'])
            for scope,g in subgroups.items():
                diagnostic.extend(compare(g,scope,mode,omitted))
                go=[r for r in g if r['observed']=='continue']
                if scope in ('main','exams','signal_explicit'):
                    bounds.extend(joint_bounds(go,mode,scope,omitted))
    tables.update(joint=bounds,comparison=diagnostic,blocks=list(same_basis(panel,legacy)),
                  sensitivity=list(clock_grid(tables['clock'])))
    out.mkdir(parents=True,exist_ok=False)
    for name, rows in tables.items():
        write(out/(name+'.csv'),rows)
    meta=dict(base=BASE,sha256=hashes,output_sha256={p.name:checksum(p) for p in sorted(out.glob('*.csv'))})
    (out/'run.json').write_text(json.dumps(meta,indent=2,sort_keys=True)+'\n')
    print({k:len(v) for k,v in tables.items()})


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)
