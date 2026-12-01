"""Preserve V1's adverse wrapper review and prepare its precisely narrowed copy."""
import json
from prepare_reviewed_r23_r24_publications import ROOT, BASE, prepare, put_json

config = {
    'slug': 'period_six_general_slice_cubic_matrix',
    'object': 'MKC-PERIOD-SIX-GENERAL-SLICE-CUBIC-MATRIX-RESIDUAL-FIBRES',
    'title': 'Universal cubic matrices and residual fibres on good general period-six slices',
    'canonical': 'period_six_universal_cubic_matrix_general_slice_residual_fibres.md',
    'artifact_record': 'artifact_period_six_universal_cubic_matrix_residual_fibres_v1.json',
    'review_record': 'review_period_six_cubic_matrix_r23.json',
    'corrects_changes_required_wrapper': True,
    'model': (
        'Original projective terminal Gorenstein Q-factorial complex threefold X with K_X linearly '
        'trivial, augmented irregularity zero and Cartier Picard number two. Retain the actual '
        'primitive nef numerically ineffective Cartier line L, L^2 numerically zero and birational '
        'second-Chern pairing zero. The other ray gives the actual connected equidimensional flat '
        'Gorenstein genus-one morphism u:X→P2, with v=u*O(1), Lv^2=6 and generic torsor period '
        'and index both six. H=L+v has its full six-dimensional section space W and gives the '
        'actual finite birational normalization map Phi:X→Z⊂P(W*) with image degree eighteen. '
        'Retain the source predecessor hypotheses giving the full relative section algebra '
        'and the good general two-hyperplane slice, whose plane image is integral of degree '
        'twelve with exactly36 ordinary nodes and no other singularities.'
    ),
    'statement': (
        'One actual Grassmannian family of four-by-four cubic bundle maps has determinant '
        'bidegree(12,6) and supplies the smooth-fibre Chow forms. On each good general slice '
        'its incidence is the complete intersection of four(3,1) equations, consisting of '
        'the actual degree-eighteen graph and36 vertical secant lines, each with two '
        'attachments; the scheme residual recovers that graph. For every geometric point '
        'on such a good general slice, the actual normalization fibre has length at most9; '
        'the bounding cubic zero scheme has length9 at span rank2, at most7 at rank3 and '
        'at most6 at rank4. Consequently at a general point of each prime conductor '
        'surface the corresponding sum of ramification-residue fibre lengths is at '
        'most9. No bound is asserted for every exceptional codimension-two fibre. '
        'The coefficient and Chow images are finite birational images of P2 of degrees '
        '9 and144, respectively, in their specified coefficient spaces.'
    ),
    'quantifiers': (
        'One compatible global Grassmannian family, and every point on each good general '
        'slice supplied by the nodal-slice theorem. The resulting conductor estimate is '
        'at a general point of each prime conductor surface. The phrase general point '
        'does not include every exceptional codimension-two normalization fibre.'
    ),
    'assumptions': [
        'The original threefold, actual line H, full six-dimensional W, actual finite normalization and period/index six are retained; an isolated elliptic normal sextic or an arbitrary cubic matrix is insufficient.',
        'All assertions about the nodal curve, symmetric fixed-pencil presentation and fibre length are made on a good general slice with its36 ordinary nodes. A simultaneous global symmetric matrix frame is not claimed.',
        'The finite cubic zero scheme contains the actual normalization fibre scheme on that slice. Fibre length and the normalization-defect or conductor colength are distinct invariants.',
        'The good-slice bound gives sum(e_i f_i)<=9 at the general point of each prime conductor surface; the conductor-degree relations in the complete proof remain separately conditional on their actual components.'
    ],
    'scope': 'Different-mathematical-author checked universal and good-general-slice calculations, with an explicitly narrowed publication correcting the earlier unqualified frozen wrapper.',
    'remaining': (
        'Exceptional codimension-two fibre lengths, global normalization-defect bounds, '
        'construction or exclusion of an actual original period-six threefold and full '
        'arbitrary-dimensional absolute/relative ordinary effective A/B and unmarked C '
        'remain open. No existence of a length-ten exceptional fibre is asserted.'
    ),
    'extra_owned': [],
    'extra_dependencies': [],
    'clarification': (
        'The exact V1 source-package review is changes-required because Root’s earlier '
        'standalone envelope omitted the good-general-slice quantifier. The complete source '
        'body already has the restricted quantifier and was checked on that scope. This '
        'publication preserves that full adverse review and its bound declaration, retains '
        'the complete source without mathematical edits, and narrows every standalone '
        'publication statement. Root prepared both envelopes and the source bearing review; '
        'a different worker must independently compare this corrected exact package before '
        'registration. V1 frozen bytes remain unchanged.'
    ),
}

if __name__ == '__main__':
    registry = json.loads((ROOT / 'research/registry.json').read_text())
    prepared = prepare(config, {x['path'] for x in registry['materials']})
    put_json(BASE / 'records/period_six_corrected_publication_preparation.json', prepared)
    print(json.dumps(prepared, ensure_ascii=False, indent=2))
