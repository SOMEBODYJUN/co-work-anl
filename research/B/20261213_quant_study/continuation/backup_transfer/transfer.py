"""Replay the frozen A/B comparison, preserving units. Python >= 3.10, stdlib."""
import argparse
import json
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from new_screen import screen
from measure import HERE, ROOT, OPTIONS, locate, read, write, checksum, check_lock, possible, calculate

RULE = ('ever', 'use_signal', 'use_ack')


def load():
    lock = json.loads((HERE/'measured/measure.json').read_text())
    for k, fp in lock['outputs'].items():
        assert checksum(HERE/'measured'/k) == fp, k
    for k, fp in lock['sha256'].items():
        assert checksum(ROOT/k) == fp, k
    docs, ids, previous, _, candidates = screen()
    extra = check_lock('C', HERE/'extra_lock', candidates)
    reviews = read(HERE/'measured/reviews.csv')
    evidence = read(HERE/'measured/evidence.csv')
    actions = read(HERE/'measured/actions.csv')
    contrasts = read(HERE/'measured/contrasts.csv')
    for e in evidence:
        d = docs[e['source_id']]
        assert e['source_sha']==d['sha'] and ids[e['source_id']]['family']==e['family']
        assert d[e['field']][int(e['start']):int(e['end'])] == e['quote']
    for r in actions + reviews + contrasts:
        assert all(previous[r['doc']][field] == r[field] for field in ('source_id','source_sha','family'))
        assert r['tier'] == ('prior_B' if previous[r['doc']]['other_B'] else 'outside_B_list')
    assert [r['doc'] for r in reviews]==list(previous)
    assert {e['record'] for e in evidence} == {r.get('key',r['doc']) for r in reviews+actions+contrasts}
    more, spans, threads = [], [], []
    for r in read(HERE/'extra_reviews.psv'):
        doc = r['doc']
        q = extra[doc]
        source = {k:q[k] for k in ('source_id','source_sha','family')}
        spans.extend(locate(docs,source,doc,r.pop('anchors')))
        more.append(dict(**r,**source,frame='C',tier='outside_B_list',year=docs[q['source_id']]['year']))
        assert r['verdict'] in ('channel','list','choice_only','guide','third_party','aggregate','duplicate','single')
        for k,d in docs.items():
            if d['thread_id'] == q['source_id']:
                threads.append(dict(doc=doc,source_id=k,kind=d['kind'],source_sha=d['sha'],chars=len(d['text'])))
    assert [r['doc'] for r in more] == list(extra)
    assert len(threads) == sum(1+r['comments'] for r in candidates)
    assert docs[extra['C09']['source_id']]['text'] == docs[extra['C10']['source_id']]['text']
    return actions, reviews, more, spans, threads


def scopes(rows):
    yield 'main', rows
    for field in ('observed','tier','frame'):
        for val in sorted({r[field] for r in rows}):
            yield val, [r for r in rows if r[field]==val]
    yield 'omit_09c', [r for r in rows if r['key']!='09c']


def panel(actions,mode):
    result = []
    for r in actions:
        if r['scope']!='main':
            continue
        assert r['observed'] in ('release','continue')
        states = possible(r['signal'],r['ack'],mode=='direct')
        assert r[mode]==' '.join(states)
        result.append(dict(key=r['key'],doc=r['doc'],source_id=r['source_id'],family=r['family'],
                           tier=r['tier'],frame=r['frame'],mode=mode,states=r[mode],observed=r['observed'],
                           release=int(r['observed']=='release'),ever=1,
                           use_signal=int(states[0][0]),use_ack=int(states[0][1])))
    return result


def agreement(pool,scope,omitted=''):
    counts = Counter(r['family'] for r in pool)
    for weight in ('action','family'):
        w = [Q(1,len(pool)) if weight=='action' else Q(1,len(counts)*counts[r['family']]) for r in pool]
        def total(pred):
            return sum(a*pred(r) for a,r in zip(w,pool,strict=True))
        for rule in RULE:
            hit = total(lambda r:r['release']*r[rule])
            kept = total(lambda r:(1-r['release'])*(1-r[rule]))
            conflict = total(lambda r:(1-r['release'])*r[rule])
            blocked = total(lambda r:r['release']*(1-r[rule]))
            assert hit+kept+conflict+blocked==1
            yield dict(scope=scope,omitted=omitted,mode=pool[0]['mode'],weight=weight,policy=rule.removeprefix('use_'),
                       n=len(pool),families=len(counts),agree=hit+kept,agree_release=hit,agree_continue=kept,
                       allow_but_continued=conflict,hold_but_released=blocked,
                       mismatch=' '.join(r['key'] for r in pool if r['release']!=r[rule]))


def main(out):
    actions, reviews, more, spans, threads = load()
    details, risks, paired, leave, agree, agleave, coverage = [], [], [], [], [], [], []
    for frame in ('A','B','C','AB','ABC'):
        for tier in ('all','prior_B','outside_B_list'):
            rr = [r for r in reviews+more if r['frame'] in frame and tier in ('all',r['tier'])]
            if not rr:
                continue
            aa = [r for r in actions if r['doc'] in {s['doc'] for s in rr}]
            cc = [r for r in aa if r['scope']=='main']
            coverage.append(dict(frame=frame,tier=tier,threads=len(rr),families=len({r['family'] for r in rr}),
                                 selected_threads=len({r['doc'] for r in cc}),selected_families=len({r['family'] for r in cc}),
                                 main=len(cc),continues=sum(r['observed']=='continue' for r in cc),boundary=len(aa)-len(cc)))
    for mode in ('direct','context'):
        rows = panel(actions,mode)
        details.extend(rows)
        for name,pool in scopes(rows):
            a,b = calculate(pool,name)
            risks.extend(a)
            paired.extend(r for r in b if r['endpoint']=='ack')
            agree.extend(agreement(pool,name))
            if name in ('main','release','continue','prior_B'):
                for family in sorted({r['family'] for r in pool}):
                    subset = [r for r in pool if r['family']!=family]
                    if not subset:
                        continue
                    _,c = calculate(subset,name,family)
                    leave.extend(r for r in c if r['endpoint']=='ack')
                    agleave.extend(agreement(subset,name,family))
    out.mkdir(parents=True,exist_ok=False)
    tables = dict(coverage=coverage,extra_reviews=more,extra_threads=threads,extra_evidence=spans,
                  panel=details,risks=risks,paired=paired,agreement=agree,leave=leave,agreement_leave=agleave)
    for name,items in tables.items():
        write(out/(name+'.csv'),items)
    deps = ['transfer.py','extra_reviews.psv','extra_lock/frame.json','measured/measure.json']
    meta = dict(sha256={k:checksum(HERE/k) for k in deps},outputs={p.name:checksum(p) for p in sorted(out.glob('*.csv'))})
    (out/'run.json').write_text(json.dumps(meta,indent=2)+'\n')
    print({k:len(v) for k,v in tables.items()})


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    main(p.parse_args().output)
