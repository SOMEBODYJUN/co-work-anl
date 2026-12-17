#!/usr/bin/env python3
"""Apply the documented G01_B decisions and use the frozen B03 scorer."""
import argparse
from collections import defaultdict
import csv
import subprocess
import sys
from pathlib import Path

from check_second import HERE, ROOT, rows, write_rows


DECISIONS = HERE / 'adjudication_20261217'
SCORER = ROOT / 'research/next_stage/B03/gate_joint/run.py'


def psv(path, data):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, list(data[0]), delimiter='|', lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


def build(target):
    origin = HERE / 'primary/input'
    target.mkdir(parents=True, exist_ok=False)
    observations = rows(origin / 'observations.psv', '|')
    evidence = rows(origin / 'evidence.psv', '|')
    observations_by_id = {r['gate']: r for r in observations}
    adjustments = rows(DECISIONS / 'changes.csv')
    for change in adjustments:
        gate, field = change['gate'], change['field']
        row = observations_by_id[gate]
        assert row[field] == change['primary'], (gate, field)
        row[field] = change['adjudicated']
        row['notes'] = row['notes'].rstrip('。') + '。复核：' + change['reason']
        role = change['move_outcome_evidence_to']
        if role:
            assert field == 'outcome' and change['adjudicated'] == '?'
            matches = [e for e in evidence if e['gate'] == gate and e['role'] == 'outcome']
            assert matches, gate
            for anchor in matches:
                anchor['role'] = role
    new_evidence = rows(DECISIONS / 'added_anchors.psv', '|')
    assert all(row['gate'] in observations_by_id for row in new_evidence)
    psv(target / 'observations.psv', observations)
    psv(target / 'evidence.psv', evidence + new_evidence)
    for filename in ('profiles.psv', 'shared_sessions.psv'):
        (target / filename).write_bytes((origin / filename).read_bytes())


def replay(output, inputs):
    subprocess.run([sys.executable, '-B', str(SCORER), str(output), '--heldout', str(inputs)],
                   cwd=ROOT, check=True)


def make_summary(destination):
    sys.path.insert(0, str(SCORER.parent))
    import run as scorer

    all_rows, _, _ = scorer.collect(destination / 'input')
    baseline, _, _ = scorer.collect(HERE / 'primary/input')
    scopes = {r['gate']: r for r in rows(HERE / 'primary/scope.csv')}
    source_flags = {r['source_id']: r for r in rows(HERE / 'comparison_20261217/source_exposure.csv')}

    def select(gates, predicate):
        return [r for r in gates if r['cohort'] == 'development' or predicate(r)]

    def own(gate):
        return scopes[gate['gate']]['who'] == 'self'

    def direct_prompt(gates):
        # QP21b is a project-triggered fundamentals question. Strictly remove that class.
        return [dict(r, tasks='X') if r['gate'] == 'QP21b' else r for r in gates]

    scenarios = {
        'primary': baseline,
        'adjudicated_all': all_rows,
        'adjudicated_self': select(all_rows, own),
        'adjudicated_self_direct_work_details': direct_prompt(select(all_rows, own)),
        'adjudicated_original_fresh_self': select(all_rows, lambda r: scopes[r['gate']]['fresh_family_and_self'] == '1'),
        'adjudicated_self_no_checked_flags': select(all_rows, lambda r: own(r) and
                                                  source_flags[r['source_id']]['no_flag_in_checked_tables'] == '1'),
    }
    summaries = []
    for name, gates in scenarios.items():
        heldout = [r for r in gates if r['cohort'] == 'heldout']
        for strict in (True, False):
            _, comparisons, _ = scorer.prep(gates, strict)
            kept = [r for r in heldout if scorer.eligible(r) and (not strict or r['link'] == 'exact')]
            cases = {r['policy']: r for r in comparisons if r['cohort'] == 'heldout'}
            pairs = [r for r in scorer.pairs(gates) if r['cohort'] == 'heldout'
                     and (not strict or r['pair_link'] == 'exact')]
            base, method = cases['base'], cases['method']
            summaries.append(dict(scenario=name, linkage='exact' if strict else 'supported',
                                  observation_rows=len(heldout), typed_gates=len(kept),
                                  typed_sessions=len({r['session'] for r in kept}),
                                  typed_families=len({r['family'] for r in kept}),
                                  typed_with_gate_result=sum(r['outcome'] != '?' for r in kept),
                                  pairs=len(pairs), pairs_both_typed=sum(r['both_typed'] for r in pairs),
                                  typed_gate_ids=';'.join(r['gate'] for r in kept),
                                  OC=base['observed'], OM=method['observed'],
                                  OM_minus_OC=method['difference'], lower=method['difference_min'],
                                  upper=method['difference_max'], route_supported=cases['route']['route_supported']))
    write_rows(destination / 'scope_scores.csv', summaries)

    # The official scorer averages typed tasks only. Include linked unknowns in a
    # declared sensitivity bound, without assigning them an observed score.
    bounds = []
    for name in ('adjudicated_all', 'adjudicated_self'):
        linked = [r for r in scenarios[name] if r['cohort'] == 'heldout'
                  and r['link'] in {'exact', 'context'} and (scorer.eligible(r) or r['tasks'] == '?')]

        def differences(row):
            return [len({'O', 'M'} & possible) - len({'O', 'C'} & possible)
                    for possible in scorer.possible(row)]

        bounds.append(dict(scenario=name, linked_gates=len(linked),
                           linked_families=len({r['family'] for r in linked}),
                           conditional_unknown=';'.join(r['gate'] for r in linked if r['tasks'] == '?'),
                           lower=scorer.family_mean(linked, lambda r: min(differences(r))),
                           upper=scorer.family_mean(linked, lambda r: max(differences(r)))))
    write_rows(destination / 'unknown_link_bounds.csv', bounds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('new_output', type=Path)
    args = parser.parse_args()
    output = args.new_output.resolve()
    if not output.is_relative_to(ROOT):
        parser.error('new input must be under repository root for the frozen scorer')
    output.mkdir(parents=True, exist_ok=False)
    build(output / 'input')
    replay(output / 'results', output / 'input')
    make_summary(output)


if __name__ == '__main__':
    main()
