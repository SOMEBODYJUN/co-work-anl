"""Action, coexistence and eventual choice. These labels cannot enter the frozen rules."""
import argparse
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
from follow import follow
from measure import HERE, read, checksum, write, possible, locate, check_lock, calculate
from transfer import panel, RULE, agreement


def get_data():
    lock = json.loads((HERE/'results/run.json').read_text())
    for k,v in lock['sha256'].items():
        assert checksum(HERE/k)==v
    for k,v in lock['outputs'].items():
        assert checksum(HERE/'results'/k)==v
    docs,ids,index,target = follow()
    index.update(check_lock('D',HERE/'target_lock',target))
    base = {r['key']:r for r in read(HERE/'measured/actions.csv') if r['scope']=='main'}
    paths, probes, evidence = [],[],[]
    for name,table in [('followup',paths),('probes',probes)]:
        for r in read(HERE/(name+'.psv')):
            q = index[r['doc']]
            s = {k:q[k] for k in ('source_id','source_sha','family')}
            evidence.extend(locate(docs,s,r['key'],r.pop('anchors')))
            if name=='followup':
                a = base[r['key']]
                assert r['doc']==a['doc']
                assert (a['observed']=='continue')==(r['constraint']=='attempted')
                item = dict(**a,**{k:v for k,v in r.items() if k not in ('key','doc')})
            else:
                assert r['key'] not in base
                item = dict(**r,**s,tier='prior_B' if q['other_B'] else 'outside_B_list',frame=r['doc'][0],
                            direct=' '.join(possible(r['signal'],r['ack'],True)),
                            context=' '.join(possible(r['signal'],r['ack'])))
            table.append(item)
    assert Counter(r['key'] for r in paths)==Counter(base.keys())
    assert {r['doc'] for r in probes if r['doc'].startswith('D')}=={k for k in index if k.startswith('D')}
    return paths,probes,evidence


def dual(pool):
    """Sensitivity over joint (S,A,C). C means target activity with no change of course on basis."""
    fams = Counter(r['family'] for r in pool)
    for left,right in combinations(RULE,2):
        for weight in ('action','family'):
            w = [1 if weight=='action' else Q(1,len(fams)*fams[r['family']]) for r in pool]
            for scenario in ('no_exclusions','reported_conflicts_bind'):
                low,high,seen,lo_c,hi_c = [0]*5
                changed = []
                for r,m in zip(pool,w,strict=True):
                    if r[left]==r[right]:
                        continue
                    assert r[left]>r[right]
                    changed.append(r['key'])
                    seen += m
                    if r['observed']=='continue':
                        co = (1,)
                    elif scenario=='reported_conflicts_bind' and r['constraint'] in ('calendar','invalidation'):
                        co = (0,)
                    else:
                        co = (0,1)
                    values = [m*c*(1-2*int(s[1])) for c,s in product(co,r['states'].split())]
                    lo_c += m*min(co)
                    hi_c += m*max(co)
                    low += min(values)
                    high += max(values)
                yield dict(mode=pool[0]['mode'],weight=weight,liberal=left.removeprefix('use_'),
                           conservative=right.removeprefix('use_'),scenario=scenario,n=len(pool),
                           families=len(fams),changed=seen,co_lo=lo_c,co_hi=hi_c,
                           net_co_lo=low,net_co_hi=high,keys=' '.join(changed))


def contrast(paths,probes):
    pairs = []
    for label in ('ZJU','THU','TJ'):
        subset = [r for r in paths+probes if r['basis_pair']==label]
        assert len({r['doc'] for r in subset})==1 and len({r['basis'] for r in subset})==1
        assert {r['observed'] for r in subset}=={'release','continue'}
        assert {r['signal'] for r in subset}=={'Y'}
        assert len({r['direct'] for r in subset})==1 and len({r['context'] for r in subset})==1
        a = subset[0]
        go = [r for r in subset if r['observed']=='continue']
        assert len(go)==1
        pairs.append(dict(sample='AB' if a['scope']=='main' else 'D',doc=a['doc'],family=a['family'],
                          basis=a['basis'],direct=a['direct'],context=a['context'],
                          released=' '.join(r['key'] for r in subset if r['observed']=='release'),
                          continued=go[0]['key'],continuation_chosen=int(go[0]['chosen']=='target'),
                          different_signals=0))
    return pairs


def main(out):
    paths, probes, evidence = get_data()
    summaries, effects, sensitivity, agreement_rows = [], [], [], []
    for what,pool in [('all',paths),('changed_ever_signal',[r for r in paths if r['signal']!='Y']),
                      ('continue',[r for r in paths if r['observed']=='continue']),
                      ('exam_continue',[r for r in paths if r['observed']=='continue' and r['activity']=='exam']),
                      ('released',[r for r in paths if r['observed']=='release'])]:
        summaries.append(dict(scope=what,n=len(pool),families=len({r['family'] for r in pool}),
                              calendar=sum(r['constraint']=='calendar' for r in pool),
                              invalidation=sum(r['constraint']=='invalidation' for r in pool),
                              attempted=sum(r['constraint']=='attempted' for r in pool),
                              unknown=sum(r['constraint']=='unknown' for r in pool),
                              target_positive=sum(r['target_result']=='positive' for r in pool),
                              target_chosen=sum(r['chosen']=='target' for r in pool),
                              basis_chosen=sum(r['chosen']=='basis' for r in pool),
                              basis_group_chosen=sum(r['chosen']=='basis_group' for r in pool),
                              third_chosen=sum(r['chosen']=='third' for r in pool)))
    for mode in ('direct','context'):
        details = {r['key']:r for r in paths}
        pool = [dict(**r,constraint=details[r['key']]['constraint']) for r in panel(paths,mode)]
        effects.extend(dual(pool))
        samples = dict(no_reported_conflict=[r for r in pool if r['constraint'] not in ('calendar','invalidation')],
                       no_calendar=[r for r in pool if r['constraint']!='calendar'],
                       no_monitor_or_contact=[r for r in pool if details[r['key']]['activity'] not in ('monitor','contact')],
                       D_linked=panel([dict(r,scope='main') for r in probes if r['scope']=='linked'],mode))
        for name,sample in samples.items():
            _, effects2 = calculate(sample,name)
            sensitivity.extend(r for r in effects2 if r['endpoint']=='ack')
            agreement_rows.extend(agreement(sample,name))
    tables = dict(actions=paths,probes=probes,evidence=evidence,summary=summaries,same_basis=contrast(paths,probes),
                  coexistence=effects,paired=sensitivity,agreement=agreement_rows)
    out.mkdir(parents=True,exist_ok=False)
    for name,rows in tables.items():
        write(out/(name+'.csv'),rows)
    files = ['target_lock/frame.json','results/run.json','outcomes.py','followup.psv','probes.psv']
    meta = dict(sha256={k:checksum(HERE/k) for k in files}, outputs={p.name:checksum(p) for p in sorted(out.glob('*.csv'))})
    (out/'run.json').write_text(json.dumps(meta,indent=2)+'\n')
    print({k:len(v) for k,v in tables.items()})


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    main(p.parse_args().output)
