"""Compare follow-up questions for contemporaneous, acceptable formal options."""
import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from pathlib import Path
from sys import path

HERE = Path(__file__).resolve().parent
path.insert(0, str(HERE.parent))
from replay import OPTIONS, ROOT, SOURCES, read_csv, write_csv


def summaries(worlds):
    formal = [n for _, n, _ in worlds]
    acceptable = [n for _, _, n in worlds]
    return min(formal), max(formal), min(acceptable), max(acceptable)


def measure(rows):
    terms = [(row['formal'].split(), row['willing'].split()) for row in rows]
    variables = sorted({term for pair in terms for clause in pair for term in clause} - {'0', '1'})
    worlds = []
    for bits in itertools.product((0, 1), repeat=len(variables)):
        values = dict(zip(variables, bits), **{'0': 0, '1': 1})
        formal = [all(values[term] for term in clause) for clause, _ in terms]
        willing = [all(values[term] for term in clause) for _, clause in terms]
        acceptable = sum(a and w for a, w in zip(formal, willing))
        worlds.append((bits, sum(formal), acceptable))
    return variables, worlds


def decision(values, threshold):
    if min(values) >= threshold:
        return 'yes'
    if max(values) < threshold:
        return 'no'
    return 'unresolved'


def main(out):
    states = OPTIONS / 'states.csv'
    added = HERE / 'option_states.psv'
    evidence = HERE / 'option_evidence.psv'
    articles = SOURCES / 'articles.jsonl'
    previous = HERE.parent / 'results/options/windows.csv'
    inputs = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in (states, added, evidence, articles, previous, Path(__file__).resolve())}
    grouped = defaultdict(list)
    for row in read_csv(states) + read_csv(added, '|'):
        grouped[row['source_id'], row['moment']].append(row)
    anchors = {}
    for row in read_csv(evidence, '|'):
        anchors[row['key']] = row
    sources = {row['source_id'] for row in anchors.values()}
    documents = {}
    with articles.open(encoding='utf-8') as stream:
        for line in stream:
            document = json.loads(line)
            if document['source_id'] in sources:
                documents[document['source_id']] = document
    for row in anchors.values():
        doc = documents[row['source_id']]
        quote = row['anchor']
        assert doc['text'].count(quote) == 1, row['key']
        start = doc['text'].index(quote)
        row.update(sha=doc['sha'], start=start, end=start+len(quote))
    for row in read_csv(added, '|'):
        assert all(anchors[key]['source_id'] == row['source_id'] for key in row['evidence'].split())
    saved = {(row['source_id'], row['moment']): row for row in read_csv(previous)}
    moments, questions = [], []
    cols = ('formal_min', 'formal_max', 'acceptable_min', 'acceptable_max')
    for (source, moment), rows in grouped.items():
        variables, worlds = measure(rows)
        bounds = summaries(worlds)
        if (source, moment) in saved:
            assert bounds == tuple(int(saved[source, moment][col]) for col in cols)
        scope = dict(source_id=source, moment=moment)
        moments.append(dict(**scope, positive=sum(int(row['positive']) for row in rows),
                            **dict(zip(cols, bounds)),
                            at_least_one=decision([x[2] for x in worlds], 1),
                            at_least_two=decision([x[2] for x in worlds], 2)))
        for size in range(1, len(variables) + 1):
            for indices in itertools.combinations(range(len(variables)), size):
                conditional = defaultdict(list)
                for world in worlds:
                    conditional[tuple(world[0][i] for i in indices)].append(world)
                for answer, compatible in sorted(conditional.items()):
                    new_bounds = summaries(compatible)
                    compatible_counts = [x[2] for x in compatible]
                    questions.append(dict(**scope, evidence_keys=' '.join(variables[i] for i in indices),
                                          answers=' '.join(map(str, answer)), facts_checked=size,
                                          **dict(zip(cols, new_bounds)),
                                          width_reduction=bounds[3]-bounds[2]-(new_bounds[3]-new_bounds[2]),
                                          at_least_one=decision(compatible_counts, 1),
                                          at_least_two=decision(compatible_counts, 2)))
    out.mkdir(parents=True, exist_ok=False)
    write_csv(out / 'moments.csv', moments)
    write_csv(out / 'questions.csv', questions)
    write_csv(out / 'evidence.csv', list(anchors.values()))
    (out / 'inputs.json').write_text(json.dumps(inputs, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
