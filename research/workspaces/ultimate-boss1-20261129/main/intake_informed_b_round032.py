"""Preserve the actual B32 return and freeze under its original author."""
import hashlib, json, pathlib, subprocess, sys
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
 out=W/'records'/f'{stem}.json';err=W/'records'/f'{stem}_stderr.txt'
 assert not out.exists() and not err.exists()
 c=subprocess.run([sys.executable,'work.py',*args],cwd=R,capture_output=True)
 out.write_bytes(c.stdout);err.write_bytes(c.stderr)
 assert c.returncode==0,(args,c.stderr.decode())
 return json.loads(c.stdout)
receipt=W/'informed-b/round032_journal_receipt.json'
d=json.loads(receipt.read_text());b=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,v in [('incoming',b[:n]),('single_append',b[n:]),('outgoing',b)]:
 assert len(v)==d[key]['bytes'] and sha(v)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['separate_seven_exact_publication_comparisons'],*d['separate_full_bearing_review'],*d['separate_corrected_revision_comparison']]
for f in [*files,*d['exact_inputs']]:
 z=(R/f['path']).read_bytes();assert len(z)==f['bytes'] and sha(z)==f['raw_sha256'],f
checker=W/'informed-b/two_generator_quotient_checks_r32.py'
c=subprocess.run([sys.executable,'-B',str(checker)],cwd=R,capture_output=True)
out=W/'records/two_generator_quotient_checks_r32_root_output.json';err=W/'records/two_generator_quotient_checks_r32_root_stderr.txt'
assert not out.exists() and not err.exists();out.write_bytes(c.stdout);err.write_bytes(c.stderr)
assert c.returncode==0 and c.stderr==b'' and c.stdout==(W/'informed-b/two_generator_quotient_checks_r32.json').read_bytes()
verification=W/'records/informed_b_round032_completion_verification.json'
dump(verification,{'files':files,'journal_prefix':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'journal_receipt':ref(receipt),'replays':[{'script':ref(checker),'author_output':ref(W/'informed-b/two_generator_quotient_checks_r32.json'),'root_output':ref(out),'stderr':ref(err),'exit_code':0,'byte_identical':True}],'root_read_scope':'Complete B32 receipt and new checker, complete source opening and next section read. The separate full/editorial reviews were already read and bound. This intake freezes the mathematical candidate without inventing full bearing approval.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-b','--note',d['round_receipt']['path'],'--next','Freeze the returned two-generator eightfold candidate, then dispatch the distinct two-period first-block gluing and original half-integral lift problem.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_b_round032_completion_event')
oldp=W/'records/artifact_nonisogenous_diagonal_gluing_all_power_targets_v1.json';old=json.loads(oldp.read_text());refs=list(old['evidence_refs'])
oldfreeze=json.loads((W/'records/nonisogenous_diagonal_gluing_all_power_targets_v1_freeze_receipt.json').read_text())
bearing=json.loads((W/'records/nonisogenous_diagonal_gluing_all_power_targets_r32_review_receipt.json').read_text())
more=[oldp,old['note_ref']['path'],oldfreeze['path'],bearing['path'],W/'informed-a/review_nonisogenous_diagonal_gluing_all_power_targets_r32.md',d['round_receipt']['path'],receipt,verification,checker,W/'informed-b/two_generator_quotient_checks_r32.json',out,err,*[x['path'] for x in d['exact_inputs']]]
for p in more:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-TWO-GENERATOR-DIAGONAL-QUOTIENT-AND-CHARACTER-TARGETS-V1'
record={'artifact_id':artifact,'line':'informed-b','state':'candidate','kind':'Original eightfold two-generator diagonal quotient, actual monodromy-character groups, ordinary domains and every fixed-base unmarked target','statement':'On the exact smooth invariant degree-two scroll fourfold U and geometric open, with its actual real-labelled smooth coordinate primes lambda and1-lambda for every0<lambda<1, take nonisogenous complex elliptic curves E1,E2 with End(Ei)=Z and one nonzero two-torsion epsilon_i in each. On U times E1^2 times E2^2 let the common binary plane T act by both simultaneous coordinate translations and by j^{chi}, chi(e1)=1,chi(e2)=0. For this free eightfold quotient, the two full faithful labelled numerical groups are pairs of integral unimodular matrices with common mod-two action preserving chi, divided by the separate scalar signs. All pseudo-automorphisms are regular. The ordinary cones retain every semidefinite real form of rational radical; their strong rational polyhedral domains have b_i>=0,a_i>=b_i,c_i>=b_i on both blocks and c_1>=2b_1 to orient the common shear. Actual descent characters, kernel Picard twists, complete graded invariant algebras, all extending valuations in the original degree-four field and monodromy on actual Albanese fibres give exactly61 unmarked connected regular targets,3 weak targets and2 Q-factorial log minimal models. The61 are17 for each nonpoint U,V,W row and10 when the fourfold is forgotten. For every fixed normal quasi-projective base and its given finite Stein last map, the source determines the actual relative group, allowed translations, ordinary nef/movable domains and target counts; the sole finite-sensitive kernel-rank pattern(2,0) or(0,2) uses the exact finite-field automorphism filter, distinguished for labelled numerical actions and unlabelled target isomorphisms, and has displayed5-to4-or3 changes. Other relative rank rows and weak counts are explicit in the source. Full different-author bearing is pending. The next original first-block two-period gluing allows half-integral quotient-map lifts and is not covered. No unrestricted arbitrary-dimensional/rank ordinary absolute or relative A/B, either unmarked C, or formulation bridge is discharged.','note_ref':ref(W/'informed-b/two_generator_diagonal_quotient_and_character_targets_r32.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
rp=W/'records/artifact_two_generator_diagonal_quotient_character_targets_v1.json';dump(rp,record)
a=cmd(['research','studio','artifact',RUN,'--record-file',str(rp.relative_to(R))],'two_generator_diagonal_quotient_character_targets_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'two_generator_diagonal_quotient_character_targets_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());entry=next(x for x in l['launches'] if x['line']=='informed-b' and x['round']==32);assert entry['status']=='working'
entry.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate complete specified two-generator eightfold ordinary domains and all-base targets,61regular/3weak/2Q-factorial. Full bearing pending. All seven editorial and both A30 decisions retained separately.')
l['completed_counts']['informed-b']=32;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b'])
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts'],'verified_files':len(files)},ensure_ascii=False,indent=2))
