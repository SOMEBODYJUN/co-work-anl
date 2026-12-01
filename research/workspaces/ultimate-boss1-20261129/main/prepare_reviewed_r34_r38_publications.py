"""Prepare four full approved proofs, retaining every original restriction.

No registry adoption occurs here. A different editor must compare the frozen
packages; source mathematical bytes, existing owners and archive bytes persist.
"""
import json
import subprocess
from pathlib import Path
import prepare_reviewed_r25_r29_publications as P
import prepare_reviewed_r28_r31_publications as T
import prepare_reviewed_r30_r34_publications as S
import prepare_reviewed_r32_r36_publications as L

ROOT,BASE,RUN=P.ROOT,P.BASE,P.RUN
CONFIG=[
 P.config('k3_moving_cusp_all_coefficients_and_first_jet',
 'Original moving cusp: all coefficients, deep valuations and the first-jet successor',
 'artifact_k3_moving_cusp_all_coefficients_first_jet_triple_point_v1.json',
 'records/review_k3_moving_cusp_all_coefficients_r37.json',
 'independent/round037.md',
 P.K3+' Fix W=s+h, the translated cusp M_c=b+27x/2+(54-16c)y-36cf+8c^2h, '
 'G1=0 and every original13+19 higher coefficient. The initial commissioned '
 '26-dimensional stratum has c=27/8 and its precise six low equations.',
 'All original reduced centres, every complex translated cusp parameter '
 'including c=0, and all32 higher coefficients. The true stationary value '
 'through order13, moving flags and sharp attained order8, finite original '
 'quadratic-field and volume tests, and all-depth contact bound retain their '
 'exact chart scopes. Three primitive smooth-generic examples are certified. '
 'The separately changed G1=2Ws has only its displayed weight-five residual '
 'and the actual triple example with next value minus1/4 in this source.',
 'The general new first-jet triple offsets are still unpaid here; I38 is not '
 'imported. Other first jets, normals, hulls, original competitors and any '
 'required full7/22 lattices, contact and compact realization remain open.',
 ['independent/round037_cusp.py','main/k3_moving_cusp_root_checks_r37.py',
  'records/k3_moving_cusp_r37_root_replay.json'],
 special='The full plane-contact and divisorial Jacobian proof, exact '
 'residue-field alternatives and boundary geometric checks are retained.'),
 P.config('k3_first_jet_triple_offsets_and_exceptional_axis',
 'First-jet triple offsets and the exceptional original double axis',
 'artifact_k3_first_jet_triple_offsets_exceptional_double_axis_v1.json',
 'records/review_k3_first_jet_triple_offsets_r38.json',
 'independent/round038.md',
 P.K3+' Use W=s+h,c=27/8,M_c and G1=2Ws on all13+19 original higher '
 'coefficients; the separate two-parameter extension varies c and '
 'G1=2gamma Ws on the same original section systems.',
 'Every original reduced centre of the commissioned family, its complete '
 'eight-parameter residual image, all triple offsets and exact next-value '
 'surjectivity, the sharp simultaneous6/7/8 flags, unequal flags through10 '
 'with the precise nonsquare tests, moving-triple finite Bezout bound, '
 'all-depth plane-contact inequality and original-field finite valuation '
 'tests. Nonexceptional parameter pairs are excluded with the own-I37 '
 'zero pair retained. At(-27/8,-1/3) the precise subcase and actual '
 'zero-axis example with I=243(U-1)^3(U+2)(3U^2-2) and its paid next '
 'quadratic are included. Four smooth projective fibres certify the '
 'examples; the rank30 unequal-flag family is persistently singular.',
 'The complete exceptional pair, simultaneous axis identities and '
 'possibly vanishing next quadratic remain unpaid here; no I39 result '
 'is imported. Other first-order quadrics, normals, hulls and compact '
 'realization remain open. The resultant rule outside the divided chart '
 'is an exact individual sign test, not a universal positivity assertion.',
 ['independent/round038_offsets.py','main/k3_first_jet_root_checks_r38.py',
  'records/k3_first_jet_r38_root_replay.json'],
 special='Original parameter, full section-lattice necessities and '
 'common-lift constraints are not changed by stationary normal completion.'),
 P.config('fourfold_crossed_cartier_neighbourhoods_and_holonomy',
 'Crossed cubic pinch: actual Cartier neighbourhoods and compact cover exclusions',
 'artifact_crossed_pinch_cartier_neighbourhoods_holonomy_v1.json',
 'informed-b/review_crossed_cartier_neighbourhoods_holonomy_r36.json',
 'informed-a/crossed_pinch_cartier_neighbourhoods_and_holonomy_r34.md',
 'The actual projective crossed cubic ordinary-double pinch from '
 'w^3=(z^2-1)/z, its specified free elliptic translations, distinct '
 'ordering, evaluated ruled normalization and three actual conductor '
 'blowups. For the separate compact conclusion require an actual '
 'projective terminal Q-factorial fourfold X of Cartier Picard rank two, '
 'K_X linearly trivial, this actual nef Cartier prime T of numerical '
 'dimension two, and its original smooth transverse double centre.',
 'The specified equivariant normal/residue unit and actual first Cartier '
 'algebra, every transition in its pushout construction and a compatible '
 'second Cartier neighbourhood of that same first choice. The next '
 'invariant obstruction group has dimension2 or3. Every compact '
 'realization satisfying the separate hypotheses has neither positive '
 'augmented irregularity, a two-K3-factor cover nor an irreducible '
 'symplectic fourfold cover; only strict Calabi-Yau type remains.',
 'The actual third overlap class, lower-choice dependence, all-order '
 'compatibility, algebraization and compact existence remain unpaid '
 'in this exact source; no A35 result is imported.',
 ['informed-a/crossed_cartier_characters_r34.py',
  'informed-b/crossed_cartier_hyperelliptic_bearing_r36.py',
  'records/crossed_cartier_neighbourhoods_holonomy_r36_root_binding_verification.json'],
 special='A projective central pinch, a Cartier nilpotent neighbourhood '
 'and a compact terminal fourfold are distinct assertions.'),
 P.config('joint_theta_descent_and_projected_character_fields',
 'Joint theta descent, projected character fields and every original finite tail',
 'artifact_joint_theta_descent_projected_character_fields_v1.json',
 'informed-a/review_joint_theta_descent_projected_character_fields_r35.json',
 'informed-b/joint_theta_descent_and_projected_character_fields_r34.md',
 S.U+' Let E1,E2 be nonisogenous complex elliptic curves with End(Ei)=Z '
 'and independent epsilon_i,eta_i in Ei[2]. For T=F2^2 with chi(e1)=1 '
 'and chi(e2)=0, the original translations on E1^2 are epsilon1*v1 '
 'and eta1*v1, and those on E2^2 are epsilon2*w1 and '
 'eta2*w1+epsilon2*w2. Retain the actual free quotient, fixed real '
 'labels0<lambda<1, original period lattices and monodromy fields.',
 'Every pair in the stated invariant open, every fixed real label and '
 'every effective real positive semidefinite form with rational radical. '
 'Joint genuine descent has index64 with a1,b1,a2,b2,c2 even, '
 'a1+a2 divisible by4 and c1 unrestricted; all four total characters '
 'and actual Picard-twisted graded rings are retained. The faithful '
 'actual group, all ordinary absolute/relative domains, every fixed '
 'normal quasi-projective base and its own finite Stein tail are '
 'included. There are77 unmarked connected regular targets '
 '(20 in each U,V,W row and17 point targets),3 weak targets and2 '
 'Q-factorial log minimal models. Integral and fractional target '
 'maps are tested against original character subfields.',
 'The additional first-block shear has only its index128 descent '
 'calculation here; no B35 classification is imported. Other actions, '
 'elliptic isogeny types and scroll factors remain outside the theorem.',
 ['informed-b/joint_theta_period_checks_r34.py',
  'informed-a/joint_theta_graph_duality_bearing_r35.py',
  'records/joint_theta_descent_projected_character_fields_r35_root_binding_verification.json'],
 special='Individual noncommuting theta sectors are allowed when their '
 'total commutator cancels. Equality of Albanese bases does not replace '
 'equality of the specified connected quadratic fields.'),
]

def clean_status(statement):
    statement,changes=L.clean_status(statement)
    replacements=[
      ('This candidate awaits full different-author bearing.',
       'The complete source has received a different-author mathematical bearing.'),
      ('This author candidate awaits complete different-author mathematical bearing.',
       'The complete source has received a different-author mathematical bearing.'),
      ('This candidate awaits full different-author mathematical bearing;',
       'The complete source has received a different-author mathematical bearing;')]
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
    P.clean_status=clean_status
    registry=P.load(Path('research/registry.json'));before=P.sha((ROOT/'research/registry.json').read_bytes())
    existing={m['path'] for m in registry['materials']};outputs=[]
    for c in CONFIG:
        package=T.add_exact_archive_transport(P.prepare(c,existing))
        r=subprocess.run(['python','work.py','research','edge-bind',package['edge'],'--batch-file',package['batch'],'--write'],cwd=ROOT,capture_output=True,text=True)
        P.put(BASE/'records'/(c['key']+'_publication_v1_edge_bind_receipt.json'),r.stdout)
        P.put(BASE/'records'/(c['key']+'_publication_v1_edge_bind_stderr.txt'),r.stderr)
        assert r.returncode==0,r.stderr
        ap=Path(package['artifact_record']);artifact=P.load(ap)
        artifact['publication_refs']=[P.ref(package['batch']),P.ref(package['edge'])]
        (ROOT/ap).write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
        package['artifact_receipt']=T.run_studio(c['key']+'_publication_v1_artifact_receipt',
           ['artifact','ultimate-boss1-20261129','--record-file',str(ap)])
        package['freeze_receipt']=T.run_studio(c['key']+'_publication_v1_freeze_receipt',
           ['freeze','ultimate-boss1-20261129','--artifact',package['artifact_id'],'--freeze-id',package['artifact_id']+'-REV1'])
        outputs.append(package)
        print(json.dumps({'prepared_and_frozen':c['key'],'count':len(outputs)}),flush=True)
    assert P.sha((ROOT/'research/registry.json').read_bytes())==before
    P.put_json(BASE/'records/reviewed_r34_r38_publications_preparation.json',outputs)
    P.put_json(BASE/'records/reviewed_r34_r38_publications_freezes.json',{
       'status':'four-complete-packages-frozen-awaiting-independent-editorial-comparison',
       'parent_status':'OPEN','registry_unchanged':True,'registry_sha256':before,'packages':outputs,'research_rounds_added':0})
    print(json.dumps({'packages':4,'registry_unchanged':True,'keys':[p['key'] for p in outputs]},indent=2))

if __name__=='__main__':main()
