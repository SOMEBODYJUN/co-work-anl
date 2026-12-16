"""Replay dated credentials and work evidence against each observed gate."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARTICLES = ROOT / 'data/sources/articles.jsonl'
COMMENTS = ROOT / 'data/sources/comments.jsonl'


def load_jsonl(path):
    with path.open(encoding='utf-8') as stream:
        return [json.loads(line) for line in stream]


def read(name):
    with (HERE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='|'))


def save(out, name, rows):
    with (out / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def locate(doc, quote):
    assert doc['text'].count(quote) == 1, (doc['source_id'], quote)
    start = doc['text'].index(quote)
    return dict(source=doc['source_id'], start=start, end=start + len(quote),
                source_sha=doc['sha'], quote=quote)


def rank_threshold(rank):
    if not rank:
        return '?'
    place, population = map(int, rank.split('/'))
    return str(int(place <= 3 or 20 * place <= population))


def cet_at_gate(p, row, cutoff):
    if row['cet_context'] == 'not_passed':
        return '0', 'explicit_same_stage'
    if p['cet_availability'] and row['date_first'] > p['cet_availability']:
        return str(int(int(p['cycle_cet'].rstrip('+')) >= cutoff)), 'released_before_gate'
    if p['before_state'] == 'not_passed' and row['date_last'] and row['date_last'] < p['cet_availability']:
        return '0', 'explicit_first_pass_after_gate'
    return '?', 'cycle_report_or_unresolved_date'


def candidate_reason(text):
    if re.search(r'综测排名.{0,8}预估|盖有鲜章的排名', text):
        return 'estimate_or_certificate'
    english = re.search(r'六级|六級|CET[-\s]?6', text, re.I)
    chronology = re.search(r'出分|出成绩|过了六级|没过六级|前[五六]学期|六级.{0,12}(?:没过|未过|通过|刚过)', text)
    task = re.search(r'复现|仿真|实现|验证|指标|算法|论文', text)
    if english and chronology and task and len(re.findall(r'面试|组面|答辩|机试|考核', text)) >= 2:
        return 'credential_task_chronology'
    return ''


def run(out):
    docs = {doc['source_id']: doc for doc in load_jsonl(ARTICLES)}
    comments = load_jsonl(COMMENTS)
    profiles = {p['source']: p for p in read('profiles.psv')}
    gates = read('gates.psv')
    anchors = [dict(row='', role='cycle_report', **locate(docs[s], p['profile_anchor']))
               for s, p in profiles.items()]
    by_row = dict(enumerate(gates, 1))
    for item in read('evidence.psv'):
        gate = by_row[int(item['row'])]
        anchors.append(dict(row=item['row'], role=item['role'], **locate(docs[gate['source']], item['quote'])))
    assert set(by_row) == {int(a['row']) for a in anchors if a['row']}
    assert len(gates) == len({(r['source'], r['gate']) for r in gates})
    observed = []
    for rid, row in by_row.items():
        p = profiles[row['source']]
        assert not row['date_first'] or row['date_first'] <= row['date_last']
        result = dict(row=rid, **row, cycle_rank=p['cycle_rank'], rank_basis=p['rank_basis'],
                      cycle_cet=p['cycle_cet'], cet_availability=p['cet_availability'],
                      prior_gate_source=p['prior_gate_source'])
        result['strict_rank'] = rank_threshold(row['rank']) if row['rank_status'] == 'explicit' else '?'
        result['context_rank'] = (rank_threshold(row['rank'])
                                  if row['rank_status'] in ('explicit', 'phase_context') else '?')
        result['cycle_rank_flag'] = rank_threshold(p['cycle_rank'])
        for cutoff in (425, 500):
            result[f'cycle_cet{cutoff}'] = str(int(int(p['cycle_cet'].rstrip('+')) >= cutoff))
            result[f'strict_cet{cutoff}'], result[f'cet{cutoff}_basis'] = cet_at_gate(p, row, cutoff)
        observed.append(result)

    counts = []
    for scope, group in [('all', observed), ('outside_prior_gate_source',
                                            [r for r in observed if r['prior_gate_source'] == '0'])]:
        for cutoff in (425, 500):
            comparisons = {
                'all_gates': group,
                'conclusion_changes_on_known_cet': [r for r in group if r[f'strict_cet{cutoff}'] != '?'
                                                     and r[f'cycle_cet{cutoff}'] != r[f'strict_cet{cutoff}']],
                'cycle_cet_unverified_before_gate': [r for r in group if r[f'strict_cet{cutoff}'] == '?'],
                'strict_joint_rank_and_cet': [r for r in group if '?' not in
                                              (r['strict_rank'], r[f'strict_cet{cutoff}'])],
                'phase_rank_and_dated_cet': [r for r in group if '?' not in
                                             (r['context_rank'], r[f'strict_cet{cutoff}'])],
                'observed_work_used_with_action_or_omission': [r for r in group if r['work_used'] == 'explicit'
                    and r['work_state'] in ('actual_action', 'explicit_omission')],
                'above_work_plus_strict_pre_gate_rank_and_cet': [r for r in group if r['work_used'] == 'explicit'
                    and r['work_state'] in ('actual_action', 'explicit_omission')
                    and '?' not in (r['strict_rank'], r[f'strict_cet{cutoff}'])],
            }
            for measurement, rows in comparisons.items():
                counts.append(dict(scope=scope, cutoff=cutoff, measurement=measurement, gates=len(rows),
                                   sources=len({r['source'] for r in rows}),
                                   rows=' '.join(str(r['row']) for r in rows)))

    candidate = []
    for s, doc in sorted(docs.items()):
        reason = candidate_reason(doc['text'])
        if reason or s in profiles:
            thread_comments = [c for c in comments if c['thread_id'] == doc['thread_id']]
            candidate.append(dict(source=s, filter=reason, coded=int(s in profiles),
                                  characters=len(doc['text']), comments=len(thread_comments), source_sha=doc['sha']))
    out.mkdir()
    save(out, 'candidates.csv', candidate)
    save(out, 'evidence.csv', anchors)
    save(out, 'matrix.csv', observed)
    save(out, 'comparisons.csv', counts)
    paths = [ARTICLES, COMMENTS, HERE / 'gates.psv', HERE / 'profiles.psv', HERE / 'evidence.psv', Path(__file__)]
    (out / 'inputs.json').write_text(json.dumps({
        'searched_articles': len(docs), 'candidate_articles': len(candidate), 'coded_threads': len(profiles),
        'source_sha256': {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    }, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    run(parser.parse_args().out)
