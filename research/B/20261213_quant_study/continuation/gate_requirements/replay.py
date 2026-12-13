"""Replay person × project × degree contrasts. Python 3.10+, standard library."""
import argparse
import csv
import json
import re
import sqlite3
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
ROOT = B.parents[2]
sys.path.insert(0, str(B / 'portfolios/v3'))
from carry import summarize
from compare import read_inputs, write, checksum

SEARCH = {
    'machine': r'机[考试].{0,30}(直博|硕士|学硕|专硕)|直博.{0,35}(机[试考]|只[有需用]?面试|纯面试)|[分成]绩.{0,10}(沿用|复用|认可|通用|直接用)|免(机考|机试|初筛)',
    'unit': r'上交.{0,3}(AI|人工智能)|南大.{0,3}(AI|人工智能|智科)|南京大学人工智能|上海交通大学人工智能',
    'rollover': r'优营.{0,22}(必须|仍|还要|再|免试|获得|无需|报名|可以|还需|不需要|效力|预推免|直接)|免初筛|(?<!推)免[复机]试|统一考核|重新考核|重新面试|再[考面]一次|要再面|免了面'
}


def candidates(docs, groups):
    for key, d in docs.items():
        text = d['title'] + '\n' + d['text']
        hit = {k: len(re.findall(pattern, text, re.I)) for k, pattern in SEARCH.items()}
        if any(hit.values()):
            yield dict(source=key, kind=d['kind'], family=groups[key]['family'], **hit)


def read(name, docs, groups, spans, conn):
    with (HERE / (name + '.psv')).open(encoding='utf8') as f:
        cases = list(csv.DictReader(f, delimiter='|'))
    for r in cases:
        assert None not in r and all(r.values()), r
        d = docs[r['source']]
        for col in ('scope_spans', 'rule_spans', 'outcome_spans'):
            for anchor in r.pop(col).split('~'):
                if anchor == '?':
                    continue
                assert d['text'].count(anchor) == 1, (r['id'], anchor, d['text'].count(anchor))
                start = d['text'].index(anchor)
                spans.append(dict(id=r['id'], source=d['source_id'], sha=d['sha'], field='text',
                                  claim=col, start=start, end=start+len(anchor), quote=anchor))
        prev = conn.execute('''SELECT source_docs,school,department,phase,degree,excellent_value,
                          attendance_value,include FROM application_analysis_wide WHERE application_id=?''',
                            (r['application_id'],)).fetchone()
        if r['application_id'] != '?':
            assert prev and r['source'] in json.loads(prev['source_docs'])
            if r['phase'] != '?':
                assert prev['phase'] == r['phase'], r
        r.update(source_sha=d['sha'], source_year=d['year'], kind=d['kind'], family=groups[r['source']]['family'],
                 old_school=prev['school'] if prev else '', old_department=prev['department'] if prev else '',
                 old_degree=prev['degree'] if prev else '', old_excellent=prev['excellent_value'] if prev else '',
                 old_in_861=prev['include'] if prev else '')
    return cases


def values(s):
    return (0, 1) if s == '?' else (int(s),)


def contrasts(machine):
    index = {r['id']: r for r in machine}
    report = []
    for year in ('24', '25'):
        # These two projects are explicitly co-reported by ONE applicant in each year.
        rows = [index[site+year+degree] for site in 'SN' for degree in 'DM']
        assert len({r['source'] for r in rows}) == 1
        assert all(r['phase'] == 'summer' for r in rows)
        assert [r['basis'] for r in rows] == ['own', 'rule'] * 2
        for var in ('machine', 'machine_points'):
            if any(r[var] == '?' for r in rows):
                continue
            sd, sm, nd, nm = [Fraction(int(r[var]), int(r['total_points']) if var == 'machine_points' else 1)
                              for r in rows]
            report.append(dict(year=year, source=rows[0]['source'], comparison=rows[2]['target'],
                               dimension='share_of_points' if var == 'machine_points' else 'requires_machine',
                               s_doc=sd, s_master=sm, n_doc=nd, n_master=nm, own_gap_n_minus_s=nd-sd,
                               s_master_minus_doc=sm-sd, n_master_minus_doc=nm-nd,
                               diff_of_gaps=(sm-sd)-(nm-nd)))
    return report


def bounds(machine, transfer):
    sdoc = [r for r in machine if r['basis']=='own' and r['id'].startswith('S')]
    assert len(sdoc) == 3 and all(r['degree']=='直博' for r in sdoc)
    result = {}
    for var in ('machine', 'oral_only'):
        totals = [sum(completion) for completion in product(*(values(r[var]) for r in sdoc))]
        result[var] = dict(program='上交AI直博', ids=[r['id'] for r in sdoc],
                           count_bound=[min(totals), max(totals)])
    matched = [r for r in transfer if r['test_key'] != '?']
    assert len({r['source'] for r in matched}) == 1 and len({r['test_key'] for r in matched}) == 1
    assert [r['role'] for r in matched] == ['original','reused']
    result['reused_test'] = dict(route_rows=len(matched), distinct_sittings=len({r['test_key'] for r in matched}),
                                 accept=[r['accepted_result'] for r in matched],
                                 advance=[r['advanced'] for r in matched])
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('out', type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    docs, groups, inputs, _ = read_inputs(ROOT)
    hits = list(candidates(docs, groups))
    spans = []
    db = ROOT / 'data/current/current_fusion.sqlite'
    with sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True) as conn:
        conn.row_factory = sqlite3.Row
        tables = {name: read(name, docs, groups, spans, conn) for name in ('machine','transfer','carry')}
    own = [r for r in tables['machine'] if r['basis']=='own']
    summary = bounds(tables['machine'], tables['transfer'])
    summary.update(own_rows=len(own), own_sources=len({r['source'] for r in own}),
                   own_families=len({r['family'] for r in own}),
                   rule_rows=len(tables['machine'])-len(own),
                   unrecorded_distinctions=[r['id'] for r in own if r['distinction']=='1' and r['old_excellent'] is None])
    all_rows = sum(tables.values(), [])
    assert len({r['id'] for r in all_rows}) == len(all_rows)
    selected = {docs[r['source']]['thread_id'] for r in all_rows}
    summary.update(candidates=Counter(r['kind'] for r in hits),
                   retrieval={k:Counter(r['kind'] for r in hits if r[k]) for k in SEARCH},
                   selected_threads=sorted(selected),
                   selected_comments=sum(d['thread_id'] in selected and d['kind']=='comment' for d in docs.values()))
    for f in [HERE / 'replay.py', HERE / 'carry.py'] + [HERE / (t+'.psv') for t in tables]:
        inputs[str(f.relative_to(ROOT))] = checksum(f)
    tables.update(summarize(tables['carry']))
    tables.update(contrasts=contrasts(tables['machine']), evidence=spans, candidates=hits)
    for name, rows in tables.items():
        write(out / (name+'.csv'), rows)
    for name, obj in [('summary',summary),('inputs',inputs)]:
        (out / (name+'.json')).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
