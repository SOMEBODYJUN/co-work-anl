"""Prepare five complete reviewed sources; registration awaits a new editor.

Original mathematical bytes and verdicts are immutable. Existing ownership is
preserved and every parent edge is context only. Preparation is single-use.
"""
import json,subprocess
from pathlib import Path
import prepare_reviewed_r25_r29_publications as P
import prepare_reviewed_r28_r31_publications as T
import prepare_reviewed_r30_r34_publications as S

ROOT,BASE,RUN=P.ROOT,P.BASE,P.RUN
CONFIG=[
 P.config('k3_changed_central_stationary_lattices',
 'Changed central K3 hyperplane: original stationary lifts and complete lattices',
 'artifact_k3_changed_central_hyperplane_stationary_lattices_v1.json',
 'records/review_k3_changed_central_stationary_lattices_r35.json',
 'independent/round035.md',
 P.K3+' Fix W=s+h, M=h and Q=W^2+t(M+tb)^2+sum(t^j G_j), '
 'with all38 original coefficients on the6/13/19 jet kernels. '
 'The central hyperplane may be singular at the original point.',
 'Every original reduced centre and actual original-field competitor '
 'in this exact family. The nonsplit central prime has full original '
 'lattice lengths1/6; the two split primes each have2/13, with all '
 'base-series cancellations and unique original pole overlap proved. '
 'All restored finite and infinite centres have positive volume order. '
 'The three displayed primitive cubics have smooth geometric generic '
 'K3 fibres. The changed M=a+h case has only its expressly stated '
 'first stationary calculation in this source.',
 'The complete M=a+h stationary quartic and its deeper fields, '
 'competitors and contact tests are open here; I36 is not imported. '
 'Other original presentations and compact realization remain unpaid.',
 ['independent/round035_stationary.py',
  'main/k3_changed_central_root_checks_r35.py',
  'records/k3_changed_central_r35_root_replay.json'],
 special='Original7/22 modules, common integral lift and historical '
 'raw source transport remain exact. No compact threefold is inferred '
 'from a smooth generic pencil.'),
 P.config('k3_stationary_quartic_and_cusp_interface',
 'Original stationary quartic: all-coefficient exclusion and the cusp interface',
 'artifact_k3_stationary_quartic_moving_cusp_obstructions_v1.json',
 'records/review_k3_stationary_quartic_moving_cusp_r36.json',
 'independent/round036.md',
 P.K3+' Fix W=s+h and M=a+h, the original equation '
 'Q=W^2+t(M+tb)^2+sum(t^j G_j), and the entire38 coefficients. '
 'The separate successor uses the exact cuspidal hyperplane '
 'M=b+27x/2-243f/2+729h/8 and G1=0.',
 'Every reduced original centre for M=a+h, first on the29-space '
 'and then all38 coefficients. The seven-parameter quartic, repeated '
 'components and singular offsets, finite exact original-field '
 'splitting and ramification rule, and unlimited-depth jet bound '
 'are proved. Strong positivity for all lifts is asserted on the '
 'deep chart and entire exterior; earlier centre reduction retains '
 'its reduced-prime scope. Exactly quartics with nonzero linear '
 'coefficient admit a smooth-generic member. On the changed cusp '
 'hyperplane only the fixed-chart d<=6, fixed23-space singularity '
 'and adjacent26-space initial moving conclusions are established.',
 'The new cusp moving obstructions through weights12/13, further '
 'competitors and any needed7/22 lattices remain open in this source; '
 'I37 is not imported. Other hyperplanes, hulls, contact and compact '
 'realization are unpaid.',
 ['independent/round036_quartic.py',
  'main/k3_stationary_quartic_root_checks_r36.py',
  'records/k3_stationary_quartic_r36_root_replay.json'],
 special='The unbounded estimate is proved by contact-jet dimension '
 'and the divisorial Jacobian; finite computations do not replace it.'),
 P.config('fourfold_marked_cubic_norm_and_first_neighbourhood',
 'Marked cubic conductor: actual normal norm and first Cartier neighbourhood',
 'artifact_fourfold_marked_cubic_norm_first_neighbourhood_v1.json',
 'informed-b/review_marked_cubic_first_neighbourhood_r34.json',
 'informed-a/fourfold_marked_cubic_norm_and_first_neighbourhood_r32.md',
 S.CONDUCTOR+' Retain the precise four-triple-fibre marked surface '
 'and actual reflection lifts of the complete source. The general '
 'equal-odd and even-multiplicity assertions retain their separately '
 'specified cyclic actions, scheme fibres and ordering hypotheses.',
 'Every original fourfold realization with that marked surface, '
 'irrespective of its admissible normalization. When q(X)=0 the '
 'original cubic connecting map is zero, h0(T)=h0(2T)=1 and h0(3T)=2; '
 'for either irregularity the actual T is semiample with surface '
 'image and n_X(P)=2. The explicit ruled normalization and three '
 'conductor-centre blowups give a projective ordinary-double pinch '
 'with the exact Picard norm. All-even branch multiplicities are '
 'excluded. The specified equal-odd families m>=5 have the stated '
 'cubic lift, with a precise m=5 normal construction. The mixed '
 '(3,3,6,6) surface has only the original vertical-normal obstruction.',
 'For the mixed surface horizontal Picard contributions and its '
 'signed-ring first-neighbourhood calculation remain open here; '
 'A33 is not imported. A projective pinch does not construct a '
 'compact terminal rank-two ambient fourfold.',
 ['informed-a/marked_cubic_residue_and_norm_checks_r32.py',
  'informed-b/cubic_sphere_bearing_r34.py',
  'records/marked_cubic_first_neighbourhood_r34_root_binding_verification.json']),
 P.config('fourfold_mixed_conductor_discriminant_and_original_cubic',
 'Mixed conductor discriminants and the original crossed cubic pinch',
 'artifact_fourfold_mixed_conductor_discriminant_original_cubic_v1.json',
 'informed-b/review_mixed_conductor_discriminant_cubic_r35.json',
 'informed-a/fourfold_mixed_conductor_discriminant_and_original_cubic_r33.md',
 S.CONDUCTOR+' In the mixed case take exactly the sixth-root curve '
 'y^6=(z^2-1)^2(z^2+1), its free diagonal elliptic action, '
 'noncommuting correspondence and ordering lifts, and the actual '
 'multiplicities(3,3,6,6). The crossed case uses '
 'w^3=(z^2-1)/z with the specified order-three elliptic translation '
 'and order-two ordering translation; the two surfaces are distinct.',
 'Every admissible normalization in the original mixed interface, '
 'including nonsplit rulings and allowed vertical modifications. '
 'Its Picard norm has an explicit horizontal solution, but every '
 'such normal has nontrivial constant elliptic two-torsion. The '
 'effective conic discriminant forces an impossible ample '
 'intersection. The complete mixed signed ring and first cohomology '
 'give the separately conditional ambient cubic lift. The precise '
 'mixed higher odd, equal odd m>=7 and six-triple cases have their '
 'stated exclusions. The crossed cubic gives an actual projective '
 'ordinary-double pinch, exact normal norm and generated6K, '
 'retaining all marking, ordering and polarization data.',
 'The crossed unit first Cartier extension d2(1), higher formal '
 'neighbourhoods and compact terminal rank-two fourfold remain '
 'open in this exact source; A34 is not imported. Other conductor '
 'configurations are not settled.',
 ['informed-a/mixed_conductor_and_graded_derivation_checks_r33.py',
  'informed-b/mixed_conic_local_bearing_r35.py',
  'records/mixed_conductor_discriminant_cubic_r35_root_binding_verification.json'],
 special='A horizontal Picard norm solution is distinguished from '
 'its ruled-normal realization; a projective pinch is distinguished '
 'from a Cartier ambient thickening and compact fourfold.'),
 P.config('two_period_first_block_gluing_and_fractional_targets',
 'Two-period first-block eightfold: genuine descent and fractional target maps',
 'artifact_two_period_first_block_gluing_fractional_targets_v1.json',
 'informed-a/review_two_period_first_block_gluing_fractional_targets_r34.json',
 'informed-b/two_period_first_block_gluing_and_fractional_targets_r33.md',
 S.U+' Let E1,E2 be nonisogenous complex elliptic curves with '
 'End(Ei)=Z. For T=F2^2 and chi(e1)=1,chi(e2)=0, translate on '
 'E1^2 by epsilon1*v1 and eta1*v1, with epsilon1,eta1 independent, '
 'and on E2^2 by epsilon2*w1 and epsilon2*w2 with epsilon2 nonzero. '
 'Retain the exact free quotient, real-labelled original primes, '
 'period lattices and connected monodromy character.',
 'Every pair in the exact invariant smooth open, every fixed real '
 'lambda in(0,1), every ordinary rational-radical real face and '
 'the full faithful actual labelled group. All original fixed '
 'normal quasi-projective bases and their individual finite '
 'Stein last maps are included. Genuine descent has index64 '
 'versus the index32 invariance lattice. There are69 unmarked '
 'connected regular targets,18 per nonpoint row and15 point '
 'targets,3 weak targets and2 Q-factorial log minimal models. '
 'Fractional first-only target derivatives are compared with '
 'the original quadratic covering fields before identifying '
 'targets, and each specified relative count and finite field '
 'diagram retains its original-morphism conditions.',
 'The additional second-block eta2*w1 period and joint cancelling '
 'theta commutators are the open next case in this source; B34 '
 'is not imported. Other actions and first factors are not covered.',
 ['informed-b/two_period_targets_checks_r33.py',
  'informed-a/two_period_pure_lattice_bearing_r34.py',
  'records/two_period_first_block_gluing_fractional_targets_r34_root_binding_verification.json']),
]

def clean_status(statement):
 statement,changes=S.clean_status(statement)
 replacements=[
  ('Complete different-author bearing of the new exclusion is pending.',
   'The complete exclusion has received a different-author mathematical bearing.'),
  ('The new exclusion awaits complete different-author bearing.',
   'The complete exclusion has received a different-author mathematical bearing.'),
  ('This candidate awaits complete different-author bearing.',
   'The complete source has received a different-author mathematical bearing.'),
  ('This new source awaits full different-author bearing;',
   'The complete source has received a different-author mathematical bearing;'),
  ('All new mathematics awaits complete different-author bearing.',
   'The complete source has received a different-author mathematical bearing.'),
 ]
 for old,new in replacements:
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
 P.put_json(BASE/'records/reviewed_r32_r36_publications_preparation.json',outputs)
 P.put_json(BASE/'records/reviewed_r32_r36_publications_freezes.json',
  {'status':'five-complete-packages-frozen-awaiting-independent-editorial-comparison',
   'parent_status':'OPEN','registry_unchanged':True,'registry_sha256':before,
   'packages':outputs,'research_rounds_added':0})
 print(json.dumps({'packages':len(outputs),'registry_unchanged':True,
                   'keys':[x['key'] for x in outputs]},indent=2))

if __name__=='__main__':main()
