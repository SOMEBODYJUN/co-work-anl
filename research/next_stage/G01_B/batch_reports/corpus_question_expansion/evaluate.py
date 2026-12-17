"""Replay recovery of previously measured work questions at equal thread budgets."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B03 = ROOT / 'B03'
KNOWN_INPUTS = (
    B03 / 'gate_joint/development/observations.psv',
    B03 / 'gate_joint/heldout/observations.psv',
    B03 / 'paired_followup/observations.psv',
)
TASKS = set('OCMIVL')


def read(path, delimiter=','):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def known_threads():
    linked = {'exact': set(), 'context': set()}
    for path in KNOWN_INPUTS:
        for row in read(path, '|'):
            if (row['link'] in linked and row['route'] != 'assigned'
                    and set(row['tasks'].split('+')) <= TASKS):
                linked[row['link']].add(row['source_id'])
    return linked['exact'], linked['exact'] | linked['context']


def cue_score(row):
    return (
        12 * int(row['gate_cues']) + 6 * int(row['work_cues'])
        + 10 * int(row['question_cues']) + 18 * int(row['link_cues'])
        + 6 * int(row['first_person'])
    )


def evaluate():
    ranks = read(HERE / 'ranks.csv')
    exact, supported = known_threads()
    by_cues = sorted(ranks, key=lambda row: (-cue_score(row), row['source']))
    conditions = {'exact': exact, 'supported': supported}
    results = []
    for name, ordering in [('cue_only', by_cues), ('cue_plus_similarity', ranks)]:
        assert supported <= {row['source'] for row in ordering}
        for k in (32, 64, 128, 256, 512):
            picked = {row['source'] for row in ordering[:k]}
            for linkage, known in conditions.items():
                results.append(dict(order=name, budget=k, linkage=linkage,
                                    known_total=len(known), known_found=len(picked & known),
                                    known_missed=sorted(known - picked)))
    return dict(known_inputs=[str(p.relative_to(ROOT.parent.parent)) for p in KNOWN_INPUTS],
                corpus_threads=len(ranks), reported_contexts=results)


if __name__ == '__main__':
    print(json.dumps(evaluate(), ensure_ascii=False, indent=2))
