"""Preserve one actually returned B31 dispatch; it is not a bearing approval."""
import hashlib, json, pathlib, subprocess, sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129'
def sha(b): return hashlib.sha256(b).hexdigest()
def ref(p):
 p=pathlib.Path(p);p=p if p.is_absolute() else R/p
 return {"path":str(p.relative_to(R)),"sha256":sha(p.read_bytes())}
def dump(p,d):
 assert not p.exists(),p
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def cmd(args,stem):
 c=subprocess.run([sys.executable,'work.py',*args],cwd=R,capture_output=True)
 (W/'records'/f'{stem}.json').write_bytes(c.stdout)
 (W/'records'/f'{stem}_stderr.txt').write_bytes(c.stderr)
 assert c.returncode==0,(args,c.stderr.decode())
 return json.loads(c.stdout)
receipt=W/'informed-b/round031_journal_receipt.json'
d=json.loads(receipt.read_text()); b=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,v in [('incoming',b[:n]),('single_append',b[n:]),('outgoing',b)]:
 assert len(v)==d[key]['bytes'] and sha(v)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['separate_full_bearing_review'],*d['separate_corrected_revision_comparison']]
for f in [*files,*d['exact_inputs']]:
 z=(R/f['path']).read_bytes();assert len(z)==f['bytes'] and sha(z)==f['raw_sha256'],f
checker=W/'informed-b/mixed_gluing_flags_r31.py'
c=subprocess.run([sys.executable,str(checker)],cwd=R,capture_output=True)
out=W/'records/mixed_gluing_flags_r31_root_output.json';err=W/'records/mixed_gluing_flags_r31_root_stderr.txt'
assert not out.exists() and not err.exists();out.write_bytes(c.stdout);err.write_bytes(c.stderr)
assert c.returncode==0 and c.stderr==b'' and c.stdout==(W/'informed-b/mixed_gluing_flags_r31.json').read_bytes()
v={"files":files,"journal_prefix":d['incoming'],"journal_append":d['single_append'],"journal_outgoing":d['outgoing'],"journal_receipt":ref(receipt),"replays":[{"script_ref":ref(checker),"original_output_ref":ref(W/'informed-b/mixed_gluing_flags_r31.json'),"root_output_ref":ref(out),"stderr_ref":ref(err),"exit_code":c.returncode,"exact":True}],"root_read_scope":"Complete B31 receipt, new finite checker, source opening and section10; complete A29 bearing report and REV2 comparison read separately and bound. This intake preserves B31 candidate and is not its different-author full bearing review.","counted_dispatches":1,"parent_status":"OPEN"}
verification=W/'records/informed_b_round031_completion_verification.json';dump(verification,v)
e=cmd(['research','studio','line','ultimate-boss1-20261129','--line','informed-b','--note',d['round_receipt']['path'],'--next','Freeze the returned one-generator nonisogenous quotient candidate, then dispatch the rank-two diagonal subgroup and monodromy-character problem.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_b_round031_completion_event')
old=json.loads((W/'records/artifact_elliptic_cube_ternary_domains_all_power_targets_v1.json').read_text())
refs=list(old['evidence_refs'])
more=[old['note_ref']['path'],str(W/'records/elliptic_cube_ternary_domains_all_power_targets_v1_freeze_receipt.json'),d['round_receipt']['path'],str(receipt),str(verification),d['exact_inputs'][0]['path'],str(checker),str(W/'informed-b/mixed_gluing_flags_r31.json'),str(out),str(err)]
for p in more:
 r=ref(p)
 if r not in refs: refs.append(r)
artifact='MKC-NONISOGENOUS-DIAGONAL-GLUING-AND-ALL-POWER-TARGETS-V1'
record={"artifact_id":artifact,"line":"informed-b","state":"candidate","kind":"Actual one-generator nonisogenous diagonal quotient ordinary domains and all fixed-base targets, with two-block all-power extension","statement":"For the precise general invariant degree-two scroll fourfold U with its actual two smooth coordinate primes labelled by real lambda and 1-lambda, 0<lambda<1, take nonisogenous complex elliptic curves E1,E2 with End(Ei)=Z and nonzero epsiloni in Ei[2]. For M=(U times E1^2 times E2)/<(j,T_((epsilon1,0),epsilon2))>, the actual Albanese contains its two canonical isotypic factors intersecting in their shared order-two subgroup, and all its affine automorphisms lift. Both full faithful labelled numerical groups are the binary point-stabilizer modulo its central sign, trivial on the fourfold and E2 blocks. The ordinary binary cone has the single strong rational polyhedral domain b>=0,a>=2b,c>=b, including all real forms on rational quotient faces. Complete original Picard-twisted graded invariant algebras and all-divisor function-field normalizations yield exactly32 connected regular targets and3 weak targets, with2 Q-factorial log minimal models. For every fixed structure, including its finite Stein last map, the source gives the exact relative group, allowed translations, ordinary nef/movable domains and over-base target lists. The source proves an extension to Ei^ni with arbitrary nonzero two-torsion ti, including two independent directions within one block: for a relative kernel rank di and fixed translation subspace dimension ki<=2, the abelian type count per regular fourfold row is product((di-ki+1)b(ki)), with b(0),b(1),b(2)=1,2,5. Absolute one-direction cases have16n1n2 regular targets, and the specified two-direction sevenfold variant has40. Small exhaustive diagnostics are separated from uniform proofs. Author proof awaits different-author full bearing review. Rank-two deck gluing is the next unpaid task; the unrestricted arbitrary-dimensional/rank absolute and relative ordinary A/B and both unmarked C remain OPEN.","note_ref":ref(W/'informed-b/nonisogenous_diagonal_gluing_and_all_power_targets_r31.md'),"evidence_refs":refs,"authors":[d['author']],"applications":[],"unpaid_obligation_ids":[],"publication_refs":[]}
rp=W/'records/artifact_nonisogenous_diagonal_gluing_all_power_targets_v1.json';dump(rp,record)
a=cmd(['research','studio','artifact','ultimate-boss1-20261129','--record-file',str(rp.relative_to(R))],'nonisogenous_diagonal_gluing_all_power_targets_v1_artifact_receipt')
f=cmd(['research','studio','freeze','ultimate-boss1-20261129','--artifact',artifact,'--freeze-id',artifact+'-REV1'],'nonisogenous_diagonal_gluing_all_power_targets_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());entry=next(x for x in l['launches'] if x['line']=='informed-b' and x['round']==31);assert entry['status']=='working'
entry.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate complete one-generator nonisogenous diagonal quotient and two-block all-power ordinary domains/targets; full bearing pending. A29 adverse REV1 and corrected REV2 approval preserved separately.')
l['completed_counts']['informed-b']=31;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b'])
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({"completion":e,"freeze":f,"counts":l['completed_counts'],"verified_files":len(files)},ensure_ascii=False,indent=2))
