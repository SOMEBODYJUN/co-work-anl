"""Read-only cross-check of two A01 sections against B's historical English tasks.

The new endpoint asks when BOTH two-module plans miss the same session.
This is an exploratory decision example, never an A01 publication or a G01 read.
"""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / 'research/next_stage/A01'
B = ROOT / 'research/B/20261214_restarted/joint_structure/results'
sys.path.insert(0, str(A))
import knowledge

PLANS = ('IV', 'IP', 'IL', 'IG')
# Alternative encodings discussed in joint_structure/score.py, scenario model_branches.
# Here R is split *after* choosing the branch, into passage L or term V.
ALTERNATIVES = {'X25': 'R/IR', 'X04': 'IR/IPR', 'X29': 'IG/IGP', 'X40': 'G/P'}


def require(valid, message):
    if not valid:
        raise ValueError(message)


def table(name):
    with (B / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def a_notes():
    rows = knowledge.read_rows(A / 'claims.jsonl')
    knowledge.check_evidence(rows)
    current = {r['claim_id']: r for r in knowledge.current_claims(rows)}
    notes = (A / 'consumers/current_preparation.md').read_text(encoding='utf-8')
    linked = defaultdict(list)
    examples = {'A-ENGLISH': '8', 'A-PROGRAM-EXAM-ROUTES': '1'}
    require(examples.keys() <= current.keys(), 'missing current A claim')
    drift = {}
    for key, claim in current.items():
        marker = f"{key}.{claim['version']}"
        sections = [s for s in notes.split('\n## ') if f'依据 `{marker}`' in s]
        if len(sections) != 1:
            drift[marker] = {'section_count': len(sections)}
        else:
            # Ignore labels/formatting around each value. A rewrite triggers review, not a verdict.
            fields = ('title', 'statement', 'action', 'unresolved',
                      'strongest_judgment', 'decision_implication', 'boundary')
            missing = [k for k in fields if claim.get(k) and claim[k] not in sections[0]]
            if missing:
                drift[marker] = {'not_verbatim': missing}
        if key not in examples:
            continue
        require(claim['version'] == examples[key] and marker not in drift, f'review changed claim: {key}')
        for anchor in claim['evidence']:
            linked[anchor['source_id']].append((marker, anchor))
    return linked, {
        'current_claims': len(current),
        'same_as_rendered': knowledge.render(list(current.values())) == notes,
        'sections_needing_text_review': drift,
    }


def inputs():
    matrix = B / 'matrix.csv'
    checksum = sha256(matrix.read_bytes()).hexdigest()
    baseline = json.loads((ROOT / 'research/A/20261217_red_nodes/english_composition.json').read_text())
    require(checksum == baseline['matrix_sha256'], 'matrix changed, review interpretation')
    rows = {r['id']: r for r in table('matrix.csv')
            if r['frame'] == 'XH' and r['tier'] in {'experienced', 'chosen'}}
    require(sorted(rows) == baseline['all_selected']['row_ids'], 'frame changed')
    documents = {r['source_id']: r for r in knowledge.read_rows(ROOT / 'data/sources/articles.jsonl')}
    refs = defaultdict(list)
    for ref in table('evidence.csv'):
        key = ref['id']
        if key not in rows:
            continue
        article = documents[rows[key]['source']]
        field = article[ref['field']]
        start, end = int(ref['start']), int(ref['end'])
        require(ref['source_id'] == article['source_id'] and
                ref['source_sha'] == article['sha'] == rows[key]['source_sha'] and
                sha256(field.encode()).hexdigest() == ref['field_sha256'] and
                0 <= start < end <= len(field) and field[start:end] == ref['quote'],
                f'bad source anchor: {key}')
        refs[key].append((ref['field'], start, end))
    require(refs.keys() == rows.keys(), 'every session must have anchored evidence')
    return rows, refs, checksum


def scenarios(rows, alternatives):
    # For each session, test the SAME possible task set under all four plans.
    families = Counter(row['family'] for row in rows.values())
    weights = {k: Fraction(1, len(families) * families[r['family']]) for k, r in rows.items()}
    hits, options = {}, {}
    for key, row in rows.items():
        raw = alternatives.get(key, row['options'])
        if 'R' in raw:
            require(row['read_unit'] in {'term', 'passage'}, f'ambiguous R: {key}')
            raw = raw.replace('R', 'V' if row['read_unit'] == 'term' else 'L')
        options[key] = raw.split('/')
        require(all(x and set(x) <= set('IGPLV') for x in options[key]), f'invalid task: {key}')
        hits[key] = [{p: set(task) <= set(p) for p in PLANS} for task in options[key]]

    def bounds(indicator):
        values = {k: [int(indicator(v)) for v in session] for k, session in hits.items()}
        return [str(sum(weights[k] * op(xs) for k, xs in values.items())) for op in (min, max)]

    def miss(v):
        return not v['IV'] and not v['IP']

    fixed = [k for k in hits if all(map(miss, hits[k]))]
    possible = [k for k in hits if k not in fixed and any(map(miss, hits[k]))]
    return {
        'coverage': {p: bounds(lambda v: v[p]) for p in PLANS},
        'both_miss': bounds(miss),
        'always_missed': fixed,
        'additional_possible_misses': possible,
        'tasks_at_issue': {k: options[k] for k in sorted(set(fixed + possible + ['X17']))},
    }


def main():
    linked, notes = a_notes()
    rows, refs, checksum = inputs()
    base = scenarios(rows, {})
    for plan, interval in base['coverage'].items():
        saved, = [r for r in table('coverage.csv') if r['sample'] == 'XH_core_split_R'
                  and r['plan'] == plan]
        require(interval == [saved['lo'], saved['hi']], f'old marginal mismatch: {plan}')
    alternative = scenarios(rows, ALTERNATIVES)
    example = {}
    for key in base['tasks_at_issue']:
        sid = rows[key]['source']
        overlaps = []
        for marker, a in linked.get(sid, []):
            if any(a['field'] == f and a['start'] < end and start < a['end'] for f, start, end in refs[key]):
                overlaps.append([marker, a['field'], a['start'], a['end']])
        example[key] = {'source': sid, 'B_spans': refs[key],
                        'A_sections_with_same_source': sorted({m for m, _ in linked.get(sid, [])}),
                        'A_spans_overlapping_B': overlaps}
    print(json.dumps({
        'status': 'development_only',
        'matrix_sha256': checksum,
        'scope': 'XH_core_split_R, equal family weights, equal session weights within family',
        'unit': 'full coverage of reported English tasks, no training or admission outcomes',
        'sessions': len(rows), 'families': len({r['family'] for r in rows.values()}),
        'A01_consumer_check': notes,
        'fixed_encoding': base, 'alternative_encodings': alternative,
        'review': example,
        'warning': 'Overlapping spans do not prove semantic agreement. Check the speaker, gate and task.',
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
