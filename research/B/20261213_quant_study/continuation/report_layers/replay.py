"""Compute sharp finite reporting bounds from table and whole-source observations."""
import argparse
import csv
import json
from fractions import Fraction
from itertools import product
from math import comb, log
from pathlib import Path
from statistics import mean

import numpy as np
import scipy
from scipy.stats import nchypergeom_fisher

from screen_sources import HERE, ROOT, read_inputs, checksum, write

STATES = [(0, 0), (1, 0), (1, 1)]
STRICT_UNCERTAIN = {
    ('AP', '南大软件学院专硕'), ('BS', '复旦物院'), ('BS', '同济物院'),
    ('FS', '上交CS直硕'), ('FP', '复旦计智CS专硕'), ('DP', '人大信院专硕'),
}
LAYERS = ('table', 'whole_strict', 'whole_context')
VIEWS = {'formal': {'formal'}, 'including_parsed': {'formal', 'parsed'}}


def rows(path, delimiter='|'):
    with path.open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def locate(text, anchor, start, end):
    if not anchor:
        return None
    pos = text.find(anchor, start, end)
    if pos < 0 or text.find(anchor, pos + 1, end) >= 0:
        raise ValueError((anchor, start, end))
    return pos


def read_matrix():
    docs, ids, hashes, prior = read_inputs(ROOT)
    for name in ('scopes.psv', 'items.psv', 'locked/queue.csv'):
        hashes[name] = checksum(HERE / name)
    locked = {row['source_id'] for row in rows(HERE / 'locked/queue.csv', ',')}
    scopes = {row['scope']: row for row in rows(HERE / 'scopes.psv')}
    matrix = []
    for item in rows(HERE / 'items.psv'):
        scope = scopes[item['scope']]
        sid = scope['source']
        if sid not in locked:
            raise ValueError(sid)
        source = docs[sid]['text']
        start = source.index(scope['begin'])
        end = source.index(scope['end'], start + len(scope['begin']))
        pos = locate(source, item['anchor'], start, end)
        exterior = source[:start] + source[end:]

        def outside(anchor):
            x = locate(exterior, anchor, 0, len(exterior))
            return x if x is None or x < start else x + end - start

        c = (item['scope'], item['target']) in STRICT_UNCERTAIN
        te, ta = item['table_e'], item['table_a']
        fe, fa = item['body_e'] or te, item['body_a'] or ta
        if (item['body_e'] or item['body_a']) and not item['evidence']:
            raise ValueError(f'Missing body evidence: {item}')
        section, extra = outside(item['section']), outside(item['evidence'])
        row = dict(**item, source_id=sid, family=ids[sid]['family'], phase=scope['phase'],
                   source_sha=docs[sid]['sha'], source_prior=';'.join(sorted(prior[ids[sid]['family']])),
                   table_start=pos, table_end=pos + len(item['anchor']), section_start=section,
                   body_start=extra, body_end=None if extra is None else extra + len(item['evidence']),
                   scope_start=start, scope_end=end, expanded=int(section is not None),
                   strict_e=fe, strict_a=ta if c else fa, context_e=fe, context_a=fa)
        if item['use'] in {'formal', 'parsed'}:
            for layer in LAYERS:
                allowed(row, layer)
        matrix.append(row)
    keys = {(row['scope'], row['target']) for row in matrix}
    if len(keys) != len(matrix):
        raise ValueError('Repeated paths in a report scope')
    return matrix, hashes, docs


def allowed(row, layer):
    prefix = {'table': 'table', 'whole_strict': 'strict', 'whole_context': 'context'}[layer]
    e, a = row[prefix + '_e'], row[prefix + '_a']
    if {e, a} - {'0', '1', '?'}:
        raise ValueError((e, a))
    states = [(x, y) for x, y in STATES if e in ('?', str(x)) and a in ('?', str(y))]
    if not states:
        raise ValueError((row['scope'], row['target'], e, a))
    return states


def totals(states):
    possible = {(0, 0)}
    for sr in states:
        possible = {(entries + e, starts + a) for entries, starts in possible for e, a in sr}
    return possible


def metrics(selected, layer):
    states = [allowed(row, layer) for row in selected]
    possible = totals(states)
    n = len(states)
    if not n:
        return None
    ratio = [Fraction(a, e) for e, a in possible if e]
    if ratio:
        # Independent check via the per-path endpoint ordering, with the zero-denominator case separate.
        extreme_min = [next(s for s in ((1, 0), (0, 0), (1, 1)) if s in r) for r in states]
        extreme_max = [next(s for s in ((1, 1), (0, 0), (1, 0)) if s in r) for r in states]
        for candidate, expected, zero_case in (
                (extreme_min, min(ratio), int(all((1, 1) in s for s in states if any(e for e, _ in s)))),
                (extreme_max, max(ratio), 0)):
            denominator = sum(e for e, _ in candidate)
            solved = Fraction(sum(a for _, a in candidate), denominator) if denominator else zero_case
            if solved != expected:
                raise AssertionError((candidate, expected, solved))
    return dict(n=n, joint_known=sum(len(r) == 1 for r in states),
                known_entry=sum(len({e for e, _ in r}) == 1 for r in states),
                entry_low=min(e for e, _ in possible), entry_high=max(e for e, _ in possible),
                started_low=min(a for _, a in possible), started_high=max(a for _, a in possible),
                start_given_entry_low=float(min(ratio)) if ratio else None,
                start_given_entry_high=float(max(ratio)) if ratio else None)


def compare_layers(matrix):
    result = []
    for view, uses in VIEWS.items():
        current = [row for row in matrix if row['use'] in uses]
        keys = [('all', current), ('expanded', [r for r in current if r['expanded']]),
                ('brief', [r for r in current if not r['expanded']])]
        keys += [(key, [r for r in current if r['scope'] == key])
                 for key in sorted({r['scope'] for r in current})]
        keys += [('omit:' + family, [r for r in current if r['family'] != family])
                 for family in sorted({r['family'] for r in current})]
        for key, selected in keys:
            for layer in LAYERS:
                numbers = metrics(selected, layer)
                if numbers:
                    result.append(dict(view=view, group=key, layer=layer, **numbers))
    return result


def condition_score(row_states, expanded, feature, coefficient):
    n, m = len(row_states), sum(expanded)
    values = [state[feature] for state in row_states]
    k, x = sum(values), sum(v * d for v, d in zip(values, expanded))
    multiplicity = comb(k, x) * comb(n-k, m-x)
    return (log(multiplicity) - nchypergeom_fisher.logpmf(x, n, k, m, np.exp(coefficient))) / n


def transfer(matrix):
    # Fit the two locked one-variable models once on all five prior families.
    # Import isolated to reuse the prior exact conditional likelihood implementation.
    from importlib.util import spec_from_file_location, module_from_spec
    import sys
    old_dir = HERE.parent / 'naming_transfer'
    sys.path.insert(0, str(old_dir))
    try:
        spec = spec_from_file_location('original_replay', old_dir / 'replay.py')
        old = module_from_spec(spec)
        spec.loader.exec_module(old)
        old_matrix, _ = old.load_rows()
    finally:
        sys.path.remove(str(old_dir))
    groups = old.strata(old_matrix, old.EXCLUSIONS['single_event'])
    entry, = old.fit_encoded(groups, ('entry',))
    started, = old.fit_encoded(groups, ('start',))
    current = [r for r in matrix if r['use'] == 'formal']
    output, diagnostics = [], []
    for scope in sorted({r['scope'] for r in current}):
        selected = [r for r in current if r['scope'] == scope]
        expanded = [r['expanded'] for r in selected]
        if sum(expanded) in (0, len(expanded)):
            continue
        null = log(comb(len(selected), sum(expanded))) / len(selected)
        choices = [allowed(row, 'whole_strict') for row in selected]
        feasible = list(product(*choices))
        contrasts = [(condition_score(rs, expanded, 0, entry), condition_score(rs, expanded, 1, started))
                     for rs in feasible]
        gains = [l1-l2 for l1, l2 in contrasts]
        initial_width = max(gains) - min(gains)
        for index, (row, states) in enumerate(zip(selected, choices)):
            if len(states) < 2:
                continue
            conditional = {}
            reductions = []
            for state in states:
                candidate = [gain for completion, gain in zip(feasible, gains) if completion[index] == state]
                low, high = min(candidate), max(candidate)
                conditional[str(state)] = [low, high]
                reductions.append(initial_width - (high - low))
            diagnostics.append(dict(scope=scope, family=row['family'], target=row['target'],
                                    main_gain_width=initial_width, smallest_reduction=min(reductions),
                                    largest_reduction=max(reductions),
                                    per_answer=json.dumps(conditional)))
        output.append(dict(scope=scope, family=selected[0]['family'], n=len(selected),
                           expanded=sum(expanded), completions=len(contrasts), null_loss=null,
                           entry_loss_low=min(a for a, _ in contrasts),
                           entry_loss_high=max(a for a, _ in contrasts),
                           start_loss_low=min(a for _, a in contrasts),
                           start_loss_high=max(a for _, a in contrasts),
                           start_gain_low=min(gains), start_gain_high=max(gains)))
    per_family = [[r for r in output if r['family'] == k] for k in sorted({r['family'] for r in output})]
    summary = dict(training_scopes=len(groups), training_families=len({rr[0]['family'] for rr in groups}),
                   test_scopes=len(output), test_families=len(per_family), entry_coef=float(entry),
                   assessment_coef=float(started), family_equal_start_gain_low=mean(
                       mean(r['start_gain_low'] for r in group) for group in per_family),
                   family_equal_start_gain_high=mean(
                       mean(r['start_gain_high'] for r in group) for group in per_family))
    family_weight = {r['family']: 1 / (len(per_family) * len(group))
                     for group in per_family for r in group}
    for row in diagnostics:
        row['global_smallest'] = row['smallest_reduction'] * family_weight[row['family']]
        row['global_largest'] = row['largest_reduction'] * family_weight[row['family']]
    diagnostics.sort(key=lambda r: (-r['global_smallest'], -r['global_largest'], r['target']))
    return output, summary, diagnostics


def main(output):
    matrix, hashes, docs = read_matrix()
    bounds = compare_layers(matrix)
    scores, compare, targets = transfer(matrix)
    active = {row['source_id'] for row in matrix}
    comments = []
    for sid, doc in sorted(docs.items()):
        if doc['kind'] != 'comment' or doc['thread_id'] not in active:
            continue
        speaker = json.loads(doc['meta'])['speaker_metadata']['is_author']
        comments.append(dict(source_id=sid, thread=doc['thread_id'], sha=doc['sha'],
                             marked_author=speaker, used=0))
    output.mkdir(parents=True)
    for name, table in (('matrix', matrix), ('bounds', bounds), ('comments', comments), ('transfer', scores),
                        ('review_value', targets)):
        write(output / f'{name}.csv', table)
    metadata = dict(hashes=hashes, source_families=len({r['family'] for r in matrix}),
                    table_rows=len(matrix), comments_scanned=len(comments), transfer=compare,
                    scipy=scipy.__version__, numpy=np.__version__)
    (output / 'run.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
