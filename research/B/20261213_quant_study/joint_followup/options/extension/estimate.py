"""Sharp finite bounds for the 32 locked actions. Python >=3.10, stdlib only."""
import argparse
import csv
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from pathlib import Path

from frame import HERE, ROOT, build, checksum, write

STATES = ('00', '10', '11')  # contemporaneous positive, actionable admission
ENDPOINTS = ('signal', 'ack')
POLICIES = ('ever', 'signal', 'ack')
# Exclusions for a narrower comparison, not a change to the frozen coding.
NONPAIR = {
    '10': '落定去向，未写具体被放手的一项或一组',
    '11a': '当时尚无保底，后来的双非不属于当次选择之间的另一项',
    '11b': '兰州和陕西同日取舍，双非是外部保底，不是陕西',
    '16b': '只讲最终选择的理由和多校清单',
    '17b': '明确不再投，未落实到具体新增申请',
}


def rows(path):
    with path.open(newline='', encoding='utf8') as stream:
        return list(csv.DictReader(stream))


def load():
    lock = json.loads((HERE / 'locked/lock.json').read_text())
    for path, fp in lock['sha256'].items():
        assert checksum(ROOT / path) == fp, path
    for name, fp in lock['outputs'].items():
        assert checksum(HERE / 'locked' / name) == fp, name
    docs, ids, fp, previous, hits = build()
    short = {h['source_id']: h for h in hits if h['short']}
    reviews, actions, context, evidence = [
        rows(HERE / f'locked/{k}.csv') for k in ('review', 'actions', 'context', 'evidence')]
    assert len(short) == len(reviews) == 59
    assert len(actions) == 32
    assert [r['source_id'] for r in reviews] == list(short)
    assert {r['source_id'] for r in reviews if r['status']=='index'} == {r['source_id'] for r in actions}
    src = {r.get('key', r.get('item')): r for r in actions + context}
    assert len(src) == len(actions)+len(context)
    assert set(src) == {r['record'] for r in evidence}
    for r in actions + reviews:
        h = short[r['source_id']]
        assert all(r[k] == h[k] for k in ('family', 'kind', 'tier', 'source_sha'))
    for e in evidence:
        k = e['source_id']
        assert src[e['record']]['source_id'] == k and docs[k]['sha'] == e['source_sha']
        assert ids[k]['family'] == e['family'] and e['family'] not in previous
        assert docs[k][e['field']][int(e['start']):int(e['end'])] == e['quote']
    for c in context:
        if c['link'] != '-':
            assert (c['family'] == src[c['link']]['family']) == (c['role'] != 'parallel')
        if c['role'] == 'same_event':
            assert c['source_id'] not in {r['source_id'] for r in actions}
    assert all(src[k]['link'] == 'linked' for k in NONPAIR)
    assert len({(r['source_id'], r['foregone']) for r in actions}) == len(actions)
    return actions, reviews


def possible(signal, ack, direct=False):
    def compatible(letter, value):
        assert letter in ('Y','N','y','n','?')
        return (letter == '?' or (direct and letter.islower())
                or (letter.upper() == 'Y') == (value == '1'))
    options = tuple(s for s in STATES if compatible(signal, s[0]) and compatible(ack, s[1]))
    if not options:
        raise ValueError(f'Incompatible states: {signal}/{ack}')
    return options


def prepare(actions, direct):
    result = []
    for r in actions:
        allowed = possible(r['signal'], r['ack'], direct)
        why = NONPAIR.get(r['key'], '' if r['link']=='linked' else '仅清单')
        result.append(dict(key=r['key'], family=r['family'], source_id=r['source_id'],
                           tier=r['tier'], stage=r['stage'], link=r['link'],
                           pair_exclusion=why, mode='direct' if direct else 'context',
                           signal=r['signal'], ack=r['ack'], states=' '.join(allowed),
                           ever=1, use_signal=int(allowed[0][0]), use_ack=int(allowed[0][1])))
    return result


def scopes(panel):
    yield 'all', panel
    for column in ('link','stage','tier'):
        for val in sorted({r[column] for r in panel}):
            yield val, [r for r in panel if r[column]==val]
    yield 'specific_pair', [r for r in panel if not r['pair_exclusion']]
    for stage in ('exam', 'choice', 'filing', 'release'):
        yield 'linked_' + stage, [r for r in panel if r['stage']==stage and r['link']=='linked']


def calculate(pool, scope, dropped=''):
    """Exact extrema. Every objective here is a sum of per-action functions."""
    fams = Counter(r['family'] for r in pool)
    allowed = [r['states'].split() for r in pool]
    meta = dict(scope=scope, mode=pool[0]['mode'], omitted=dropped, n=len(pool),
                families=len(fams), assignments=prod(map(len, allowed)))
    decisions = {p: [r['ever' if p=='ever' else 'use_'+p] for r in pool] for p in POLICIES}
    out, contrasts = [], []
    for weight in ('action', 'family'):
        # Action results are integer counts. Family results are shares of total weight.
        w = [1 if weight == 'action' else Q(1, len(fams)*fams[r['family']]) for r in pool]
        assert sum(w) == (len(pool) if weight=='action' else 1)

        def total(x):
            return sum(a*b for a,b in zip(w,x,strict=True))

        for t, endpoint in enumerate(ENDPOINTS):
            lo = [int(s[0][t]) for s in allowed]
            hi = [int(s[-1][t]) for s in allowed]
            base = dict(**meta, weight=weight, endpoint=endpoint)
            for p, d in decisions.items():
                def false(z):
                    return total(x*(1-b) for x,b in zip(d,z))

                def missed(z):
                    return total((1-x)*b for x,b in zip(d,z))

                out.append(dict(**base, policy=p, live_lo=total(lo), live_hi=total(hi),
                                release=total(d), false_lo=false(hi), false_hi=false(lo),
                                miss_lo=missed(lo), miss_hi=missed(hi),
                                released_keys=' '.join(r['key'] for r,x in zip(pool,d) if x)))
            for liberal, conservative in combinations(POLICIES, 2):
                # Same completion in both rules. Loss difference on the changing subset.
                diff = [x-y for x,y in zip(decisions[liberal], decisions[conservative])]
                assert set(diff) <= {0,1}
                changed = total(diff)
                good_lo, good_hi = (total(x*b for x,b in zip(diff,z)) for z in (lo,hi))
                contrasts.append(dict(**base, liberal=liberal, conservative=conservative,
                                      changed=changed, saved_false_lo=changed-good_hi,
                                      saved_false_hi=changed-good_lo, added_miss_lo=good_lo,
                                      added_miss_hi=good_hi, net_saved_lo=changed-2*good_hi,
                                      net_saved_hi=changed-2*good_lo,
                                      break_even_lo=Q(good_lo,changed) if changed else '',
                                      break_even_hi=Q(good_hi,changed) if changed else ''))
    return out, contrasts


def main(out):
    actions, reviews = load()
    panels, risks, paired, leave = [], [], [], []
    for direct in (False,True):
        panel = prepare(actions, direct)
        panels.extend(panel)
        for name, pool in scopes(panel):
            a,b = calculate(pool, name)
            risks.extend(a)
            paired.extend(b)
            if name in ('all', 'linked', 'specific_pair'):
                for f in sorted({r['family'] for r in pool}):
                    _, b = calculate([r for r in pool if r['family'] != f], name, f)
                    leave.extend(r for r in b if r['endpoint']=='ack' and
                                 (r['liberal'],r['conservative']) in (('ever','signal'),('signal','ack')))
    frame = []
    for tier in ('all','reused_B','outside_B_list'):
        for kind in ('all','article','comment'):
            rr = [r for r in reviews if (tier=='all' or r['tier']==tier)
                  and (kind=='all' or r['kind']==kind)]
            ac = [r for r in actions if r['source_id'] in {s['source_id'] for s in rr}]
            frame.append(dict(tier=tier, kind=kind, documents=len(rr), families=len({r['family'] for r in rr}),
                              selected_docs=len({r['source_id'] for r in ac}),
                              selected_families=len({r['family'] for r in ac}), actions=len(ac),
                              linked=sum(r['link']=='linked' for r in ac)))
    out.mkdir(parents=True,exist_ok=True)
    outputs = {}
    for k,data in [('frame_yield',frame),('panel',panels),('risks',risks),('paired',paired),('leave_one',leave)]:
        path = out / f'{k}.csv'
        write(path,data)
        outputs[path.name] = checksum(path)
    inputs = {k: checksum(HERE / k) for k in ('estimate.py','locked/lock.json')}
    (out / 'replay.json').write_text(json.dumps(dict(inputs=inputs, outputs=outputs),indent=2)+'\n')
    print(frame[0])


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
