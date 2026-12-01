"""Preserve frozen V1 and qualify every standalone A2/klt publication statement."""
import copy
import json
from prepare_reviewed_r23_r24_publications import ROOT, BASE, CONFIG, prepare, put_json

config = copy.deepcopy(next(c for c in CONFIG if c['slug'] == 'anticanonical_pencil_a2_klt_centres'))
config['publication_version'] = 2
config['canonical'] = 'anticanonical_pencil_a2_and_klt_scheme_centres_v2.md'
config['statement'] = (
    'The full binary section identity h0(U,kL)=k+1 and intrinsic h0(P,kZ)=1 hold. '
    'If K_Z is not pseudoeffective or some positive pluricanonical section exists, '
    'Nakayama’s integer dimension defined by sections with one fixed ample twist '
    'satisfies kappa_sigma(P,D|P)=0, even when D|P is not nef. The original '
    'real-labelled rank-two pair then reaches a small generated anticanonical model, '
    'with the stated actual-group ordinary absolute domains and unmarked finiteness. '
    'In a finite D-negative program from the actual marking to that generated '
    'marking, consider the first source flipping locus containing the generic '
    'point of the still-birational strict transform of Z. Its existence and '
    'uniruledness force Z uniruled and exclude every positive plurigenus for '
    'this Gorenstein klt centre. In dimension four surface nonvanishing exhausts '
    'the alternatives and K_Z is not pseudoeffective. The A2 resolution and '
    'separated-boundary DHP extension include the exact weak restricted '
    'inequality, even for a canonical unit. The explicit nonbig scroll example '
    'and separate big positive comparison retain their distinct models.'
)
config['quantifiers'] += (
    ' The dimension used on the possibly non-nef restriction is exactly Nakayama’s '
    'fixed-ample-twist integer kappa_sigma. The first-flip argument concerns '
    'a finite D-negative program ending at the generated marking, and the '
    'generic point of a still-birational strict transform, not an arbitrary '
    'small modification merely meeting the centre.'
)
config['assumptions'].append(
    'Every occurrence of the restriction dimension means Nakayama’s integer fixed-ample-twist '
    'kappa_sigma. The first-flip argument uses the proved finite D-negative program to '
    'a generated marking and the first source flipping locus containing the generic '
    'point of the still-birational strict transform of Z.'
)
config['remaining'] = (
    'In centre dimension at least three, the remaining potential klt-centre case '
    'has pseudoeffective K_Z and every positive plurigenus zero; its existence '
    'or exclusion is not settled by this source. Simple elliptic and other '
    'non-klt centres, nonreduced scheme bases and the unrestricted arbitrary-dimensional '
    'absolute/relative ordinary A+B+C remain open. Informed-b24 is not imported.'
)
config['clarification'] = (
    'V1’s exact publication comparison required the non-nef restriction dimension '
    'and the first-flip quantifiers to be explicit in each standalone claim. V2 '
    'does so and states the remaining pseudoeffective case as having every '
    'positive plurigenus zero. The complete original source body is unchanged '
    'apart from the same reversible local-link relocation. V1 and its full '
    'adverse comparison remain evidence, and a different worker must compare '
    'this exact V2 before registration. No new research round is created.'
)

if __name__ == '__main__':
    registry = json.loads((ROOT / 'research/registry.json').read_text())
    prepared = prepare(config, {x['path'] for x in registry['materials']})
    put_json(BASE / 'records/a2_klt_publication_v2_preparation.json', prepared)
    print(json.dumps(prepared, ensure_ascii=False, indent=2))
