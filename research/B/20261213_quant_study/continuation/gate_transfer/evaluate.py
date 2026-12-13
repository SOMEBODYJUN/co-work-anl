"""Replay the fixed gate-format transfer on source-family holdouts. Python 3.10+, stdlib."""
import itertools
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
from lock import HERE, ROOT, checksum, get_rows, select, write

# Keys deliberately literal. An unspecified CS professional degree does not establish 0854.
KEYS = {('RUC', 'IS', '专业硕士'), ('RUC', 'Gaoling', '学硕'), ('BUAA', 'CS', '0854计算机技术')}
POLICIES = ('all', 'school', 'detail')
COSTS = (1, 2)


def document(rows, docs, ids, spans):
    for r in rows:
        s = r['source']
        d = docs[s]
        r.update(family=ids[s]['family'], source_year=d['year'])
        assert d['kind'] == 'article'
        for q in r['evidence'].split('~'):
            assert q and d['text'].count(q) == 1, (r['id'], q)
            i = d['text'].index(q)
            spans.append(dict(id=r['id'], source=s, field='text', source_sha=d['sha'],
                              start=i, stop=i+len(q), quote=q))


def key(r):
    return r['school'], r['unit'], r['degree']


def decision(anchors, target, unit_only=False):
    # One vote per family at the requested grain, missing/tie -> prepare.
    pool = [a for a in anchors if a['school'] == target['school']
            and a['stage'] == target['stage'] and a['source_year'] == target['source_year']]
    def votes(rows):
        ballots = {}
        for a in rows:
            assert ballots.setdefault(a['family'], int(a['machine'])) == int(a['machine'])
        return ballots
    def predict(ballots):
        return int(sum(ballots.values())*2 >= len(ballots))
    school = votes(pool)
    exact = votes(a for a in pool if key(a) == key(target) and key(a) in KEYS)
    if unit_only:
        exact = votes(a for a in pool if a['unit'] == target['unit'])
    return dict(all=1, school=predict(school), detail=predict(exact or school),
                support=len(exact), school_ones=sum(school.values()), school_total=len(school))


def evaluate(rows, miss):
    """Extrema over all feasible joint completions, equal weights within and across families."""
    ns = Counter(r['family'] for r in rows)
    uncertain = [r['id'] for r in rows if r['machine'] == '?']
    detail = []
    for values in itertools.product((0,1), repeat=len(uncertain)):
        truth = dict(zip(uncertain, values))
        loss = defaultdict(Q)
        macro = defaultdict(Q)
        counts = Counter()
        for r in rows:
            y = int(truth.get(r['id'], r['machine']))
            w = Q(1,len(ns)*ns[r['family']])
            for p in POLICIES:
                e = r[p] - y
                cost = int(e > 0) + miss * int(e < 0)
                loss[p] += w*cost
                macro[p] += Q(cost, len(rows))
                counts[p+'_extra'] += e>0
                counts[p+'_miss'] += e<0
        detail.append(dict(unknown=' '.join(f'{k}={v}' for k,v in truth.items()) or '-',
                           **counts, **loss, gain_school=loss['school']-loss['detail'],
                           gain_all=loss['all']-loss['detail'],
                           pooled_gain_school=macro['school']-macro['detail'],
                           pooled_gain_all=macro['all']-macro['detail']))
    # Independent additive check, pairing decisions on the *same* uncertain truth.
    for p in ('all','school'):
        for suffix,op in [('lo',min), ('hi',max)]:
            def cost(a, y):
                return Q(max(a-y,0)+miss*max(y-a,0))
            bound = sum(op(cost(r[p],y)-cost(r['detail'],y)
                        for y in ((0,1) if r['machine']=='?' else (int(r['machine']),)))
                        / (len(ns)*ns[r['family']]) for r in rows)
            assert bound == op(a['gain_'+p] for a in detail), (p,suffix)
    bounds = {}
    for name in detail[0]:
        if name == 'unknown':
            continue
        vals = [r[name] for r in detail]
        bounds[name+'_lo'] = min(vals)
        bounds[name+'_hi'] = max(vals)
    return dict(paths=len(rows), families=len(ns), known=len(rows)-len(uncertain),
                decisions_changed=sum(r['school'] != r['detail'] for r in rows), **bounds), detail


def run(out):
    docs,ids,fp,records,csp,old = select()
    assert [{k:str(v) for k,v in row.items()} for row in records] == get_rows(HERE/'challenge.csv')
    by_source = {r['source']:r for r in records if r['selected']}
    held = {r['family'] for r in by_source.values()}
    assert not held & (csp|old)
    out.mkdir(parents=True,exist_ok=True)
    anchors = get_rows(HERE/'anchors.psv','|')
    reviews = get_rows(HERE/'review.psv','|')
    spans = []
    document(anchors+reviews, docs, ids, spans)
    assert len(set(a['id'] for a in anchors+reviews)) == len(anchors+reviews)
    assert {r['source'] for r in reviews} == set(by_source)
    assert {a['family'] for a in anchors} <= csp-old
    assert all(a['when'].startswith(str(a['source_year'])) for a in anchors)
    assert all(r['machine'] in ('1','0','?') and r['entry'] in ('1','0','0a','x','?') and
               r['attended'] in ('1','0','partial','?','x') and r['source_year']==2026 for r in reviews)
    for r in reviews:
        r['short_snippet'] = by_source[r['source']]['short_snippet']
        r['eligible'] = int(r['stage']=='pre' and r['entry']=='1')
        r['exact'] = int(r['eligible'] and key(r) in KEYS)
    write(out/'audit.csv',reviews)
    write(out/'evidence.csv',spans)
    base = [r for r in reviews if r['eligible']]
    def predict(rows, refs=anchors, unit_only=False):
        predictions = []
        for r in rows:
            d = dict(r)
            d['school_id'] = d.pop('school')
            d.update(decision(refs, r, unit_only))
            predictions.append(d)
        return predictions
    main = predict(base)
    assert all(r['support'] == r['exact'] for r in main)
    write(out/'decisions.csv',main)
    train = {a['family'] for a in anchors if a['source_year']==2026}
    cases = [('strict', [r for r in main if r['exact']]),
             ('all_regular', main),
             ('known', [r for r in main if r['machine']!='?']),
             ('not_snippeted', [r for r in main if not r['short_snippet']]),
             ('unit_relaxed', predict(base,unit_only=True)),
             ('keep_if_backoff', [{**r,'detail':r['detail'] if r['support'] else 1} for r in main]),
             ('mixed_season_as_pre', predict(base+[{**r,'stage':'pre'} for r in reviews
                               if r['stage']=='?' and r['entry']=='1']))]
    cases += [('omit_target_'+f, [r for r in main if r['family']!=f]) for f in sorted(
        {r['family'] for r in main})]
    cases += [('omit_anchor_'+f,predict(base,[a for a in anchors if a['family']!=f]))
              for f in sorted(train)]
    summary,scenarios = [],[]
    for tag,rows in cases:
        for miss in COSTS:
            result,table = evaluate(rows,miss)
            summary.append(dict(design=tag, missed_cost=miss, **result))
            scenarios.extend(dict(design=tag, missed_cost=miss, **x) for x in table)
    write(out/'bounds.csv',summary)
    write(out/'completions.csv',scenarios)
    # Post hoc value of resolving each missing assessment format, with joint truths.
    checks = []
    for miss in COSTS:
        for r in main:
            if r['machine'] != '?':
                continue
            for y in (0,1):
                sub = [{**a,'machine':str(y)} if a['id']==r['id'] else a for a in main]
                bounds,_ = evaluate(sub,miss)
                checks.append(dict(verify=r['id'], missed_cost=miss, answer=y,
                                   **{k:v for k,v in bounds.items() if k.startswith('gain_all_')}))
    write(out/'queries.csv',checks)
    # Person-level comparisons require a common narrative within a single article, never a family match alone.
    pairs=[]
    for a,b in itertools.combinations(main,2):
        if a['source']!=b['source'] or a['school_id']!=b['school_id'] or '?' in (a['machine'],b['machine']):
            continue
        pairs.append(dict(left=a['id'],right=b['id'],source=a['source'],
                          left_minus_right=int(a['machine'])-int(b['machine']),
                          school_id=a['school_id'],school_diff=a['school']-b['school'],
                          detail_diff=a['detail']-b['detail']))
    write(out/'paired.csv',pairs)
    for p in ['lock.py','challenge.csv','anchors.psv','evaluate.py','review.psv']:
        f=HERE/p
        fp[str(f.relative_to(ROOT))]=checksum(f)
    for p in ('machine','transfer','carry','candidates'):
        f=HERE.parent/'gate_requirements'/'results'/(p+'.csv')
        fp[str(f.relative_to(ROOT))]=checksum(f)
    meta=dict(articles=len(by_source), comments=sum(r['comments'] for r in by_source.values()),
              families=len(held),csp_excluded=len(csp), anchor_families_2026=len(train),
              actual_run='CPython '+sys.version.split()[0],inputs_sha256=fp)
    (out/'inputs.json').write_text(json.dumps(meta,indent=2,sort_keys=True)+'\n')
    return summary


if __name__ == '__main__':
    run(Path(sys.argv[1]))
