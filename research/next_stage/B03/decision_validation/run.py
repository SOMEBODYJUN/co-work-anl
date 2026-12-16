"""Replay gate-level evidence coverage and two fixed preparation choices."""
import argparse
import csv
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

from screen import ROOT, HERE, scan

CATEGORIES = frozenset('OCMIVL')
METHOD = frozenset('OM')
CONTRIBUTION = frozenset('OC')


def records(path, delimiter='|'):
    with path.open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter=delimiter))


def save(path, rows):
    with path.open('x', encoding='utf-8', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def jsonl(path):
    with path.open(encoding='utf-8') as f:
        yield from map(json.loads, f)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def count_support(rows, name, predicate):
    statuses = [predicate(row) for row in rows]
    lo = [row for row, status in zip(rows, statuses) if status == '1']
    hi = [row for row, status in zip(rows, statuses) if status != '0']
    return dict(definition=name, gates=len(rows), certain_gates=len(lo), possible_gates=len(hi),
                certain_sources=len({row['source_id'] for row in lo}),
                possible_sources=len({row['source_id'] for row in hi}))


def conjunction(row, keys):
    values = {row[key] for key in keys}
    if '0' in values:
        return '0'
    return '?' if '?' in values else '1'


def list_scores(row):
    known = frozenset(row['topics'].split('+'))
    assert known <= CATEGORIES, row
    unseen = sorted(CATEGORIES - known)
    differences = []
    for additional in itertools.product((0, 1), repeat=len(unseen)):
        complete = known | {task for task, used in zip(unseen, additional) if used}
        differences.append(len(complete & METHOD) - len(complete & CONTRIBUTION))
    return dict(id=row['id'], source_id=row['source_id'], scope=row['topic_scope'],
                method=len(METHOD & known), contribution=len(CONTRIBUTION & known),
                observed=differences[0], lower=min(differences), upper=max(differences))


def combine(name, rows):
    by_source = defaultdict(list)
    for row in rows:
        by_source[row['source_id']].append(row)
    values = {key: mean(mean(row[key] for row in items) for items in by_source.values())
              for key in ('observed', 'lower', 'upper')}
    return dict(scope=name, gates=len(rows), sources=len(by_source), **values)


def run(out):
    body = ROOT / 'data/sources/articles.jsonl'
    comments = ROOT / 'data/sources/comments.jsonl'
    candidates = HERE / 'candidates.csv'
    assert [{k: str(v) for k, v in r.items()} for r in scan()] == records(candidates, ','), 'Candidate frame changed'
    routes = defaultdict(set)
    for row in records(candidates, ','):
        if row['prior_touched'] == '0':
            routes[row['source_id']].add(row['route'])
    gates = records(HERE / 'gates.psv')
    reviews = records(HERE / 'reviews.psv')
    assert set(routes) == {r['source_id'] for r in reviews}
    docs = {r['source_id']: r for r in jsonl(body)}
    assert len(docs) == 2234
    counts = Counter(r['thread_id'] for r in jsonl(comments))
    assert counts.total() == 6254
    assert [r['id'] for r in gates] == sorted({r['id'] for r in gates})
    assert {r['source_id'] for r in gates} == {r['source_id'] for r in reviews if r['disposition'] == 'included'}
    gate_index = {r['id']: r for r in gates}
    evidence = []
    for row in records(HERE / 'evidence.psv'):
        source_id = gate_index[row['id']]['source_id']
        doc = docs[source_id]
        assert doc['text'].count(row['quote']) == 1, row
        start = doc['text'].index(row['quote'])
        evidence.append(dict(**row, source_id=source_id, sha=doc['sha'], start=start, end=start+len(row['quote'])))
    assert {r['id'] for r in evidence if r['role'] == 'profile'} == set(gate_index)
    reviewed = [dict(**r, routes='+'.join(sorted(routes[r['source_id']])), sha=docs[r['source_id']]['sha'],
                     comments=counts[docs[r['source_id']]['thread_id']], chars=len(docs[r['source_id']]['text'])) for r in reviews]
    formal = [r for r in gates if r['scope'] == 'formal']
    fields = ('rank_asof', 'cet_asof', 'own_action', 'work_named', 'asked_person', 'individual_result')
    definitions = [('time_qualified_background', fields[:2]), ('action_named_work_and_personal_question', fields[2:5]),
                   ('same_gate_joint_through_question', fields[:5]), ('same_gate_joint_through_individual_result', fields)]
    support = [count_support(formal, 'cycle_rank_and_english', lambda row: '1' if row['rank'] and row['cet'] else '0')]
    for name, columns in definitions:
        support.append(count_support(formal, name, lambda row: conjunction(row, columns)))
    scores = [list_scores(row) for row in formal if row['topic_scope'] in ('work', 'general') and row['topics'] != '?']
    comparisons = [combine('named_work_only', [r for r in scores if r['scope'] == 'work']),
                   combine('also_unspecified_work', scores)]
    out.mkdir()
    for name, rows in [('evidence', evidence), ('screen_dispositions', reviewed), ('matrix', gates),
                       ('joint_support', support), ('scores', scores), ('comparisons', comparisons)]:
        save(out / f'{name}.csv', rows)
    source_files = [body, comments, candidates] + [HERE / name for name in
                    ('screen.py', 'run.py', 'prior_source_ids.txt', 'reviews.psv', 'gates.psv', 'evidence.psv')]
    manifest = {str(p.relative_to(ROOT)): sha(p) for p in source_files}
    (out / 'inputs.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
