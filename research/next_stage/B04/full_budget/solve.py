"""Solve the cohort-wide minimax verification problem at any rank budget."""

import argparse
from collections import Counter, defaultdict
from functools import cache
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
B04 = HERE.parent
sys.path.insert(0, str(B04 / 'evidence_budget'))
import rank_budget
from rank_budget import RANKS, group_policy, read_csv, write_csv

FIXED = B04 / 'evidence_budget/rules/cohort_curve.csv'
FIRST = B04 / 'adaptive_budget/results/cohort.csv'


class Decisions:
    def __init__(self):
        self.nodes = [(0, ())]
        self.ids = {self.nodes[0]: 0}

    def group(self, sequence, seats):
        initial, blocks, bounds, questions, _ = group_policy(sequence, seats)

        @cache
        def build(state):
            low, high = bounds(state)
            if low == high:
                return 0
            choices = {tuple(sorted(map(build, answers))) for _, answers in questions(state)}
            node = (high - low, tuple(sorted(choices)))
            if node not in self.ids:
                self.ids[node] = len(self.nodes)
                self.nodes.append(node)
            return self.ids[node]

        return build(initial), sum(map(len, blocks))

    def solve(self, groups, limit):
        # Cohort widths add because no answer restricts a different group's
        # possible assignments. A group with known gain can be removed.
        @cache
        def loss(state, remaining):
            if remaining == 0 or not state:
                return sum(self.nodes[node][0] for node in state)

            def replace(index, answer):
                other = state[:index] + state[index + 1:]
                return tuple(sorted((*other, answer))) if answer else other

            candidates = []
            for i, node in enumerate(state):
                if i and state[i - 1] == node:
                    continue
                for lower, upper in self.nodes[node][1]:
                    candidates.append(max(loss(replace(i, lower), remaining - 1),
                                          loss(replace(i, upper), remaining - 1)))
            return min(candidates)

        start = tuple(sorted(group for group in groups if group))
        curve = [loss(start, budget) for budget in range(limit + 1)]
        return curve, loss.cache_info().currsize


def run(out):
    original = {(row['cohort'], int(row['budget'])): int(row['worst_width'])
                for row in read_csv(FIXED)}
    one_step = {(row['cohort'], int(row['budget'])): int(row['width_with_reallocation'])
                for row in read_csv(FIRST)}
    algorithms = defaultdict(Decisions)
    groups = defaultdict(list)
    valid = Counter()
    for row in read_csv(RANKS):
        if row['omitted']:
            continue
        cohort = row['key']
        valid[cohort] += 1
        node, size = algorithms[cohort].group(row['sequence'], int(row['listed']))
        if node:
            groups[cohort].append((node, size))

    rows, sizes = [], []
    for cohort, algorithm in sorted(algorithms.items()):
        active = groups[cohort]
        limit = sum(size for _, size in active)
        curve, states = algorithm.solve([node for node, _ in active], limit)
        assert curve[-1] == 0 and all(a >= b for a, b in zip(curve, curve[1:]))
        sizes.append(dict(cohort=cohort, groups=valid[cohort], variable_groups=len(active),
                          decision_nodes=len(algorithm.nodes), solved_states=states))
        for budget, width in enumerate(curve):
            key = (cohort, budget)
            fixed, first = original[key], one_step[key]
            assert width <= first <= fixed, (key, width, first, fixed)
            rows.append(dict(cohort=cohort, budget=budget, fixed_width=fixed,
                             one_reallocation_width=first, fully_adaptive_width=width,
                             reduction_vs_fixed=fixed - width))
    assert len(rows) == len(original) == len(one_step)
    out.mkdir(parents=True, exist_ok=False)
    write_csv(out / 'cohort.csv', rows)
    write_csv(out / 'search_size.csv', sizes)
    files = (Path(__file__).resolve(), Path(rank_budget.__file__), B04 / 'replay.py', RANKS, FIXED, FIRST)
    manifest = {str(f.relative_to(B04.parents[2])): hashlib.sha256(f.read_bytes()).hexdigest()
                for f in files}
    (out / 'inputs.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
