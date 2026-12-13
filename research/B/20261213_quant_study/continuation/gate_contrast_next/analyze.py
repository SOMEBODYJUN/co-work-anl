"""Read frozen source text, check measured histories and replay alternative preparation decisions."""
import csv
import itertools
import json
import re
import sqlite3
import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
ROOT = B.parents[2]
sys.path.insert(0, str(B / 'portfolios/v2'))
from readlists import inputs, write, checksum

QUERIES = {
    'se': r'(?<![中东])南软|南大 *(?:软件|软院)|南京大学软件|NJU *(?:SE|软件)',
    'cs': r'(?<![中东])南计|南大 *(?:计算机|cs|计院)|南京大学 *计算机|NJU *(?:CS|计算机)',
    'other': r'武大 *(?:cs|计)|武汉大学计算机|哈深|哈工深|HITSZ|浙软|浙大软'
}
METRICS = ('W', 'P')


def read(name):
    with (HERE / (name + '.psv')).open(encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='|'))
    assert all(None not in row and all(row.values()) for row in rows)
    return rows


def load():
    docs, ids, hashes = inputs(ROOT)
    old = {}
    for folder, names in [('gate_transfer', ['anchors.psv', 'review.psv']),
                          ('gate_requirements', ['machine.psv', 'transfer.psv', 'carry.psv'])]:
        for name in names:
            p = HERE.parent / folder / name
            with p.open(encoding='utf8') as f:
                for r in csv.DictReader(f, delimiter='|'):
                    old.setdefault(ids[r['source']]['family'], set()).add(folder)
            hashes[str(p.relative_to(ROOT))] = checksum(p)
    for name in ('sources.psv', 'paths.psv', 'analyze.py'):
        hashes[str((HERE/name).relative_to(ROOT))] = checksum(HERE/name)
    hashes[str((B / 'portfolios/v2/readlists.py').relative_to(ROOT))] = checksum(B/'portfolios/v2/readlists.py')
    sources = {x['key']: x for x in read('sources')}
    rows = {r['id']: r for r in read('paths')}
    assert len(rows) == len(read('paths')) and len(sources) == len(read('sources'))
    passages = []

    def extract(ref, source, name, phrases):
        d = docs[source]
        for phrase in phrases.split('~'):
            t = d['text']
            assert phrase and t.count(phrase) == 1, (ref, phrase)
            pos = t.index(phrase)
            passages.append(dict(ref=ref, source=source, sha=d['sha'], role=name,
                                 start=pos, stop=pos+len(phrase), text=phrase))

    for k, r in sources.items():
        s = r['source']
        d = docs[s]
        assert d['kind'] == 'article' and str(d['year']) == r['year']
        fam = ids[s]['family']
        r.update(family=fam, sha=d['sha'], previous_gate_family='+'.join(sorted(old.get(fam, []))),
                 in_wide=int(ids[s]['wide']>0), comments=sum(t['thread_id']==s and t['kind']=='comment'
                                                           for t in docs.values()))
        extract(k, s, 'background', r.pop('basis'))
    assert len({v['family'] for v in sources.values()}) == len(sources)
    selected = {v['source'] for v in sources.values()}
    hits = []
    for s, d in docs.items():
        counts = {k:len(re.findall(pat, d['title']+' '+d['text'], re.I)) for k,pat in QUERIES.items()}
        if any(counts.values()):
            hits.append(dict(source=s, sha=d['sha'], kind=d['kind'], year=d['year'],
                             family=ids[s]['family'], selected=int(s in selected), **counts))
    assert selected <= {r['source'] for r in hits}
    db = ROOT/'data/current/current_fusion.sqlite'
    with sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True) as con:
        for k,r in rows.items():
            parent = sources[k[0]]
            s = parent['source']
            r.update(source=s,year=parent['year'],family=parent['family'],sha=parent['sha'])
            for f in ['basis', 'action']:
                extract(k, s, f, r.pop(f))
            link = con.execute('select source_docs, include, attendance_value from application_analysis_wide '
                               'where application_id=?', (r['application_id'],)).fetchone()
            if r['application_id'] != '?':
                assert link and s in json.loads(link[0])
            r.update(in861=link[1] if link else '', old_attendance=link[2] if link else '')
            assert all(r[x] in '01?' for x in ('W','P','M'))
            assert (r['admit']=='1') == (r['site']!='x' and r['coded']!='x')
            if r['coded']=='1':
                assert r['site']==r['M']=='1'
    # Inspect all final NJU software aliases in articles dated 2026. Keep screening
    # snippets out of the core matrix and its count of reviewed application routes.
    exclusions = {
        'ZH-157494CCB5': ('no_entry', '获得南软老师推荐~南软没进（貌似因为卡专业）'),
        'ZH-20521A6085': ('other_title', '211计算机保研回忆录（北航SE，北航CS，南软，厦大ASC，东南PALM）'),
        'ZH-C766575F89': ('no_entry', '南大软件专硕×没套磁导致的~一开始先是无套南软出了没入')
    }
    se = {r['source']:r for r in rows.values() if r['unit']=='NJU_SE' and r['year']=='2026'}
    assert {h['source'] for h in hits if h['year']==2026 and h['se']}==set(se)|set(exclusions)
    for h in hits:
        s=h['source']
        h['software_2026']=''
        if s in exclusions:
            tag, phrases=exclusions[s]
            extract(s, s, tag, phrases)
            h['software_2026']=tag
        elif s in se:
            h['software_2026']=se[s]['id']
    return sources,rows,passages,hits,hashes


def comparisons(rows):
    pairs = []
    for a,b in itertools.combinations(rows.values(), 2):
        if a['source']!=b['source'] or 'x' in (a['admit'], b['admit']):
            continue
        if a['stage']==b['stage']=='pre' and a['admit']==b['admit']=='1':
            kind='both_pre'
        elif a['unit']=='NJU_CS' and b['unit']=='NJU_SE' and (
                a['stage']==b['stage'] or (a['stage'],b['stage'])==('merged','pre')):
            kind='two_units'
        elif a['unit']==b['unit'] and a['admit']==b['admit']=='1':
            kind='two_rounds'
        else:
            continue
        def gap(field):
            x,y = a[field], b[field]
            return 'x' if 'x' in (x,y) else '?' if '?' in (x,y) else int(x)-int(y)
        pairs.append(dict(source=a['source'], left=a['id'],right=b['id'], comparison=kind,
                          same_track=int(a['track']==b['track'] and a['track'] in ('专硕','学硕','直博')),
                          same_program=int(a['program']!='?' and a['program']==b['program']),
                          **{field:gap(field) for field in ('admit','site','coded','W','P','M')}))
    return pairs


def pair_bounds(rows,pairs):
    """A single unknown route shared across multiple comparisons gets only one completion."""
    checks = []
    standard = [r for r in pairs if r['comparison']=='both_pre']
    for design, sub, relax in [
            ('all',standard,()),
            ('same_degree',[p for p in standard if p['same_track']],()),
            ('uncertain_J2',[*standard],('J2',)),
            ('no_assumed_M_for_decliners',standard,('C2',)),
            ('exclude_J',[p for p in standard if not p['left'].startswith('J')],())]:
        paths = sorted({p[x] for x in ('left','right') for p in sub})
        unknown = [k for k in paths if rows[k]['M']=='?' or k in relax]
        persons = {p['source'] for p in sub}
        different, any_diff, mean_diff = [], [], []
        for v in itertools.product((0,1), repeat=len(unknown)):
            replace = dict(zip(unknown,v))
            truth = {k:int(replace.get(k,rows[k]['M'])) for k in paths}
            grouped = [[int(truth[p['left']]!=truth[p['right']])
                        for p in sub if p['source']==s] for s in persons]
            different.append(sum(map(sum,grouped)))
            any_diff.append(sum(map(any,grouped)))
            mean_diff.append(sum(Q(sum(g),len(g)) for g in grouped)/len(grouped))
            if design=='all':
                # Independent check: in a complete per-person comparison graph n1*n0 differ.
                by_source=[[truth[k] for k in paths if rows[k]['source']==s] for s in persons]
                assert sum(sum(a)*(len(a)-sum(a)) for a in by_source)==different[-1]
        checks.append(dict(design=design, sources=len(persons), paths=len(paths), pairs=len(sub),
                           unknown_paths=','.join(unknown),
                           unknown_pairs=sum(bool({p['left'],p['right']} & set(unknown)) for p in sub),
                           diff_lo=min(different),diff_hi=max(different),any_diff_lo=min(any_diff),
                           any_diff_hi=max(any_diff),mean_diff_lo=min(mean_diff),mean_diff_hi=max(mean_diff)))
    return checks


def choose(target, refs, grain, min_sources):
    plan, info = {}, {}
    for x in METRICS:
        known = [r for r in refs if r['family']!=target['family'] and r[x]!='?' and (
            grain=='unit' or
            (target['track'] in ('专硕','学硕') and target['track']==r['track'] and (
                grain=='degree' or target['program']!='?' and target['program']==r['program'])))]
        info['refs_'+x] = ','.join(r['id'] for r in known) or '-'
        assert len({r['family'] for r in known}) == len(known)
        support = {int(r[x]) for r in known}
        plan[x] = next(iter(support)) if len(known)>=min_sources and len(support)==1 else OLD[x]
    return plan, info


# Baseline covers only explicitly named components from previous B2. P missing is
# no allocation under this rule, not a claim of historical absence.
OLD = {'W':1,'P':0}


def evaluate(rows, sources):
    pool = [r for r in rows.values() if r['unit']=='NJU_SE' and r['admit']=='1'
            and r['year']=='2026' and r['stage']=='pre']
    assert ''.join(r['id'] for r in pool)=='C2D2E1F1G1'
    assert OLD == {x:int(rows['B2'][x]=='1') for x in METRICS}
    unknown = [(r['id'], x) for r in pool for x in METRICS if r[x]=='?']
    worlds = [dict(zip(unknown,w)) for w in itertools.product([0,1],repeat=len(unknown))]
    plans, results, details = [], [], []
    for scenario in ('exact','degree','unit','two_refs','attenders_as_refs',
                     'new_only','both','fresh_targets','attenders_as_targets','known_master'):
        refs = pool
        targets = pool
        if scenario=='attenders_as_refs':
            refs=[r for r in pool if r['site']=='1']
        elif scenario=='new_only':
            refs=[r for r in pool if not sources[r['id'][0]]['previous_gate_family']]
        elif scenario=='fresh_targets':
            targets=[r for r in pool if not sources[r['id'][0]]['previous_gate_family']]
        elif scenario=='attenders_as_targets':
            targets=[r for r in pool if r['site']=='1']
        elif scenario=='known_master':
            targets=refs=[r for r in pool if r['id'] in ('D2','F1','G1')]
        grain = scenario if scenario in ('degree','exact') else 'unit'
        decisions = {}
        for t in targets:
            plan, info = choose(t, refs, grain, 2 if scenario=='two_refs' else 1)
            if scenario=='both':
                plan={'W':1,'P':1}
                info={'refs_W':'-','refs_P':'-'}
            decisions[t['id']]=plan
            plans.append(dict(design=scenario, target=t['id'], **info, **plan))
        for miss_w, miss_p in ((1,1),(2,1),(1,2),(2,2)):
            def loss(x,action,y):
                return int(action>y)+{'W':miss_w,'P':miss_p}[x]*int(action<y)
            comparisons=[]
            for w in worlds:
                old=updated=0
                for t in targets:
                    for x in METRICS:
                        y=int(w.get((t['id'],x),t[x]))
                        old+=loss(x,OLD[x],y)
                        updated+=loss(x,decisions[t['id']][x],y)
                comparisons.append(Q(old-updated,len(targets)))
                if scenario=='unit':
                    details.append(dict(miss_W=miss_w,miss_P=miss_p,
                                        **{k+x:y for (k,x),y in w.items()},
                                        old=old,revised=updated,gain=comparisons[-1]))
            # Check by optimizing each unreported component directly on paired differences.
            for fn in (min,max):
                edge=sum(fn(loss(x,OLD[x],y)-loss(x,decisions[t['id']][x],y)
                            for y in ([0,1] if t[x]=='?' else [int(t[x])]))
                         for t in targets for x in METRICS)
                assert Q(edge,len(targets))==fn(comparisons)
            results.append(dict(design=scenario,miss_W=miss_w,miss_P=miss_p,
                                paths=len(targets), changes=sum(p!=OLD for p in decisions.values()),
                                both_known=sum('?' not in (r['W'],r['P']) for r in targets),
                                gain_lo=min(comparisons),gain_hi=max(comparisons)))
    return plans, results, details


def run(out):
    sources,rows,spans,hits,hashes = load()
    pairs=comparisons(rows)
    plans,results,details=evaluate(rows,sources)
    out.mkdir(exist_ok=True,parents=True)
    for file, data in [('paths',rows.values()), ('sources',sources.values()), ('evidence',spans),
                       ('pairs',pairs),('pair_bounds',pair_bounds(rows,pairs)),('decisions',plans),('sensitivity',results),('scenarios',details),
                       ('search',hits)]:
        write(out/(file+'.csv'),list(data))
    within=[r for r in pairs if r['comparison']=='both_pre']
    summary=dict(sources=len(sources), new_gate_families=sum(not r['previous_gate_family'] for r in sources.values()),
                 comments=sum(r['comments'] for r in sources.values()), rows=len(rows), admissions=Counter(
                     r['admit'] for r in rows.values()), search=Counter(r['kind'] for r in hits),
                 same_pre_pairs=len(within), mentioned_M=Counter(str(r['M']) for r in within),
                 same_pre_sources=len({r['source'] for r in within}), spans=len(spans),
                 inputs_sha256=hashes)
    (out/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n',encoding='utf8')


if __name__=='__main__':
    run(Path(sys.argv[1]))
