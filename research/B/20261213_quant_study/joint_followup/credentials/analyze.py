"""Check credential paths against the frozen corpus and stress-test blanket gates."""
import argparse
import csv
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
ROOT = STUDY.parents[2]
DB = ROOT / 'data/current/current_fusion.sqlite'
sys.path.insert(0, str(STUDY / 'portfolios/v3'))
from compare import read_inputs, write, checksum

HINTS = {
    'credential': r'排名|绩点|综测|英语|六级|四级|雅思|托福|论文|推荐|志愿',
    'material': r'盖章|证明|成绩单|签字|出分|审核|确认|可填写|提交|补交|上传|填写|发布',
    'stage': r'保研|推免|夏令营|考核|入营|报名|offer|面试|专硕|学硕|直博',
    'restriction': r'不让|不收|不认|不给|只[看能有]|没过|未过|没用|才出|卡|替[代换]|来不及|有效',
}
PATTERNS = {k: re.compile(value, re.I) for k, value in HINTS.items()}
WINDOW = re.compile(r'[^。！？\n；]{1,150}')


def read(name):
    with (HERE / name).open(encoding='utf8', newline='') as handle:
        rows = list(csv.DictReader(handle, delimiter='|'))
    assert all(None not in r and all(r.values()) for r in rows)
    assert len(rows) == len({r['id'] for r in rows})
    return rows


def retrieve(docs, groups):
    for source, doc in docs.items():
        thread = docs[doc['thread_id']]
        if not PATTERNS['stage'].search(
                doc['title'] + thread['title'] + doc['text'] + thread['text']):
            continue
        counts = Counter()
        for segment in WINDOW.finditer(doc['title'] + '\n' + doc['text']):
            if PATTERNS['credential'].search(segment.group()):
                counts.update(k for k in ('material', 'restriction')
                              if PATTERNS[k].search(segment.group()))
        if counts:
            yield dict(source=source, thread=doc['thread_id'], kind=doc['kind'],
                       family=groups[source]['family'], material=counts['material'],
                       restriction=counts['restriction'])


def locate(case, doc):
    for role in ('claim_anchor', 'result_anchor'):
        for raw in case[role].split('~'):
            if raw == '?':
                continue
            field = 'title' if raw.startswith('@title:') else 'text'
            quote = raw.removeprefix('@title:')
            body = doc[field]
            if body.count(quote) != 1:
                raise ValueError((case['id'], role, quote, body.count(quote)))
            start = body.index(quote)
            yield dict(path_id=case['id'], source=case['source'], source_hash=doc['sha'],
                       role=role, field=field, start=start, end=start+len(quote), quote=quote)


def make_matrix(cases, docs, groups, hits):
    hit_sources = {row['source'] for row in hits}
    with sqlite3.connect(DB.as_uri()+'?mode=ro&immutable=1', uri=True) as conn:
        conn.row_factory = sqlite3.Row
        for case in cases:
            case = dict(case)
            source = case['source']
            doc = docs[source]
            app = case['application_id']
            old = conn.execute('''
                SELECT person_id, source_docs, phase, include, evidence_level,
                       CAST(activity_entry_value AS INTEGER) AS activity_entry
                FROM application_analysis_wide WHERE application_id=?''', (app,)).fetchone()
            if app != '?':
                assert old and source in json.loads(old['source_docs']), (case['id'], app)
            case['matched_legacy'] = bool(old)
            if old and case['channel'] == '外校活动初筛':
                assert case['stage'] == old['phase'], (case['id'], old['phase'])
                assert old['activity_entry'] == int(case['outcome'] == 'passed'), case['id']
            yield dict(**case, kind=doc['kind'], source_sha=doc['sha'],
                       thread=doc['thread_id'], family=groups[source]['family'],
                       direct_hit=source in hit_sources, old_person=old['person_id'] if old else '',
                       old_include=old['include'] if old else '',
                       old_evidence_level=old['evidence_level'] if old else '',
                       old_activity_entry=old['activity_entry'] if old else '')


def eligibility(flag, threshold):
    """Exclude when this evidence is sufficient to place the measure below the floor."""
    state = flag['state']
    if state == 'not_passed':
        assert flag['metric'] == 'cet' and threshold >= 425
        return True
    value = float(flag['value'])
    if flag['metric'] == 'rank':
        assert state == 'exact'
        return value > threshold
    if state == 'at_least' and value < threshold:
        return None
    return value < threshold


def stress(matrix, flags):
    source = {row['id']: row for row in matrix}
    report = []
    for scope in ('explicit_gate', 'all_reported'):
        for metric, threshold in (('cet', 425), ('cet', 500), ('rank', 5)):
            rows = []
            for flag in flags:
                if flag['metric'] != metric:
                    continue
                if scope == 'explicit_gate' and flag['evidence_scope'] != 'explicit_gate':
                    continue
                row = source[flag['id']]
                assert row['outcome'] in ('passed', 'failed') and row['outcome_direct'] == '1'
                rows.append(dict(**flag, id_for_scope=scope, ceiling_or_floor=threshold,
                                 family=row['family'], outcome=row['outcome'],
                                 would_exclude=eligibility(flag, threshold)))
            report.extend(rows)
    return report


def summary(rows, hits, docs, replay):
    result = {
        'corpus_by_kind': Counter(d['kind'] for d in docs.values()),
        'candidate_by_kind': Counter(h['kind'] for h in hits),
        'candidate_families': len({h['family'] for h in hits}),
        'paths': len(rows), 'source_documents': len({r['source'] for r in rows}),
        'source_families': len({r['family'] for r in rows}),
        'retrieved_before_thread_expansion': sum(r['direct_hit'] for r in rows),
        'legacy_linked': sum(r['matched_legacy'] for r in rows),
        'linked_in_861': sum(r['old_include'] == 1 for r in rows),
        'direct_observed_outcomes': sum(r['outcome_direct'] == '1' for r in rows),
        'institutional_reason_verified': 0,
        'by_display_state': Counter(r['display'] for r in rows),
        'by_path_outcome': Counter(r['outcome'] for r in rows),
        'by_rule_basis': Counter(r['rule'] for r in rows),
    }
    by_test = defaultdict(list)
    for row in replay:
        by_test[(row['id_for_scope'], row['metric'], row['ceiling_or_floor'])].append(row)
    result['gate_replays'] = []
    for (scope, metric, cutoff), test in by_test.items():
        positives = [r for r in test if r['outcome'] == 'passed']
        exclusions = [r for r in positives if r['would_exclude'] is True]
        result['gate_replays'].append(dict(
            scope=scope, metric=metric, cutoff=cutoff, total=len(test),
            positives=len(positives), false_exclusions=len(exclusions),
            exclusion_families=len({r['family'] for r in exclusions}),
            unknown_decisions=sum(r['would_exclude'] is None for r in test),
            excluded_positive_ids=[r['id'] for r in exclusions]))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    out = parser.parse_args().output
    docs, groups, inputs, _ = read_inputs(ROOT)
    cases = read('observations.psv')
    flags = read('thresholds.psv')
    hits = list(retrieve(docs, groups))
    anchors = [item for case in cases for item in locate(case, docs[case['source']])]
    rows = list(make_matrix(cases, docs, groups, hits))
    replay = stress(rows, flags)
    for filename in ('analyze.py', 'observations.psv', 'thresholds.psv'):
        relative = (HERE/filename).relative_to(ROOT)
        inputs[str(relative)] = checksum(ROOT/relative)
    out.mkdir(parents=True, exist_ok=True)
    write(out/'candidates.csv', hits)
    write(out/'matrix.csv', rows)
    write(out/'evidence.csv', anchors)
    write(out/'gate_replay.csv', replay)
    (out/'inputs.json').write_text(json.dumps(inputs, indent=2)+'\n')
    (out/'summary.json').write_text(json.dumps(summary(rows, hits, docs, replay), indent=2)+'\n')


if __name__ == '__main__':
    main()
