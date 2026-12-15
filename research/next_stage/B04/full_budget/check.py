"""Check the compressed solver against explicitly enumerated rank assignments."""

from functools import cache
from itertools import product
import json

from solve import Decisions, RANKS, read_csv


def worlds(row):
    sequence, seats = row['sequence'], int(row['listed'])
    unknown = [i for i, code in enumerate(sequence) if code in 'GU?']
    collective = [j for j, i in enumerate(unknown) if sequence[i] == 'G']
    result = []
    for answer in product((0, 1), repeat=len(unknown)):
        if collective and not any(answer[j] for j in collective):
            continue
        excluded = {unknown[j] for j, yes in enumerate(answer) if yes}
        eligible = [code for i, code in enumerate(sequence)
                    if code not in 'ECAH' and i not in excluded]
        result.append((answer, eligible[:seats].count('R')))
    return result


def direct_curve(rows):
    all_worlds = [(sum((a for a, _ in parts), ()), sum(gain for _, gain in parts))
                  for parts in product(*(worlds(row) for row in rows))]
    budget = len(all_worlds[0][0])

    @cache
    def minimize(current, remaining):
        hits = [all_worlds[i][1] for i in current]
        width = max(hits) - min(hits)
        if remaining == 0 or width == 0:
            return width
        best = width
        for rank in range(budget):
            no = tuple(i for i in current if not all_worlds[i][0][rank])
            if not no or len(no) == len(current):
                continue
            yes = tuple(i for i in current if all_worlds[i][0][rank])
            best = min(best, max(minimize(no, remaining - 1), minimize(yes, remaining - 1)))
        return best

    full = tuple(range(len(all_worlds)))
    return [minimize(full, n) for n in range(budget + 1)]


def main():
    selected = {}
    report = {}
    algorithm = Decisions()
    for row in read_csv(RANKS):
        if row['omitted']:
            continue
        node, count = algorithm.group(row['sequence'], int(row['listed']))
        if not node or count > 9:
            continue
        key = (row['key'], row['first'])
        selected[key] = (row, node, count)
        brute = direct_curve([row])
        assert brute == algorithm.solve([node], count)[0], key

    bundles = [[('km22', '11'), ('km22', '174'), ('km22', '175'), ('km22', '178')],
               [('sw26', '102'), ('sw26', '178')]]
    for bundle in bundles:
        rows, nodes, limits = zip(*(selected[key] for key in bundle), strict=True)
        brute = direct_curve(rows)
        assert brute == algorithm.solve(nodes, sum(limits))[0], bundle
        report['+'.join(':'.join(key) for key in bundle)] = brute
    print(json.dumps({'single_groups': len(selected), 'bundles': report}, indent=2))


if __name__ == '__main__':
    main()
