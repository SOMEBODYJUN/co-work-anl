"""Finite identification for alternatives explicitly reported by an applicant."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from statistics import mean

from retrieve import HERE, ROOT, checksum, corpus, write

POSITIVES = {'拟录取', '录取', 'offer', '复试通过后更正候补'}
STATUS = {'live': (1, 1), 'later': (0, 0), 'pending': (0, 0),
          'corrected': (0, 0), 'unknown': (0, 1)}


def records(name):
    path = HERE / name
    with path.open(encoding='utf-8', newline='') as f:
        names = next(f).removeprefix('# ').strip().split('|')
        for row in csv.DictReader(f, fieldnames=names, delimiter='|'):
            if None in row or not all(row.values()):
                raise ValueError(row)
            yield row


def source_info(docs, ids, prior, source_id):
    d = docs[source_id]
    family = ids[source_id]['family']
    if family in prior:
        raise ValueError('Previously measured source family ' + family)
    return dict(source_id=source_id, thread_id=d['thread_id'], family=family,
                kind=d['kind'], thread_year=docs[d['thread_id']]['year'],
                source_sha=d['sha'])


def locate(docs, source, key, anchors):
    text = docs[source['source_id']]['text']
    for q in anchors.split('~'):
        field = 'text'
        if q.startswith('@title:'):
            q = q[7:]
            field = 'title'
        raw = text if field == 'text' else docs[source['source_id']]['title']
        if not q or raw.count(q) != 1:
            raise ValueError((key, q, raw.count(q)))
        start = raw.index(q)
        yield dict(record=key, **source, field=field, start=start, end=start + len(q), quote=q)


def decisions(docs, ids, prior):
    bases, rows, spans = {}, [], []
    for rec in records('decisions.psv'):
        key = rec['case']
        source = source_info(docs, ids, prior, rec.pop('source'))
        spans.extend(locate(docs, source, key, rec.pop('firsthand_anchor~...')))
        if key in bases:
            raise ValueError(key)
        bases[key] = dict(**rec, **source)
    counts = Counter()
    for alt in records('alternatives.psv'):
        key = alt.pop('case')
        counts[key] += 1
        base = bases[key]
        for t in ['first', 'last']:
            if alt['live_' + t] not in STATUS:
                raise ValueError(alt)
        if alt['live_last'] == 'live' and alt['signal_anytime'] not in POSITIVES:
            raise ValueError(alt)
        rows.append(dict(pair=key + str(counts[key]), **base, **alt,
                         ever_reported_positive=alt['signal_anytime'] in POSITIVES))
    if counts.keys() != bases.keys():
        raise ValueError('A decision without an alternative')
    if len(bases) != len(set(r['source_id'] for r in bases.values())):
        raise ValueError('Reused narrator record')
    return rows, spans


def bounds(row, moment='last', direct_only=False):
    """[low,high] for this alternative's positive signal at this comparison point."""
    if direct_only and row['evidence_strength'] == 'context':
        return STATUS['unknown']
    return STATUS[row['live_' + moment]]


def shares(rows, states):
    """Collapse alternatives within each action, then compute equal-family share."""
    by_case, by_family = defaultdict(list), defaultdict(list)
    for row, z in zip(rows, states, strict=True):
        by_case[row['case']].append(z)
    family = {r['case']: r['family'] for r in rows}
    for case, vals in by_case.items():
        by_family[family[case]].append(max(vals))
    frac = lambda a: Fraction(sum(a), len(a))
    return dict(pair=frac(states), decision=frac([max(v) for v in by_case.values()]),
                family=mean(frac(v) for v in by_family.values()))


def identify(rows, moment='last', direct_only=False):
    """Enumerate all completions, without a prior on unknowns."""
    limits = [bounds(r, moment, direct_only) for r in rows]
    low, high = zip(*limits, strict=True)
    feasible = [shares(rows, xs) for xs in product(*(sorted(set(v)) for v in limits))]
    summary = dict(moment=moment, direct_only=direct_only, pairs=len(rows),
                   actions=len({r['case'] for r in rows}), families=len({r['family'] for r in rows}),
                   live=sum(low), unresolved=sum(high)-sum(low), unavailable=len(rows)-sum(high),
                   assignments=len(feasible))
    for k in feasible[0]:
        lo, hi = min(v[k] for v in feasible), max(v[k] for v in feasible)
        assert shares(rows, low)[k] == lo and shares(rows, high)[k] == hi
        summary[k + '_lower'] = str(lo)
        summary[k + '_upper'] = str(hi)
    return summary


def compare_alternatives(rows):
    positive = [r for r in rows if r['ever_reported_positive']]
    filters = {
        'all_compared': rows,
        'ever_reported': positive,
        'no_revoked_pass': [r for r in positive if r['live_last'] != 'corrected'],
        'choice_or_accept': [r for r in positive if r['milestone'] in ('choice', 'accept')],
        'article': [r for r in positive if r['kind'] == 'article'],
        'comment': [r for r in positive if r['kind'] == 'comment'],
    }
    filters.update({'drop_' + f: [r for r in positive if r['family'] != f]
                    for f in sorted(set(r['family'] for r in positive))})
    return [dict(scope=name, members=' '.join(r['pair'] for r in data),
                 **identify(data, moment, direct_only))
            for name, data in filters.items() if data
            for moment in ['first', 'last'] for direct_only in [False, True]]


def main(out):
    docs, ids, fp, prior = corpus()
    rows, spans = decisions(docs, ids, prior)
    results = compare_alternatives(rows)
    out.mkdir(parents=True, exist_ok=True)
    for name, table in [('alternatives', rows), ('evidence', spans), ('bounds', results)]:
        write(out / (name + '.csv'), table)
    for path in ('retrieve.py', 'evaluate.py', 'decisions.psv', 'alternatives.psv'):
        fp[str((HERE / path).relative_to(ROOT))] = checksum(HERE / path)
    (out / 'inputs.json').write_text(json.dumps(fp, indent=2) + '\n')
    print(results[6])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    main(parser.parse_args().out)
