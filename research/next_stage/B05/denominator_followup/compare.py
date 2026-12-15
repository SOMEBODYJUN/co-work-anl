"""Rescore one frozen research-action model contrast with source-qualified totals."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
STUDY = ROOT / 'research/B/20261213_quant_study/continuation/naming_selection/results'
PRED = ROOT / 'research/B/20261214_restarted/research_actions/fitted/predictions.csv'
SOURCES = ROOT / 'data/sources/articles.jsonl'
IN_SCOPE = HERE / 'scopes.psv'
FROZEN_SCOPE = STUDY / 'scoped_totals.csv'
NAMING = STUDY / 'naming_by_scope.csv'


def read(path, delimiter=','):
    with path.open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def write(path, rows):
    with path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def points():
    result = {}
    for row in read(PRED):
        if row['C'] == '1' and row['ctrl'] == 'usual' and row['name'] in ('profile', 'actions'):
            block = result.setdefault((row['sid'], row['phase']), {})
            assert row['name'] not in block
            block[row['name']] = row
    return result


def rescore(delta_at_zero, delta_at_one, lo, hi):
    endpoints = [delta_at_zero + (delta_at_one - delta_at_zero) * rate for rate in (lo, hi)]
    return min(endpoints), max(endpoints)


def run(out):
    models = points()
    new = read(IN_SCOPE, '|')
    sources = {row['source_id'] for row in new}
    evidence = {}
    with SOURCES.open(encoding='utf-8') as stream:
        for line in stream:
            doc = json.loads(line)
            if doc['source_id'] in sources:
                evidence[doc['source_id']] = doc
    existing = read(FROZEN_SCOPE)
    named = {row['bag']: row for row in read(NAMING)}
    results, admissions, anchors = [], [], []
    for row in existing + new:
        sid, phase = row['source_id'], row['phase']
        key = (sid, phase)
        case = row.get('case', row.get('bag'))
        has_model = key in models
        admissions.append(dict(source_id=sid, phase=phase, case=case,
                               model_pair_found=int(has_model),
                               counted_as_exact=int(row.get('tier') == 'exact' and has_model),
                               notes=row.get('qualification', row.get('interpretation'))))
        if 'case' in row:
            doc = evidence[sid]
            quote = row['anchor']
            assert doc['text'].count(quote) == 1
            start = doc['text'].index(quote)
            anchor_key = (sid, start)
            if anchor_key not in {(r['source_id'], r['start']) for r in anchors}:
                anchors.append(dict(source_id=sid, source_sha=doc['sha'], start=start,
                                    end=start+len(quote), quote=quote))
        if not has_model:
            continue
        ref, alt = (models[key][name] for name in ('profile', 'actions'))
        assert all(ref[k] == alt[k] for k in ('fold', 'group', 'panel', 'n', 'k'))
        p, q = float(ref['p']), float(alt['p'])
        low_delta, high_delta = math.log1p(-q) - math.log1p(-p), math.log(q)-math.log(p)
        threshold = -low_delta/(high_delta-low_delta) if p != q else ''
        legacy = int(ref['k'])/int(ref['n'])
        checks = rescore(low_delta, high_delta, legacy, legacy)
        assert abs(checks[0]-float(alt['gain'])) < 1e-9
        if 'bag' in row:
            n_lo, n_hi, k_lo, k_hi = (row[field] for field in ('N_lo', 'N_hi', 'K_lo', 'K_hi'))
        else:
            n_lo, n_hi, k_lo, k_hi = (row[field] for field in ('n_lo', 'n_hi', 'k_lo', 'k_hi'))
        lo = int(k_lo)/int(n_hi) if n_hi else 0  # infimum when unbounded
        hi = min(1, int(k_hi)/int(n_lo))
        scenarios = [('archive_projects', 'archive_project_unit', legacy, legacy, False)]
        if row.get('bag') in named:
            named_row = named[row['bag']]
            good, bad = int(named_row['named_yes']), int(named_row['named_no'])
            if good + bad:
                named_rate = good/(good+bad)
                scenarios.append(('named_within_report', row['unit'], named_rate, named_rate, False))
        scenarios.append(('reported_scope' if 'bag' in row else case, row['unit'], lo, hi, not n_hi))
        for target, unit, r_lo, r_hi, open_limit in scenarios:
            gain_min, gain_max = rescore(low_delta, high_delta, r_lo, r_hi)
            results.append(dict(source_id=sid, phase=phase, case=case, panel=ref['panel'], fold=ref['fold'],
                                scenario=target, unit=unit, p_profile=p, p_actions=q,
                                gain_positive_above_equal_rate=int(q > p), equal_rate=threshold,
                                rate_lo=r_lo, rate_hi=r_hi, rate_lo_is_infimum=int(open_limit),
                                gain_min=gain_min, gain_max=gain_max))
    write(out / 'scope_eligibility.csv', admissions)
    write(out / 'additional_evidence.csv', anchors)
    write(out / 'scores.csv', results)
    inputs = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in (IN_SCOPE, FROZEN_SCOPE, NAMING, SOURCES, PRED, Path(__file__).resolve())}
    (out / 'inputs.json').write_text(json.dumps(inputs, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    run(args.output)
