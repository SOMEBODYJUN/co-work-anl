"""Create seven complete scoped publications, then freeze for another editor.

Only new, not-yet-frozen packages are prepared. Complete proof copying and
ownership use the prior reviewed factory. A separate exact transport manifest
replaces the three historical raw I28 paths by their committed lossless archive
before any artifact is recorded. Existing proofs, records and gates are unchanged.
"""
from pathlib import Path
import hashlib
import json
import subprocess

import prepare_reviewed_r25_r29_publications as P

ROOT, BASE, RUN = P.ROOT, P.BASE, P.RUN

SCROLL = (
    'Over C use the exact smooth weighted hypersurface V: '
    'x^2+y^3+z^6+wv^5+w^6=0 in P(3,2,1,1,1) for d=1, or '
    'x^2+y^4+z^4+wv^3+w^4=0 in P(2,1,1,1,1) for d=2; '
    'H=O_V(1). In the quotient scroll P_V(O plus H plus H), '
    'with tautological xi and coordinates a,b,c of classes xi,xi-H,xi-H, '
    'take U: wa^2+abQ_b+acQ_c+b^2C_bb+bcC_bc+c^2C_cc=0. '
    'Q_b,Q_c are degree-two H sections and the three C are degree-three '
    'H sections, in the nonempty general open where U and both coordinate '
    'primes are smooth, the general conic is smooth connected and no plane '
    'fibre occurs, with Q_b(o),Q_c(o) nonzero at the vertex. '
    'D=xi-H, P_b=(b=0)|_U, P_c=(c=0)|_U and the actual real boundary '
    'is lambda P_b+(1-lambda)P_c for each fixed0<lambda<1. '
    'No numerical boundary replacement or independently altered prime is allowed.'
)
SIX = (
    'Use the d=2 row of the preceding explicit weighted-scroll construction, '
    'with all five coefficient sections general in the systems pulled back '
    'from P3 and in the same simultaneous smoothness/conic open. '
    'The involution j negates x and fixes the two actual coordinate primes. '
    'For a complex elliptic curve E with End(E)=Z and a nonzero '
    'epsilon in E[2], set t=(epsilon,0) and M=(U times E^2)/<(j,T_t)>. '
    'This is the actual free etale degree-two quotient, with the descended '
    'individual real boundary lambda P_b+(1-lambda)P_c,0<lambda<1. '
    'The actual covering marking, line bundles and translations are retained.'
)
FOUR_CONDUCTOR = (
    P.FOUR+' For the conductor conclusion T is an existing nef integral '
    'Cartier prime. Its only non-plt locus is the connected smooth ordinary '
    'double surface Z in X_sm; V is smooth along connected conductor D, '
    'pi:D->Z is connected etale of degree two with its actual sign line, '
    'and L=K_V+D is the actual semiample Cartier log line defining a curve '
    'map. Its restriction D->B is connected, and the smooth general '
    'surface is elliptic ruled with one connected elliptic bisection. '
    'The separate product theorem is for complex projective klt X with '
    'numerical K_X=0 and dimension minus augmented irregularity at most '
    'three, and a nef Cartier line possessing an actual effective positive power.'
)

CONFIG = [
    P.config(
        'fourfold_ramified_two_section_residues_and_lifting',
        'Ramified two-section conductors: original-base residues and actual Cartier lifts',
        'artifact_fourfold_ramified_two_section_residues_lifting_v1_revision2.json',
        'informed-b/review_ramified_residue_revision2_r31.json',
        'informed-a/fourfold_ramified_two_section_residues_and_lifting_r29.md',
        P.FOUR+' T is an existing nef integral prime Cartier divisor, '
        'with connected smooth ordinary double surface Z in X_sm, plt '
        'elsewhere. Its normalization is smooth along connected conductor '
        'D, whose ordering D->Z is connected etale of degree two with its '
        'actual sign line. The actual semiample Cartier L=K_V+D defines '
        'f:V->B; D->B factors through connected u:D->Bprime and a branched '
        'degree-two h:Bprime->B. The smooth general surface of f is '
        'elliptic ruled with two disjoint degree-one sections. Where a '
        'smooth branch is required, u is smooth on that whole fibre and '
        'f is smooth along it, exactly as in the retained source.',
        'Every k>=1 has the single theta-signed O_B residue direct image. '
        'The second iota sign is imposed on global sections alone. One '
        'specified smooth ramification fibre rules out fibrewise ordering. '
        'The full rational-base semiampleness and actual kT lift with '
        'k<=4 retain both smooth branch fibres; the higher-genus '
        'Euler-characteristic claims retain smoothness at every branch '
        'and precisely the stated zero-Euler trivial-Hodge exceptions. '
        'Projective normalization/pinch controls do not assert compact '
        'original fourfold realization.',
        'Singular branch fibres and the residual positive-genus '
        '(2,2)/(4,0) cases remain unpaid in this exact historical source; '
        'later A30/A31 arguments are not imported. General fourfold '
        'abundance is not asserted.',
        ['informed-a/ramified_two_section_checks_r29.py',
         'informed-b/ramified_conductor_independent_checks_r31.py',
         'informed-b/ramified_residue_revision2_comparison_r31.py',
         'records/ramified_two_section_r31_bearing_binding_verification.json',
         'records/ramified_residue_revision2_r31_binding_verification.json'],
        bearing='informed-b/review_ramified_two_section_residues_and_lifting_r31.json',
        special='The full B31 bearing review returned changes-required '
        'for the REV1 envelope because the second sign is generally not '
        'O_B-linear. The unchanged manuscript already distinguishes the '
        'single eigensheaf and simultaneous global sections. The same '
        'reviewer approves the exact REV2 one-sentence replacement; '
        'the adverse history and full source are retained.'),
    P.config(
        'k3_mixed_normal_all_centres',
        'All original centres of the mixed-normal cubic K3 family',
        'artifact_k3_mixed_normal_all_centres_exclusion_v1.json',
        'records/review_k3_mixed_normal_all_centres_r30.json',
        'independent/round030.md',
        P.K3+' On the fixed hull use M=X1+lambda X2+eta X3, '
        'Q=s^2+t(M+tX0)^2+sum t^jG_j, and all original kernels '
        'G_j in H0(2H tensor m_p^(5-j)),j=1,2,3, of dimensions6,13,19.',
        'Every complex lambda,eta and all38 original coefficients, at '
        'every possible original centre, including all finite offsets and '
        'all-length straight or specified quadratic-graph flags. The '
        'changed nonlinear normal X1+X2+X4 is limited here to its exterior '
        'and the single actual closed nonsquare example stated in this source.',
        'The nonlinear normal all-coefficient theorem belongs to the '
        'separate I31 source and is not imported. Compact original '
        'realizations, discriminant-contact survivors and other presentations '
        'remain unpaid.',
        ['independent/round030_mixed.py','main/k3_mixed_normal_root_checks_r30.py',
         'records/k3_mixed_normal_r30_root_replay.json'],
        special='Historical raw I28 replay inputs are represented by the '
        'committed lossless archive, inventory and exact missing-only '
        'materializer in the separate source-transport manifest; their '
        'original bytes and old frozen references are unchanged.'),
    P.config(
        'fourfold_irregular_product_conductor_quartic_lifting',
        'Actual irregular nef-effective lines and connected conductor quartic lifting',
        'artifact_fourfold_irregular_product_conductor_quartic_lifting_v1.json',
        'informed-b/review_irregular_product_and_conductor_quartic_r29.json',
        'informed-a/fourfold_irregular_product_and_conductor_quartic_lifting_r28.md',
        FOUR_CONDUCTOR,
        'Every actual line satisfying the separate effective-power product '
        'hypotheses is semiample as that line. In the original fourfold '
        'connected-restriction elliptic-bisection case, T is semiample and '
        'n_X(P)=2; for q(X)=0 an original2T or4T has a second section. '
        'Only an additional assumption n_X(P)=4 creates a contradiction. '
        'The projective spectral and pinch controls retain their conditional '
        'compact-realization status and exact signed normal identities.',
        'Ramified conductor Stein degree two, singular conductors, other '
        'general fibres and a prescribed numerical class without actual '
        'effectivity are outside this source; A29/A30/A31 are not imported.',
        ['informed-a/conductor_quartic_lifting_checks_r28.py',
         'informed-b/conductor_quartic_independent_check_r29.py',
         'records/irregular_product_conductor_quartic_r29_binding_verification.json']),
    P.config(
        'elliptic_scroll_global_chambers_and_targets',
        'The two original elliptic-scroll fourfolds: ordinary chambers and every fixed base',
        'artifact_elliptic_scroll_global_chambers_unmarked_targets_v1.json',
        'informed-a/review_elliptic_scroll_global_chambers_r29.json',
        'informed-b/elliptic_scroll_global_chambers_and_targets_r28.md',
        SCROLL,
        'For both d=1,2 on the full specified general open and every actual '
        'fixed real coefficient, the actual graph, normal small plus model '
        'and non-Q-factorial wall have precisely the source cones, faithful '
        'group images and source-dependent connected regular and nonextracting '
        'weak target lists. Quantify over every projective surjective map '
        'to an integral normal quasi-projective base, preserving finite last '
        'Stein maps. The wall has its own Cartier space and actual real '
        'adjoint, although K_W is not individually Q-Cartier.',
        'These family theorems do not classify arbitrary elliptic scrolls, '
        'higher-rank first factors or nonpolyhedral quotient targets. '
        'The separate B28 sixfold statement and B29 extension are not '
        'silently included; d=1 embedded scheme fibres are not replaced by '
        'their reduced supports.',
        ['informed-b/elliptic_scroll_global_chambers_checks_r28.py',
         'informed-a/elliptic_scroll_chambers_independent_r29.py',
         'records/informed_a_round029_completion_verification.json']),
    P.config(
        'elliptic_scroll_diagonal_quotient_ordinary_cones',
        'The specified free diagonal sixfold: ordinary cones and prescribed mixed bases',
        'artifact_elliptic_scroll_free_diagonal_quotient_ordinary_cones_v1.json',
        'informed-a/review_elliptic_scroll_diagonal_quotient_r29.json',
        'informed-b/elliptic_scroll_diagonal_quotient_r28.md',
        SCROLL+' In this statement select only its invariant d=2 subfamily. '+SIX,
        'For each exact quotient, compute its actual numerical space and '
        'ordinary effective intersections including rational-radical real '
        'forms. The displayed congruence subgroup is a realized subgroup, '
        'not a proved equality with the entire absolute numerical image in '
        'this historical source. Relative assertions concern precisely the '
        'fixed mixed bases S_ell in that source and preserve their actual '
        'finite target actions and the distinction between E and E/<epsilon>.',
        'Complete absolute and every-base group equality, strong domains '
        'and unmarked target exhaustion are still unpaid in this historical '
        'source; later B29 conclusions are not imported.',
        ['informed-b/elliptic_scroll_global_chambers_checks_r28.py',
         'informed-a/elliptic_scroll_chambers_independent_r29.py',
         'records/informed_a_round029_completion_verification.json']),
    P.config(
        'sixfold_diagonal_quotient_all_bases_domains_targets',
        'The original diagonal sixfold: full actual groups, ordinary domains and all targets',
        'artifact_sixfold_diagonal_quotient_all_bases_domains_targets_v1.json',
        'informed-a/review_sixfold_all_bases_domains_targets_r30.json',
        'informed-b/sixfold_quotient_section_algebras_and_domains_r29.md',
        SCROLL+' Select only the invariant d=2 coefficient subfamily. '+SIX,
        'Every quotient in that nonempty prescribed open, each actual '
        '0<lambda<1 boundary and every projective surjective structure '
        'map to an integral normal quasi-projective base, including its '
        'finite final Stein map. Use the full faithful numerical images '
        'of the actual coefficient-preserving groups, ordinary cone '
        'intersections and actual marked section algebras with all '
        'Picard twists. Absolute weak targets are exactly three and '
        'connected regular targets exactly16 up to genuine isomorphism; '
        'the complete fixed-base distinctions are the precise section8 tables.',
        'Elliptic cubes, arbitrary powers, other abelian isogeny factors, '
        'positive-Picard-variety first factors and arbitrary original '
        'models are not settled here; B30/B31 are not imported.',
        ['informed-b/sixfold_congruence_and_target_checks_r29.py',
         'informed-a/sixfold_all_bases_independent_r30.py',
         'records/sixfold_all_bases_r30_bearing_binding_verification.json']),
    P.config(
        'k3_nonlinear_normal_all_centres',
        'All original centres of the nonlinear-normal cubic K3 families',
        'artifact_k3_nonlinear_normal_all_centres_exclusion_v1.json',
        'records/review_k3_nonlinear_normal_all_centres_r31.json',
        'independent/round031.md',
        P.K3+' On the fixed original hull take '
        'M=X1+lambda X2+eta X3+gamma X4+mu X5+kappa X6 with X0 '
        'coefficient zero, Q=s^2+t(M+tX0)^2+sum t^jG_j and the '
        'unchanged original6/13/19-dimensional quadratic kernels at p.',
        'Every complex five-tuple and all38 original coefficients at '
        'every possible original centre, with all stated original-field '
        'competitors and complete same-equation lattices. The normalized '
        'X2 and X3 boundary families have their separate hypotheses and '
        'quantifiers;6/38 is one actual X3 equation, not a universal '
        'second index. The displaced X0+X1+X2+X4 case remains a diagnostic.',
        'The displaced full family, later X4/X5 lattice results, other '
        'normal directions, compact original realizations and actual '
        'contact fulfillment are not inferred here. I32/I33 are not imported.',
        ['independent/round031_nonlinear.py',
         'main/k3_nonlinear_normal_root_checks_r31.py',
         'records/k3_nonlinear_normal_r31_root_replay.json'],
        special='Historical raw I28 replay inputs retain their exact '
        'archive representation and missing-only materializer, as in '
        'the separate source-transport manifest. No original frozen text '
        'is normalized or silently omitted.'),
]

OLD_CLEAN_STATUS = P.clean_status


def clean_status(statement):
    statement, changes = OLD_CLEAN_STATUS(statement)
    replacements = [
        ('this candidate excludes', 'this result excludes'),
        ('The candidate proves', 'The result proves'),
        ('Complete different-author bearing review is pending.', ''),
        ('Complete different-author bearing review remains pending.', ''),
        ('Complete different-author bearing review of this new source is pending.', ''),
        ('Full different-author bearing review is required.',
         'Full different-author bearing review has been completed for exactly this restricted source.'),
        ('These are original-model family theorems, pending full different-author bearing review;',
         'These are internally independently reviewed original-model family theorems;'),
        ('The authors reconstruct the arguments but a full different-author bearing review is pending; the two B28 prerequisite reviews remain separate.',
         'The full new proof has a distinct different-author bearing approval; the two B28 prerequisite reviews remain separate.'),
    ]
    for old, new in replacements:
        if old in statement:
            changes.append({'old': old, 'new': new, 'count': statement.count(old)})
            statement = statement.replace(old, new)
    return statement.strip(), changes


def add_exact_archive_transport(package):
    """Finalize a new unfrozen package without exposing untracked raw refs."""
    artifact_path = Path(package['artifact_record'])
    batch_path = Path(package['batch'])
    artifact = P.load(artifact_path)
    batch = P.load(batch_path)
    index = P.load(RUN/'studio.json')
    assert artifact['artifact_id'] not in index['artifacts']
    raw_paths = {
        str(BASE/'independent/round028.md'),
        str(RUN/'notes/da03f0eaf5ff4669ba950be365d4e88e.md'),
        str(RUN/'studio/artifact-notes/5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d.md'),
    }
    removed = [r for r in artifact['evidence_refs'] if r['path'] in raw_paths]
    if not removed:
        return package
    archive_refs = [P.ref(BASE/'records/round028_frozen_trailing_newline_exact_sources.tar.gz'),
                    P.ref(BASE/'records/round028_frozen_trailing_newline_transport.json'),
                    P.ref(BASE/'main/materialize_round028_exact_sources.py')]
    transport_path = BASE/'records'/(package['key']+'_publication_v1_archived_inputs.json')
    P.put_json(transport_path, {
        'scope': 'Exact source transport only; all old sources, freezes and mathematical assertions unchanged.',
        'raw_source_refs_represented_by_archive': removed,
        'archive_inventory_and_missing_only_restorer': archive_refs,
        'expected_raw_source_bytes': 35477,
        'expected_raw_source_sha256': '5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d',
        'instructions': 'On a fresh clone run the exact missing-only materializer before replaying historical raw-path references; it verifies all archive members and refuses to replace a differing existing file.',
        'complete_canonical_ref': package['canonical_ref'],
        'complete_source_ref': package['complete_source_ref'],
    })
    replacement = archive_refs+[P.ref(transport_path)]
    for record, key in [(artifact,'evidence_refs'), (batch['objects'][0],'evidence')]:
        entries = [r for r in record[key] if r['path'] not in raw_paths]+replacement
        record[key] = list({r['path']:r for r in entries}.values())
        assert all(r['path'] not in raw_paths for r in record[key])
    batch['materials'].append({**P.ref(transport_path),'disposition':'objects',
                               'object_ids':[batch['objects'][0]['object_id']],
                               'reason':'Exact reviewed source transport for unchanged historical raw inputs.'})
    # These were just created above and have not been recorded or frozen.
    (ROOT/artifact_path).write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
    (ROOT/batch_path).write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
    package['archived_inputs_manifest'] = str(transport_path)
    return package


def run_studio(label, args):
    result = subprocess.run(['python','work.py','research','studio',*args],
                            cwd=ROOT,capture_output=True,text=True)
    P.put(BASE/'records'/(label+'.json'),result.stdout)
    P.put(BASE/'records'/(label+'_stderr.txt'),result.stderr)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


if __name__ == '__main__':
    # Refuse a replay that could edit or replace any previously prepared edition.
    for c in CONFIG:
        assert not (ROOT/P.ARCHIVE/(c['key']+'.md')).exists(), c['key']
    P.clean_status = clean_status
    registry = P.load(Path('research/registry.json'))
    original_registry_sha = P.sha((ROOT/'research/registry.json').read_bytes())
    existing = {m['path'] for m in registry['materials']}
    outputs = []
    for c in CONFIG:
        package = add_exact_archive_transport(P.prepare(c,existing))
        # Edge binding is a separate normal runtime command.
        result = subprocess.run(['python','work.py','research','edge-bind',package['edge'],
                                 '--batch-file',package['batch'],'--write'],
                                cwd=ROOT,capture_output=True,text=True)
        P.put(BASE/'records'/(c['key']+'_publication_v1_edge_bind_receipt.json'),result.stdout)
        P.put(BASE/'records'/(c['key']+'_publication_v1_edge_bind_stderr.txt'),result.stderr)
        assert result.returncode == 0, result.stderr
        # edge-bind adds the exact registration context; update its ref before freezing.
        ap = Path(package['artifact_record']); artifact = P.load(ap)
        artifact['publication_refs'] = [P.ref(package['batch']),P.ref(package['edge'])]
        (ROOT/ap).write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
        saved = run_studio(c['key']+'_publication_v1_artifact_receipt',
                           ['artifact','ultimate-boss1-20261129','--record-file',str(ap)])
        frozen = run_studio(c['key']+'_publication_v1_freeze_receipt',
                            ['freeze','ultimate-boss1-20261129','--artifact',package['artifact_id'],
                             '--freeze-id',package['artifact_id']+'-REV1'])
        package['artifact_receipt'] = saved
        package['freeze_receipt'] = frozen
        outputs.append(package)
    assert P.sha((ROOT/'research/registry.json').read_bytes()) == original_registry_sha
    P.put_json(BASE/'records/reviewed_r28_r31_publications_preparation.json',outputs)
    P.put_json(BASE/'records/reviewed_r28_r31_publications_freezes.json',
               {'status':'seven-complete-packages-frozen-awaiting-independent-editorial-comparison',
                'parent_status':'OPEN','registry_unchanged':True,'packages':outputs,
                'research_rounds_added':0})
    print(json.dumps({'packages':len(outputs),'registry_unchanged':True,
                      'keys':[p['key'] for p in outputs]},indent=2))
