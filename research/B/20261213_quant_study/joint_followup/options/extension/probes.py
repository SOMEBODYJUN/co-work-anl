"""Targeted source checks and explicitly separate, post-lock sensitivity analyses."""
import argparse
import json
import re
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

from estimate import HERE, build, checksum, load, prepare, calculate, write, possible
from evaluate import locate
from frame import corpus
from lock import read

HINTS = (
    r'接受.{0,5}(?:[拟待]录取|录取通知)|[拟待]录取.{0,5}(?:确认|接受)|确认.{0,4}[拟待]录取|'
    r'[拟待]录取通知|[拟待]录取.{0,4}放弃|[拟待]录取.{0,4}(?:拒绝|点)|回复时限',
    r'接受了?|点击?了?同意|确认了?|立刻回复|同意了?|同意录取|拒了|待录取.{0,12}拒|拒绝.{0,9}(?:[待拟]录取|[a-zA-Z]+的offer)',
)


def supplements(actions):
    docs, ids, fp, previous, hits = build()
    prior = corpus()[3]
    originals = {r['family'] for r in actions}
    scan, cases, spans = [], [], []
    for h in hits:
        if h['short']:
            continue
        k = h['source_id']
        counts = [len(list(re.finditer(p, docs[k]['text']))) for p in HINTS]
        scan.append(dict(source_id=k, source_sha=h['source_sha'], family=h['family'], tier=h['tier'],
                         notice_hits=counts[0], reply_hits=counts[1]))
    selected = {r['source_id'] for r in scan if r['notice_hits'] or r['reply_hits']}
    for obs in read('probes.psv'):
        k = obs.pop('source_id')
        d, fam = docs[k], ids[k]['family']
        assert fam not in previous
        if obs['scope'] != 'missed_short':
            assert k in selected and fam not in originals
        else:
            assert fam in originals and len(d['text']) <= 1400
        info = dict(source_id=k, thread_id=d['thread_id'], family=fam, kind=d['kind'],
                    thread_year=docs[d['thread_id']]['year'], source_sha=d['sha'])
        spans.extend(locate(docs,info,obs['case'],obs.pop('anchors')))
        cases.append(dict(**obs, **info, prior='|'.join(sorted(prior.get(fam,()))),
                          tier='reused_B' if fam in prior else 'outside_B_list',
                          context_states=' '.join(possible(obs['signal'],obs['ack'])),
                          direct_states=' '.join(possible(obs['signal'],obs['ack'],True))))
    # d1 has an erroneous "not in the prior B list" narrative in the locked context.
    r = next(r for r in cases if r['case']=='R')
    assert r['prior'] == 'portfolios/v3/results/spans.csv' and r['tier']=='reused_B'
    assert len({r['case'] for r in cases}) == len(cases)
    q = next(r for r in cases if r['case']=='Q')
    assert docs[q['source_id']]['text'].count('主包由于只填了一所东南大学') == 2
    return scan, cases, spans


def timestamps(spans):
    # Calendar dates and minute-precision labels, no imputed year or hour of release.
    seq = [r['quote'] for r in spans if r['record']=='T']
    day = int(re.search(r'(\d+)号',seq[3])[1])
    assert seq[2].startswith(f'9月{day}日')
    times = []
    for name, quote in zip(('file', 'retest_notice', 'admission_notice'),seq[4:],strict=True):
        end, hour, minute = map(int,re.match(r'9月(\d+)日(\d+):(\d+)',quote).groups())
        delta = (end-day)*1440 + 60*hour + minute
        # Release minute can be 00:00..23:59 inclusive. Publication precision, not seconds elapsed.
        times.append(dict(case='T', event=name, release_day=day, stamp=quote,
                          lag_min_minutes=delta-1439, lag_max_minutes=delta))
    assert 0 < times[0]['lag_min_minutes'] < times[1]['lag_min_minutes'] < times[2]['lag_min_minutes']
    return times


def sensitivities(actions,cases):
    extra = next(r for r in cases if r['case']=='17c')
    x = dict(**extra, key=extra['case'], link='list', stage='filing')
    assert x['source_id'] == next(r['source_id'] for r in actions if r['key']=='17b')
    assert all(x['foregone'] != r['foregone'] and x['key'] != r['key'] for r in actions)
    pools = {
        'locked':actions,
        'plus_17c':actions+[x],
        'ambiguous_08':[dict(r,signal='?',ack='?') if r['key']=='08' else r for r in actions],
        'plus_17c_drop_08':[r for r in actions if r['key']!='08']+[x],
        'qualification_14_open':[dict(r,ack='?') if r['key']=='14' else r for r in actions]
    }
    comparisons = []
    for scenario, pool in pools.items():
        for direct in (False,True):
            panel = prepare(pool,direct)
            data = [('all',panel)]
            if scenario in ('locked','qualification_14_open'):
                data.append(('specific_pair',[r for r in panel if not r['pair_exclusion']]))
            for name,sample in data:
                _, b = calculate(sample, name)
                comparisons.extend(dict(scenario=scenario, **r) for r in b
                                   if r['endpoint']=='ack' and (r['liberal'],r['conservative']) in
                                   (('ever','signal'),('signal','ack')))
    return comparisons


def needed(actions):
    """Minimum further determinations for strict equal-cost ranking, conditional on their sign."""
    for direct in (False,True):
        pool = [r for r in prepare(actions,direct) if r['link']=='linked']
        count = Counter(r['family'] for r in pool)
        use = [r for r in pool if r['use_signal'] and not r['use_ack']]
        open_rows = [r for r in use if '11' in r['states'].split()]
        for weight in ('action','family'):
            w = {r['key']: Q(1) if weight=='action' else Q(1,len(count)*count[r['family']]) for r in pool}
            total = sum(w[r['key']] for r in use)
            no = total-sum(w[r['key']] for r in open_rows)
            for result in (0,1):
                # With the rest left unknown, a strict majority must be determined on one side.
                for k in range(len(open_rows)+1):
                    wins = [group for group in combinations(open_rows,k)
                            if (0 if result else no)+sum(w[r['key']] for r in group) > total/2]
                    if wins:
                        # Prefer the fewest distinct sources, then a deterministic witness.
                        witness = min(wins,key=lambda g:(len({r['family'] for r in g}),[r['key'] for r in g]))
                        yield dict(mode=use[0]['mode'],scope='linked',weight=weight,ack_if_measured=result,
                                   better_if_determined='signal' if result else 'ack',
                                   unknown=' '.join(r['key'] for r in open_rows),minimum_actions=k,
                                   min_families_at_minimum=len({r['family'] for r in witness}),
                                   witness=' '.join(r['key'] for r in witness),valid_minimal_sets=len(wins))
                        break


def main(out):
    actions, _ = load()
    scan, cases, spans = supplements(actions)
    out.mkdir(parents=True,exist_ok=True)
    tables = dict(scan=scan,cases=cases,evidence=spans,timing=timestamps(spans),
                  sensitivity=sensitivities(actions,cases), needed=list(needed(actions)))
    outputs = {}
    for name,data in tables.items():
        path = out / (name+'.csv')
        write(path,data)
        outputs[path.name] = checksum(path)
    count = dict(long_candidates=len(scan), notice=sum(bool(x['notice_hits']) for x in scan),
                 reply=sum(bool(x['reply_hits']) for x in scan),
                 either=sum(bool(x['reply_hits'] or x['notice_hits']) for x in scan),
                 selected_long_sources=len({r['source_id'] for r in cases if r['scope']!='missed_short'}),
                 extra_short_actions=sum(r['scope']=='missed_short' for r in cases),
                 evidence=len(spans))
    files = ['estimate.py','locked/lock.json','probes.psv','probes.py']
    info = dict(inputs={k:checksum(HERE / k) for k in files}, outputs=outputs, counts=count)
    (out / 'replay.json').write_text(json.dumps(info,indent=2)+'\n')
    print(count)


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    main(p.parse_args().output)
