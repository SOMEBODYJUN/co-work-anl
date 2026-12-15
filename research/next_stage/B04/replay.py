"""Measure priority evidence at real recommendation cutoffs and at two choice paths."""
import argparse
import csv
import hashlib
import itertools
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RANKS = ROOT / 'research/B/20261213_quant_study/final_conditions/inputs/rank_inputs.csv'
REASONS = ROOT / 'research/B/20261213_quant_study/final_conditions/reasons.psv'
OLD_BOUNDS = ROOT / 'research/B/20261213_quant_study/final_conditions/results/rank_groups.csv'
PREVIOUS = ROOT / 'research/next_stage/B01/opportunities/results/rank_positions.csv'
SOURCES = ROOT / 'data/sources'
OPTIONS = HERE / 'constraints/options'
CLOCK = ROOT / 'research/B/20261213_quant_study/continuation/options_joint_next/results/actions.csv'
DROP = set('ECAH')
UNKNOWN = set('GU?')
DEADLINE = re.compile('截止|失效|卡[了着]?志愿|解锁|放弃|过期|拒绝|撤销')
NOTICE = re.compile('待录取|拟录取|确认录取|填系统|点确认|系统开|系统里')
TIME = re.compile(r'(?:[0-9]{1,2}|[一二三四五六七八九十]+)(?:[：:][0-9]{2}|点|小时|分钟)|半小时')


def read_csv(path, delimiter=','):
    with path.open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def write_csv(path, rows):
    with path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def bounds(values):
    return min(values), max(values)


def cutoff(seq, seats, removed):
    open_ranks = (rank for rank in range(1, len(seq) + 1) if rank not in removed)
    return tuple(itertools.islice(open_ranks, seats))


def rules(out):
    rows = read_csv(RANKS)
    baseline_groups = read_csv(PREVIOUS)
    comparison = {(row['cohort'], row['first']): int(row['restored_listed'])
                  for row in baseline_groups}
    bounds_by_group = {(row['key'], row['first']): (int(row['E_gain_min']), int(row['E_gain_max']))
                       for row in read_csv(OLD_BOUNDS)}
    groups, queries = [], []
    for row in rows:
        if row['omitted']:
            continue
        seq = row['sequence']
        nominees = {i for i, ch in enumerate(seq, 1) if ch == 'R'}
        seat_count = int(row['listed'])
        known = {i for i, ch in enumerate(seq, 1) if ch in DROP}
        other = {i for i, ch in enumerate(seq, 1) if ch in 'CAH'}
        unknown = [i for i, ch in enumerate(seq, 1) if ch in UNKNOWN]
        g_indexes = [j for j, i in enumerate(unknown) if seq[i - 1] == 'G']
        ref = len(nominees.intersection(cutoff(seq, seat_count, other)))
        identity = dict(cohort=row['key'], first=row['first'], last=row['last'])
        assert len(nominees) == seat_count
        assert len(nominees.intersection(cutoff(seq, seat_count, known))) - ref == comparison[row['key'], row['first']]
        gains = set()
        conditional = [{0: set(), 1: set()} for _ in unknown]
        selected = set()
        clear_worlds = 0
        admissible = 0
        for bits in itertools.product((0, 1), repeat=len(unknown)):
            if g_indexes and not any(bits[j] for j in g_indexes):
                continue
            removed = known | {i for i, bit in zip(unknown, bits, strict=True) if bit}
            chosen = cutoff(seq, seat_count, removed)
            matched = len(nominees.intersection(chosen))
            gain = matched - ref
            gains.add(gain)
            selected.update(chosen)
            admissible += 1
            clear_worlds += int(matched == seat_count)
            for pos, bit in enumerate(bits):
                conditional[pos][bit].add(gain)
        low, high = bounds(gains)
        assert (low, high) == bounds_by_group[row['key'], row['first']]
        groups.append(dict(**identity, seats=seat_count, unresolved=len(unknown), assignments=admissible,
                           min_gain=low, max_gain=high, width=high-low,
                           clearance_observed_in_all_worlds=int(clear_worlds == admissible),
                           at_cutoff_unresolved=len(selected.intersection(unknown))))
        for rank, states in zip(unknown, conditional, strict=True):
            if len(gains) == 1 or not all(states.values()):
                continue
            n_lo, n_hi = bounds(states[0])
            y_lo, y_hi = bounds(states[1])
            queries.append(dict(**identity, position=rank, prior_reason=seq[rank-1],
                                no_min=n_lo, no_max=n_hi, yes_min=y_lo, yes_max=y_hi,
                                best_reduction=high-low-min(n_hi-n_lo, y_hi-y_lo),
                                worst_reduction=high-low-max(n_hi-n_lo, y_hi-y_lo)))
    write_csv(out / 'groups.csv', groups)
    write_csv(out / 'queries.csv', queries)
    grouped = defaultdict(list)
    for row in groups:
        grouped[row['cohort']].append(row)
    summary = []
    for cohort, subset in grouped.items():
        q = [row for row in queries if row['cohort'] == cohort]
        summary.append(dict(cohort=cohort, groups=len(subset), assignments=sum(r['assignments'] for r in subset),
                            min_gain=sum(r['min_gain'] for r in subset), max_gain=sum(r['max_gain'] for r in subset),
                            uncertain_groups=sum(r['width'] > 0 for r in subset),
                            possible_queries=sum(r['best_reduction'] > 0 for r in q),
                            guaranteed_queries=sum(r['worst_reduction'] > 0 for r in q)))
    write_csv(out / 'summary.csv', summary)


def candidate_search(documents, prior):
    results = []
    for doc in documents.values():
        if doc['thread_id'] in prior:
            continue
        body = doc['text']
        hits = [m for m in DEADLINE.finditer(body)
                if NOTICE.search(body[max(0, m.start()-85):m.end()+135])
                and TIME.search(body[max(0, m.start()-45):m.end()+80])]
        if hits:
            results.append(dict(source_id=doc['source_id'], thread_id=doc['thread_id'], kind=doc['kind'],
                                sha=doc['sha'], hits=len(hits), first_start=hits[0].start(),
                                title=doc['title']))
    return sorted(results, key=lambda row: (-row['hits'], row['source_id']))


def options(out):
    documents = {}
    for name in ('articles', 'comments'):
        with (SOURCES / f'{name}.jsonl').open(encoding='utf-8') as stream:
            for line in stream:
                document = json.loads(line)
                documents[document['source_id']] = document
    evidence = {}
    for row in read_csv(OPTIONS / 'evidence.psv', '|'):
        doc = documents[row['source_id']]
        assert doc['text'].count(row['anchor']) == 1, row['key']
        start = doc['text'].index(row['anchor'])
        evidence[row['key']] = dict(**row, sha=doc['sha'], start=start, end=start+len(row['anchor']))
    prior = {row['thread'] for row in read_csv(CLOCK)}
    candidates = candidate_search(documents, prior)
    write_csv(out / 'evidence.csv', list(evidence.values()))
    write_csv(out / 'search.csv', candidates)
    by_person = defaultdict(list)
    for row in read_csv(OPTIONS / 'states.csv'):
        for key in row['evidence'].split():
            assert evidence[key]['source_id'] == row['source_id']
        by_person[row['source_id']].append(row)
    valid_candidates = {row['source_id'] for row in candidates}
    assert by_person.keys() <= valid_candidates
    answers = []
    for source, rows in by_person.items():
        stages = defaultdict(list)
        variables = sorted({row[k] for row in rows for k in ('formal', 'willing') if row[k] not in ('0', '1')})
        worlds = [dict(zip(variables, bits, strict=True), **{'0': 0, '1': 1})
                  for bits in itertools.product((0, 1), repeat=len(variables))]
        for row in rows:
            stages[row['moment']].append(row)
        for moment, subset in stages.items():
            formal_counts = [sum(w[r['formal']] for r in subset) for w in worlds]
            ready_counts = [sum(w[r['formal']] * w[r['willing']] for r in subset) for w in worlds]
            answers.append(dict(source_id=source, moment=moment, mentioned=len(subset),
                                positive=sum(int(r['positive']) for r in subset),
                                formal_min=min(formal_counts), formal_max=max(formal_counts),
                                acceptable_min=min(ready_counts), acceptable_max=max(ready_counts)))
    write_csv(out / 'windows.csv', answers)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    for name, run in [('rules', rules), ('options', options)]:
        target = args.output / name
        target.mkdir(parents=True, exist_ok=False)
        run(target)
    source_paths = [RANKS, REASONS, PREVIOUS, OLD_BOUNDS, CLOCK, SOURCES / 'articles.jsonl', SOURCES / 'comments.jsonl',
                    OPTIONS / 'evidence.psv', OPTIONS / 'states.csv']
    manifest = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in source_paths}
    (args.output / 'inputs.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
