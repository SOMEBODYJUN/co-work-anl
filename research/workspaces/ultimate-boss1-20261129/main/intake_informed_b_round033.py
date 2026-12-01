"""Preserve the returned two-period B33 proof under its actual author."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129'
RUN='ultimate-boss1-20261129'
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
 o.write_bytes(c.stdout);e.write_bytes(c.stderr)
 assert c.returncode==0,c.stderr.decode()
 return json.loads(c.stdout)
receipt=W/'informed-b/round033_journal_receipt.json';d=json.loads(receipt.read_text())
b=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,value in [('incoming',b[:n]),('single_append',b[n:]),('outgoing',b)]:
 assert len(value)==d[key]['bytes'] and sha(value)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['separate_full_bearing_review']]
for f in [*files,*d['exact_inputs']]:
 raw=(R/f['path']).read_bytes();assert len(raw)==f['bytes'] and sha(raw)==f['raw_sha256'],f
checker=W/'informed-b/two_period_targets_checks_r33.py'
c=subprocess.run([sys.executable,'-B',str(checker)],cwd=R,capture_output=True)
out=W/'records/two_period_targets_checks_r33_root_output.json';err=W/'records/two_period_targets_checks_r33_root_stderr.txt'
assert not out.exists() and not err.exists();out.write_bytes(c.stdout);err.write_bytes(c.stderr)
assert c.returncode==0 and c.stderr==b'' and c.stdout==(W/'informed-b/two_period_targets_checks_r33.json').read_bytes()
verification=W/'records/informed_b_round033_completion_verification.json'
dump(verification,{'files':files,'journal_prefix':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'journal_receipt':ref(receipt),'replays':[{'script':ref(checker),'author_output':ref(W/'informed-b/two_period_targets_checks_r33.json'),'root_output':ref(out),'stderr':ref(err),'exit_code':0,'byte_identical':True}],'root_read_scope':'Complete B33 receipt, new checker, source opening and final next section read. Separate full A31 bearing previously read, replayed and bound. This is candidate intake, not a full different-author bearing of B33.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-b','--note',d['round_receipt']['path'],'--next','Freeze the returned original two-period eightfold, then dispatch the exact added eta2*w1 period, jointly cancelling theta commutators and actual periods/characters/all-base targets.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_b_round033_completion_event')
oldp=W/'records/artifact_two_generator_diagonal_quotient_character_targets_v1.json';old=json.loads(oldp.read_text());refs=list(old['evidence_refs'])
oldf=json.loads((W/'records/two_generator_diagonal_quotient_character_targets_v1_freeze_receipt.json').read_text())
review=json.loads((W/'records/two_generator_diagonal_quotient_character_targets_r33_review_receipt.json').read_text())
for p in [oldp,old['note_ref']['path'],oldf['path'],review['path'],W/'informed-a/review_two_generator_diagonal_quotient_character_targets_r33.md',d['round_receipt']['path'],receipt,verification,checker,W/'informed-b/two_period_targets_checks_r33.json',out,err,*[a['path'] for a in d['exact_inputs']]]:
 q=ref(p)
 if q not in refs:refs.append(q)
artifact='MKC-TWO-PERIOD-FIRST-BLOCK-GLUING-AND-FRACTIONAL-TARGETS-V1'
record={'artifact_id':artifact,'line':'informed-b','state':'candidate','kind':'Actual two-period first-block eightfold gluing, integral line descent and fractional target maps over every fixed base','statement':'For the exact smooth invariant degree-two scroll fourfold U, its actual two smooth coordinate primes with real coefficients lambda and1-lambda for every0<lambda<1, and nonisogenous complex E1,E2 with End(Ei)=Z, use T=F2^2 with chi(e1)=1,chi(e2)=0. On E1^2 translate e1,e2 by independent epsilon1,eta1 on the same first coordinate, and on E2^2 by epsilon2 on the two respective coordinates. The smooth free eightfold quotient has actual Albanese whose entire affine automorphism group lifts; all labelled pseudo-automorphisms are regular. The full faithful numerical group is the product of the first binary point stabilizer and the second principal level-two subgroup, modulo independent scalar signs. All ordinary rational-radical real faces are retained, with the level-two triangles and the first-block cut a>=2b giving strong rational polyhedral domains. Actual full line descent requires4 dividing the first special diagonal and2 dividing its mixed entry; in this model the second-block commutator cannot cancel an obstructed invariant line. Complete character-graded Picard-twisted rings and all valuations in the original field give69 unmarked connected regular target varieties,18 in each nonpoint U,V,W row and15 in the point row,3 weak targets and2 Q-factorial log minimal models. The genuine fractional first-only abelian target lift is separated from the original connected monodromy double cover, which forces integrality when a nonpoint fibre survives. Every fixed normal quasi-projective structure and its finite Stein tail has the specified actual relative group, ordinary domains, target counts and exact field-diagram test, with a concrete extra finite-tail automorphism exchanging quadratic fields but not lifting to the original pair. The different added second-block eta2 period has cancelling commutators and remains the next open case. This new source awaits full different-author bearing; no unrestricted ordinary absolute/relative A/B, either unmarked C or formulation bridge is discharged.','note_ref':ref(W/'informed-b/two_period_first_block_gluing_and_fractional_targets_r33.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
rp=W/'records/artifact_two_period_first_block_gluing_fractional_targets_v1.json';dump(rp,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(rp.relative_to(R))],'two_period_first_block_gluing_fractional_targets_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'two_period_first_block_gluing_fractional_targets_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());entry=next(a for a in l['launches'] if a['line']=='informed-b' and a['round']==33);assert entry['status']=='working'
entry.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate complete original two-period first-block eightfold, true descent and fractional target distinction,69regular/3weak/2Q-factorial and all fixed-base field diagrams. Full bearing pending. Separate A31 full bearing bound.')
l['completed_counts']['informed-b']=33;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b'])
l['latest_local_publications']['r34_eight_awaiting_editor']={'status':'eight-complete-source-packages-frozen-awaiting-different-editor-comparison','handoff':str((W/'records/reviewed_r30_r34_publications_freezes.json').relative_to(R)),'parent_status':'OPEN','research_rounds_added':0}
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
