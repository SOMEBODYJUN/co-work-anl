"""Rescore saved research-action probabilities on explicit school and project scopes."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scope_reconstruction'))
from replay import PRED, ROOT, SOURCES, loss, points, read, score_case, write
from replay import __file__ as scope_replay

OBSERVATIONS = HERE / 'observations.psv'
OLDER = HERE.parent / 'denominator_followup/scopes.psv'
FIFTEEN = 'ZH-6EE06AADEA'
CROSSWALK = 'ZH-F000228C4B'


def find(doc, quote):
    assert doc['text'].count(quote) == 1, (doc['source_id'], quote)
    start = doc['text'].index(quote)
    return dict(source_sha=doc['sha'], start=start, end=start + len(quote))


def school_rows(rows):
    schools = defaultdict(list)
    for row in rows:
        schools[row['source_id'], row['phase'], row['institution']].append(row)
    results = []
    for (sid, phase, school), members in schools.items():
        states = {row['entry'] for row in members}
        entry = next(state for state in ('yes', 'unknown', 'no') if state in states)
        results.append(dict(source_id=sid, phase=phase, institution=school, entry=entry,
                            units=' / '.join(row['unit'] for row in members)))
    return results


def count_scope(case, rows, unit, basis, total=None):
    sid, phase = rows[0]['source_id'], rows[0]['phase']
    assert all(row['source_id'] == sid and row['phase'] == phase for row in rows)
    count = len(rows) if total is None else total
    assert count >= len(rows)
    yes = sum(row['entry'] == 'yes' for row in rows)
    no = sum(row['entry'] == 'no' for row in rows)
    return dict(case=case, source_id=sid, phase=phase, unit=unit, application_lo=count,
                application_hi=count, entry_lo=yes, entry_hi=count - no,
                comparability='entry_comparable', basis=basis)


def run(out):
    observations = read(OBSERVATIONS, '|')
    assert len({(r['source_id'], r['phase'], r['institution'], r['unit']) for r in observations}) == len(observations)
    assert all(row['entry'] in ('yes', 'no', 'unknown') for row in observations)
    source_ids = {row['source_id'] for row in observations}
    docs = {}
    with SOURCES.open(encoding='utf-8') as f:
        for line in f:
            doc = json.loads(line)
            if doc['source_id'] in source_ids:
                docs[doc['source_id']] = doc
    assert docs.keys() == source_ids

    evidence = [dict(**row, **find(docs[row['source_id']], row['anchor'])) for row in observations]
    schools = school_rows(observations)
    old = next(row for row in read(OLDER, '|') if row['source_id'] == FIFTEEN)
    anchor = old['anchor']
    total = int(old['n_lo'])
    assert total == int(old['n_hi']) and str(total) in anchor
    evidence.append(dict(source_id=FIFTEEN, phase='pre', institution='', unit='总数', entry='',
                         anchor=anchor, **find(docs[FIFTEEN], anchor)))

    scopes = [count_scope('math_pre_identified_institutions',
                          [row for row in schools if row['source_id'] == FIFTEEN],
                          '院校', '八校实际面试，三校明示未获机会。南航及三所未具名院校状态未知。', total)]
    for phase in ('summer', 'pre'):
        for rows, suffix, unit in [(observations, 'projects', '项目'), (schools, 'schools', '院校')]:
            selected = [r for r in rows if r['source_id'] == CROSSWALK and r['phase'] == phase]
            basis = '按原文具名清单。院校入口为至少一项获邀。' if suffix == 'schools' else '按原文具名清单。'
            scopes.append(count_scope(f'numerical_math_{phase}_{suffix}', selected, unit, basis))

    models = points()
    scores = [score_case(scope, models) for scope in scopes]
    sensitivity = []
    for scope in scopes:
        paired = models[scope['source_id'], scope['phase']]
        p, q = (float(paired[name]['p']) for name in ('profile', 'actions'))
        n = scope['application_lo']
        for k in range(scope['entry_lo'], scope['entry_hi'] + 1):
            sensitivity.append(dict(case=scope['case'], n=n, k=k, profile=p, actions=q,
                                    gain=loss(k, n, p) - loss(k, n, q)))

    out.mkdir(parents=True, exist_ok=False)
    for name, rows in [('scores', scores), ('sensitivity', sensitivity), ('schools', schools), ('evidence', evidence)]:
        write(out / f'{name}.csv', rows)
    inputs = (Path(__file__).resolve(), OBSERVATIONS, OLDER, PRED, SOURCES, Path(scope_replay),
              HERE.parent / 'denominator_followup/compare.py')
    manifest = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in inputs}
    (out / 'inputs.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
