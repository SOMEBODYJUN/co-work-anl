"""Rank original evidence questions using the saved shared B9 time bounds."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXTENSION = HERE.parent / 'extension'
sys.path.insert(0, str(EXTENSION))
from shared import (FRAME, ROOT, data, evidence, export, gain_table,
                    optimize, read, review_orders, rules)

BASE = EXTENSION / 'results/people.csv'
BOUNDS = EXTENSION / 'results/bounds.csv'


def conditional_bounds(values, states, valid, eligible, target, event, before):
    restricted = eligible.copy()
    restricted[:, target] &= (((states >> event) & 1) == before)
    bounds = []
    for sign in (-1, 1):
        solution, _ = optimize(values, sign, valid, restricted)
        bound, masks = solution[-1]
        if masks is None:
            raise ValueError('screened relationship unexpectedly has an infeasible answer')
        assert all(restricted[mask, i] and valid[mask] for i, mask in enumerate(masks))
        assert all(a & b == a for a, b in zip(sorted(masks), sorted(masks)[1:]))
        assert abs(bound - values[masks, np.arange(len(masks))].mean()) < 1e-12
        bounds.append(bound)
    return bounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    groups, predictions, scales, updates = data()
    extra, _ = evidence()
    inherited, _ = review_orders(read(FRAME))
    people = {r['person']: (float(r['shared_min']), float(r['shared_max']))
              for r in read(BASE) if (r['mode'], r['split']) == ('context', 'joint')}
    lo, hi = np.mean(list(people.values()), axis=0)
    n = len(people)
    assert np.allclose(sorted(float(r['common']) for r in read(BOUNDS)
                              if r['mode'] == 'context'), [lo, hi], atol=1e-12)
    rows, screened = [], 0
    for person, links in groups.items():
        person_low, person_high = people[person]
        if person_high - person_low < 1e-12:
            continue
        events, targets, tables, _ = gain_table(links, predictions, scales, updates)
        values = tables['joint']
        states = np.arange(len(values))
        valid, eligible, _, _ = rules(events, targets, extra, inherited, True, False)
        possible = eligible & valid[:, None]
        screen = []
        for target_i in range(len(targets)):
            unconditioned = np.ptp(values[possible[:, target_i], target_i])
            if unconditioned < 1e-12:
                continue
            for event_i in range(len(events)):
                status = (states >> event_i) & 1
                partitions = [values[possible[:, target_i] & (status == a), target_i]
                              for a in (0, 1)]
                if all(len(p) for p in partitions):
                    shrink = [max(0., unconditioned - np.ptp(p)) for p in partitions]
                    screen.append((max(shrink), min(shrink), target_i, event_i))
        screened += len(screen)
        by_pair = {(r['target_event_id'], r['consumed_summer_event_id']): r for r in links}
        # Within each person use a cheap one-target calculation to choose at most two
        # questions. Both exact answers below keep every other target and shared order.
        for proxy, _, j, i in sorted(screen, key=lambda x: (-x[0], -x[1], x[2], x[3]))[:2]:
            early, late = (conditional_bounds(values, states, valid, eligible, j, i, a)
                           for a in (True, False))
            assert abs(min(early[0], late[0]) - person_low) < 1e-12
            assert abs(max(early[1], late[1]) - person_high) < 1e-12
            record = dict(by_pair[targets[j], events[i]])
            for label, (a, b) in [('known', early), ('not_yet_known', late)]:
                record[label + '_low'] = lo + (a - person_low) / n
                record[label + '_high'] = hi + (b - person_high) / n
                record[label + '_width_reduction'] = max(0., (person_high - person_low - b + a) / n)
            reductions = [record[k] for k in ('known_width_reduction', 'not_yet_known_width_reduction')]
            record.update(worst_width_reduction=min(reductions), best_width_reduction=max(reductions),
                          one_target_screen=proxy, person_interval_width=person_high - person_low)
            rows.append(record)
    rows.sort(key=lambda r: (-round(r['worst_width_reduction'], 12),
                             -round(r['best_width_reduction'], 12),
                             r['target_event_id'], r['consumed_summer_event_id']))
    export(out / 'questions.csv', [dict(rank=i, **r) for i, r in enumerate(rows, 1)])
    paths = [ROOT / p for p in json.loads((EXTENSION / 'results/run.json').read_text())['inputs']]
    paths.extend([BASE, BOUNDS, EXTENSION / 'results/run.json', Path(__file__)])
    meta = dict(baseline_low=lo, baseline_high=hi, rows_with_two_screened_answers=screened,
                exact_questions=len(rows), persons=len(people),
                max_best_case=max(r['best_width_reduction'] for r in rows),
                max_worst_case=max(r['worst_width_reduction'] for r in rows),
                inputs={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in paths})
    (out / 'question_run.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
