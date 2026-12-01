"""Prepare exact full copies of the two independently reviewed r24 sources."""
import json
from prepare_reviewed_r23_r24_publications import ROOT, BASE, prepare, put_json

CONFIGS = [
    {
        'slug': 'fivefold_slot_multiplicity_fourfold_signed_axes',
        'object': 'MKC-FIVEFOLD-SLOT-MULTIPLICITY-FOURFOLD-SIGNED-AXES',
        'title': 'Actual fivefold slots and bounded signed axes on one terminal fourfold',
        'canonical': 'fivefold_slot_multiplicity_and_fourfold_signed_axes.md',
        'artifact_record': 'artifact_fivefold_slot_multiplicity_fourfold_signed_axes_v1.json',
        'review_record': 'review_fivefold_slot_multiplicity_fourfold_axes_r25.json',
        'model': (
            'Fix an integral normal projective complex Q-factorial terminal fourfold X with K_X linearly trivial, '
            'an integral nef Cartier P with P^4=0 and nef dimension n(X,P)=4, and an ample Cartier J. '
            'Set epsilon=1/256. The actual rational Cartier terms are Q=a(P+tJ), a,t>0 rational, t tending to zero, '
            'with epsilon^4/2<=Q^4<=2epsilon^4. Retain the reviewed lower-dimensional input: on terminal '
            'Q-factorial K-linearly-trivial threefolds with integral nef N^3=0 and n(N)=3, the two bounded '
            'effective signed axes come from one multisection and the same normalized term. Its reviewed '
            'consequence is bigness of K_Y+N_Y on the actual smooth non-uniruled measured projective threefold '
            'for integral nef Cartier N_Y of full nef dimension. The scalar fourfold and fixed-term ninefold '
            'Seshadri implications in the complete source are used with exactly those inputs. The auxiliary '
            'integer q>2*20^9/(315*epsilon^8) is fixed before selecting a sufficiently late term satisfying '
            'all the source thresholds; it is not allowed to vary during the fixed-term argument.'
        ),
        'statement': (
            'For every sufficiently late actual Q there is an integral fourfold F in P_X(O plus O(P)), '
            'meeting the complement of both axes and generically finite of degree e>0 over X. The two '
            'axes on this same F push to effective integral Weil divisors D0 and Dinf on this same X '
            'with D0-Dinf linearly equivalent to eP and 0<=Q^3 D_i<=60*epsilon^4=15/1073741824. '
            'The proof controls entire moving jet kernels, actual fivefold slot fibres and the original '
            'two-projection correspondences, with all conductor and measured canonical errors retained. '
            'If additionally the Cartier Picard number is two, P is numerically equivalent to an effective '
            'rational Cartier divisor. This last consequence is numerical effectivity, and does not assert '
            'a nonzero section of the prescribed line bundle or its semiampleness.'
        ),
        'quantifiers': (
            'For each sufficiently late Q on the stated tail, both axes and the positive linear difference '
            'are measured on one common F at that term. F, e and the fixed-term finite-cover data may vary '
            'with Q. Either pushed divisor may be zero. No single F for all t or uniform open cover across '
            'the tail is asserted. The Picard-two conclusion applies only with that additional hypothesis.'
        ),
        'assumptions': [
            'The complete original fourfold, integral Cartier line, nef-dimension-four condition, small-volume interval and epsilon=1/256 remain part of every quantitative assertion.',
            'The lower threefold same-multisection signed-axis premise and its measured adjoint consequence are retained explicitly; neither independent bounds on unrelated models nor an arbitrary fourfold abundance theorem substitutes for them.',
            'All multiplicities use the entire upper and lower kernels before evaluation and restriction to the actual five-dimensional slot; the residual correspondence retains both original dominant projections and the same testing class.',
            'The measured fourfold adjoint is proved big only after a realized cover pair forces an abelian birational model. The source and bearing review explain the required regularly acting abelian group with countably many cosets and disclose the primary-access limit for one Hanamura reference.',
            'The signed difference is linear equivalence of actual pushed Weil cycles, while the final rank-two consequence is only numerical equivalence to an effective rational Cartier divisor.'
        ],
        'scope': 'Conditional actual-model local theorem, with a separate rank-two numerical-effectivity consequence; complete different-author bearing proof approved.',
        'remaining': (
            'The actual-line-bundle nonvanishing and section-lifting step from the effective numerical prime, '
            'general fourfold abundance, other original models and full arbitrary-dimensional absolute/relative '
            'ordinary effective A/B for the actual groups and unmarked C remain open. No informed-a25 new '
            'prime/conductor lifting candidate is imported into this publication.'
        ),
        'extra_owned': ['records/review_fivefold_slot_multiplicity_fourfold_axes_r25_root_verification.json',
                        'informed-a/fivefold_slot_multiplicity_checks_r24.py',
                        'records/fivefold_slot_multiplicity_r24_root_replay.json'],
        'extra_dependencies': [],
        'clarification': (
            'The exact source-bearing report covers every step of the original moving incidence, actual '
            'slot adjunction, finite covers, group orbits and measured abelian resolution. Its report '
            'discloses that the 1988 Hanamura publisher full text was not directly readable and supplies '
            'an alternative reconstruction of the exact required group assertion from accessible '
            'Prokhorov–Shramov primary theorems. The complete report is retained as evidence. This '
            'publication requires a different worker to compare all exact canonical and standalone '
            'claims before formal registration; that comparison adds no research round.'
        ),
    },
    {
        'slug': 'anticanonical_pencil_simple_elliptic_centre',
        'object': 'MKC-ANTICANONICAL-PENCIL-SIMPLE-ELLIPTIC-CENTRE',
        'title': 'An ordinary simple elliptic centre on an actual anticanonical pencil',
        'canonical': 'anticanonical_pencil_simple_elliptic_centre.md',
        'artifact_record': 'artifact_anticanonical_pencil_simple_elliptic_centre_v1.json',
        'review_record': 'review_anticanonical_pencil_simple_elliptic_r24.json',
        'model': (
            'Start with an absolute normal projective complex Q-factorial klt pair (X,Delta), effective '
            'real nonzero Delta, K_X+Delta numerically zero and Cartier Picard number two. Its anticanonical '
            'class is nonzero, nonbig and closed movable. Fix an actual smooth projective marked small '
            'fourfold U, with the actual Cartier D=-K_U of Iitaka dimension one. Two actual sections of '
            'L=mD, integer m>=1, have no common prime; their nonempty codimension-two scheme base Z is '
            'integral, normal, smooth except at one point analytically x^3+y^3+z^3=0. The source proves '
            'that one very general original member P is smooth and integral and that the companion cuts '
            'the actual Cartier Z on it. A separate wider lemma assumes any smooth integral projective '
            'complex threefold P, nonzero effective Cartier Z, K_P Q-linearly equivalent to tZ for rational '
            't>=0 and h0(P,kZ)=1 for every positive integer k; it does not assert those hypotheses for '
            'an arbitrary nonreduced-base pencil.'
        ),
        'statement': (
            'On the actual member h0(P,kZ)=1 for all k>0, every fixed Cartier twist h0(P,T+aZ) is bounded '
            'and eventually constant, and Nakayama integer fixed-ample-twist kappa_sigma(P,D restricted '
            'to P)=0. The original marked fourfold admits a finite negative small programme to a '
            'generated anticanonical marking, giving the established scoped ordinary absolute domains '
            'for actual numerical automorphism and pseudoautomorphism groups, support/coefficient '
            'variants, unmarked model and contraction finiteness and the prior marked weak-target '
            'conclusions for the original real pair. Necessarily m=1, K_P is linearly trivial and '
            'h1(O_P)=0. The resolved centre is ruled over an elliptic curve, and its exceptional plane '
            'cubic maps isomorphically to the ruling base; K_Z is not pseudoeffective and all its positive '
            'plurigenera vanish. Under the analogous same hypotheses with only ordinary triple points, '
            'at least two such isolated singular points are impossible. The wider threefold lemma gives '
            'the same bounded fixed-twist conclusion without requiring reducedness or normality of '
            'its effective Cartier Z. The complete proof also computes the conditional restricted '
            'ambient DHP order test and constructs an actual nonbig negative scroll and a separate '
            'ample positive comparison.'
        ),
        'quantifiers': (
            'One same very general original member has all intrinsic counts and bounds for every fixed '
            'Cartier twist. The broader lemma retains its own smooth-member and full-system hypotheses. '
            'The finite small programme is obtained before using the first source flipping locus '
            'containing the generic point of the still birational centre. The nonbig restricted series '
            'is empty at small perturbations; a zero restricted negative part is asserted only on the '
            'separate ample comparison. The endpoint consequence remains within the stated absolute '
            'rank-two fourfold scope.'
        ),
        'assumptions': [
            'Keep the original real-labelled klt pair, actual smooth small marking, actual Cartier pencil, Iitaka-one full binary system and integral normal ordinary Fermat triple scheme centre.',
            'The fixed-twist argument uses the classical threefold log MMP and log abundance with Matsuki\'s correction; it retains all effective exceptional terms and uses equality of effective divisors from the entire one-dimensional system.',
            'The numerical dimension is Nakayama\'s integer fixed-ample-twist definition, valid here without nefness of the original member restriction; good-model use includes Fujino\'s corrected theorem for the rational auxiliary klt adjoint.',
            'The natural SNC derived restriction and both adjunction sequences are required: uniruledness of the resolution alone does not prove singular-surface canonical non-pseudoeffectivity. All-degree squared-log-form descent excludes multisection degree at least two.',
            'The DHP test retains the actual restricted ambient negative part, the negative exceptional pushdown ideal, simultaneous ambient and restricted orders and the printed non-strict inequality. Empty restricted systems are not assigned cap zero.',
            'The positive projective comparison has ample anticanonical class and Iitaka dimension four and is separate from the nonbig original theorem.'
        ],
        'scope': 'Actual absolute rank-two marked-fourfold centre theorem and separate bounded-twist lemma for smooth threefolds, with a complete different-mathematical-author bearing reconstruction.',
        'remaining': (
            'Ordinary quartic and higher points, other singularity types, nonnormal or nonreduced scheme '
            'base existence with the needed smooth member, higher-dimensional good-model inputs and '
            'full unrestricted arbitrary-dimensional absolute/relative ordinary effective A/B for the '
            'actual groups and unmarked C remain open. No new informed-b25 quartic candidate is imported.'
        ),
        'extra_owned': ['records/review_anticanonical_pencil_simple_elliptic_r24_root_verification.json',
                        'informed-b/anticanonical_pencil_simple_elliptic_checks_r24.py',
                        'records/anticanonical_pencil_simple_elliptic_r24_author_replay.json',
                        'records/anticanonical_pencil_simple_elliptic_r24_root_replay.json'],
        'extra_dependencies': [],
        'clarification': (
            'Root independently reconstructed the entire new mathematical proof, including the natural '
            'SNC cohomology map, Bochner step and invariant squared-log-form descent. Root also prepared '
            'this publication, so a different worker must compare its exact canonical and standalone '
            'scope before registration. The classical abundance citation is read with Matsuki\'s '
            'correction (https://arxiv.org/pdf/math/0302360); the preserved source and full review '
            'record this bibliographic clarification without assuming arbitrary-dimensional abundance.'
        ),
    },
]

if __name__ == '__main__':
    registry = json.loads((ROOT / 'research/registry.json').read_text())
    existing = {x['path'] for x in registry['materials']}
    result = [prepare(config, existing) for config in CONFIGS]
    put_json(BASE / 'records/fivefold_and_simple_elliptic_publications_preparation.json', result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
