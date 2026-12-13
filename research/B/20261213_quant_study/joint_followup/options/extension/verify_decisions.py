"""Cross-check measured files by family-level state enumeration independent of bound formulas."""
import csv
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

from estimate import checksum, possible

HERE = Path(__file__).resolve().parent
POLICIES = ('ever','signal','ack')


def read(path):
    with (HERE / path).open(encoding='utf8',newline='') as stream:
        return list(csv.DictReader(stream))


def exercise(answer, mode):
    cases = defaultdict(list)
    allowed = {'Y':{1}, 'N':{0}, '?':{0,1}}
    for r in read('locked/actions.csv'):
        if r['link']!='linked' and answer=='linked':
            continue
        s,a = [k.upper() if mode=='context' or not k.islower() else '?' for k in (r['signal'],r['ack'])]
        states = [(i,j) for i in allowed[s] for j in allowed[a] if i>=j]
        cases[r['family']].append(states)
    n = sum(map(len,cases.values()))
    # Independently enumerate policy errors for a whole family at once.
    bounds = defaultdict(lambda: [Q(),Q()])
    assignments = 1
    for fam, choices in cases.items():
        m = len(choices)
        sim = defaultdict(list)
        assignments *= math.prod(map(len,choices))
        for world in itertools.product(*choices):
            decisions = {'ever': [True]*m,
                         'signal': [all(s for s,a in options) for options in choices],
                         'ack': [all(a for s,a in options) for options in choices]}
            for endpoint,z in zip(('signal','ack'),zip(*world)):
                losses = {}
                for p,act in decisions.items():
                    key = (endpoint, p)
                    pairs = list(zip(act,z))
                    f = pairs.count((True,0))
                    h = pairs.count((False,1))
                    sim[key,'false'].append(f)
                    sim[key,'miss'].append(h)
                    sim[key,'live'].append(sum(z))
                    sim[key,'release'].append(sum(act))
                    losses[p] = f,h
                for p,q in itertools.combinations(POLICIES,2):
                    key = (endpoint,p,q)
                    f,h = losses[p]
                    g,k = losses[q]
                    sim[key,'net_saved'].append(f+h-g-k)
                    sim[key,'saved_false'].append(f-g)
                    sim[key,'added_miss'].append(k-h)
        for (key,metric),values in sim.items():
            for wt,div in (('action',1), ('family',m*len(cases))):
                b = bounds[key,metric,wt]
                b[0] += Q(min(values),div)
                b[1] += Q(max(values),div)
    count = 0
    for sheet,metrics in [('risks',('live','false','miss','release')),
                          ('paired',('net_saved','saved_false','added_miss'))]:
        for r in read(f'measured/{sheet}.csv'):
            if r['mode']!=mode or r['scope']!=answer:
                continue
            assert (int(r['assignments']),int(r['families']),int(r['n']))==(assignments,len(cases),n)
            key = ((r['endpoint'],r['policy']) if sheet=='risks'
                   else (r['endpoint'],r['liberal'],r['conservative']))
            for metric in metrics:
                expected = ([Q(r['release'])]*2 if metric=='release'
                            else [Q(r[metric+s]) for s in ('_lo','_hi')])
                assert bounds[key,metric,r['weight']]==expected, (r, metric)
                count += 1
    assert count == len(bounds) == 84
    return count


def main():
    for group in ('checks','measured'):
        meta = json.loads((HERE / group / 'replay.json').read_text())
        for k, sha in meta['inputs'].items():
            assert checksum(HERE / k)==sha
        for k, sha in meta['outputs'].items():
            assert checksum(HERE / group / k)==sha
    assert possible('?', 'Y') == ('11',) and possible('N','?') == ('00',)
    assert possible('?', 'n', True) == ('00','10','11')
    try:
        possible('N','Y')
    except ValueError:
        pass
    else:
        raise AssertionError('A live actionable notice requires a positive signal')
    examples = {r['case']:r for r in read('checks/cases.csv')}
    assert examples['R']['direct_states']=='11' and examples['R']['scope']=='other_channel'
    assert examples['T']['direct_states']==examples['B']['direct_states']=='10'
    assert not ({r['key'] for r in read('measured/panel.csv')} & set(examples))
    checked = sum(exercise(scope, mode) for scope in ('all','linked') for mode in ('context','direct'))
    contrasts = read('measured/paired.csv') + read('measured/leave_one.csv') + read('checks/sensitivity.csv')
    for row in contrasts:
        changed = Q(row['changed'])
        for end,opp in (('lo','hi'),('hi','lo')):
            saved,missed = Q(row['saved_false_'+end]),Q(row['added_miss_'+opp])
            assert saved + missed == changed and saved - missed == Q(row['net_saved_'+end])
            value = row['break_even_'+opp]
            assert (Q(value)*changed == missed if changed else value=='')
    print(checked,'enumerated intervals;',len(contrasts),'paired checks; manifests and nesting verified')


if __name__=='__main__':
    main()
