"""Compare alternate readings with unchanged B03 gate_joint scoring, on stdout."""
import csv
import hashlib
import sys
from pathlib import Path

P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[4] / 'B03' / 'gate_joint'))
import run as gate_joint

lock = (P.parent / 'notes.json.sha256').read_text().split()[0]
assert lock == hashlib.sha256((P.parent / 'notes.json').read_bytes()).hexdigest()
rows, spans, _ = gate_joint.collect(P)
assert sum(r['cohort'] == 'heldout' for r in rows) == 4
assert not any(p['cohort'] == 'heldout' for p in gate_joint.pairs(rows))

A, B, C, D = 'T5_5D_HKUST', 'T5_5BF_DIGITAL', 'T5_6B_AGENT', 'T5_4A_JBHI'
cases = {
    'proposed': {},
    'only_explicit_interview_outcome': {C: {'outcome': '?'}},
    'infer_all_failed': {A: {'outcome': 'fail'}},
    'intro_is_format_only': {C: {'tasks': '?'}},
    'personal_contribution': {B: {'tasks': 'C+V'}},
    'method_contribution': {B: {'tasks': 'M+V'}},
    'treat_publication_timing_as_reason': {D: {'tasks': 'M'}},
}
writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow('case linkage typed both_answer_and_outcome outcomes base_all method_all learned_item learned_all method_minus_base_min method_minus_base_max'.split())
for name, changes in cases.items():
    varied = [dict(r, **changes.get(r['gate'], {})) for r in rows]
    for strict in [True, False]:
        items, stats, fitted = gate_joint.prep(varied, strict)
        stats = {r['policy']: r for r in stats if r['cohort'] == 'heldout'}
        gates = {r['gate'] for r in items if r['cohort'] == 'heldout'}
        with_results = [r for r in varied if r['gate'] in gates and r['outcome'] != '?']
        writer.writerow([name, 'exact' if strict else 'supported', len(gates),
                         sum(r['answer'] != '?' for r in with_results), len(with_results),
                         *[stats[k]['covered_all_reported'] for k in ('base', 'method')],
                         fitted[0], stats['global']['covered_all_reported'],
                         stats['method']['difference_min'], stats['method']['difference_max']])
