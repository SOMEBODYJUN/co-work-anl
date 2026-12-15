"""Score locked checklists against explicitly reported, work-linked questions."""
import csv
import hashlib
import itertools
import json
from pathlib import Path
from statistics import mean
import sys

D = Path(__file__).resolve().parent
R = D.parents[3]
sys.path.insert(0, str(D.parent))
import leads


def read(path, delimiter='|'):
    with path.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def write(path, rows, fields=None):
    fields = fields or list(rows[0])
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def labels(value):
    return set(value.split('+')) if value else set()


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    for line in (D/'prior.sha256').read_text().splitlines():
        value, name = line.split('  ')
        assert digest(D/name) == value, name
    priors = {r['id']: r for r in read(D/'prior.psv')}
    observations = read(D/'observations.psv')
    assert len(priors) == 6
    assert len({r['event'] for r in observations}) == len(observations)
    assert set(r['id'] for r in observations) == set(priors)
    families = [leads.ids[r['sid']]['family'] for r in priors.values()]
    assert len(set(families)) == 6
    evidence = []
    for row in read(D/'evidence.psv'):
        text = leads.docs[row['sid']]['text']
        assert text.count(row['quote']) == 1, row
        start = text.index(row['quote'])
        evidence.append(dict(**row, start=start, end=start+len(row['quote']),
                             source_sha=leads.docs[row['sid']]['sha']))
    write(out/'evidence.csv', evidence)
    source_rows = []
    for p in priors.values():
        sid = p['sid']
        source_rows.append(dict(id=p['id'], sid=sid, family=leads.ids[sid]['family'],
                                source_sha=leads.docs[sid]['sha'],
                                text_sha256=hashlib.sha256(leads.docs[sid]['text'].encode()).hexdigest(),
                                chars=len(leads.docs[sid]['text']),
                                comments=sum(d['thread_id'] == sid and d['kind'] == 'comment'
                                             for d in leads.docs.values()),
                                related='+'.join(s for s, d in leads.docs.items()
                                                 if d['kind'] == 'article' and s != sid
                                                 and leads.ids[s]['family'] == leads.ids[sid]['family']),
                                family_in_prior=leads.ids[sid]['family_in_prior']))
    write(out/'sources.csv', source_rows)
    policies = ('baseline', 'method', 'validation', 'baseline_plus_V')
    pairs = (('method', 'baseline'), ('validation', 'baseline'), ('validation', 'method'),
             ('baseline_plus_V', 'baseline'))
    event_rows, summary = [], []
    for linkage, coding in itertools.product(('supported', 'explicit_only'), ('main', 'V_as_M')):
        selected = [r for r in observations if r['status'] == 'linked'
                    and (linkage == 'supported' or r['link'] == 'explicit')]
        by_pair = {pair: [] for pair in pairs}
        for row in selected:
            prior = priors[row['id']]
            plans = {p: labels(prior[p]) for p in policies if p != 'baseline_plus_V'}
            plans['baseline_plus_V'] = plans['baseline'] | {'V'}
            known = labels(row['known'])
            if coding == 'V_as_M' and 'V' in known:
                known.remove('V')
                known.add('M')
            assert known <= set('OCMIVL') and known
            completions = {frozenset(known)}
            if int(row['unspecified']):
                completions = {frozenset(known | set(comb)) for n in range(7)
                               for comb in itertools.combinations('OCMIVL', n)}
            scores = {p: len(known & plans[p]) for p in policies}
            for left, right in pairs:
                deltas = [len(t & plans[left])-len(t & plans[right])
                          for t in completions]
                event = dict(linkage=linkage, coding=coding, event=row['event'], id=row['id'],
                             sid=prior['sid'], family=leads.ids[prior['sid']]['family'],
                             comparison=left+'-'+right, known='+'.join(sorted(known)),
                             left_units=len(plans[left]), right_units=len(plans[right]),
                             unspecified=row['unspecified'], left_hits=scores[left],
                             right_hits=scores[right], delta=scores[left]-scores[right],
                             lower=min(deltas), upper=max(deltas))
                event_rows.append(event)
                by_pair[(left, right)].append(event)
        for (left, right), rows in by_pair.items():
            groups = {f: [r for r in rows if r['family'] == f] for f in {r['family'] for r in rows}}
            for weight in ('event', 'family'):
                units = [rows] if weight == 'event' and rows else list(groups.values())
                # Each family's internal events have equal weight. No duplicated people.
                average = lambda field: mean(mean(r[field] for r in g) for g in units) if units else ''
                summary.append(dict(linkage=linkage, coding=coding, weighting=weight,
                                    comparison=left+'-'+right, events=len(rows), families=len(groups),
                                    known_delta=average('delta'), lower=average('lower'), upper=average('upper')))
    write(out/'event_scores.csv', event_rows)
    write(out/'comparisons.csv', summary)
    task_only = []
    for row in observations:
        if row['status'] == 'task_only':
            p = priors[row['id']]
            task_only.append(dict(event=row['event'], id=row['id'], known=row['known'],
                                  **{k: len(labels(row['known']) & labels(p[k]))
                                     for k in policies if k != 'baseline_plus_V'}))
    write(out/'task_only.csv', task_only)
    coverage = [dict(sources=len(priors), source_families=len(set(families)),
                     observation_rows=len(observations),
                     supported_question_events=sum(r['status'] == 'linked' for r in observations),
                     explicit_question_events=sum(r['status'] == 'linked' and r['link'] == 'explicit'
                                                  for r in observations),
                     task_only=sum(r['status'] == 'task_only' for r in observations),
                     evidence_spans=len(evidence))]
    write(out/'coverage.csv', coverage)
    paths = [D/'prior.psv', D/'prior.sha256', D/'PRIOR.md', D/'shown.jsonl',
             D/'select.py', D/'observations.psv', D/'evidence.psv', D/'run.py',
             D.parent/'leads.py', leads.B/'portfolios/v2/readlists.py']
    hashes = dict(leads.sha)
    hashes.update({str(p.relative_to(R)): digest(p) for p in paths})
    (out/'inputs.json').write_text(json.dumps(hashes, sort_keys=True, indent=2)+'\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]))
