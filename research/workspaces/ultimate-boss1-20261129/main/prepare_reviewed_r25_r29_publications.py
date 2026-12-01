"""Prepare complete reviewed-source publications without registering them.

Unlike the earlier factory, the complete proof source is explicit and checked
inside the approved freeze. Full bearing reports and later editorial approvals
are distinguished. Ownership is explicit, existing owners are preserved, and a
footer keeps exact historically frozen terminal newlines inside the source copy.
Every package still requires a different editor's exact-version comparison.
"""
from pathlib import Path
import json
import os
import re

from prepare_reviewed_r23_r24_publications import (
    ROOT, BASE, RUN, ARCHIVE, EDGE, sha, ref, put as put_new,
)


def put(path, data):
    body=data if isinstance(data,bytes) else data.encode()
    if (ROOT/path).exists():
        assert (ROOT/path).read_bytes()==body,('Refusing to change a previously prepared file',path)
    else:
        put_new(path,body)


def put_json(path, data):
    put(path,json.dumps(data,ensure_ascii=False,indent=2)+'\n')

K3 = ('Original smooth simply connected projective complex threefold X with '
      'K_X numerically trivial, Cartier Picard number two, actual nef Cartier L '
      'satisfying L^3=c2(X)L=0 and L^2 numerically nonzero, and an actual connected '
      'K3 pencil. Retain the primitive square-ten generic polarization, chosen '
      'split smooth quintic del Pezzo hull, primitive cubic base degree and '
      'unique simple original volume-trace zero. The original reduced fibre '
      'prime has base value one and volume order zero; every distinct '
      'original-field vertical prime has positive volume order. Both complete '
      'extension lengths use one integral lift: ell1=7(n-1), ell2=44n-25. '
      'Geometric generic smoothness and the source\'s original discriminant '
      'constraints are retained, not asserted for diagnostic equations.')
FOUR = ('Original complex projective Q-factorial terminal fourfold X with '
        'K_X linearly trivial, Cartier Picard number two and nef Cartier P '
        'of numerical dimension two. Every effective prime or positive '
        'combination in the conclusion is the actual stated Cartier or '
        'rational divisor, numerically a positive rational multiple of P; '
        'a different numerical representative is not substituted.')
PENCIL = ('Original normal projective complex Q-factorial real klt pair '
          '(X,Delta) with nonzero effective boundary, Cartier Picard rank two '
          'and numerically trivial log canonical class. The anticanonical '
          'class is nonzero, nonbig and closed movable. Fix the actual smooth '
          'projective small fourfold marking U, D=-K_U of Iitaka dimension '
          'one, two independent sections of mD for a positive integer m, '
          'no common prime, and nonempty integral normal codimension-two '
          'scheme base Z. All claims use the actual members and scheme base.')
OPEN = ('Full arbitrary-dimensional and arbitrary-rank absolute and relative '
        'ordinary effective A/B for the actual real-labelled groups, and '
        'unmarked minimal-model and contraction-target C, remain OPEN.')


def config(key, title, artifact, review, source, model, quantifiers, remaining,
           owned, bearing=None, special=''):
    return {'key':key, 'title':title, 'artifact_record':'records/'+artifact,
            'effective_review_record':review, 'complete_source':source,
            'model':model, 'quantifiers':quantifiers, 'remaining':remaining+' '+OPEN,
            'owned':owned, 'bearing_review_record':bearing or review,
            'special':special}


CONFIG = [
    config('k3_reduced_first_curve_exclusion',
           'All reduced first curves in the stated original cubic K3 presentation',
           'artifact_k3_reduced_first_curve_exclusion_nonreduced_next_v1.json',
           'records/review_k3_reduced_first_curve_exclusion_r25.json',
           'independent/round025.md',
           K3+' Here Q=s^2+tq1+t^2q2+t^3q3 has smooth D=(s=0), q1|D nonzero, '
           'and reduced first curve C=div_D(q1|D). The separate nonreduced '
           '2E+R construction is only a central-divisor and Taylor control.',
           'Every reduced C in this precise presentation, with all regular '
           'offsets and the specified nonlinear key; the nonreduced control '
           'has its own restricted hypotheses and is not an original threefold.',
           'Nonreduced coupled coefficient systems, other hyperplane supports '
           'and other presentations remain outside this source; later I26 is not imported.',
           ['independent/round025_flags.py','informed-a/k3_reduced_exclusion_recompute_r25.py',
            'records/review_k3_reduced_first_curve_exclusion_r25_root_verification.json'],
           special='The complete proof is independent/round025.md. The shorter Main '
           'candidate envelope is retained as provenance but is not substituted for that proof.'),
    config('k3_doubled_line_coupled_lengths',
           'Doubled-line K3 first curves: coupled lengths and competing primes',
           'artifact_k3_doubled_line_coupled_lengths_competing_primes_v1.json',
           'records/review_k3_doubled_line_coupled_lengths_competing_primes_r26.json',
           'independent/round026.md',
           K3+' The doubled hyperplane D is smooth; C=2E+R with E a del Pezzo '
           'line and smooth R in |2H_D-2E|, R|E=3p+pprime at the specified '
           'point away from the three meeting lines. The separately stated '
           'quadruple-contact and constructed nodal-residual variants retain '
           'their own complete hypotheses.',
           'All point flags in the specified 2E+R presentation, including '
           'coupled global coefficients, common normal inverse and actual '
           'original-field competitors; only the explicit additional variants are included.',
           'Other nonreduced configurations, doubled cusps and excess contact '
           'remain outside this source; later I27 is not imported.',
           ['independent/round026_coupled.py','main/k3_doubled_line_recompute_r26.py',
            'records/review_k3_doubled_line_coupled_lengths_competing_primes_r26_root_verification.json']),
    config('anticanonical_pencil_ordinary_high_point_exclusion',
           'Excluding one ordinary multiplicity-at-least-four pencil centre',
           'artifact_anticanonical_pencil_ordinary_high_point_exclusion_v1.json',
           'informed-a/review_ordinary_high_point_exclusion_r26.json',
           'informed-b/anticanonical_pencil_ordinary_quartic_exclusion_r25.md',
           PENCIL+' The base is smooth apart from one isolated ordinary point '
           'of multiplicity r>=4 with smooth plane tangent cone. The separate '
           'intrinsic theorem assumes a smooth connected projective K-linearly-'
           'trivial threefold P, normal integral Cartier Z with that sole '
           'singularity, uniruled strict resolution, and h0(P,Z)=1.',
           'Every original pencil with the one specified ordinary singularity, '
           'and every separately hypothesized intrinsic rigid uniruled Cartier '
           'surface. The two projective controls have their explicitly different purposes.',
           'Multiple or nonordinary singularities and other original models '
           'remain outside this result; later isolated-hypersurface conclusions are not imported.',
           ['informed-b/anticanonical_pencil_ordinary_quartic_checks_r25.py',
            'informed-a/ordinary_high_point_independent_checks_r26.py',
            'records/review_ordinary_high_point_exclusion_r26_root_verification.json']),
    config('fourfold_prime_conductor_threshold',
           'Fourfold prime combinations at a disjoint threshold and a vertical double conductor',
           'artifact_fourfold_prime_conductor_threshold_extension_v1.json',
           'records/review_fourfold_prime_conductor_threshold_extension_r26.json',
           'informed-a/fourfold_prime_conductor_threshold_extension_r25.md',
           FOUR+' In the threshold theorem a nonzero positive rational '
           'combination of the given effective primes has a crepant dlt '
           'modification at its global log canonical threshold with disjoint '
           'coefficient-one components. The separate split-double-surface '
           'prime is Cartier with all local and normalization assumptions '
           'of source section6, both conductor sections vertical for its actual adjoint map.',
           'Each actual combination satisfying the global disjoint-dlt '
           'hypothesis, and each fully specified vertical split conductor. '
           'The conclusion is actual semiampleness and nef reduction dimension two.',
           'Horizontal conductors, other crossings and threshold models with '
           'intersecting coefficient-one strata are not settled here; later A26 is not imported.',
           ['informed-a/fourfold_prime_threshold_checks_r25.py',
            'records/review_fourfold_prime_conductor_threshold_extension_r26_root_verification.json']),
    config('fourfold_double_conductor_hodge_index',
           'Original fourfold double conductors, Hodge index and residue obstructions',
           'artifact_fourfold_double_conductor_hodge_index_obstruction_v1.json',
           'records/review_fourfold_double_conductor_hodge_index_r26.json',
           'informed-a/fourfold_double_conductor_hodge_residues_r26.md',
           FOUR+' T is an existing nef integral prime Cartier divisor. The '
           'ordinary double surface is smooth in the smooth ambient, the pair '
           'is plt away from it, and the normalization, ordering and actual '
           'adjoint have all smoothness and semiampleness premises of the '
           'source. Split and connected orderings, vertical and horizontal '
           'restrictions, and Stein degrees one and two are distinguished.',
           'All split conductors in the exact model yield the vertical '
           'semiample conclusion. Connected cases have only the separately '
           'stated exclusions or necessary inequalities; ramified inequalities '
           'retain their extra smoothness, and the index mismatch retains '
           'the connected elliptic bisection hypothesis.',
           'Ramified Stein-two and index-mismatched Stein-one cases remain '
           'pending in this historical source; later A27/A28 are not imported.',
           ['informed-a/fourfold_double_conductor_checks_r26.py',
            'main/fourfold_double_conductor_root_checks_r26.py',
            'records/fourfold_double_conductor_r26_root_replay.json']),
    config('k3_doubled_cusp_and_tacnode_exclusion',
           'Doubled cuspidal and specified tacnodal K3 first-curve exclusions',
           'artifact_k3_doubled_cusp_coupled_lengths_tacnode_exclusion_v1.json',
           'informed-b/review_k3_doubled_cusp_coupled_lengths_tacnode_exclusion_r27.json',
           'independent/round027.md',
           K3+' The doubled hyperplane D is smooth. The first case is twice '
           'a cuspidal anticanonical curve at a point off the ten del Pezzo '
           'lines. The second is the specifically constructed doubled '
           'tacnodal conic and twisted cubic, with its stated incidence and jet data.',
           'All original flags covered by the complete cusp proof, including '
           'regular and specified quadratic-key charts and distinct '
           'competitors; the tacnodal assertion is for the specified construction.',
           'Other nonreduced configurations and singular-hyperplane '
           'presentations remain outside this source. The displayed singular '
           'generic equation is a diagnostic, and I28 is not imported.',
           ['independent/round027_cusp.py','informed-b/k3_cusp_recompute_r27.py',
            'records/review_k3_doubled_cusp_coupled_lengths_tacnode_exclusion_r27_root_verification.json']),
    config('anticanonical_isolated_hypersurface_log_canonicity',
           'Isolated hypersurface pencil centres and actual trace quotients, corrected scope',
           'artifact_anticanonical_pencil_isolated_hypersurface_log_canonicity_v1_revision2.json',
           'informed-a/review_isolated_hypersurface_log_canonicity_revision2_r27.json',
           'informed-b/anticanonical_pencil_brieskorn_trace_and_log_canonicity_r26.md',
           PENCIL+' Every singular point of Z has embedding dimension three. '
           'The assertion m=1 and K_P linearly trivial additionally requires '
           'Z to be singular. The intrinsic reduced-trace theorem is for an '
           'integral normal projective Cartier surface in a smooth complex '
           'threefold; its further numerical bound has the additional '
           'K-triviality, nonempty finite singular set and resolution '
           'plurigenus-zero assumptions stated in the complete source.',
           'Every original hypersurface-singularity pencil under the full '
           'model, every separately hypothesized embedded Cartier surface '
           'for the trace surjection, and only the exact Brieskorn and cusp '
           'configurations explicitly excluded in the source.',
           'Other log-canonical configurations, nonnormal bases and embedding '
           'dimension four are not settled; later B27 constructions are not imported.',
           ['informed-b/anticanonical_pencil_brieskorn_checks_r26.py',
            'informed-a/isolated_hypersurface_independent_checks_r27.py',
            'records/review_isolated_hypersurface_log_canonicity_revision2_r27_root_verification.json'],
           bearing='informed-a/review_isolated_hypersurface_log_canonicity_r27.json',
           special='The full A27 bearing report returned changes-required '
           'for the original standalone envelope, while supporting the '
           'properly qualified source. The immutable adverse history is '
           'retained. Its same-reviewer exact REV2 comparison approves the '
           'repaired envelope. These two roles are recorded separately; '
           'neither is a comparison of this new publication.'),
    config('k3_singular_hyperplane_coupled_lattices',
           'Singular-hyperplane K3 centre: all coupled coefficients and exact lattices',
           'artifact_k3_singular_hyperplane_coupled_lattices_centre_exclusion_v1.json',
           'records/review_k3_singular_hyperplane_coupled_lattices_r28.json',
           'independent/round028.md',
           K3+' At p in X0=1 use a=X1,x=X2,y=X3 and the exact seven '
           'hull functions of the source. The prescribed family is '
           'Q=s^2+t(a+t)^2+sum_j t^j G_j, with all global quadratic kernels '
           'G_j in m_p^(5-j), j=1,2,3. The central hyperplane is singular.',
           'All 38 coupled parameters, all finite shifts and the complete '
           'closed-flag/competitor argument over this assigned original '
           'centre p. This source does not exclude every possible centre '
           'or every changed-normal presentation.',
           'Other original centres, changed normals, compact realizations '
           'and excess-contact survivors remain unpaid; later I29/I30 are not imported.',
           ['independent/round028_singular.py','main/k3_singular_hyperplane_root_checks_r28.py',
            'records/k3_singular_hyperplane_r28_root_replay.json'],
           special='The exact frozen source has a final blank line. It is '
           'retained byte-for-byte inside this complete proof segment, '
           'followed by a publication footer. The historical raw source '
           'is also retained in its committed lossless archive; the '
           'documented exact materializer is required on a fresh clone '
           'before replaying those original path references.'),
    config('k3_swapped_normal_global_presentation',
           'Swapped-normal cubic K3 presentations excluded at every original centre',
           'artifact_k3_swapped_normal_global_presentation_exclusion_v1.json',
           'records/review_k3_swapped_normal_global_presentation_r29.json',
           'independent/round029.md',
           K3+' The exact assigned family is Q=s^2+t(X2+tX0)^2+'
           'sum_j t^j G_j on the specified singular hyperplane, '
           'G_j in the complete global quadratic m_p^(5-j) kernels.',
           'Every coefficient triple in that 38-dimensional family and '
           'every possible original prime centre on the presentation. '
           'Smooth-generic diagnostic pencils are general within their '
           'own parameter family; the subsequent mixed normal is one '
           'diagnostic only, not a complete classification.',
           'All other global normals and presentations, mixed-normal '
           'full coefficients and excess contact are unpaid in this '
           'source; later I30/I31 are not imported.',
           ['independent/round029_swapped.py','main/k3_swapped_normal_root_checks_r29.py',
            'records/k3_swapped_normal_r29_root_replay.json']),
    config('fourfold_conductor_quadratic_cover_contact',
           'Original quadratic conductor cover, corrected contact and section scope',
           'artifact_fourfold_conductor_quadratic_cover_contact_sections_v1_revision2.json',
           'informed-a/review_conductor_quadratic_scope_revision2_r28.json',
           'informed-a/fourfold_conductor_quadratic_cover_and_contact_r27.md',
           FOUR+' The actual nef integral prime Cartier T has the stated '
           'smooth ordinary double surface in X_smooth, plt elsewhere, '
           'connected etale ordering D to Z, normalization smooth near D, '
           'and actual semiample Cartier log line with curve base. The '
           'restriction D to that curve has connected fibres and the '
           'smooth general surface is elliptic ruled with one connected bisection.',
           'Every exact original model for the necessary cover/Hodge '
           'identities and conditional section criterion. The spectral '
           'normalizations and projective pinchings exist as specified, '
           'while their compact original-fourfold embeddings are additional '
           'conditions. Semiampleness excludes only an added n(P)=4 branch.',
           'The specified positive-irregularity case, other conductor '
           'configurations and compact realizations remain unpaid in this '
           'historical source; A28 is not imported.',
           ['informed-a/fourfold_conductor_quadratic_checks_r27.py',
            'main/conductor_quadratic_root_checks_r27.py',
            'records/conductor_quadratic_r27_root_replay.json'],
           bearing='records/review_fourfold_conductor_quadratic_cover_contact_sections_r27.json',
           special='Root is the different mathematical author who wrote the '
           'complete A27 bearing report and the editor responsible for '
           'the overbroad historical envelope. Its changes-required '
           'decision remains intact. A28 independently approves the '
           'precise corrected REV2: T semiample, n(P)=2, and exclusion '
           'only with an additional n(P)=4 demand. That editorial review '
           'is separate from both the full source review and this new publication.'),
    config('anticanonical_degree_one_two_elliptic_scrolls',
           'Original degree-one and degree-two elliptic-scroll pencil fourfolds',
           'artifact_anticanonical_pencil_degree_one_two_elliptic_scrolls_v1.json',
           'informed-a/review_original_elliptic_scrolls_r28.json',
           'informed-b/anticanonical_pencil_degree_one_two_elliptic_scrolls_r27.md',
           'The two explicit complex smooth projective fourfold families '
           'of the complete source, over the specified degree-one/two '
           'weighted Fano threefolds and prescribed scroll coefficients. '
           'They have Cartier Picard rank two, actual labelled klt '
           'boundary lambda P_b+(1-lambda)P_c, 0<lambda<1, and R-linearly '
           'trivial log canonical divisor. The separate universal ruling '
           'constraint assumes a smooth connected projective K-trivial '
           'member, normal integral Cartier centre with only the named '
           'simple elliptic singularity, uniruled resolution and '
           'h0(P,aZ)=1 for every positive integer a.',
           'Each of the two specified nonempty general coefficient '
           'families, all Cartier powers on the same selected smooth '
           'member, and every separately hypothesized rigid member for '
           'the degree-one elliptic ruling assertion. The strict and '
           'reduced embedded traces are distinct actual maps.',
           'Multiple singularities, other centres and the global '
           'fourfold cone/target classification are not asserted here; '
           'later B28/B29 are not imported.',
           ['informed-b/elliptic_scroll_checks_r27.py',
            'informed-a/elliptic_scroll_independent_checks_r28.py',
            'records/informed_a_round028_review_binding_verification.json']),
]


def load(path):
    return json.loads((ROOT/path).read_bytes())


def checked_review(path):
    review=load(path)
    semantic=sha(json.dumps(review,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
    bound=RUN/'studio/reviews'/review['review_id']/(semantic+'.json')
    assert ref(bound)=={'path':bound.as_posix(),'sha256':ref(path)['sha256']}
    fp=RUN/'studio/freezes'/review['freeze_id']/(review['freeze_revision_pin']+'.json')
    frozen=load(fp)
    assert ref(frozen['artifact_ref']['path'])['sha256']==frozen['artifact_ref']['sha256']
    assert review['reviewed_content_refs']==frozen['content_refs']
    for r in frozen['content_refs']+[review['report_ref']]:
        assert ref(r['path'])==r
    return review,bound,frozen,fp


def clean_status(statement):
    """Explicit editorial substitutions only; record every exact replacement."""
    changes=[]
    replacements=[
        ('Candidate only in the complete','In the complete'),
        ('Candidate on the original','On the original'),
        ('Candidate on a complex','On a complex'),
        ('Candidate on the complete','On the complete'),
        ('the candidate excludes','the result excludes'),
        ('The candidate constructs','The result constructs'),
        ('This candidate excludes','This result excludes'),
        ('The constructions, universal constraint and exact maps remain candidate pending full different-author bearing review. ',''),
        ('The full new proof awaits different-author bearing review.',''),
        ('This source is a candidate awaiting a complete different-author bearing review.',''),
        ('Candidate awaiting full review by an author different from both source coauthors.',''),
        ('All new proofs await full different-author bearing review.',''),
        ('Full different-author bearing review is pending.',''),
        ('Full different-author bearing review pending.',''),
        ('; full different-author bearing review is pending.','.'),
        ('; complete different-author bearing review is pending.','.'),
        ('; full different-author bearing review is pending',''),
        ('; complete different-author bearing review is pending',''),
        ('Root corrects its own administrative statement in this Main revision; a different editor must compare this exact revision before approval. ',''),
    ]
    for old,new in replacements:
        if old in statement:
            changes.append({'old':old,'new':new,'count':statement.count(old)})
            statement=statement.replace(old,new)
    return statement.strip(),changes


def prepare(c, existing):
    original_path=BASE/c['artifact_record'];original=load(original_path)
    effective, bound, frozen, freeze_path=checked_review(BASE/c['effective_review_record'])
    bearing,bearing_bound,_,bearing_freeze=checked_review(BASE/c['bearing_review_record'])
    assert effective['verdict']=='approve'
    assert bearing['verdict']=='approve' or c['bearing_review_record']!=c['effective_review_record']
    source=BASE/c['complete_source'];source_ref=ref(source)
    source_matches=[r for r in frozen['content_refs'] if r['sha256']==source_ref['sha256']]
    assert source_matches,('Complete source is absent from approved frozen inputs',source)
    assert all((ROOT/r['path']).read_bytes()==(ROOT/source).read_bytes() for r in source_matches)
    saved_original=load(Path(frozen['artifact_ref']['path']))
    for key,value in original.items():
        if key=='note_ref':
            assert value['sha256']==saved_original[key]['sha256']
            assert (ROOT/value['path']).read_bytes()==(ROOT/saved_original[key]['path']).read_bytes()
        else:
            assert value==saved_original[key],('Config differs from exact approved artifact',original_path,key)
    body=(ROOT/source).read_bytes();source_text=body.decode()
    object_id=original['artifact_id'].removesuffix('-V1')
    canonical=ARCHIVE/(c['key']+'.md');stem=c['key']+'_publication_v1'
    relocated=source_text;changes=[]
    # Coefficient extraction such as [u^j](H_i/h_0) inside TeX is not a link.
    scan=re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)|```.*?```|~~~.*?~~~|`[^`\n]*`',
                lambda m:' '*len(m.group()),source_text,flags=re.S)
    for old in dict.fromkeys(re.findall(r'\]\(([^)]+)\)',scan)):
        if re.match(r'(?:https?:|mailto:|#)',old):continue
        # All presently included local source links are file paths, without anchors.
        target=(ROOT/source.parent/old).resolve();assert target.is_file(),(source,old)
        new=os.path.relpath(target,ROOT/canonical.parent)
        changes.append({'kind':'local-link-relocation','old':old,'new':new,
                        'count':source_text.count(']('+old+')'),'target_ref':ref(target.relative_to(ROOT))})
        relocated=relocated.replace(']('+old+')',']('+new+')')
    reverse=relocated
    for ch in reversed(changes):reverse=reverse.replace(']('+ch['new']+')',']('+ch['old']+')')
    assert reverse.encode()==body
    statement,status_edits=clean_status(original['statement'])
    assumptions=[c['model'],c['quantifiers'],
                 'All actual line bundles, markings, schemes, coefficient ranges, original-field valuations and separately conditional constructions are exactly those of the complete retained source and its full bearing report.',
                 'No later source or unpublished strengthening is imported. The original mathematical statement and its precise effective revision approval govern this publication.']
    scope=('Internally independently reviewed original-model result, with all explicit conditional and diagnostic distinctions retained. '+c['special']).rstrip()
    prefix=(f"# {c['title']}\n\n## Exact model\n\n{c['model']}\n\n"
            f"## Reviewed conclusion\n\n{statement}\n\n## Quantifiers and assumptions\n\n{c['quantifiers']}\n\n"+
            '\n'.join('- '+x for x in assumptions[2:])+f"\n\n## Scope and unpaid work\n\n{scope}\n\n{c['remaining']}\n\n"
            f"## Full proof and review provenance\n\nThe complete source is `{source}`, SHA256 `{source_ref['sha256']}`. "
            f"The complete mathematical bearing report is `{bearing['report_ref']['path']}` by `{bearing['reviewer_agent_id']}`, bound at `{bearing_bound}`. "
            f"The effective exact source revision is approved by `{effective['reviewer_agent_id']}` at `{bound}`. "
            'When these are different reports, the second is the scope-repair comparison above the first, not a new full proof review. '
            'Only recorded administrative candidate-status wording changes in this new introduction; the following full source is retained with reversible local-link relocation. '
            'Its historical candidate language is preserved. This publication still requires a different editor to compare its exact package before registration.\n\n---\n\n').encode()
    suffix=('\n---\n\nEnd of the complete historical source. The publication introduction and the pinned full bearing review specify its current assessed scope. '
            'The complete parent A/B/C remains OPEN.\n').encode()
    retained=relocated.encode();put(canonical,prefix+retained+suffix)
    copy_path=BASE/'records'/(stem+'_copy_manifest.json')
    copy={'canonical_ref':ref(canonical),'source_ref':source_ref,'source_bytes':len(body),
          'prefix_bytes':len(prefix),'prefix_sha256':sha(prefix),
          'retained_source_bytes':len(retained),'retained_source_sha256':sha(retained),
          'suffix_bytes':len(suffix),'suffix_sha256':sha(suffix),
          'source_retained_complete':True,'reverse_relocation_recovers_source_byte_for_byte':True,
          'exact_source_matches_in_approved_freeze':source_matches,
          'changes':changes,'original_approved_statement':original['statement'],
          'new_statement':statement,'administrative_status_edits':status_edits,
          'effective_review_ref':ref(bound),'full_bearing_review_ref':ref(bearing_bound),
          'scope':scope,'remaining_obligations':c['remaining']}
    put_json(copy_path,copy)
    evidence=[source_ref,original['note_ref'],ref(original_path),ref(frozen['artifact_ref']['path']),ref(freeze_path),ref(bearing_freeze),
              bearing['report_ref'],ref(bearing_bound),effective['report_ref'],ref(bound),ref(copy_path)]
    evidence+=original.get('evidence_refs',[])+[ref(BASE/x) for x in c['owned']]
    if c['complete_source']=='independent/round028.md':
        evidence+=[ref(BASE/'records/round028_frozen_trailing_newline_exact_sources.tar.gz'),
                   ref(BASE/'records/round028_frozen_trailing_newline_transport.json'),
                   ref(BASE/'main/materialize_round028_exact_sources.py')]
    unique={}
    for e in evidence:assert ref(e['path'])==e;unique[e['path']]=e
    evidence=list(unique.values())
    obj={'object_id':object_id,'version':1,'title':c['title'],'kind':'theorem','truth_status':'proved',
         'model':c['model'],'statement':c['model']+' '+statement,'quantifiers':c['quantifiers'],
         'assumptions':assumptions,'scope':scope,'objections':c['remaining'],'body':ref(canonical),
         'evidence':evidence,'sources':['Complete exact source and its primary references.',
             'Pinned different-mathematical-author full bearing report and effective exact-revision approval.',
             'Reversible complete-source copy; later candidates are not used.']}
    explicit={str(source),bearing['report_ref']['path'],str(bearing_bound),effective['report_ref']['path'],str(bound),str(copy_path)}
    explicit|={str(BASE/x) for x in c['owned']}
    if c['complete_source']=='independent/round028.md':
        # Its exact source path is materialized from the tracked lossless archive.
        explicit.remove(str(source))
        explicit|={str(BASE/'records/round028_frozen_trailing_newline_exact_sources.tar.gz'),
                   str(BASE/'records/round028_frozen_trailing_newline_transport.json'),
                   str(BASE/'main/materialize_round028_exact_sources.py')}
    materials=[ref(canonical)]+[e for e in evidence if e['path'] in explicit and e['path'] not in existing]
    existing.update(e['path'] for e in materials)
    batch_path=BASE/'records'/(stem+'_registration.json')
    put_json(batch_path,{'schema':2,'objects':[obj],'materials':[
        {**e,'disposition':'objects','object_ids':[object_id],
         'reason':'Complete reviewed proof, actual source/review provenance or explicit reproducible evidence; prior owners are preserved.'}
        for e in materials],'edge_files':[]})
    edge_path=EDGE/(c['key']+'_context.json')
    edge={'edge_id':'mkc-'+c['key'].replace('_','-')+'-context','kind':'motivates','status':'accepted',
          'premises_mode':'all','source_ids':[object_id],'target_ids':['MKC-ULTIMATE'],
          'conditions':c['model']+' '+c['quantifiers'],'scope':'Context only. '+scope+' No unrestricted parent implication.',
          'explanation':statement,'roles':{object_id:c['title'],'MKC-ULTIMATE':OPEN},
          'evidence':[ref(canonical),bearing['report_ref'],effective['report_ref']],
          'relation_mode':'context','reviewed_by':'/root (scope mapping); '+bearing['reviewer_agent_id']+' (full source proof).',
          'review_note':c['remaining']+' Exact publication comparison is required before adoption.'}
    put_json(edge_path,edge)
    note=BASE/'main'/(stem+'.md')
    put(note,'# Exact publication package — '+c['title']+'\n\n'+c['model']+'\n\n'+statement+'\n\n'+
        c['quantifiers']+'\n\n'+scope+'\n\n'+c['remaining']+'\n\n'+
        'The full proof, separate full-bearing and effective-revision records, exact copy manifest, proposed registration and context-only edge form one reviewable package. '
        'A different editor must compare this exact package before adoption. No packaging or review counts as a research dispatch.\n')
    artifact_path=BASE/'records'/('artifact_'+stem+'.json')
    artifact={'artifact_id':object_id+'-PUBLICATION-V1','line':'main','state':'established',
              'kind':'Complete internally reviewed proof publication with exact original scope, pending separate package comparison',
              'statement':c['model']+' '+statement,'note_ref':ref(note),
              'authors':list(dict.fromkeys(original['authors']+['/root'])),
              'applications':[],'unpaid_obligation_ids':[],
              'evidence_refs':[ref(canonical)]+evidence,'publication_refs':[ref(batch_path),ref(edge_path)]}
    put_json(artifact_path,artifact)
    return {'key':c['key'],'artifact_id':artifact['artifact_id'],'artifact_record':str(artifact_path),
            'batch':str(batch_path),'edge':str(edge_path),'canonical_ref':ref(canonical),
            'complete_source_ref':source_ref,'source_review':str(bound),
            'full_bearing_review':str(bearing_bound),'copy_manifest':str(copy_path)}


if __name__=='__main__':
    registry=load(Path('research/registry.json'))
    existing={m['path'] for m in registry['materials']}
    outputs=[prepare(c,existing) for c in CONFIG]
    put_json(BASE/'records/reviewed_r25_r29_publications_preparation.json',outputs)
    print(json.dumps(outputs,ensure_ascii=False,indent=2))
