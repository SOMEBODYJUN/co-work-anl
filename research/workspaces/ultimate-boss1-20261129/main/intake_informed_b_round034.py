"""Preserve the returned joint theta B34 proof under its actual author, once."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129'
RUN='ultimate-boss1-20261129'
def sha(b): return hashlib.sha256(b).hexdigest()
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
 o.write_bytes(c.stdout);e.write_bytes(c.stderr)
 assert c.returncode==0,c.stderr.decode()
 return json.loads(c.stdout)
receipt=W/'informed-b/round034_journal_receipt.json';d=json.loads(receipt.read_text())
b=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,value in [('incoming',b[:n]),('single_append',b[n:]),('outgoing',b)]:
 assert len(value)==d[key]['bytes'] and sha(value)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['separate_full_bearing_review'],*d['separate_eight_exact_publication_comparisons']]
for f in [*files,*d['exact_inputs'],d['publications_bound_registration']]:
 raw=(R/f['path']).read_bytes();assert len(raw)==f['bytes'] and sha(raw)==f['raw_sha256'],f
checker=W/'informed-b/joint_theta_period_checks_r34.py'
c=subprocess.run([sys.executable,'-B',str(checker)],cwd=R,capture_output=True)
out=W/'records/joint_theta_period_checks_r34_root_output.json';err=W/'records/joint_theta_period_checks_r34_root_stderr.txt'
assert not out.exists() and not err.exists();out.write_bytes(c.stdout);err.write_bytes(c.stderr)
assert c.returncode==0 and c.stderr==b'' and c.stdout==(W/'informed-b/joint_theta_period_checks_r34.json').read_bytes()
verification=W/'records/informed_b_round034_completion_verification.json'
dump(verification,{'files':files,'journal_prefix':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'journal_receipt':ref(receipt),'replays':[{'script':ref(checker),'author_output':ref(W/'informed-b/joint_theta_period_checks_r34.json'),'root_output':ref(out),'stderr':ref(err),'exit_code':0,'byte_identical':True}],'root_read_scope':'Complete B34 receipt, machine receipt and new checker, source opening and entire exact successor section read. Separate full A32 bearing and all eight exact publication comparisons were previously read, replayed and bound. This is candidate intake, not a full different-author mathematical bearing of B34.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-b','--note',d['round_receipt']['path'],'--next','Freeze the returned original joint theta eightfold, then dispatch the exact additional first-block epsilon1*v2 shear, its mixed projected period/character fields and every fixed-base target identification.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_b_round034_completion_event')
oldp=W/'records/artifact_two_period_first_block_gluing_fractional_targets_v1.json';old=json.loads(oldp.read_text());refs=list(old['evidence_refs'])
oldf=json.loads((W/'records/two_period_first_block_gluing_fractional_targets_v1_freeze_receipt.json').read_text())
review=json.loads((W/'records/two_period_first_block_gluing_fractional_targets_r34_review_receipt.json').read_text())
for p in [oldp,old['note_ref']['path'],oldf['path'],review['path'],W/'informed-a/review_two_period_first_block_gluing_fractional_targets_r34.md',d['round_receipt']['path'],receipt,verification,checker,W/'informed-b/joint_theta_period_checks_r34.json',out,err,*[a['path'] for a in d['exact_inputs']]]:
 q=ref(p)
 if q not in refs:refs.append(q)
artifact='MKC-JOINT-THETA-DESCENT-AND-PROJECTED-CHARACTER-FIELDS-V1'
record={'artifact_id':artifact,'line':'informed-b','state':'candidate','kind':'Original joint theta descent, genuine graded twists and projected covering characters over every fixed base','statement':'For the exact smooth invariant degree-two scroll fourfold U and its actual smooth coordinate primes with fixed real coefficients lambda and1-lambda for every0<lambda<1, take nonisogenous complex E1,E2 with End(Ei)=Z and T=F2^2 with chi(e1)=1,chi(e2)=0. On E1^2 the translations are epsilon1*v1 and eta1*v1; on E2^2 they are epsilon2*w1 and eta2*w1+epsilon2*w2, with independent epsilon_i,eta_i. For this free smooth eightfold quotient the joint integral pullback lattice has a1,b1,a2,b2,c2 even, a1+a2 divisible by4 and c1 unrestricted, of index64. Four total characters exist, including the sector where each individual theta extension is noncommuting. Complete original graded rings, signed sections and actual Picard twists on the descended connected kernel determine every positive degree. Its faithful numerical source group is the first binary v1-stabilizer times the second principal level-two group, modulo independent signs; all labelled pseudo-automorphisms are regular. Ordinary rational polyhedral domains retain every real positive semidefinite form of rational radical, absolutely and for every original fixed structure. The original-field divisor comparisons and projected lattice/character classification give77 unmarked connected regular target varieties,20 for each U,V,W row and17 for the point row,3 weak targets and2 Q-factorial log minimal models. Two full second-block rank-one elliptic quotients share their Albanese but have distinct connected quadratic fields. Integral and fractional finite-tail involutions that change the character do not lift to the original pair. Every normal quasi-projective fixed base and its own finite Stein tail has the stated actual groups, cones, target counts and field-diagram test. The separately begun additional first-block epsilon1*v2 shear has index128 and leaves its complete mixed-flag/all-base classification open. This candidate awaits full different-author mathematical bearing; unrestricted ordinary absolute/relative A/B, both unmarked C conclusions and formulation bridges stay OPEN.','note_ref':ref(W/'informed-b/joint_theta_descent_and_projected_character_fields_r34.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
rp=W/'records/artifact_joint_theta_descent_projected_character_fields_v1.json';dump(rp,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(rp.relative_to(R))],'joint_theta_descent_projected_character_fields_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'joint_theta_descent_projected_character_fields_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());entry=next(a for a in l['launches'] if a['line']=='informed-b' and a['round']==34);assert entry['status']=='working'
entry.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate complete joint theta eightfold: index64 with cancelling individual commutators, actual graded twists,77regular/3weak/2Q-factorial and every fixed-base field diagram. Full bearing pending. Separate A32 full bearing and eight exact publication comparisons already bound.')
l['completed_counts']['informed-b']=34;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b'])
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
