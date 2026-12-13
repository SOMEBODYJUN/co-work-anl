"""Recheck the locked retrieval order with supplemental labels and reading budgets."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import sys

import pandas as pd

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
ROOT = STUDY.parents[2]
sys.path[:0] = [str(STUDY / 'reporting' / 'retrieval'), str(STUDY / 'reporting')]
from study import (SCOPE, contrast, diagnostic_scores, rank_lists,
                   read, verify_inputs)

# Eight original reading orders remain fixed. Each can stop at any earlier prefix.
CHAR_BUDGETS = (20000, 35000, 50000, 65000, 80000, 100000)
HIT_TARGETS = (3, 6, 9, 12)


def additional_reviews():
    rows = list(csv.DictReader((HERE / 'review.psv').open(encoding='utf8'), delimiter='|'))
    ids = {r['doc_id'] for r in rows}
    legacy_ids = {r['doc_id'] for r in read(STUDY / 'reporting/retrieval/extra_ids.csv')}
    assert ids == legacy_ids and len(ids) == len(rows)
    with (ROOT / 'data/sources/articles.jsonl').open(encoding='utf8') as stream:
        bodies = {d['source_id']: d['text'] for d in map(json.loads, stream)
                  if d['source_id'] in ids}
    for row in rows:
        text = bodies[row['doc_id']]
        anchor = row['anchor']
        assert text.count(anchor) == 1, row['doc_id']
        row.update(chars=len(text), start=text.index(anchor),
                   text_sha256=hashlib.sha256(text.encode()).hexdigest())
    return {r['doc_id']: r for r in rows}


def summarize(scores, orders, reviews):
    lengths = scores['chars'].to_dict()
    prefixes = {}
    assignments = []
    for name, order in orders.items():
        count = 0
        prefixes[name] = [(0, [])]
        for i, doc in enumerate(order, 1):
            count += lengths[doc]
            prefixes[name].append((count, order[:i]))
            assignments.append(dict(model=name, position=i, doc_id=doc,
                                    family=scores.at[doc, 'family'],
                                    chars=lengths[doc], cumulative_chars=count,
                                    label=reviews[doc]['label']))
    by_budget, targets = [], []
    for scope in SCOPE:
        for name, prefix in prefixes.items():
            for unit, budgets in [('documents', range(1, 13)), ('characters', CHAR_BUDGETS)]:
                for budget in budgets:
                    def eligible(items):
                        return max((cost, ids) for cost, ids in items
                                   if (cost if unit == 'characters' else len(ids)) <= budget)

                    cost, ids = eligible(prefix)
                    _, meta = eligible(prefixes['metadata'])
                    _, task = eligible(prefixes['task_first'])
                    low, high = contrast(ids, [], reviews, scope)
                    mlo, mhi = contrast(ids, meta, reviews, scope)
                    tlo, thi = contrast(ids, task, reviews, scope)
                    by_budget.append(dict(model=name, endpoint=scope, budget_unit=unit,
                                          budget=budget, chars=cost, documents=len(ids),
                                          hits_low=low, hits_high=high,
                                          vs_metadata_low=mlo, vs_metadata_high=mhi,
                                          vs_task_low=tlo, vs_task_high=thi))
            evaluations = [(cost, *contrast(ids, [], reviews, scope)) for cost, ids in prefix]
            for goal in HIT_TARGETS:
                targets.append(dict(model=name, endpoint=scope, hits=goal, min_chars_possible=
                                    next((cost for cost, lo, hi in evaluations if hi >= goal), ''),
                                    min_chars_confirmed=
                                    next((cost for cost, lo, hi in evaluations if lo >= goal), '')))
    return by_budget, targets, assignments


def main(output):
    original = verify_inputs()
    extra = additional_reviews()
    assert not original.keys() & extra.keys()
    reviews = original | extra
    scores = diagnostic_scores()
    orders = rank_lists(scores)
    assert set().union(*orders.values()) == reviews.keys()
    by_budget, targets, assignments = summarize(scores, orders, reviews)
    output.mkdir(parents=True, exist_ok=False)
    for name, rows in [('budget', by_budget), ('minimum_chars', targets),
                       ('ranks', assignments), ('additional_evidence', extra.values())]:
        pd.DataFrame(rows).to_csv(output / f'{name}.csv', index=False)
    count = Counter(row['label'] for row in extra.values())
    (output / 'inputs.json').write_text(json.dumps(dict(
        frozen_base='0d1e9be9c9676df4e8b76636083d5ee92b47a944',
        extra_labels=dict(count), candidate_documents=len(scores),
        all_reviewed=len(reviews), review_sha256=hashlib.sha256(
            (HERE / 'review.psv').read_bytes()).hexdigest(),
        char_budgets=CHAR_BUDGETS, document_budget_max=12,
    ), indent=2) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
