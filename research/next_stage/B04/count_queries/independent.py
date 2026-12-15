"""Run from the repo root. Uses only the frozen inputs and old B04 bounds."""
import csv
import hashlib
from collections import defaultdict
from itertools import combinations
from pathlib import Path

F = Path('research/B/20261213_quant_study/final_conditions')
B = Path('research/next_stage/B04')


def read(path, sep=','):
    with path.open(encoding='utf-8-sig', newline='') as csvfile:
        return list(csv.DictReader(csvfile, delimiter=sep))


def tag(r):
    return r['key'], int(r['first'])


def values(row, fields):
    return tuple(int(row[field]) for field in fields.split())


def check_reasons(groups):
    # Locate the reported reason via the publication row BEFORE mapping to rank.
    observed = {}
    for a in read(F/'reasons.psv', '|'):
        if (a['key'], a['row']) in {('km22','53'), ('km22','186')}:
            # Both fall in omitted groups (rank collision and mixed track).
            continue
        owner, = [k for k, r in groups.items()
                  if k[0] == a['key'] and k[1] <= int(a['row']) <= int(r['last'])]
        bounds = list(map(int, a['gap_rank'].split('-')))
        for rank in range(bounds[0], bounds[-1]+1):
            assert observed.setdefault((owner, rank), a['reason']) == a['reason']
    encoded = {(k, rank): mark for k, r in groups.items()
               for rank, mark in enumerate(r['sequence'], 1) if mark not in 'R?'}
    assert encoded == observed


def evaluate(row):
    seq, capacity = row['sequence'], int(row['listed'])
    assert len(seq) and seq.count('R') == capacity
    assert set(seq) <= set('RECAHG?U')
    queue = [i for i, c in enumerate(seq, 1) if c not in 'CAH']
    gaps = [i for i in queue if seq[i-1] in 'G?U']
    collective = {i for i in gaps if seq[i-1] == 'G'}
    assert not collective or len(collective) == max(collective) - min(collective) + 1
    known = {i for i in queue if seq[i-1] == 'E'}

    def hits(skipped):
        remaining = [i for i in queue if i not in skipped]
        return sum(seq[i-1] == 'R' for i in remaining[:capacity])

    base = hits(set())
    tables = defaultdict(set)
    witnesses = {}
    essential = set()
    worlds = 0
    top = hits(known.union(gaps))
    for count in range(len(gaps)+1):
        for subset in combinations(gaps, count):
            if collective and collective.isdisjoint(subset):
                continue
            worlds += 1
            actual = hits(known.union(subset))
            gain = actual - base
            tables[count].add(gain)
            if count == len(gaps)-1 and actual != top:
                essential.update(set(gaps) - set(subset))
            if len(gaps) <= 3:
                witnesses[subset] = gain
    return gaps, base, tables, witnesses, essential, worlds


def main():
    for path, digest in [
        ('inputs/rank_inputs.csv', 'a5d1fd0b40af41513857c04328d7de16343cb56de460455b8e93b78cec74faf0'),
        ('reasons.psv', '7bea32b4f49439de65409151ccd3780f5c2b5b7db06b5f03e1414389e15afb78'),
        ('results/rank_groups.csv', 'a7aa54900547e974fddb4e4fd0147b94ab2d7a89864f46f3f83ac17320729ba8'),
    ]:
        assert hashlib.sha256((F/path).read_bytes()).hexdigest() == digest
    groups = {tag(r): r for r in read(F/'inputs/rank_inputs.csv') if not r['omitted']}
    old = {tag(r): r for r in read(F/'results/rank_groups.csv')}
    assert len(groups) == 313 and groups.keys() == old.keys()
    check_reasons(groups)
    totals = defaultdict(lambda: {(0,0)})
    summary = defaultdict(lambda: [0]*7)
    ambiguous = {}
    worlds = 0
    for key, row in groups.items():
        cohort, first = key
        gaps, base, table, witnesses, essential, n = evaluate(row)
        worlds += n
        support = {(count, gain) for count in table for gain in table[count]}
        low = min(g for _, g in support)
        high = max(g for _, g in support)
        assert values(old[key], 'other E_gain_min E_gain_max') == (base, low, high)
        totals[cohort] = {(t+c, v+g) for t,v in totals[cohort] for c,g in support}
        if not gaps:
            assert low == high
            continue
        assert low < high and essential == set(gaps)
        split = {c: sorted(gs) for c, gs in table.items() if len(gs) != 1}
        width = max(max(gs)-min(gs) for gs in table.values())
        print(cohort, first, 'gaps', gaps, 'gain bounds', low, high, 'ambiguous counts', split)
        if split:
            ambiguous[key] = split
            print('  removals -> gain', witnesses)
            partitions = []
            for isolated in gaps:
                by_bin = defaultdict(set)
                for subset, gain in witnesses.items():
                    by_bin[(len(subset), isolated in subset)].add(gain)
                if all(len(s) == 1 for s in by_bin.values()):
                    partitions.append(isolated)
            assert partitions == [9]
            for subset, gain in witnesses.items():
                assert gain == bool({2, 5}.intersection(subset)) + (len(subset) == 3)
        else:
            # Separate hypothesis check, no shortcut in the direct enumeration.
            assert all(gain == (count == len(gaps)) for count, gain in support)
        data = [1, len(gaps), n, len(table), len(split), width, 1+int(bool(split))]
        summary[cohort] = [a+b for a,b in zip(summary[cohort], data)]
    assert worlds == 262688
    assert ambiguous == {('km22',11): {1: [0,1]}}
    print('groups, sum of within-group feasible assignments', len(groups), worlds)
    print('variable groups, ranks, worlds, count answers, ambiguous answers, worst residual, count cells for exact gain')
    previous = read(B/'full_budget/results/cohort.csv')
    for cohort, support in sorted(totals.items()):
        benchmark = min(int(r['budget']) for r in previous
                        if r['cohort'] == cohort and int(r['fully_adaptive_width']) == 0)
        assert benchmark == summary[cohort][1]
        print(cohort, summary[cohort], 'old worst rank budget', benchmark)
        by_count = defaultdict(set)
        for count, gain in support:
            by_count[count].add(gain)
        worst = max(max(s)-min(s) for s in by_count.values())
        print('  if only ONE count across entire cohort, worst residual', worst,
              [(c, min(s), max(s)) for c,s in sorted(by_count.items()) if max(s)-min(s) == worst])


if __name__ == '__main__':
    main()
