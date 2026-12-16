"""Measure linked interview tasks and replay family-separated preparation comparisons."""
import argparse
import csv
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent))
import leads

TASKS = frozenset('OCMIVL')
SECOND = 'CMIVL'
GROUPS = ('development', 'heldout')
ROUTES = ('assigned', 'mentor', 'panel', 'unknown')
LINKS = {'exact', 'context', 'unclear', 'different'}
PSV = {
    'observations': 'gate source_id work round program route route_known link exposure tasks task_complete answer outcome notes'.split(),
    'profiles': 'source_id work carrier rank cet6 paper action as_of notes'.split(),
    'evidence': 'gate source_id role quote'.split(),
}


def read(path, fields):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream, delimiter='|')
        assert reader.fieldnames == fields, (path, reader.fieldnames)
        rows = list(reader)
    assert all(None not in row and None not in row.values() for row in rows), path
    return rows


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, rows, empty_fields=()):
    fields = list(rows[0]) if rows else empty_fields
    assert fields, path
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def mean(values):
    values = list(values)
    return sum(values, Fraction()) / len(values) if values else None


def collect(heldout):
    docs, ids = leads.docs, leads.ids
    profiles, gates, spans, paths = {}, {}, [], []
    for cohort in GROUPS:
        tables = {}
        for name, fields in PSV.items():
            directory = HERE / 'development' if cohort == 'development' else heldout
            path = directory / f'{name}.psv'
            paths.append(path)
            tables[name] = read(path, fields)
        for row in tables['profiles']:
            key = row['source_id'], row['work']
            assert key not in profiles, key
            assert row['as_of'] in {'dated', 'retrospective', 'unknown'}, row
            profiles[key] = row
        for row in tables['observations']:
            gate, sid = row['gate'], row['source_id']
            assert gate not in gates and docs[sid]['kind'] == 'article', row
            assert row['route'] in ROUTES and row['link'] in LINKS, row
            assert row['route_known'] in {'0', '1'} and row['exposure'] in {'0', '1', '?'}, row
            assert row['task_complete'] in {'0', '1'}, row
            lbl = row['tasks']
            assert lbl in {'?', '-', 'X'} or set(lbl.split('+')) <= TASKS, row
            assert lbl != '?' or row['task_complete'] == '0', row
            key = sid, row['work']
            assert row['link'] in {'unclear', 'different'} or key in profiles, row
            profile = profiles.get(key, {})
            gates[gate] = dict(cohort=cohort, family=ids[sid]['family'], **row,
                               **{k: profile.get(k, '?') for k in PSV['profiles'][2:-1]})
        for row in tables['evidence']:
            anchor_source = docs[row['source_id']]
            gate_source = gates[row['gate']]['source_id']
            assert gates[row['gate']]['cohort'] == cohort, row
            assert anchor_source['thread_id'] == gate_source or anchor_source['source_id'] == gate_source, row
            t = anchor_source['text']
            assert row['quote'] and t.count(row['quote']) == 1, row
            start = t.index(row['quote'])
            spans.append(dict(**row, start=start, end=start + len(row['quote']), source_sha=anchor_source['sha']))
    roles = defaultdict(set)
    for span in spans:
        roles[span['gate']].add(span['role'])
    for gate, row in gates.items():
        assert roles[gate], row
        if row['route_known'] == '1':
            assert row['route'] != 'unknown' and 'route' in roles[gate], row
        if row['exposure'] == '1':
            assert 'exposure' in roles[gate], row
        if row['link'] in {'exact', 'context'}:
            assert {'work', 'task'} <= roles[gate], row
            if row['answer'] != '?':
                assert 'answer' in roles[gate], row
            if row['outcome'] != '?':
                assert 'outcome' in roles[gate], row
    aliases = {}
    session_directories = {'development': HERE / 'development', 'heldout': heldout}
    for cohort, directory in session_directories.items():
        session_path = directory / 'shared_sessions.psv'
        if not session_path.is_file():
            continue
        paths.append(session_path)
        for row in read(session_path, ['gate', 'session', 'reason']):
            gate, session = row['gate'], row['session']
            assert gate not in aliases and row['reason'], row
            assert gates[gate]['cohort'] == gates[session]['cohort'] == cohort, row
            assert gates[gate]['source_id'] == gates[session]['source_id'], row
            aliases[gate] = session
    assert all(aliases.get(session, session) == session for session in aliases.values()), (
        'Use the same representative gate for every alias.'
    )
    dev, new = ({r['family'] for r in gates.values() if r['cohort'] == name} for name in GROUPS)
    assert not dev & new, sorted(dev & new)
    return [dict(r, session=aliases.get(r['gate'], r['gate']), shared_recall=int('recall' in roles[r['gate']]))
            for r in gates.values()], spans, paths


def known(row):
    return frozenset(row['tasks'].split('+')) if row['tasks'] not in {'?', '-', 'X'} else frozenset()


def possible(row):
    seen = known(row)
    if row['tasks'] == '-' or row['task_complete'] == '1':
        return [seen]
    unseen = sorted(TASKS - seen)
    return [seen.union(extra) for n in range(len(unseen) + 1) for extra in itertools.combinations(unseen, n)]


def family_mean(rows, metric):
    scores = defaultdict(list)
    for row in rows:
        scores[row['family']].append(metric(row))
    return mean(mean(group) for group in scores.values())


def choice(rows):
    if not rows:
        return 'C'
    return max(SECOND, key=lambda label: family_mean(rows, lambda r: int(label in known(r))))


def eligible(row):
    return row['link'] in {'exact', 'context'} and bool(known(row))


def policy(train):
    global_item = choice(train)
    by_route = {}
    support = {}
    for route in ROUTES[:-1]:
        local = [r for r in train if r['route_known'] == '1' and r['route'] == route]
        support[route] = len({r['family'] for r in local})
        if support[route] >= 2:
            by_route[route] = choice(local)
    return global_item, by_route, support


def prep(gates, strict):
    matched = [r for r in gates if eligible(r) and (not strict or r['link'] == 'exact')]
    train = [r for r in matched if r['cohort'] == 'development']
    full = policy(train)
    models = {family: policy([r for r in train if r['family'] != family])
              for family in {r['family'] for r in train}}
    items = []
    for row in matched:
        global_item, by_route, _ = models.get(row['family'], full)
        route = row['route'] if row['route_known'] == '1' else 'unknown'
        options = {'base': 'C', 'method': 'M', 'global': global_item, 'route': by_route.get(route, global_item)}
        for key, item in options.items():
            plan = {'O', item}
            base = {'O', 'C'}
            seen = known(row)
            diffs = [len(plan & scenario) - len(base & scenario) for scenario in possible(row)]
            items.append(dict(gate=row['gate'], cohort=row['cohort'], family=row['family'], work=row['work'],
                              route=route, link=row['link'], policy=key, item=item,
                              route_supported=int(route in by_route), observed=len(plan & seen),
                              covered_all_reported=int(seen <= plan),
                              difference=len(plan & seen) - len(base & seen),
                              difference_min=min(diffs), difference_max=max(diffs)))
    report = []
    for cohort, key in itertools.product(GROUPS, ('base', 'method', 'global', 'route')):
        rows = [r for r in items if r['cohort'] == cohort and r['policy'] == key]
        metrics = {field: family_mean(rows, lambda r: r[field]) for field in
                   ('observed', 'covered_all_reported', 'difference', 'difference_min', 'difference_max')}
        report.append(dict(cohort=cohort, policy=key, gates=len(rows), groups=len({r['family'] for r in rows}),
                           route_supported=sum(r['route_supported'] for r in rows), **metrics))
    return items, report, full


def pairs(gates):
    grouped = defaultdict(list)
    for row in gates:
        if row['link'] in {'exact', 'context'}:
            grouped[(row['cohort'], row['source_id'], row['work'])].append(row)
    result = []
    for (cohort, source, work), rows in sorted(grouped.items()):
        for left, right in itertools.combinations(rows, 2):
            assert left['session'] != right['session'], (left, right)
            a, b = known(left), known(right)
            sizes = [len(x ^ y) for x, y in itertools.product(possible(left), possible(right))]
            both = bool(a) and bool(b)
            result.append(dict(cohort=cohort, source_id=source, family=left['family'], work=work,
                               gate_a=left['gate'], gate_b=right['gate'],
                               shared_recall=int(left['shared_recall'] or right['shared_recall']),
                               pair_link='exact' if left['link'] == right['link'] == 'exact' else 'context',
                               tasks_a=left['tasks'], tasks_b=right['tasks'], both_typed=int(both),
                               route_a=left['route'], route_b=right['route'],
                               route_a_known=left['route_known'], route_b_known=right['route_known'],
                               exposure_a=left['exposure'], exposure_b=right['exposure'],
                               shared='+'.join(sorted(a & b)), only_a='+'.join(sorted(a - b)),
                               only_b='+'.join(sorted(b - a)), observed_difference=len(a ^ b) if both else '',
                               min_difference=min(sizes), max_difference=max(sizes),
                               answer_a=left['answer'], answer_b=right['answer'],
                               outcome_a=left['outcome'], outcome_b=right['outcome']))
    return result


def run(output, heldout):
    gates, evidence, inputs = collect(heldout)
    output.mkdir(parents=True, exist_ok=False)
    write(output / 'matrix.csv', gates)
    write(output / 'evidence.csv', evidence)
    linked = pairs(gates)
    fields = 'cohort source_id family work gate_a gate_b shared_recall pair_link tasks_a tasks_b both_typed route_a route_b route_a_known route_b_known exposure_a exposure_b shared only_a only_b observed_difference min_difference max_difference answer_a answer_b outcome_a outcome_b'.split()
    write(output / 'pairs.csv', linked, fields)
    summary = []
    for linkage, cohort in itertools.product(('exact', 'supported'), GROUPS):
        examined = [r for r in gates if r['cohort'] == cohort]
        joined = [r for r in examined if r['link'] == 'exact' or linkage == 'supported' and r['link'] == 'context']
        typed = [r for r in joined if eligible(r)]
        outcomes = [r for r in typed if r['outcome'] in {'pass', 'fail', 'wait', 'withdraw'}]
        tested_pairs = [r for r in linked if r['cohort'] == cohort and (linkage == 'supported' or r['pair_link'] == 'exact')]
        summary.append(dict(linkage=linkage, cohort=cohort, observed_rows=len(examined), linked_gates=len(joined),
                            linked_sessions=len({r['session'] for r in joined}),
                            linked_families=len({r['family'] for r in joined}), typed_gates=len(typed),
                            typed_sessions=len({r['session'] for r in typed}), typed_with_outcome=len(outcomes),
                            typed_outcome_sessions=len({r['session'] for r in outcomes}),
                            typed_with_dated_action=sum(r['as_of'] == 'dated' and r['action'] != '?' for r in typed),
                            typed_with_dated_action_and_outcome=sum(r['as_of'] == 'dated' and r['action'] != '?'
                            and r['outcome'] in {'pass', 'fail', 'wait', 'withdraw'} for r in typed),
                            pairs=len(tested_pairs), both_typed=sum(r['both_typed'] for r in tested_pairs),
                            pair_families=len({r['family'] for r in tested_pairs}),
                            must_differ=sum(r['min_difference'] > 0 for r in tested_pairs),
                            may_differ=sum(r['max_difference'] > 0 for r in tested_pairs)))
    write(output / 'coverage.csv', summary)
    score_rows, compare_rows, fitted = [], [], {}
    for strict in (True, False):
        linkage = 'exact' if strict else 'supported'
        items, report, model = prep(gates, strict)
        score_rows.extend(dict(linkage=linkage, **r) for r in items)
        compare_rows.extend(dict(linkage=linkage, **r) for r in report)
        fitted[linkage] = dict(second=model[0], by_route=model[1], support=model[2])
    write(output / 'scores.csv', score_rows)
    write(output / 'comparison.csv', compare_rows)
    # Additional checks after reading the sources. They do not set the primary policy.
    sensitivity = []
    for case, alternative in [
        ('exclude_shared_recall', [r for r in gates if not r['shared_recall']]),
        ('all_asked_tasks_potentially_incomplete', [dict(r, task_complete='0') for r in gates]),
        ('figure_as_overview', [dict(r, tasks='O+V') if r['gate'] == 'H01' else r for r in gates]),
        ('apparatus_as_implementation', [dict(r, tasks='I+M') if r['gate'] == 'D05' else r for r in gates]),
        ('fresh_heldout_only', [r for r in gates if r['gate'] != 'H03']),
    ]:
        _, report, _ = prep(alternative, False)
        test_pairs = pairs(alternative)
        sensitivity.extend(dict(case=case, **r,
                                pairs=sum(p['cohort'] == r['cohort'] for p in test_pairs),
                                must_differ=sum(p['cohort'] == r['cohort'] and p['min_difference'] > 0
                                                for p in test_pairs)) for r in report)
    write(output / 'sensitivity.csv', sensitivity)
    inputs.extend((HERE / 'DESIGN.md', Path(__file__).resolve(), HERE.parent / 'leads.py',
                   leads.B / 'portfolios/v2/readlists.py'))
    for name in ('picks.psv', 'lock.py', 'extend.py', 'locked/lock.json', 'added/lock.json', 'first.sha256'):
        candidate = heldout / name
        if candidate.is_file():
            inputs.append(candidate)
    hashes = leads.sha | {str(p.relative_to(ROOT)): checksum(p) for p in inputs}
    record = dict(base='99077ad8e3189088e2b202abab7822b19215b05c', training=fitted, sha256=hashes)
    (output / 'run.json').write_text(json.dumps(record, sort_keys=True, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--heldout', type=Path, default=HERE / 'heldout',
                        help='Repository directory with three measurement tables and optional shared_sessions.psv')
    args = parser.parse_args()
    heldout = args.heldout.resolve()
    if not heldout.is_relative_to(ROOT):
        parser.error('the heldout inputs must be inside the repository')
    run(args.output, heldout)
