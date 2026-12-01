"""Preserve V1 and restore the complete lower-threefold interface everywhere."""
import copy
import json
import os
from pathlib import Path

from prepare_fivefold_and_simple_elliptic_publications import CONFIGS
from prepare_reviewed_r23_r24_publications import ROOT, BASE, RUN, prepare, put_json

config = copy.deepcopy(CONFIGS[0])
config['publication_version'] = 2
config['canonical'] = 'fivefold_slot_multiplicity_and_fourfold_signed_axes_v2.md'
lower_input = (
    'Retain the following complete lower-threefold premise. For each normal complex projective '
    'Q-factorial terminal threefold Y with K_Y linearly trivial, integral nef Cartier N with '
    'N^3=0 and n(Y,N)=3, and fixed ample Cartier H, take the actual rational Cartier terms '
    'A_t=b_t(N+tH), b_t,t>0 rational, t tending to zero, whose cubes lie in a fixed compact '
    'positive interval [alpha,beta]. At every sufficiently late term a single integral '
    'threefold multisection of P_Y(O plus O(N)), contained in neither axis and generically '
    'finite of positive integer degree e_t, supplies both effective integral Weil divisors '
    'U_t,V_t on that same Y, with U_t-V_t linearly equivalent to plus or minus e_t N. '
    'Both 0<=A_t^2 U_t<=C and 0<=A_t^2 V_t<=C hold with C independent of the term; '
    'either divisor may vanish. For epsilon^3/2<=A_t^3<=2epsilon^3, C=56epsilon^3=7/2097152. '
    'A general fixed interval uses one fixed integer rescaling s with beta/s^3<=2epsilon^3, '
    'lower bound alpha/s^3>0, and C=56s^2epsilon^3; s and the corresponding auxiliary '
    'integer are fixed before choosing a late term. Neither unrelated numerical divisor '
    'pairs nor separate multisections replace these common actual linear data. '
    'Its distinct reviewed measured consequence is bigness of K_Yprime+Nprime on the actual '
    'smooth complex non-uniruled projective threefold Yprime for an integral nef Cartier '
    'Nprime of full nef dimension. '
)
config['model'] = (
    'Fix an integral normal projective complex Q-factorial terminal fourfold X with K_X '
    'linearly trivial, an integral nef Cartier P with P^4=0 and nef dimension n(X,P)=4, '
    'and an ample Cartier J. Set epsilon=1/256. The actual rational Cartier terms are '
    'Q=a(P+tJ), a,t>0 rational, t tending to zero, with epsilon^4/2<=Q^4<=2epsilon^4. '
    + lower_input +
    'The scalar fourfold and fixed-term ninefold Seshadri implications in the complete '
    'source are used with precisely those inputs. The auxiliary integer '
    'q>2*20^9/(315*epsilon^8) is fixed before selecting a sufficiently late term satisfying '
    'all source thresholds; it does not vary within the fixed-term argument.'
)
config['assumptions'][1] = lower_input
config['quantifiers'] += (
    ' The full lower-threefold premise in the model is an assumption on its actual '
    'Cartier line, same multisection, signed linear Weil cycles and both uniform squared '
    'degrees; its normalization interval and fixed rescaling precede the late-term choice.'
)
config['clarification'] += (
    ' The V1 comparison required one correction to all five standalone publication '
    'surfaces: their abbreviated lower-threefold premise omitted essential line-bundle '
    'and linear-cycle data. V2 states the whole premise, including its fixed positive '
    'volume interval and both bounds, in the common model used by the canonical preface, '
    'Main note, artifact, registry object and context edge. The complete source body '
    'and its mathematical approval are unchanged. The exact V1, its frozen inputs and '
    'full changes-required comparison remain evidence; a fresh comparison of this '
    'exact V2 is required. This repair creates zero research rounds.'
)

def normalize_references(prepared):
    # Historical evidence may live outside BASE, but registered paths must be
    # canonical and remain inside this same repository.
    def canonicalize(value):
        if isinstance(value, list):
            answer = [canonicalize(item) for item in value]
            if answer and all(isinstance(item, dict) and 'path' in item and 'sha256' in item for item in answer):
                answer = list({item['path']: item for item in answer}.values())
            return answer
        if isinstance(value, dict):
            answer = {key: canonicalize(item) for key, item in value.items()}
            if 'path' in answer and 'sha256' in answer:
                answer['path'] = (ROOT / answer['path']).resolve().relative_to(ROOT).as_posix()
            return answer
        return value
    for field in ('batch', 'artifact_record'):
        path = ROOT / prepared[field]
        path.write_text(json.dumps(canonicalize(json.loads(path.read_text())), ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    old_review_path = BASE / 'records/review_fivefold_slot_multiplicity_fourfold_axes_publication_v1_r25.json'
    old_review = json.loads((ROOT / old_review_path).read_text())
    old_freezes = list((ROOT / RUN / 'studio/freezes' / old_review['freeze_id']).glob('*.json'))
    assert len(old_freezes) == 1
    old_freeze = old_freezes[0]
    assert old_freeze.stem == old_review['freeze_revision_pin']
    frozen = json.loads(old_freeze.read_text())
    old_bounds = list((ROOT / RUN / 'studio/reviews' / old_review['review_id']).glob('*.json'))
    assert len(old_bounds) == 1
    historic = [ROOT / r['path'] for r in frozen['content_refs']]
    historic += [old_freeze, old_bounds[0], ROOT / old_review_path,
                 ROOT / old_review['report_ref']['path'],
                 ROOT / BASE / 'records/review_fivefold_slot_multiplicity_fourfold_axes_publication_v1_r25_root_verification.json']
    config['extra_dependencies'] += [os.path.relpath(p, ROOT / BASE) for p in historic]
    registry = json.loads((ROOT / 'research/registry.json').read_text())
    prepared = prepare(config, {m['path'] for m in registry['materials']})
    normalize_references(prepared)
    put_json(BASE / 'records/fivefold_publication_v2_preparation.json', prepared)
    print(json.dumps(prepared, ensure_ascii=False, indent=2))
