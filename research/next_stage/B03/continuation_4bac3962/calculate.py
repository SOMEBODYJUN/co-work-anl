"""Replay source checks, work linkage bounds and observed rehearsal comparisons."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import sys

from search import docs, ids, root, HERE, P, gj, leads, search, records

def counts(rows):
    return dict(rows=len(rows), sessions=len({r['session'] for r in rows} - {'?'}),
                sources=len({r['source'] for r in rows}), families=len({r['family'] for r in rows}))


def evidence(output, by_id):
    rows = []
    def add(refs, sid, role, field, quote):
        assert all(by_id[k]['source']==docs[sid]['thread_id'] for k in refs.split())
        text = docs[sid][field]
        assert quote and text.count(quote) == 1, (quote, sid)
        start = text.index(quote)
        rows.append(dict(ids=refs, source_id=sid, source_sha=docs[sid]['sha'], role=role,
                         field=field, start=start, end=start+len(quote), quote=quote))
    for a in records(HERE/'anchors.psv','|'):
        add(a['ids'], by_id[a['ids'].split()[0]]['source'], a['role'], 'text', a['quote'])
    assert set(by_id)=={k for r in rows if r['role']=='task' for k in r['ids'].split()}
    for k,num in [('G1',3), ('G1',22), ('J1',1), ('J1',2)]:
        sid = by_id[k]['source']+f':comment-{num:04d}'
        add(k, sid, 'comment_speaker_unknown', 'text', docs[sid]['text'])
    add('H1',by_id['H1']['source'],'questioner','title',docs[by_id['H1']['source']]['title'])
    gj.write(output/'evidence.csv',rows)


def compare(output, by_id):
    matrix = list(by_id.values())
    typed = [r for r in matrix if r['stratum']=='typed']
    # One question type is one slot. Average within the same sitting before averaging within a family.
    def score(r):
        known = gj.known(r)
        assert known <= gj.TASKS
        if r['stratum']=='typed':
            assert known
        completions = gj.possible(dict(r, task_complete='0'))
        assert len(completions) == 2**(6-len(known))
        for item in gj.SECOND:
            plan = {'O',item}
            observed = len(plan & known)
            diffs = [len(plan & x) - len({'O','C'} & x) for x in completions]
            yield dict(id=r['id'], family=r['family'], session=r['session'], second=item,
                               hit=observed, all_reported=int(known <= plan),
                               difference=observed-len({'O','C'} & known), lo=min(diffs), hi=max(diffs))
    gj.write(output/'scores.csv',[s for r in typed for s in score(r)])
    groups = {
        'all':matrix, 'typed':typed,
        'named_gate': [r for r in typed if r['id'] not in ('G1','H1')],
        'no_old_joint_or_prior':[r for r in typed if not r['family_prior'] and not r['old_joint']],
        'two_schools_modeling':[by_id['B1'],by_id['B2']],
        'sharp_work': [r for r in typed if r['link']=='exact'],
        'typed_program': [r for r in typed if r['program_result']!='?'],
        'typed_individual': [r for r in typed if r['individual']!='?'],
        'untyped': [r for r in matrix if r['stratum']=='untyped'],
        'control': [r for r in matrix if r['stratum']=='control'],
        'direct_english_work':[r for r in typed if r['english']=='P'],
    }
    gj.write(output/'coverage.csv',[dict(scope=k,**counts(g)) for k,g in groups.items()])
    reports=[]
    def summarize(scope, rs, only_bounds=False):
        scores=[s for r in rs for s in score(r)]
        selected = {r['id'] for r in rs}
        for second in gj.SECOND:
            rows = [s for s in scores if s['second']==second and s['id'] in selected]
            assert len(rows)==len(selected)
            # Family weights sum to 1. Distinct task rows within one session split its weight.
            weights=[]
            for s in rows:
                family_rows = [t for t in rows if t['family']==s['family']]
                n = len({t['session'] for t in family_rows})
                size = sum(t['session']==s['session'] for t in family_rows)
                weights.append(Fraction(1, counts(rs)['families']*n*size))
            assert sum(weights)==1
            metrics = {k:sum(w*s[k] for w,s in zip(weights,rows))
                       for k in ('hit','all_reported','difference','lo','hi')}
            if only_bounds:
                for key in ('hit','all_reported','difference'):
                    metrics[key]=''
            reports.append(dict(scope=scope, second=second, **counts(rs), **metrics))
    for scope in ('typed','named_gate','no_old_joint_or_prior','two_schools_modeling','sharp_work','typed_program'):
        summarize(scope,groups[scope])
    for family in sorted({r['family'] for r in typed}):
        summarize('without_'+family,[r for r in typed if r['family']!=family])
    # Recheck whether defensible changes to the task labels change the direction.
    for scope, changes in [
        ('architecture_without_L',{'G1':'M'}),
        ('hallucination_as_implementation',{'I1':'I'}),
        ('component_selection_as_implementation',{'E3':'I'}),
        ('component_selection_as_both',{'E3':'M+I'}),
        ('data_source_as_validation',{'C1':'V'}),
    ]:
        summarize(scope,[dict(r,tasks=changes.get(r['id'],r['tasks'])) for r in typed])
    summarize('include_untyped_bounds_only',typed+groups['untyped'],only_bounds=True)
    gj.write(output/'comparison.csv',reports)
    return reports


def bounds(output, by_id):
    pairs=[]
    for r in records(HERE/'pairs.psv','|'):
        a,b = (by_id[r[k]] for k in ('left','right'))
        assert a['source']==b['source']
        assert (a['session']==b['session'])==(r['state']=='same_session')
        t,u=gj.known(a),gj.known(b)
        pairs.append(dict(**r, source=a['source'], observed_a=a['tasks'], observed_b=b['tasks'],
                          shared='+'.join(sorted(t&u)), both_typed=int(bool(t and u)),
                          both_program=int(a['program_result']!='?' and b['program_result']!='?'),
                          both_individual=int(a['individual']!='?' and b['individual']!='?')))
    gj.write(output/'pairs.csv',pairs)
    # Identity scenarios concern only the named, same-category task candidates, not all possible pairs.
    pools={'model':'B1 B2', 'competition':'C3 C5 C7', 'project':'C1 C2 C4 C6'}
    scenarios=[]
    for k, members in pools.items():
        candidates=[r for r in pairs if r['key']==k]
        assert [(r['left'],r['right']) for r in candidates] == list(combinations(members.split(),2))
        assert all(r['both_typed'] and r['state']=='unknown' for r in candidates)
        scenarios.append(dict(pool=k, source=candidates[0]['source'], candidates=len(candidates),
                              confirmed=0, if_all_same=len(candidates),
                              shared_C_if_same=sum('C' in r['shared'] for r in candidates),
                              with_both_program=sum(r['both_program'] for r in candidates),
                              with_both_individual=sum(r['both_individual'] for r in candidates)))
    gj.write(output/'linkage.csv',scenarios)
    # A1: aggregate over channels, not individual questions or invented sittings.
    assignments=[]
    for a,b,c in product(range(1,8),repeat=3):
        # Conditional assumption: these three listed categories cover all three channel types.
        if a|b|c != 7:
            continue
        assignments.append(dict(overview=a, contribution=b, reflection=c,
                                channels_both=(a&b).bit_count(), channels_C=b.bit_count(),
                                overlap_with_recommendation=int(bool(b&1)),
                                reported_OM_minus_OC=Fraction(-b.bit_count(),3)))
    gj.write(output/'channel_scenarios.csv',assignments)
    assert len(assignments)==265
    summary = []
    for k in ('channels_both','channels_C','overlap_with_recommendation','reported_OM_minus_OC'):
        values = [r[k] for r in assignments]
        summary.append(dict(metric=k,assignments=len(values),minimum=min(values),maximum=max(values)))
    gj.write(output/'channel_bounds.csv',summary)


def run(output):
    output.mkdir(parents=True,exist_ok=False)
    inputs = search(output)
    assert len(docs)==8488 and sum(d['kind']=='article' for d in docs.values())==2234
    audit={r['source']:r for r in records(output/'audit.csv')}
    raw=records(HERE/'gates.psv','|')
    assert all(None not in r and None not in r.values() for r in raw)
    program = {r['id']:r for r in records(HERE/'program.psv','|')}
    assert set(program) <= {r['id'] for r in raw}
    by_id = {r['id']:dict(**r, family=ids[r['source']]['family'],
                         program_result=program.get(r['id'],{}).get('verdict','?'),
                         program_unit=program.get(r['id'],{}).get('scope','?'),
                         family_prior=ids[r['source']]['family_in_prior'], old_joint=audit[r['source']]['old_joint'])
             for r in raw}
    assert len(raw)==len(by_id) and set(audit)=={r['source'] for r in raw}
    gj.write(output/'matrix.csv',list(by_id.values()))
    evidence(output,by_id)
    bounds(output,by_id)
    compare(output,by_id)
    matrix=list(by_id.values())
    assert all(len({r['source'] for r in matrix if r['session']==s})==1
               for s in {r['session'] for r in matrix}-{'?'})
    old_path=P/'english_transfer/observations.psv'
    old_eng=[r for r in records(old_path,'|') if r['modules']!='?']
    new_eng=[r for r in matrix if r['english']=='P']
    assert not {ids[r['source']]['family'] for r in old_eng}&{r['family'] for r in new_eng}
    english=[dict(id=r['id'],source=r['source'], program=r['gate'], group='prior')
             for r in old_eng if r['own_work_target']=='1']
    english.extend(dict(id=r['id'], source=r['source'], program=r['program'], group='new_to_english_transfer')
                   for r in new_eng)
    gj.write(output/'english_targets.csv',english)
    # Check the prior personal English question at source, without adding it as a new gate.
    old_anchor_path=P/'english_transfer/anchors.psv'
    by_old={r['id']:r for r in old_eng if r['own_work_target']=='1'}
    prior_evidence=[]
    for row in records(old_anchor_path,'|'):
        if row['id'] not in by_old:
            continue
        sid=by_old[row['id']]['source']
        text=docs[sid]['text']
        assert text.count(row['quote'])==1
        start=text.index(row['quote'])
        prior_evidence.append(dict(**row,source=sid,source_sha=docs[sid]['sha'],start=start,end=start+len(row['quote'])))
    gj.write(output/'prior_english_evidence.csv',prior_evidence)
    inputs += [old_path,old_anchor_path,HERE/'program.psv']+[HERE/name for name in ('calculate.py','search.py','reviews.psv','gates.psv',
                                                   'anchors.psv','pairs.psv','prior_inputs.txt')]
    metadata=dict(base='4bac3962e25316626b53bd8a7c483aa603446e63',
                  documents=len(docs), reviewed=counts(matrix),
                  files=leads.sha | {str(p.relative_to(root)):gj.checksum(p) for p in inputs})
    (output/'inputs.json').write_text(json.dumps(metadata,sort_keys=True,indent=2)+'\n')

if __name__=='__main__':
    run(Path(sys.argv[1]))
