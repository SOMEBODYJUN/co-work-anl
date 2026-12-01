"""Preserve B35's exact original and uniform restricted-family candidates, once."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4];W=R/'research/workspaces/ultimate-boss1-20261129';RUN='ultimate-boss1-20261129'
def sha(b):return hashlib.sha256(b).hexdigest()
def ref(p):
 p=pathlib.Path(p);p=p if p.is_absolute() else R/p
 return {'path':str(p.relative_to(R)),'sha256':sha(p.read_bytes())}
def dump(p,d):
 assert not p.exists(),p
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def cmd(args,stem):
 o=W/'records'/f'{stem}.json';e=W/'records'/f'{stem}_stderr.txt'
 assert not o.exists() and not e.exists()
 c=subprocess.run([sys.executable,'work.py',*args],cwd=R,capture_output=True)
 o.write_bytes(c.stdout);e.write_bytes(c.stderr);assert c.returncode==0,c.stderr.decode()
 return json.loads(c.stdout)
receipt=W/'informed-b/round035_journal_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_doubly_sheared_targets_and_mixed_conductor_audit_r35'
b=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,value in [('incoming',b[:n]),('single_append',b[n:]),('outgoing',b)]:
 assert len(value)==d[key]['bytes'] and sha(value)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['separate_full_bearing_review'],*d['separate_five_exact_publication_comparisons']]
for f in [*files,*d['exact_inputs'],d['A33_bound'],d['publications_bound_registration']]:
 raw=(R/f['path']).read_bytes();assert len(raw)==f['bytes'] and sha(raw)==f['raw_sha256'],f
checker=W/'informed-b/doubly_sheared_period_targets_r35.py';out=W/'records/doubly_sheared_period_targets_r35_root_output.json';err=W/'records/doubly_sheared_period_targets_r35_root_stderr.txt'
assert out.read_bytes()==(W/'informed-b/doubly_sheared_period_targets_r35.json').read_bytes() and err.read_bytes()==b''
verification=W/'records/informed_b_round035_completion_verification.json'
dump(verification,{'files':files,'journal_prefix':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'journal_receipt':ref(receipt),'replays':[{'script':ref(checker),'author_output':ref(W/'informed-b/doubly_sheared_period_targets_r35.json'),'root_output':ref(out),'stderr':ref(err),'exit_code':0,'byte_identical':True}],'root_read_scope':'Complete B35 return, machine receipt and new checker, source opening and entire exact complementary-kernel successor section11 read. Separate full A33 bearing and five exact publication comparisons previously read, replayed and bound. Candidate intake is not full different-author mathematical bearing of B35 or its uniform theorem.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-b','--note',d['round_receipt']['path'],'--next','Freeze the exact doubly-sheared targets and uniform restricted family, then continue the original complementary-kernel K,J action and every mixed character/fixed-tail equivalence; independently audit the exact A34 crossed Cartier source.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_b_round035_completion_event')
oldp=W/'records/artifact_joint_theta_descent_projected_character_fields_v1.json';old=json.loads(oldp.read_text());refs=list(old['evidence_refs']);oldf=json.loads((W/'records/joint_theta_descent_projected_character_fields_v1_freeze_receipt.json').read_text());review=json.loads((W/'records/joint_theta_descent_projected_character_fields_r35_review_receipt.json').read_text())
for p in [oldp,old['note_ref']['path'],oldf['path'],review['path'],W/'informed-a/review_joint_theta_descent_projected_character_fields_r35.md',d['round_receipt']['path'],receipt,verification,checker,W/'informed-b/doubly_sheared_period_targets_r35.json',out,err,*[a['path'] for a in d['exact_inputs']]]:
 q=ref(p)
 if q not in refs:refs.append(q)
artifact='MKC-DOUBLY-SHEARED-TARGETS-FINITE-TAILS-AND-UNIFORM-FAMILY-V1'
record={'artifact_id':artifact,'line':'informed-b','state':'candidate','kind':'Doubly-sheared original targets, finite-tail-sensitive unmarked counts and a fixed-fibre arbitrary-rank family','statement':'For the specified smooth invariant conic-scroll fourfold U, involution j and actual smooth coordinate primes with real coefficients lambda,1-lambda for every0<lambda<1, take two nonisogenous End=Z elliptic squares and T=F2^2,chi(a,b)=a. Both translation blocks are epsilon_i(a*n_i1+b*n_i2)+eta_i*b*n_i1 with independent two-torsion periods. This original free eightfold quotient has all six symmetric entries even and a1+a2 divisible by4, integral descent index128, all four total characters, genuine flat twists and the complete graded all-power multiplication and connected-kernel orders. Actual labelled pseudo-automorphisms are regular; the faithful numerical group is two independent principal level-two groups modulo signs and has ordinary domains on the complete real rational-radical cones. Full original-field and both-direction period/character comparison gives92 unmarked connected regular targets (25 per U,V,W and17 point targets),3 weak and2 Q-factorial log minimal models, and excludes all fractional old-coordinate derivatives in this particular action. Every original fixed normal quasi-projective base and its particular finite Stein tail is classified: five point refinements over the one-full-sheared-factor connected base become four for its shear involution tail and remain five for its negation tail. The uniform theorem retains exactly this U,j and real-labelled primes while allowing arbitrary finite products of pairwise nonisogenous non-CM elliptic powers of arbitrary ranks, any finite subgroup acting injectively by translations and any fibre sign. It proves ordinary absolute/relative A/B and both unmarked finiteness conclusions for that fixed-fibre family, with the actual period/character/finite-field group test and congruence extension on every contracted lattice; it is not an arbitrary-pair theorem. A separate E^3 example has a genuine fractional relative numerical source involution. The next explicit K,J action changes only the first generator by eta1*v2, has index128 with a1-c1+a2 divisible by4, and has complementary individual lost-label kernels whose product retains the sum character. Its exact new mixed equivalences, all-tail counts and specialized all-power algebra remain open. Full different-author bearing of this new source is pending; unrestricted MKC-ULTIMATE A/B/C and formulation bridges remain OPEN.','note_ref':ref(W/'informed-b/doubly_sheared_original_targets_and_finite_tails_r35.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
rp=W/'records/artifact_doubly_sheared_targets_finite_tails_uniform_family_v1.json';dump(rp,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(rp.relative_to(R))],'doubly_sheared_targets_finite_tails_uniform_family_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'doubly_sheared_targets_finite_tails_uniform_family_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());entry=next(a for a in l['launches'] if a['line']=='informed-b' and a['round']==35);assert entry['status']=='working'
entry.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate exact doubly-sheared92 regular/3 weak/2 Q-factorial targets with actual finite-tail-sensitive counts and full groups; separate uniform arbitrary-rank fixed-U translation family. Full new bearing pending. Complementary K,J projected character classification is the next original task; parent OPEN.')
l['completed_counts']['informed-b']=35;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
