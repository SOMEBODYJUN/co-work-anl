"""Freeze the actual A32 mathematical return under its original author."""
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
receipt=W/'informed-a/round032_journal_receipt.json'
d=json.loads(receipt.read_text());b=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,v in [('incoming',b[:n]),('single_append',b[n:]),('outgoing',b)]:
 assert len(v)==d[key]['bytes'] and sha(v)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays']]
for f in [*files,*d['fixed_inputs']]:
 z=(R/f['path']).read_bytes();assert len(z)==f['bytes'] and sha(z)==f['raw_sha256'],f
checker=W/'informed-a/marked_cubic_residue_and_norm_checks_r32.py'
c=subprocess.run([sys.executable,'-B',str(checker)],cwd=R,capture_output=True)
out=W/'records/marked_cubic_residue_and_norm_checks_r32_root_output.json';err=W/'records/marked_cubic_residue_and_norm_checks_r32_root_stderr.txt'
assert not out.exists() and not err.exists();out.write_bytes(c.stdout);err.write_bytes(c.stderr)
assert c.returncode==0 and c.stderr==b'' and c.stdout==(W/'informed-a/marked_cubic_residue_and_norm_checks_r32.json').read_bytes()
verification=W/'records/informed_a_round032_completion_verification.json'
dump(verification,{'files':files,'journal_prefix':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'journal_receipt':ref(receipt),'replays':[{'script':ref(checker),'author_output':ref(W/'informed-a/marked_cubic_residue_and_norm_checks_r32.json'),'root_output':ref(out),'stderr':ref(err),'exit_code':0,'byte_identical':True}],'root_read_scope':'Complete A32 receipt and new checker, complete source opening and next section read. The separate B31 full bearing was already read, replayed and bound. This intake freezes the new mathematical candidate without inventing full bearing approval.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-a','--note',d['round_receipt']['path'],'--next','Freeze the original marked cubic lift and actual norm candidate, then dispatch the exact mixed(3,3,6,6) surface, horizontal Picard normals and original first-neighbourhood cubic.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_a_round032_completion_event')
oldp=W/'records/artifact_fourfold_cartier_half_fibres_hodge_signs_v1.json';old=json.loads(oldp.read_text());refs=list(old['evidence_refs'])
oldfreeze=json.loads((W/'records/fourfold_cartier_half_fibres_hodge_signs_v1_freeze_receipt.json').read_text())
more=[oldp,old['note_ref']['path'],oldfreeze['path'],d['round_receipt']['path'],receipt,verification,checker,W/'informed-a/marked_cubic_residue_and_norm_checks_r32.json',out,err,*[x['path'] for x in d['fixed_inputs']]]
for p in more:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-FOURFOLD-MARKED-CUBIC-NORM-AND-FIRST-NEIGHBOURHOOD-V1'
record={'artifact_id':artifact,'line':'informed-a','state':'candidate','kind':'Actual ruled conductor normal norms and the original first-neighbourhood cubic in the marked odd cyclic surface families','statement':'In the exact original terminal Q-factorial K_X linearly trivial Cartier-rank-two fourfold interface, with actual nef Cartier P of numerical dimension2 and proportional nef integral Cartier prime T, smooth ordinary double conductor, connected etale ordering, and the actual semiample Cartier log line on the elliptic-ruled two-section normalization, take the precise four-triple-fibre marked surface and its actual reflection lifts. For every original realization and every admissible normalization the original cubic connecting homomorphism is zero when q(X)=0, giving h0(X,T)=h0(X,2T)=1 and h0(X,3T)=2; for either irregularity actual T is semiample with surface image and n_X(P)=2. The proof uses the intrinsic elliptic cup class, the actual signed degree3/4/6 ring and the boundary derivation on the first Cartier neighbourhood. A projective ruled normalization and three conductor-centre blowups give an actual projective ordinary double pinch with exactly the required Picard-group normal norm; no compact terminal fourfold is constructed. If all section-exchange branch fibre multiplicities are even the original Cartier-fibre and ordering-cover interface is impossible. The same original cubic lifts in the specified equal odd multiplicity m>=5 cyclic families, with a further exact normal construction at m=5. For the new mixed(3,3,6,6) surface the required norm is -F+2A+5(B1+B2), impossible for every vertical divisor normal; horizontal Picard contributions and the mixed signed-ring first-neighbourhood calculation remain open. This candidate awaits complete different-author bearing. Unrestricted ordinary absolute/relative A/B, both unmarked C statements and formulation bridges remain OPEN.','note_ref':ref(W/'informed-a/fourfold_marked_cubic_norm_and_first_neighbourhood_r32.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
rp=W/'records/artifact_fourfold_marked_cubic_norm_first_neighbourhood_v1.json';dump(rp,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(rp.relative_to(R))],'fourfold_marked_cubic_norm_first_neighbourhood_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'fourfold_marked_cubic_norm_first_neighbourhood_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());entry=next(x for x in l['launches'] if x['line']=='informed-a' and x['round']==32);assert entry['status']=='working'
entry.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate original marked cubic vanishing, actual projective normal/pinch constructions and even-multiplicity exclusion. Mixed(3,3,6,6) horizontal normal and cubic remain open. Full new bearing pending; separate B31 full bearing bound.')
l['completed_counts']['informed-a']=32;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b'])
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts'],'verified_files':len(files)},ensure_ascii=False,indent=2))
