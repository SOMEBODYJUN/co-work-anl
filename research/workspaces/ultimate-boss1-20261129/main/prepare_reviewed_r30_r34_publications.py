"""Prepare eight complete exact-source packages; registration waits for an editor.

Use the prior reviewed reversible-copy and explicit ownership factories, and
the unchanged exact archive transport for historical I28 input. No source,
old verdict, gate or registry entry is modified by this preparation.
"""
import json,subprocess
from pathlib import Path
import prepare_reviewed_r25_r29_publications as P
import prepare_reviewed_r28_r31_publications as T

ROOT,BASE,RUN=P.ROOT,P.BASE,P.RUN
CONDUCTOR=(P.FOUR+' T is the actual existing nef integral Cartier prime, '
 'with connected smooth ordinary double surface Z in X_sm and plt elsewhere. '
 'The normalization is smooth along connected smooth conductor D with '
 'connected etale ordering pi:D->Z and its actual sign line. Retain the '
 'exact Picard-group normal norm and actual semiample Cartier log line '
 'L=K_V+D defining the connected curve map f:V->B. Its conductor restriction '
 'has connected genus-one Stein map u:D->C followed by a branched double '
 'h:C->B. The smooth geometric general surface is elliptic ruled, with two '
 'disjoint degree-one marked elliptic sections and their intrinsic '
 'correspondence. Every multiple scheme fibre and both distinct involutions '
 'are the actual ones of the source.')
U=(T.SCROLL+' For this theorem select only d=2, with all five coefficients '
 'general in their invariant systems pulled from P3 and in the specified '
 'simultaneous nonempty smoothness and conic open. The involution j negates '
 'the weight-two x and fixes both actual coordinate primes individually.')

CONFIG=[
 P.config('k3_displaced_normal_and_x4_lattices',
 'Original displaced K3 normals and the affine X4 section lattices',
 'artifact_k3_displaced_normal_exclusion_x4_mobius_lattices_v1.json',
 'records/review_k3_displaced_normal_and_x4_lattices_r32.json',
 'independent/round032.md',
 P.K3+' Keep Q=s^2+t(M+tX0)^2+sum(t^jG_j) on the original '
 '6/13/19-dimensional jet kernels at p, and the exact original t and field.',
 'All38 coefficients for the assigned M=X0+X1+X2+X4 and the proved '
 'nonzero-X0 normal extension, at every original centre and offset. '
 'The precise section lists and resonance distinctions retain their '
 'assigned-normal scope. Separately all32 original coefficients of the '
 'affine M=X4 root(A-1)/2 have complete7/44 lattices and original '
 'elementary orders. Diagnostic equations and ramified valuations retain '
 'their stated meaning and original multiplicities.',
 'The reciprocal X4 root remains unpaid in this exact source; I33 is '
 'not imported. Other presentations, compact realization and the original '
 'contact obligations remain open.',
 ['independent/round032_displaced.py',
  'main/k3_displaced_normal_root_checks_r32.py',
  'records/k3_displaced_normal_r32_root_replay.json'],
 special='All historical raw I28 inputs retain their exact lossless archive '
 'transport, with no normalization of the original frozen bytes.'),
 P.config('k3_x4_mobius_all_coefficients_and_first_x5_lattices',
 'Every original X4 root and the first X5 complete section lattices',
 'artifact_k3_x4_mobius_all_coefficients_first_x5_lattices_v1.json',
 'records/review_k3_x4_mobius_all_coefficients_r33.json',
 'independent/round033.md',
 P.K3+' Fix central square s^2, moving normal M=X4 and all original '
 '6/13/19-dimensional quadratic jet kernels; retain the separately '
 'specified first M=X5 root family.',
 'All38 X4 coefficients, with all original leading factor cases, '
 'all32 residual coefficients in each reciprocal, mixed, coincident '
 'denominator and affine root family, complete saturation and individual '
 'original orders. The first X5 root-1/(6A) has the proved7/44 obstruction. '
 'The different root(A-1)/(6A) has only its first index in this source.',
 'The second X5 lattice and all its original competitors/contact and '
 'compact realization remain unpaid here; I34 is not imported. Other '
 'central hyperplanes and original presentations are outside this result.',
 ['independent/round033_mobius.py','main/k3_mobius_root_checks_r33.py',
  'records/k3_mobius_r33_root_replay.json'],
 special='Unchanged historical raw I28 references are represented by the '
 'exact archive transport and missing-only restorer.'),
 P.config('k3_second_x5_lattices_and_central_hyperplane',
 'Second X5 lattices and every normal in the fixed central span',
 'artifact_k3_second_x5_lattices_central_hyperplane_exclusion_v1.json',
 'records/review_k3_second_x5_central_hyperplane_r34.json',
 'independent/round034.md',
 P.K3+' Keep central square s^2 and M=alpha X4+beta X5+gamma X6 '
 'with all original38 coefficients. The explicit second-X5 branch '
 'has d nonzero,v arbitrary and all32 residual coefficients.',
 'Every original leading quadratic factor case and every generic '
 'central discriminant case, including the quartic-square and zero '
 'specializations. The actual second-X5 full lattices are7/44, while '
 'the original nonsplit central prime has1/6. Both are computed on '
 'the same explicit primitive smooth-generic rational equation. The '
 'changed square(s+h)^2 is limited to the source next-stratum calculation.',
 'The changed central square33-parameter family, other presentations, '
 'compact original realization and remaining contact constraints are '
 'not resolved here; I35 is not imported.',
 ['independent/round034_x5.py','main/k3_second_x5_root_checks_r34.py',
  'records/k3_second_x5_r34_root_replay.json'],
 special='All original-field valuations and raw I28 archive inputs remain '
 'exactly those of the frozen source.'),
 P.config('fourfold_positive_genus_two_section_cartier_lifts',
 'Positive-genus two-section conductors and actual Cartier lifts',
 'artifact_fourfold_positive_genus_two_section_cartier_lifts_v1_revision2.json',
 'informed-b/review_positive_genus_revision2_r32.json',
 'informed-a/fourfold_positive_genus_two_section_cartier_lifts_r30.md',
 CONDUCTOR+' In the positive-genus conclusions retain zero Euler '
 'characteristic, trivial actual downstairs Hodge line, distinct '
 'nontrivial base involutions and the displayed branch rows(2,2)/(4,0).',
 'Every original configuration satisfying the particular row and '
 'smoothness/sign hypotheses stated. One specified smooth branch '
 'suffices for the first semiampleness theorem. Without that condition '
 'the positive sign retains its exact counts and vanishings; the '
 'negative sign has first count1+c_minus and the precisely qualified '
 'first-or-second section conclusion, not the positive-sign cohomology '
 'formula. Surface and pinch controls remain conditional on ambient realization.',
 'The negative-sign equality cases(a,N)=(0,4),(1,2), their ambient '
 'normalization and connecting scalar are unpaid in this exact source. '
 'No A31 or A32 proof is imported and no general fourfold abundance is asserted.',
 ['informed-a/positive_genus_two_section_checks_r30.py',
  'informed-b/positive_genus_frozen_audit_r32.py',
  'informed-b/positive_genus_revision2_compare_r32.py',
  'records/positive_genus_revision2_r32_binding_verification.json'],
 bearing='informed-b/review_positive_genus_two_section_cartier_lifts_r32.json',
 special='The full REV1 bearing returned changes-required for an '
 'overbroad envelope sentence. The complete original proof and adverse '
 'history are retained. The same reviewer approves only the exact '
 '207-byte-to574-byte sentence replacement in REV2; all surrounding '
 'statement bytes and original evidence remain unchanged.'),
 P.config('fourfold_cartier_half_fibres_and_hodge_signs',
 'Original Cartier half-fibres, scheme-fibre traces and Hodge signs',
 'artifact_fourfold_cartier_half_fibres_hodge_signs_v1.json',
 'informed-b/review_cartier_half_fibres_hodge_signs_r33.json',
 'informed-a/fourfold_cartier_half_fibres_and_hodge_signs_r31.md',
 CONDUCTOR,
 'The negative Hodge sign is excluded at each actual branch, including '
 'reducible/nonreduced scheme fibres, through a genuine original Cartier '
 'half-fibre and its etale normalized ordering cover. The precise '
 'positive-genus residual rows, original section counts, cohomology '
 'and semiampleness retain the source hypotheses. The rational-base '
 'four-triple-fibre control has only the stated one-dimensional cubic '
 'obstruction and spectral-normal modification obstruction.',
 'Other ruled normals, the original cubic connecting scalar and '
 'compact terminal fourfold realization remain open in this exact '
 'source; A32 is not imported. General conductor configurations and '
 'fourfold abundance are not settled.',
 ['informed-a/cartier_half_fibre_and_marked_checks_r31.py',
  'informed-b/half_fibre_independent_checks_r33.py',
  'records/cartier_half_fibres_hodge_signs_r33_root_binding_verification.json']),
 P.config('elliptic_cube_ordinary_domains_and_all_power_targets',
 'Original elliptic-cube ordinary domains and all-power target families',
 'artifact_elliptic_cube_ternary_domains_all_power_targets_v1.json',
 'informed-a/review_ternary_all_power_domains_targets_r31.json',
 'informed-b/elliptic_cube_ordinary_domains_and_targets_r30.md',
 U+' Take a complex elliptic curve E with End(E)=Z and nonzero '
 'epsilon in E[2]. The exact free quotient is '
 '(U times E^3)/<(j,T_(epsilon,0,0))>, with the descended actual '
 'real-labelled primes and their original covering marking. '
 'The separate all-power statement uses the same U,E and E^n,n>=2.',
 'Every member of the precise invariant smooth open and every fixed '
 'real lambda in(0,1), all ordinary rational-radical real faces, the '
 'full faithful actual groups, all fixed normal quasi-projective '
 'bases and their individual finite Stein last maps. The single '
 'ternary Dirichlet cone,336 nondominated tuples and824 maximal boxes '
 'have a completeness proof. The cube has24 regular/3 weak targets; '
 'the stated same-curve all-power extension has8n regular/3 weak targets.',
 'Different elliptic isotypic factors, different gluing or first '
 'factors are not covered; B31/B32 are not imported. The parent '
 'non-Q-factorial representation and general formulation bridges remain open.',
 ['informed-b/ternary_domain_certificate_r30.py',
  'informed-b/sevenfold_boundary_and_flag_checks_r30.py',
  'informed-a/ternary_tetrahedron_audit_r31.py',
  'records/ternary_all_power_domains_targets_r31_root_binding_verification.json']),
 P.config('nonisogenous_diagonal_gluing_and_all_power_targets',
 'One-generator nonisogenous gluing: original groups and all targets',
 'artifact_nonisogenous_diagonal_gluing_all_power_targets_v1.json',
 'informed-a/review_nonisogenous_diagonal_gluing_all_power_targets_r32.json',
 'informed-b/nonisogenous_diagonal_gluing_and_all_power_targets_r31.md',
 U+' Let E1,E2 be nonisogenous complex elliptic curves with End(Ei)=Z '
 'and nonzero epsiloni in Ei[2]. Retain the exact free quotient '
 '(U times E1^2 times E2)/<(j,T_((epsilon1,0),epsilon2))>. '
 'The separate all-power result keeps this one-generator diagonal '
 'action and uses the specified arbitrary nonzero two-torsion '
 'vectors on Ei^ni, including the two-period-direction case.',
 'All ordinary rational-radical faces and actual faithful labelled '
 'groups in the exact original model, all fixed bases and their '
 'finite last maps. The explicit sevenfold has32 regular/3 weak/2 '
 'Q-factorial targets. Relative counts in the all-power extension '
 'are product((di-ki+1)b(ki)), with b(0),b(1),b(2)=1,2,5; '
 'one-direction absolute cases have16n1n2 regular targets and '
 'the specified two-direction sevenfold has40. Integral lifts, '
 'Picard twists and original-field normalizations are retained.',
 'Rank-two deck gluing is outside this exact source; B32/B33 are '
 'not imported. Other first factors and general target finiteness remain open.',
 ['informed-b/mixed_gluing_flags_r31.py',
  'informed-a/nonisogenous_flags_and_domain_audit_r32.py',
  'informed-a/nonisogenous_frozen_refs_and_replays_r32.py',
  'records/nonisogenous_diagonal_gluing_all_power_targets_r32_root_binding_verification.json']),
 P.config('two_generator_diagonal_quotient_and_character_targets',
 'Two-generator original eightfold: character groups and all-base targets',
 'artifact_two_generator_diagonal_quotient_character_targets_v1.json',
 'informed-a/review_two_generator_diagonal_quotient_character_targets_r33.json',
 'informed-b/two_generator_diagonal_quotient_and_character_targets_r32.md',
 U+' Let E1,E2 be nonisogenous complex elliptic curves with End(Ei)=Z '
 'and choose one nonzero epsiloni in Ei[2]. On E1^2 times E2^2 the '
 'same ordered binary plane T translates by epsiloni tensor its '
 'two coordinate vectors in each block. Its action on U is '
 'j^chi with chi(e1)=1,chi(e2)=0. Retain this exact free quotient, '
 'both original period lattices and the actual real-labelled primes.',
 'Every pair in the precise smooth open, all ordinary rational-radical '
 'faces and actual full faithful groups, every fixed normal '
 'quasi-projective base with its given finite Stein last map. '
 'There are61 regular/3 weak/2 Q-factorial targets. The full '
 'relative group and row counts retain the finite-sensitive '
 '(2,0)/(0,2) filters and distinguish labelled source action '
 'from unlabelled target isomorphism. All Picard twists, '
 'characters and original degree-four field extensions are retained.',
 'The new first-block two-period gluing and its fractional target '
 'lifts are outside this source; B33 is not imported. Other '
 'first factors and unrestricted formulations remain open.',
 ['informed-b/two_generator_quotient_checks_r32.py',
  'informed-a/two_generator_decorated_graph_bearing_r33.py',
  'records/two_generator_diagonal_quotient_character_targets_r33_root_binding_verification.json']),
]

def clean_status(statement):
 statement,changes=T.clean_status(statement)
 pairs=[
  ('Source is an unreviewed author candidate; replay is not a bearing approval.',
   'The exact source has a complete different-author bearing approval; arithmetic replay remains separate evidence.'),
  ('The complete source awaits full different-author bearing review.',''),
  ('Author proof awaits full different-author bearing review.',''),
  ('Entire new source awaits full different-author bearing review.',''),
  ('Author proof awaits different-author bearing review.',''),
  ('Author proof awaits independent different-author bearing review.',''),
  ('Author proof awaits different-author full bearing review.',''),
  ('Full different-author bearing is pending.',''),
 ]
 for old,new in pairs:
  if old in statement:
   changes.append({'old':old,'new':new,'count':statement.count(old)})
   statement=statement.replace(old,new)
 return statement.strip(),changes

def main():
 for c in CONFIG:
  assert not (ROOT/P.ARCHIVE/(c['key']+'.md')).exists(),c['key']
  for rel in [c['artifact_record'],c['effective_review_record'],c['bearing_review_record'],c['complete_source'],*c['owned']]:
   assert (ROOT/BASE/rel).is_file(),rel
  P.checked_review(BASE/c['effective_review_record'])
  P.checked_review(BASE/c['bearing_review_record'])
 P.clean_status=clean_status
 registry=P.load(Path('research/registry.json'))
 existing={m['path'] for m in registry['materials']}
 before=P.sha((ROOT/'research/registry.json').read_bytes())
 outputs=[]
 for c in CONFIG:
  package=T.add_exact_archive_transport(P.prepare(c,existing))
  p=subprocess.run(['python','work.py','research','edge-bind',package['edge'],
                    '--batch-file',package['batch'],'--write'],cwd=ROOT,capture_output=True,text=True)
  P.put(BASE/'records'/(c['key']+'_publication_v1_edge_bind_receipt.json'),p.stdout)
  P.put(BASE/'records'/(c['key']+'_publication_v1_edge_bind_stderr.txt'),p.stderr)
  assert p.returncode==0,p.stderr
  ap=Path(package['artifact_record']);artifact=P.load(ap)
  artifact['publication_refs']=[P.ref(package['batch']),P.ref(package['edge'])]
  (ROOT/ap).write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
  package['artifact_receipt']=T.run_studio(c['key']+'_publication_v1_artifact_receipt',
    ['artifact','ultimate-boss1-20261129','--record-file',str(ap)])
  package['freeze_receipt']=T.run_studio(c['key']+'_publication_v1_freeze_receipt',
    ['freeze','ultimate-boss1-20261129','--artifact',package['artifact_id'],
     '--freeze-id',package['artifact_id']+'-REV1'])
  outputs.append(package)
  print(json.dumps({'prepared_and_frozen':c['key'],'count':len(outputs)}),flush=True)
 assert P.sha((ROOT/'research/registry.json').read_bytes())==before
 P.put_json(BASE/'records/reviewed_r30_r34_publications_preparation.json',outputs)
 P.put_json(BASE/'records/reviewed_r30_r34_publications_freezes.json',
  {'status':'eight-complete-packages-frozen-awaiting-independent-editorial-comparison',
   'parent_status':'OPEN','registry_unchanged':True,'registry_sha256':before,
   'packages':outputs,'research_rounds_added':0})
 print(json.dumps({'packages':len(outputs),'registry_unchanged':True,
                   'keys':[x['key'] for x in outputs]},indent=2))

if __name__=='__main__':main()
