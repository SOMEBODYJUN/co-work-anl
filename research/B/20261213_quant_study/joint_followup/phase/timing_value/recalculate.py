"""Apply the measured calendar scenarios to the fixed shared B9 model."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sqlite3
from pathlib import Path

import numpy as np

from prioritize import BASE, BOUNDS, EXTENSION, HERE
from shared import (DB, EVENTS, FRAME, OOF, ROOT, data, evidence, export, gain_table,
                    optimize, read, review_orders, rules)


def check_reading():
    reviews = read(HERE / 'review.psv', '|')
    with EVENTS.open(encoding='utf-8-sig', newline='') as handle:
        events = {r['event_id']: r for r in csv.DictReader(handle)}
    frame = {(r['consumed_summer_event_id'], r['target_event_id']) for r in read(FRAME)}
    scored = {r['event_id'] for r in read(OOF) if r['model'] == 'hier_full_library'}
    anchors = []
    with sqlite3.connect(DB.as_uri() + '?mode=ro&immutable=1', uri=True) as conn:
        for index, r in enumerate(reviews, 1):
            early, target = r['earlier_event'], r['target_event']
            assert events[early]['doc_id'] == events[target]['doc_id'] == r['source_id']
            assert events[early]['person_id'] == events[target]['person_id']
            is_scored_pair = (early, target) in frame
            if r['assessment'] == 'direct_unscored':
                assert not is_scored_pair and target not in scored
                assert events[early]['phase'] == events[target]['phase'] == 'pre'
            else:
                assert is_scored_pair
            body, sha = conn.execute('select text, sha from source_documents where source_id=?',
                                     (r['source_id'],)).fetchone()
            for field in ('earlier_excerpt', 'target_excerpt'):
                excerpt = r[field]
                assert body.count(excerpt) == 1, (r['source_id'], field)
                start = body.index(excerpt)
                anchors.append(dict(review=index, source_id=r['source_id'], source_sha=sha,
                                    text_sha=hashlib.sha256(body.encode()).hexdigest(), field=field,
                                    start=start, end=start + len(excerpt), excerpt=excerpt,
                                    scored_pair=int(is_scored_pair)))
    return reviews, anchors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    observed, locations = check_reading()
    export(out / 'review_anchors.csv', locations)
    groups, predictions, scales, updates = data()
    constraints, _ = evidence()
    inherited, _ = review_orders(read(FRAME))
    people = {r['person']: (float(r['shared_min']), float(r['shared_max']))
              for r in read(BASE) if (r['mode'], r['split']) == ('context', 'joint')}
    cases = {r['assessment']: (r['earlier_event'], r['target_event']) for r in observed
             if r['assessment'] in {'filing_window_before', 'public_only_after'}}
    branches = {'whu_regular_window': {'filing_window_before': 1},
                'fudan_public_date_only': {'public_only_after': 0},
                'both_calendar_assumptions': {'filing_window_before': 1, 'public_only_after': 0}}
    outputs, changed = [], []
    for name, branch in branches.items():
        scores = people.copy()
        applied = set()
        for person, links in groups.items():
            lookup = {(r['consumed_summer_event_id'], r['target_event_id']) for r in links}
            matched = [(a, cases[a], b) for a, b in branch.items() if cases[a] in lookup]
            if not matched:
                continue
            events, targets, tables, _ = gain_table(links, predictions, scales, updates)
            values = tables['joint']
            valid, eligible, _, _ = rules(events, targets, constraints, inherited, True, False)
            states = np.arange(len(values))
            for tag, (earlier, target), before in matched:
                eligible[:, targets.index(target)] &= (((states >> events.index(earlier)) & 1) == before)
                applied.add(tag)
            bounds = []
            for sign in (-1, 1):
                solution, _ = optimize(values, sign, valid, eligible)
                value, masks = solution[-1]
                assert masks and all(valid[m] and eligible[m, i] for i, m in enumerate(masks))
                chain = sorted(set(masks))
                assert all(a & b == a for a, b in zip(chain, chain[1:]))
                bounds.append(value)
            assert people[person][0] <= bounds[0] + 1e-12 <= bounds[1] + 1e-12
            assert bounds[1] <= people[person][1] + 1e-12
            scores[person] = bounds
            changed.append(dict(scenario=name, person=person, low=bounds[0], high=bounds[1],
                                original_low=people[person][0], original_high=people[person][1]))
        assert applied == set(branch)
        low, high = np.mean(list(scores.values()), axis=0)
        outputs.append(dict(scenario=name, persons=len(people), pairs=len(applied), low=low, high=high))
    low, high = np.mean(list(people.values()), axis=0)
    outputs.insert(0, dict(scenario='existing_context', persons=len(people), pairs=0, low=low, high=high))
    export(out / 'calendar_bounds.csv', outputs)
    export(out / 'calendar_changes.csv', changed)
    paths = [Path(__file__), HERE / 'review.psv', HERE / 'calendar.psv', DB, EVENTS,
             BASE, BOUNDS, FRAME, OOF, EXTENSION / 'results/run.json']
    meta = dict(reviewed_pairs=len(observed), located_excerpts=len(locations),
                before_evidence_in_old_pair=0, direct_order_outside_old_frame=1,
                inputs={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in paths})
    (out / 'calendar_run.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
