"""Compare seat-gain bounds after rank checks and de-identified count responses."""

import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
B04 = HERE.parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(B04 / 'evidence_budget'))
from rank_budget import RANKS, group_policy, read_csv, write_csv

RANK_POLICY = B04 / 'full_budget/results/cohort.csv'
SOURCES = RANKS.with_name('public_sha.csv')


def worlds(blocks, bounds):
    sizes = tuple(map(len, blocks))
    for counts in product(*(range(size + 1) for size in sizes)):
        end = tuple((count, size - count) for count, size in zip(counts, sizes, strict=True))
        gain = bounds(end)
        if gain is not None:
            assert gain[0] == gain[1]
            yield counts, gain[0]


def intervals(answers):
    gains = defaultdict(set)
    for answer, gain in answers:
        gains[answer].add(gain)
    return {answer: (min(values), max(values)) for answer, values in sorted(gains.items())}


def width(ranges):
    return max(high - low for low, high in ranges.values())


def best_one_count(blocks, possible):
    # Ranks within one block are interchangeable. For a selected subset of
    # t ranks in a block of size n, x exclusions imply y in [max(0,x-n+t), min(t,x)].
    sizes = tuple(map(len, blocks))
    best = None
    for selected in product(*(range(size + 1) for size in sizes)):
        count = sum(selected)
        if count == 0:
            continue
        ranks = tuple(rank for block, size in zip(blocks, selected, strict=True) for rank in block[:size])
        answers = []
        for counts, gain in possible:
            limits = [(max(0, x - n + t), min(t, x))
                      for x, n, t in zip(counts, sizes, selected, strict=True)]
            lower, upper = map(sum, zip(*limits, strict=True))
            answers.extend((y, gain) for y in range(lower, upper + 1))
        candidate = width(intervals(answers)), count, ranks
        if best is None or candidate < best:
            best = candidate
    return best


def inspect_group(row, source):
    initial, blocks, bounds, _, _ = group_policy(row['sequence'], int(row['listed']))
    low, high = bounds(initial)
    if low == high:
        return None

    key = dict(cohort=row['key'], first=row['first'], last=row['last'])
    ranks = sum(blocks, ())
    possible = list(worlds(blocks, bounds))
    total = intervals((sum(counts), gain) for counts, gain in possible)
    total_width = width(total)
    best_width, _, best_ranks = best_one_count(blocks, possible)
    assert best_width <= total_width

    profiles = [('group_total', (ranks,), total)]
    if total_width:
        for cut in range(1, len(blocks)):
            bands = sum(blocks[:cut], ()), sum(blocks[cut:], ())
            split = intervals(((sum(counts[:cut]), sum(counts[cut:])), gain)
                              for counts, gain in possible)
            if not width(split):
                profiles.append(('two_rank_bands', bands, split))
                break
        else:
            raise ValueError(f'No two-band answer determines gain for {key}')

    fmt = lambda values: ' '.join(map(str, values))
    row = dict(**key, unknown_ranks=fmt(ranks), gain_min=low, gain_max=high,
               baseline_width=high - low, total_width=total_width,
               best_one_count_width=best_width, best_one_count_ranks=fmt(best_ranks),
               exact_answer_fields=len(profiles[-1][1]), source_url=source['url'],
               source_sha256=source['sha256'])
    responses = []
    for question, bands, ranges in profiles:
        for answer, (left, right) in ranges.items():
            responses.append(dict(**key, question=question, ranks=' | '.join(map(fmt, bands)),
                                  counts=fmt(answer) if isinstance(answer, tuple) else answer,
                                  gain_min=left, gain_max=right))
    return row, responses


def allocate(curves):
    # Count fields are allocated to groups in advance. Independently feasible
    # group responses can attain their worst widths at the same time.
    best = {0: 0}
    for curve in curves:
        updated = {}
        for prior_fields, prior_width in best.items():
            for fields, group_width in enumerate(curve):
                total_fields, total_width = prior_fields + fields, prior_width + group_width
                updated[total_fields] = min(updated.get(total_fields, total_width), total_width)
        best = updated
    return best


def run(out):
    sources = {row['key']: row for row in read_csv(SOURCES)}
    rank_widths = defaultdict(dict)
    for row in read_csv(RANK_POLICY):
        rank_widths[row['cohort']][int(row['budget'])] = int(row['fully_adaptive_width'])

    groups, responses = [], []
    for row in read_csv(RANKS):
        if row['omitted']:
            continue
        result = inspect_group(row, sources[row['key']])
        if result is not None:
            group, group_responses = result
            groups.append(group)
            responses.extend(group_responses)

    cohorts, budgets = [], []
    for cohort, rank_curve in sorted(rank_widths.items()):
        active = [row for row in groups if row['cohort'] == cohort]
        totals = allocate([(g['baseline_width'], g['total_width']) for g in active])
        targeted = allocate([(g['baseline_width'], g['best_one_count_width'], 0)
                             if g['exact_answer_fields'] == 2 else (g['baseline_width'], 0)
                             for g in active])
        assert totals[0] == targeted[0] == rank_curve[0]
        assert max(totals) == len(active)
        assert targeted[max(targeted)] == 0

        cohorts.append(dict(cohort=cohort, variable_groups=len(active), initial_width=rank_curve[0],
                            rank_answers_to_identify=min(n for n, w in rank_curve.items() if w == 0),
                            group_totals_only_width=totals[max(totals)],
                            count_fields_to_identify=max(targeted), group_forms_to_identify=len(active)))
        for budget, rank_width in rank_curve.items():
            budgets.append(dict(cohort=cohort, budget=budget, individual_rank_width=rank_width,
                                whole_group_count_width=totals[min(budget, max(totals))],
                                targeted_count_width=targeted[min(budget, max(targeted))]))

    out.mkdir(parents=True, exist_ok=False)
    for name, rows in [('cohort', cohorts), ('budget', budgets), ('groups', groups), ('responses', responses)]:
        write_csv(out / f'{name}.csv', rows)
    inputs = [Path(__file__).resolve(), RANKS, SOURCES, Path(group_policy.__code__.co_filename),
              B04 / 'replay.py', RANK_POLICY]
    manifest = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in inputs}
    (out / 'inputs.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
