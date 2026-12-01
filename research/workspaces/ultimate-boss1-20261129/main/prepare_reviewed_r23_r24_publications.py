"""Prepare exact full-source publications; this does not register or approve them.

Every source byte is retained except explicitly reversible local Markdown-link
relocation. The source-bearing review and the later publication review are
different records. Root serially runs the normal studio/registry commands.
"""
from pathlib import Path
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[4]
BASE = Path('research/workspaces/ultimate-boss1-20261129')
RUN = Path('research/runs/ultimate-boss1-20261129')
ARCHIVE = Path('archives/morrison-kawamata-cone/state')
EDGE = Path('map/edges/mkc-ultimate-boss1-20261129')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ref(path):
    path = Path(path)
    return {'path': path.as_posix(), 'sha256': sha((ROOT / path).read_bytes())}


def put(path, data):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise RuntimeError(f'Refusing to overwrite prepared publication: {path}')
    target.write_bytes(data if isinstance(data, bytes) else data.encode())


def put_json(path, data):
    put(path, json.dumps(data, ensure_ascii=False, indent=2) + '\n')


K3_MODEL = (
    'Original smooth simply connected projective complex threefold X with K_X numerically trivial, '
    'Cartier Picard number two, an actual nef Cartier L with L^3=c2(X)L=0 and L^2 numerically nonzero, '
    'and an actual connected K3 pencil over P1. The primitive generic polarization has square ten '
    'in the chosen split smooth V5 hull, primitive base degree three and a unique simple volume-trace '
    'zero. At that zero Q=s^2+tq1+t^2q2+t^3q3, with smooth D=(s=0), q1|D nonzero and C=div_D(q1|D). '
    'The actual unique reduced fibre prime has v(t)=1 and zero volume order. The same integral '
    'hyperplane lift supplies ell1=7(n-1) and ell2=44n-25.'
)

CONFIG = [
    {
        'slug': 'k3_competing_fibre_valuations',
        'object': 'MKC-K3-COMPETING-FIBRE-VALUATIONS-REDUCED-POINTS',
        'title': 'Competing fibre valuations, all curve centres and reduced point discrepancies through six',
        'canonical': 'k3_competing_fibre_valuations_and_reduced_point_centres.md',
        'artifact_record': 'artifact_k3_competing_fibre_valuations_reduced_points_v1.json',
        'review_record': 'review_k3_competing_fibre_valuations_r23.json',
        'model': K3_MODEL,
        'statement': (
            'Every curve-centred restriction of the actual original fibre valuation is excluded, including '
            'nonreduced C, by computing the volume order on every algebraic lift of each competing base '
            'prime. If C is reduced, every closed-point case through base log discrepancy six is excluded. '
            'The third transverse global-jet fixture has lengths15/98, but its generic fibre is singular '
            'and every specified15-dimensional point-jet repair retains the fixed singularity. The '
            'discrepancy-six weighted point estimate, with arbitrary regular offsets, has quadratic caps '
            '171 off the ten lines and194 on one line, below195 required by the same original lift.'
        ),
        'quantifiers': 'All curve centres, their finite residue extensions and every actual algebraic lift of each competing prime; all reduced-C point cases through discrepancy six. The explicit jet fixture is an equation model only.',
        'assumptions': [
            K3_MODEL,
            'The half-divisor C/2 fails log canonicity at a relevant actual centre. Reducedness of C is imposed only for the point-centre conclusions, not for the exclusion of all curve centres.',
            'All section filtrations use full global coefficient spaces over constants, with arbitrary regular t-dependent corrections. The two Euler lengths belong to the same integral lift.',
            'The Morse-form lift is recovered in the original algebraic function field. Every distinct competing prime must have strictly positive original volume order; completion alone is not substituted for this algebraic distinction.'
        ],
        'scope': 'Internally reviewed original-model local exclusion and complete global-jet calculations. The source through independent23 is retained in full.',
        'remaining': 'Discrepancy-seven flag(4,3,3,3), deeper point valuations, nonreduced point branches and other central supports or presentations are outside this source. Independent24 and later results are not imported. Arbitrary-dimensional absolute and relative ordinary effective A/B and unmarked C remain open.',
        'extra_owned': ['informed-a/k3_competing_valuations_recompute_r23.py', 'records/review_k3_competing_fibre_valuations_r23_root_verification.json'],
        'extra_dependencies': ['informed-a/k3_second_tangent_recompute_r23.py'],
    },
    {
        'slug': 'ninefold_frobenius_determinant',
        'object': 'MKC-NINEFOLD-FROBENIUS-DETERMINANT-FIXED-FOURFOLD-TERM',
        'title': 'Conditional ninefold Seshadri obstruction from a fixed-term two-slot Frobenius determinant',
        'canonical': 'ninefold_frobenius_determinant_fixed_fourfold_term.md',
        'artifact_record': 'artifact_ninefold_frobenius_determinant_fixed_fourfold_term_v1.json',
        'review_record': 'review_ninefold_frobenius_determinant_r24.json',
        'model': (
            'An actual terminal Q-factorial integral projective complex fourfold X with K_X linearly '
            'trivial, integral nef Cartier P, P^4=0 and nef dimension n(X,P)=4, and ample Cartier J. '
            'Assume the reviewed threefold same-actual-multisection bounded signed-axis premise and its '
            'reviewed fourfold scalar implication. Fix an integer q>0 and epsilon=1/256 before selecting '
            'one sufficiently late rational Q=a(P+tJ) on the hypothetical nonbig tail t decreasing to '
            'zero, with epsilon^4/2<=Q^4<=2epsilon^4, a>=q, a>1 and '
            'a/(Q^4)^(1/4)>max{27,63m2,48m3^2}, where mf are the specified Birkar-Zhang '
            'empty-boundary index-one nef Cartier birationality constants. On '
            'Z=P_(XxX)(O(P)_1 plus O(P)_2) put R=Q1+Q2+q xi.'
        ),
        'statement': (
            'The ample R has Seshadri constant at most10 at every smooth torus point. Under the '
            'hypothetical contrary assumption that one such point has Seshadri constant greater '
            'than10, ordinary jets construct a single p^8-column minor for arbitrarily large '
            'good characteristics. That same hypothetical minor has diagonal order greater '
            'than3p^8/4 and at most(15/64+O(1/p))p^8 on one fixed movable curve, a contradiction. '
            'These incompatible orders are conditional on that contrary assumption; no such '
            'minor is asserted to exist unconditionally. The full four-dimensional flag count '
            'retains its factor1/24 and index-uniform error.'
        ),
        'quantifiers': 'Each fixed q followed by a sufficiently late actual term satisfying all stated inequalities; every smooth torus point at that term. Characteristic changes keep that term, its denominators, flag and movable curve fixed. The contradictory minor exists only within the Seshadri>10 contradiction hypothesis.',
        'assumptions': [
            'On the corresponding terminal K-linearly-trivial threefold, the same integral multisection of the one-slot bundle supplies two effective integral Weil cycles differing linearly by plus or minus eP3, both measured on the same normalized terms. The complete reviewed conditional scalar proof is an input, not a newly established unconditional fourfold theorem.',
            'The actual small volume window with epsilon=1/256, the order q then the late term, a>=q, and the high-normalization threshold are all retained. No rescaling of arbitrary volume data is permitted.',
            'Only ordinary HN semipositivity after restriction and its controlled reduction error are used. No all-characteristic strong semistability or all-nef-divisor assertion is assumed.',
            'The same determinant minor, its two complementary weights and the actual nonreduced Frobenius diagonal are used for both order estimates.'
        ],
        'scope': 'Internally reviewed conditional fixed-term obstruction on the ninefold, including the exact two-slot volume and whole high-jet kernel consequences; no assertion of original fourfold nonexistence.',
        'remaining': 'Actual proper fivefold slot fibres, their sliced correspondences, common bounded integral fourfold axes and arbitrary-dimensional nonvanishing are outside this source. Informed-a24 is not imported. Full arbitrary-dimensional absolute and relative ordinary A/B and unmarked C remain open.',
        'extra_owned': ['records/review_ninefold_frobenius_determinant_r24_root_verification.json'],
        'extra_dependencies': [],
        'clarification': 'The source-bearing reviewer required the contradiction hypothesis to be explicit in every standalone summary of the incompatible orders. This publication makes that hypothesis explicit without changing the source body. It does not claim an existing minor with incompatible orders.'
    },
    {
        'slug': 'anticanonical_pencil_a2_klt_centres',
        'object': 'MKC-ANTICANONICAL-PENCIL-A2-AND-KLT-CENTRES',
        'title': 'Actual anticanonical pencils with A2 and normal klt scheme centres',
        'canonical': 'anticanonical_pencil_a2_and_klt_scheme_centres.md',
        'artifact_record': 'artifact_anticanonical_pencil_a2_and_klt_centres_v1.json',
        'review_record': 'review_anticanonical_pencil_a2_klt_centres_r24.json',
        'model': (
            'Original normal projective Q-factorial complex klt real pair (X,Delta), with Delta '
            'effective and nonzero, Cartier Picard number two and K_X+Delta numerically zero. '
            'The anticanonical class is nonzero, nonbig and in the closed movable cone. Fix '
            'an actual smooth projective small marked model U of dimension at least four, '
            'D=-K_U of Iitaka dimension one and two independent actual sections of L=mD, '
            'integer m>=1, with no fixed prime and nonempty integral normal codimension-two '
            'scheme base Z. Assume Z is klt and a very general actual pencil member P is '
            'smooth along all of Z. The detailed A2 surface case has dimension U=4 and '
            'Z smooth apart from finitely many xy=z^3 points.'
        ),
        'statement': (
            'The full binary section identity h0(U,kL)=k+1 and intrinsic h0(P,kZ)=1 hold. '
            'If K_Z is not pseudoeffective or some positive pluricanonical section exists, '
            'the specified restriction D|P has numerical dimension zero and the original '
            'real-labelled rank-two pair reaches a small generated anticanonical model, '
            'with the stated actual-group ordinary absolute domains and unmarked finiteness. '
            'The first negative small modification through Z forces Z uniruled, excluding '
            'all positive plurigenera for this Gorenstein klt centre. In dimension four '
            'surface nonvanishing exhausts the alternatives and K_Z is not pseudoeffective. '
            'The A2 resolution and separated-boundary DHP extension include the exact weak '
            'restricted inequality, even for a canonical unit. The explicit nonbig scroll '
            'example and the separate big positive comparison retain their distinct models.'
        ),
        'quantifiers': 'Every actual marked pair and actual two-section scheme centre satisfying the full hypotheses. The general klt-centre extension requires smoothness of the very general actual member along every point of Z. Surface exhaustion is only in dimension U=4; the positive-plurigenus exclusion extends to klt centre dimensions at least two.',
        'assumptions': [
            'The given real boundary, its support and coefficients, original marking and actual automorphism and pseudo-automorphism groups are retained throughout the endpoint statement.',
            'The pencil is made of actual sections in the specified L=m(-K_U), its scheme base is integral and normal, and the very general member is smooth along all of the klt centre. A normalization of a different base scheme is not substituted.',
            'The DHP argument uses the original member, its separated embedded resolution, the exact effective error and restricted support cap. A unit pluricanonical section is covered by the proved weak inequality.',
            'Surface abundance is used for the dimension-four exhaustion; no arbitrary-dimensional canonical nonvanishing theorem is assumed. The big positive A2 comparison has kappa(D)=4 and lies outside the original kappa(D)=1 model.'
        ],
        'scope': 'Internally reviewed A2 embedded calculation, general normal klt scheme-centre implication, actual first-flip obstruction and original rank-two endpoint under precisely the stated hypotheses.',
        'remaining': 'Higher-dimensional pseudoeffective klt centres with no known positive pluricanonical section, simple elliptic and other non-klt centres, nonreduced scheme bases and the unrestricted arbitrary-dimensional absolute/relative ordinary A+B+C remain open. Informed-b24 is not imported.',
        'extra_owned': ['records/review_anticanonical_pencil_a2_klt_centres_r24_root_verification.json'],
        'extra_dependencies': [],
    },
    {
        'slug': 'k3_point_flags_seven_nine_depth_bound',
        'object': 'MKC-K3-POINT-FLAGS-SEVEN-TO-NINE-AND-DEPTH-BOUND',
        'title': 'Reduced K3 point flags at discrepancies seven to nine and a uniform necessary depth bound',
        'canonical': 'k3_reduced_point_flags_seven_to_nine_and_depth_bound.md',
        'artifact_record': 'artifact_k3_point_flags_seven_nine_depth_bound_v1.json',
        'review_record': 'review_k3_point_flags_seven_nine_depth_bound_r24.json',
        'model': K3_MODEL + ' In this result C is reduced. The full original residual Milnor identity and total original Milnor number48 also hold as reconstructed in the source.',
        'statement': (
            'The actual fibre valuation cannot have base log discrepancy7,8 or9. The discrepancy7 '
            'central line plus three common-tangent twisted cubics exists on D, but its global '
            'quadratic section capacity is at most204 against239 required on the same original '
            'threefold. The whole original three-variable Jacobian ideal, constrained '
            'simultaneously by the last point valuation and the actual valuation, bounds every '
            'deeper flag by at most18 initial closed-point blowups and base log discrepancy '
            'at most52. This is a necessary numerical bound with continuous centres and '
            'no asserted realization at either endpoint.'
        ),
        'quantifiers': 'Every reduced-C point flag on the original degree-ten split smooth-hull branch. All regular offsets and the specified nonlinear quadratic key are allowed. The bounds count necessary numerical candidates only, not all valuations in other branches and not realizations at the endpoints.',
        'assumptions': [
            K3_MODEL + ' C is reduced.',
            'The same original two Euler lengths and full residual identity 47+sum(mu(C,p)+mu(b_p))=204+mu_X(x), with sum_y mu_X(y)=48, are used. The whole three-variable critical-value germ b_p is retained.',
            'Both valuations constrain the same original Jacobian ideal. The monomial union has no repeated elements; no separate colength lower bounds are added without their overlap being removed.',
            'Surface graded-space bounds allow curved regular coordinates and arbitrary t-dependent global-section corrections. The explicit central divisor is not asserted to be an original threefold.'
        ],
        'scope': 'Different-mathematical-author reviewed discrepancy7-9 exclusions and a finite necessary numerical range for deeper reduced point flags, with an independent exact checker importing no author checker.',
        'remaining': 'Both discrepancy10 flags, remaining deeper flags, continuous centres, nonreduced C and other central supports/presentations remain outside this source. Independent25 is not imported. Full arbitrary-dimensional absolute and relative ordinary A/B and unmarked C remain open.',
        'extra_owned': ['main/k3_point_flags_r24_recompute.py'],
        'extra_dependencies': [],
        'clarification': 'Root is a different mathematical author from the independent24 source and performed the bearing proof review, but prepared the source envelope and this publication. That review is not an independent editorial approval of Root packaging. A different worker must compare this exact publication before registration.'
    },
]


def prepare(c, existing_materials):
    records = BASE / 'records'
    publication_version = c.get('publication_version', 1)
    publication_stem = c['slug'] + f'_publication_v{publication_version}'
    original = json.loads((ROOT / records / c['artifact_record']).read_text())
    review = json.loads((ROOT / records / c['review_record']).read_text())
    assert review['verdict'] == 'approve' or (
        c.get('corrects_changes_required_wrapper') is True and review['verdict'] == 'changes-required'
    )
    source = Path(original['note_ref']['path'])
    source_bytes = (ROOT / source).read_bytes()
    assert sha(source_bytes) == original['note_ref']['sha256']
    bound_files = list((ROOT / RUN / 'studio/reviews' / review['review_id']).glob('*.json'))
    assert len(bound_files) == 1
    bound = bound_files[0].relative_to(ROOT)
    assert ref(bound)['sha256'] == ref(records / c['review_record'])['sha256']
    canonical = ARCHIVE / c['canonical']
    source_text = source_bytes.decode()
    changes = []
    for old in dict.fromkeys(re.findall(r'\]\(([^)]+)\)', source_text)):
        if re.match(r'(?:https?:|mailto:|#)', old):
            continue
        target = (ROOT / source.parent / old).resolve()
        assert target.is_file(), (source, old)
        new = os.path.relpath(target, ROOT / canonical.parent)
        count = source_text.count('](' + old + ')')
        changes.append({'kind': 'local-link-relocation', 'old': old, 'new': new, 'count': count, 'target_ref': ref(target.relative_to(ROOT))})
    retained = source_text
    for ch in changes:
        retained = retained.replace('](' + ch['old'] + ')', '](' + ch['new'] + ')')
    reversed_copy = retained
    for ch in reversed(changes):
        reversed_copy = reversed_copy.replace('](' + ch['new'] + ')', '](' + ch['old'] + ')')
    assert reversed_copy.encode() == source_bytes
    prefix = (
        f"# {c['title']}\n\n"
        '## Exact model and reviewed conclusion\n\n' + c['model'] + '\n\n' + c['statement'] + '\n\n'
        '## Quantifiers and assumptions\n\n' + c['quantifiers'] + '\n\n' +
        '\n'.join('- ' + a for a in c['assumptions']) + '\n\n'
        '## Scope and remaining obligations\n\n' + c['scope'] + '\n\n' + c['remaining'] + '\n\n'
        '## Provenance and complete retained proof\n\n'
        f"The complete source `{source.as_posix()}` has SHA-256 `{sha(source_bytes)}`. "
        f"The full source-bearing review is `{review['report_ref']['path']}`, SHA-256 `{review['report_ref']['sha256']}`, "
        f"by `{review['reviewer_agent_id']}`, bound in `{bound.as_posix()}`. "
        'The complete source follows. Only its local Markdown link destinations are relocated, with a reversible '
        'byte-copy manifest. Its original candidate-status wording records its historical author state; the '
        'different-author bearing review supplies the later assessed scope. Publication registration additionally '
        'requires a different worker to compare this exact full package. No later candidate is silently imported.\n\n' +
        (c.get('clarification', '') + '\n\n' if c.get('clarification') else '') +
        '---\n\n'
    ).encode()
    put(canonical, prefix + retained.encode())
    copy_path = records / (publication_stem + '_copy_manifest.json')
    copy = {
        'canonical_ref': ref(canonical), 'source_ref': ref(source),
        'source_bytes': len(source_bytes), 'prefix_bytes': len(prefix), 'prefix_sha256': sha(prefix),
        'retained_source_bytes': len(retained.encode()), 'retained_source_sha256': sha(retained.encode()),
        'source_retained_complete': True, 'reverse_relocation_recovers_source_byte_for_byte': True,
        'changes': changes, 'scope': c['scope'], 'remaining_obligations': c['remaining']
    }
    put_json(copy_path, copy)
    evidence = [ref(source), review['report_ref'], ref(bound), ref(copy_path)]
    evidence += original.get('evidence_refs', [])
    evidence += [ref(BASE / p) for p in c['extra_owned'] + c['extra_dependencies']]
    unique = {}
    for e in evidence:
        assert ref(e['path']) == e, e
        unique[e['path']] = e
    evidence = list(unique.values())
    obj = {
        'object_id': c['object'], 'version': 1, 'title': c['title'], 'kind': 'theorem',
        'truth_status': 'proved', 'model': c['model'], 'statement': c['model'] + ' ' + c['statement'],
        'quantifiers': c['quantifiers'], 'assumptions': c['assumptions'], 'scope': c['scope'],
        'objections': c['remaining'], 'body': ref(canonical), 'evidence': evidence,
        'sources': ['Complete exact frozen source and its cited primary literature.',
                    'Full different-mathematical-author bearing review, bound exact declaration and reproducible evidence.',
                    'No later round is imported; full source and review govern every definition and conditional application.']
    }
    dependency_paths = {x['path'] for x in original.get('evidence_refs', [])}
    explicit_owned = {source.as_posix(), review['report_ref']['path'], bound.as_posix(), copy_path.as_posix()}
    explicit_owned |= {(BASE / p).as_posix() for p in c['extra_owned']}
    # The source's own executable belongs here if not already registered; earlier
    # source papers/checkers remain evidence dependencies, never re-assigned.
    source_round = '024' if 'seven_nine' in c['slug'] else '023'
    for e in evidence:
        if e['path'].endswith('.py') and source_round in e['path'] and e['path'] not in existing_materials:
            explicit_owned.add(e['path'])
    materials = [ref(canonical)] + [e for e in evidence if e['path'] in explicit_owned and e['path'] not in existing_materials]
    batch = {'schema': 2, 'objects': [obj], 'materials': [
        {**e, 'disposition': 'objects', 'object_ids': [c['object']],
         'reason': 'Complete canonical/source proof, full bearing report and bound declaration, exact copy provenance or directly reproducible evidence.'}
        for e in materials], 'edge_files': []}
    batch_path = records / (publication_stem + '_registration.json')
    put_json(batch_path, batch)
    edge_path = EDGE / (c['slug'] + ('_context' if publication_version == 1 else f'_context_v{publication_version}') + '.json')
    edge = {
        'edge_id': 'mkc-' + c['slug'].replace('_', '-') + '-context' + ('' if publication_version == 1 else f'-v{publication_version}'), 'kind': 'motivates',
        'status': 'accepted', 'premises_mode': 'all', 'source_ids': [c['object']], 'target_ids': ['MKC-ULTIMATE'],
        'conditions': c['model'] + ' ' + ' '.join(c['assumptions']),
        'scope': 'Context only. ' + c['scope'] + ' No unrestricted parent implication.',
        'explanation': c['statement'],
        'roles': {c['object']: c['title'], 'MKC-ULTIMATE': 'Full arbitrary-dimensional absolute and relative ordinary actual effective A/B and unmarked minimal-model/contraction finiteness.'},
        'evidence': [ref(canonical), review['report_ref']], 'relation_mode': 'context',
        'reviewed_by': '/root (scope mapping); ' + review['reviewer_agent_id'] + ' (full mathematical source review).',
        'review_note': c['remaining'] + ' Exact publication comparison is required before adoption.'
    }
    put_json(edge_path, edge)
    note_path = BASE / 'main' / (publication_stem + '.md')
    put(note_path, '# Exact publication package — ' + c['title'] + '\n\n' + c['model'] + '\n\n' +
        c['statement'] + '\n\n' + c['quantifiers'] + '\n\n' + c['remaining'] + '\n\n' +
        c.get('clarification', '') + '\n\n' +
        f"Canonical `{canonical.as_posix()}` retains the complete source. Exact source/body/review/code pins, reverse-copy manifest, proposed registration and context edge are frozen with this note. "
        'The different-author source bearing review is distinct from the required exact publication comparison. '
        'No copying, comparison, registration or checkpoint creates a new mathematical research round.\n')
    artifact_path = records / ('artifact_' + publication_stem + '.json')
    artifact = {
        'artifact_id': c['object'] + f'-PUBLICATION-V{publication_version}', 'line': 'main', 'state': 'established',
        'kind': 'Exact complete publication of reviewed source with original-model hypotheses and explicit remaining scope',
        'statement': c['model'] + ' ' + c['statement'], 'note_ref': ref(note_path),
        'authors': original['authors'] + ['/root'], 'applications': [], 'unpaid_obligation_ids': [],
        'evidence_refs': [ref(canonical)] + evidence,
        'publication_refs': [ref(batch_path), ref(edge_path)]
    }
    # edge-bind is run before the artifact is submitted; Root updates its one edge
    # reference to the bound edge digest in a separate serial operation.
    put_json(artifact_path, artifact)
    return {'slug': c['slug'], 'artifact_id': artifact['artifact_id'], 'artifact_record': artifact_path.as_posix(),
            'batch': batch_path.as_posix(), 'edge': edge_path.as_posix(), 'canonical_ref': ref(canonical),
            'source_ref': ref(source), 'source_review': bound.as_posix(), 'copy_manifest': copy_path.as_posix()}


if __name__ == '__main__':
    registry = json.loads((ROOT / 'research/registry.json').read_text())
    existing = {m['path'] for m in registry['materials']}
    outputs = [prepare(c, existing) for c in CONFIG]
    put_json(BASE / 'records/reviewed_r23_r24_publications_preparation.json', outputs)
    print(json.dumps(outputs, ensure_ascii=False, indent=2))
