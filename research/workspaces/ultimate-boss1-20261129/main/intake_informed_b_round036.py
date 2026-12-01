"""Freeze original B36 under its sole author; the full new bearing is unpaid."""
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
receipt=W/'informed-b/round036_journal_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_complementary_kernel_targets_and_crossed_cartier_audit_r36'
j=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,b in [('incoming',j[:n]),('single_append',j[n:]),('outgoing',j)]:
 assert len(b)==d[key]['bytes'] and sha(b)==d[key]['raw_sha256'],key
files=[*d['exact_inputs'],d['round_receipt'],*d['own_mathematics_and_replays'],*d['separate_full_bearing_review'],d['A34_bound']]
for f in files:
 b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['raw_sha256'],f
out=W/'records/complementary_kernel_period_targets_r36_root_output.json';err=W/'records/complementary_kernel_period_targets_r36_root_stderr.txt'
assert err.read_bytes()==b'' and out.read_bytes()==(W/'informed-b/complementary_kernel_period_targets_r36.json').read_bytes()
v=W/'records/informed_b_round036_completion_verification.json'
dump(v,{'machine_receipt':ref(receipt),'files':files,'journal_incoming':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'root_replay':{'checker':ref(W/'informed-b/complementary_kernel_period_targets_r36.py'),'stdout':ref(out),'stderr':ref(err),'exit_code':0,'byte_exact':True},'read_scope':'Complete original checker, round and machine receipts, source opening and complete original repeated-elliptic successor section8 read. Every fixed input and journal segment verified. New-mathematics intake is not full different-author bearing. A34 full report already read, independently replayed and bound.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-b','--note',d['round_receipt']['path'],'--next','Freeze exact complementary-kernel original98 targets/all fixed bases. Continue same-E fourfold multiplicity lattice, retained ranks2/3, fractional true periods and connected fields, actual fixed-base diagrams and genuine mixed all-power twists.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_b_round036_completion_event')
oldp=W/'records/artifact_doubly_sheared_targets_finite_tails_uniform_family_v1.json';old=json.loads(oldp.read_text());oldf=json.loads((W/'records/doubly_sheared_targets_finite_tails_uniform_family_v1_freeze_receipt.json').read_text());refs=list(old['evidence_refs'])
for p in [oldp,old['note_ref']['path'],oldf['path'],receipt,v,out,err,*[x['path'] for x in files]]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-COMPLEMENTARY-KERNEL-TARGETS-AND-REPEATED-ELLIPTIC-FIELDS-V1'
record={'artifact_id':artifact,'line':'informed-b','state':'candidate','kind':'Actual complementary projected kernels, all original target fields and fixed bases, and the repeated-elliptic successor','statement':'For the exact invariant degree-two smooth scroll fourfold U, involution j and two actual prime divisors with fixed real coefficients lambda,1-lambda for every0<lambda<1, take the original free T=F2^2 quotient with nonisogenous End=Z elliptic squares and translation codes(h,Kh),(h,Jh), where K swaps the two coordinates, J(h1,h2)=(h2,0), and chi(h)=h1. The actual integral Cartier lattice has all six old entries even and4 dividing a1-c1+a2, index128. The full genuine graded algebra includes every character, both sign sectors and the exact descended-kernel twist order d*ord(kappa_d). All projected periods, original connected character fields and all possible rational old derivatives are tested in both directions. Exactly OO,CO,OC lose the character; CC retains the third quadratic subfield of the original product. The full actual source group is regular and its faithful numerical image is the product of principal level-two groups modulo signs. There are98 unmarked connected regular target varieties,25 in each nonpoint fourfold row and23 in the point row,3 weak targets and2 Q-factorial models. For every original normal quasi-projective fixed base and its particular finite Stein tail, the stated field diagram and exact relative counts apply; tails change allowable maps and fields but cause no further target mergers for this action. Ordinary absolute and relative effective domains include the complete rational-radical boundary and arbitrary real positive forms. Original degree-four DVR analysis and all individual residue signs are retained. Separately, identifying both elliptic factors with the same E and marked halves yields the precise mixed Sym4 Cartier lattice of index1024 and8 binary source residues; retained rank one has4 point and7 nonpoint targets with genuine derivatives1/2 and2. The full retained ranks2/3 classification, mixed all-power algebra and original fixed-tail counts remain open in that successor. This entire new source awaits full different-author mathematical bearing. Arbitrary-dimensional ordinary effective absolute/relative A/B for actual faithful real-labelled groups, both unmarked C and Stein/non-Q-factorial Cartier representation and all formulation bridges remain OPEN.','note_ref':ref(W/'informed-b/complementary_kernel_original_targets_and_character_fields_r36.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_complementary_kernel_targets_repeated_elliptic_fields_v1.json';dump(p,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'complementary_kernel_targets_repeated_elliptic_fields_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'complementary_kernel_targets_repeated_elliptic_fields_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='informed-b' and x['round']==36);assert a['status']=='working'
a.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate exact complementary K,J action index128, original98 targets, all actual fixed-base fields/domains and degree-four DVRs. Same-E successor mixed index1024,8 source residues and rank-one4/7 targets with actual fractional maps paid; full retained ranks2/3 and mixed tail refinement remain open. Full new bearing pending; exact A34 full bearing separately bound.')
l['completed_counts']['informed-b']=36;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
