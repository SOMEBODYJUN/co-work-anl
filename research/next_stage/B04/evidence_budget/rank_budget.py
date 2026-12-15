"""Compute worst remaining cutoff ambiguity under a budget of rank-level queries."""
import argparse
import itertools
import re
from functools import cache
from pathlib import Path

from sys import path

HERE = Path(__file__).resolve().parent
path.insert(0, str(HERE.parent))
from replay import OLD_BOUNDS, RANKS, cutoff, read_csv, write_csv


def group_policy(sequence, seats):
    # Consecutive unknowns with the same reason code are interchangeable for
    # the published-seat matching count and the collective G constraint.
    blocks = [tuple(range(match.start() + 1, match.end() + 1))
              for match in re.finditer(r'G+|U+|\?+', sequence)]
    collective = tuple(sequence[block[0] - 1] == 'G' for block in blocks)
    removed = {i for i, ch in enumerate(sequence, 1) if ch in 'ECAH'}
    other = {i for i, ch in enumerate(sequence, 1) if ch in 'CAH'}
    nominees = {i for i, ch in enumerate(sequence, 1) if ch == 'R'}
    baseline = len(nominees.intersection(cutoff(sequence, seats, other)))

    def gain(counts):
        skipped = set(itertools.chain.from_iterable(block[:count] for block, count in zip(blocks, counts)))
        return len(nominees.intersection(cutoff(sequence, seats, removed | skipped))) - baseline

    @cache
    def bounds(state):
        yes = tuple(pair[0] for pair in state)
        max_yes = tuple(len(block) - pair[1] for pair, block in zip(state, blocks))
        high = gain(max_yes)
        if not any(collective) or any(flag and count for flag, count in zip(collective, yes)):
            return gain(yes), high
        eligible = [i for i, flag in enumerate(collective) if flag and max_yes[i]]
        if not eligible:
            return None
        low = min(gain(tuple(count + (i == j) for i, count in enumerate(yes))) for j in eligible)
        return low, high

    def questions(state):
        for i, (block, (yes, no)) in enumerate(zip(blocks, state)):
            if yes + no == len(block):
                continue
            answers = (state[:i] + (pair,) + state[i + 1:] for pair in ((yes + 1, no), (yes, no + 1)))
            viable = tuple(answer for answer in answers if bounds(answer) is not None)
            if len(viable) == 2:
                yield i, viable

    @cache
    def residual(state, budget):
        low, high = bounds(state)
        if budget == 0 or low == high:
            return high - low
        return min(max(residual(answer, budget - 1) for answer in branches)
                   for _, branches in questions(state))

    initial = tuple((0, 0) for _ in blocks)
    return initial, blocks, bounds, questions, residual


def study(out):
    prior = {(row['key'], row['first']): (int(row['E_gain_min']), int(row['E_gain_max']))
             for row in read_csv(OLD_BOUNDS)}
    upper_rows = read_csv(HERE.parent / 'results/rules/queries.csv')
    prior_queries = {(row['cohort'], row['first'], int(row['position'])): (
        (int(row['yes_min']), int(row['yes_max'])), (int(row['no_min']), int(row['no_max'])))
        for row in upper_rows}
    local_rows, budget_rows, by_cohort = [], [], {}
    for row in read_csv(RANKS):
        if row['omitted']:
            continue
        cohort, first, last = (row[key] for key in ('key', 'first', 'last'))
        initial, blocks, bounds, questions, residual = group_policy(row['sequence'], int(row['listed']))
        low, high = bounds(initial)
        assert (low, high) == prior[cohort, first]
        if low == high:
            continue
        for i, branches in questions(initial):
            for rank in blocks[i]:
                assert tuple(map(bounds, branches)) == prior_queries[cohort, first, rank]
        size = sum(map(len, blocks))
        curve = [residual(initial, budget) for budget in range(size + 1)]
        assert curve[-1] == 0
        assert all(next_width <= width for width, next_width in itertools.pairwise(curve))
        by_cohort.setdefault(cohort, []).append((first, curve))
        identity = dict(cohort=cohort, first=first, last=last)
        for budget, width in enumerate(curve):
            ranks = [rank for i, branches in questions(initial)
                     if budget and max(residual(branch, budget - 1) for branch in branches) == width
                     for rank in blocks[i]]
            local_rows.append(dict(**identity, budget=budget, worst_width=width,
                                   optimal_first_ranks=' '.join(map(str, ranks))))

    # Allocate a rank-query budget across groups in advance. Within each group
    # the next question can depend on previous answers. Zip costs with saved
    # curves instead of assuming that single-rank reductions add up.
    for cohort in sorted({key for key, _ in prior}):
        groups = by_cohort.get(cohort, [])
        total = sum(len(curve) - 1 for _, curve in groups)
        best = {0: (0, ())}
        for first, curve in groups:
            combined = {}
            for budget, (past, allocation) in best.items():
                for cost, width in enumerate(curve):
                    new_allocation = allocation + ((first, cost),) if cost else allocation
                    proposal = past + width, new_allocation
                    capacity = budget + cost
                    combined[capacity] = min(proposal, combined.get(capacity, proposal))
            best = combined
        for budget in range(total + 1):
            width, allocation = best[budget]
            budget_rows.append(dict(cohort=cohort, budget=budget, worst_width=width,
                                    allocation=' '.join(f'{first}:{cost}' for first, cost in allocation)))
    write_csv(out / 'group_curve.csv', local_rows)
    write_csv(out / 'cohort_curve.csv', budget_rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    out = parser.parse_args().output
    out.mkdir(parents=True, exist_ok=False)
    study(out)


if __name__ == '__main__':
    main()
