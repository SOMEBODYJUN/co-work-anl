"""Freeze the actual A34 return, preserving its author and every raw journal byte."""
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
 assert c.returncode==0,(args,c.stderr.decode())
 return json.loads(c.stdout)
receipt=W/'informed-a/round034_journal_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_crossed_pinch_cartier_and_two_period_audit_r34'
j=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,b in [('incoming',j[:n]),('single_append',j[n:]),('outgoing',j)]:
 assert len(b)==d[key]['bytes'] and sha(b)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['fixed_inputs']]
for f in files:
 b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['raw_sha256'],f
checker=W/'informed-a/crossed_cartier_characters_r34.py'
out=W/'records/crossed_cartier_characters_r34_root_output.json'
err=W/'records/crossed_cartier_characters_r34_root_stderr.txt'
assert not out.exists() and not err.exists()
c=subprocess.run([sys.executable,'-B',str(checker)],cwd=R,capture_output=True)
out.write_bytes(c.stdout);err.write_bytes(c.stderr)
assert c.returncode==0 and c.stderr==b'' and c.stdout==(W/'informed-a/crossed_cartier_characters_r34.json').read_bytes()
v=W/'records/informed_a_round034_completion_verification.json'
dump(v,{'files':files,'journal_receipt':ref(receipt),'incoming':d['incoming'],'single_append':d['single_append'],'outgoing':d['outgoing'],'root_replay':{'script':ref(checker),'stdout':ref(out),'stderr':ref(err),'exit_code':0,'byte_exact':True},'read_scope':'Full receipt, full new checker, source opening and complete next third-order Cartier/compact task read. Separate B33 full bearing already read, replayed and bound. Intake of new mathematics is not a full bearing.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-a','--note',d['round_receipt']['path'],'--next','Freeze exact crossed-pinch first and second Cartier neighbourhoods and compact cover exclusions, then continue its actual third overlap defect and dependence on all lower-order choices, with the strict Calabi-Yau compact interface separate.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_a_round034_completion_event')
oldp=W/'records/artifact_fourfold_mixed_conductor_discriminant_original_cubic_v1.json';old=json.loads(oldp.read_text())
oldf=json.loads((W/'records/fourfold_mixed_conductor_discriminant_original_cubic_v1_freeze_receipt.json').read_text())
refs=list(old['evidence_refs'])
for p in [oldp,old['note_ref']['path'],oldf['path'],receipt,v,out,err,*[f['path'] for f in files]]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-CROSSED-PINCH-CARTIER-NEIGHBOURHOODS-AND-HOLONOMY-V1'
record={'artifact_id':artifact,'line':'informed-a','state':'candidate','kind':'Actual crossed-pinch first and second Cartier neighbourhoods and restrictions on every original compact cover type','statement':'On the exact projective crossed cubic ordinary-double pinch T0 constructed from w^3=(z^2-1)/z, its specified free elliptic translations, ordering, evaluated ruled normalization and three actual conductor-centre blowups, the unit first Cartier differential d2(1) for conormal omega_T0^-1 vanishes. A degree-six etale elliptic base change gives the actual product with two blown-up ruled surfaces glued by the distinct ordering involution. Their normal product is identified by dz/z with its true branch-exchange sign. The explicit conormal algebra and transition ratios give T[1], and the invariant tangent and conductor-ideal obstruction vanishings extend the same choice to T[2], locally f^3=0. The next invariant obstruction group has dimension2 or3; its actual third overlap class and its variation under lower choices remain open. Independently, any projective terminal Q-factorial Cartier-rank-two fourfold X with K_X linearly trivial, this actual nef Cartier prime T of numerical dimension2 and the original smooth transverse centre cannot have positive augmented irregularity, a K3-times-K3 cover or an irreducible-symplectic fourfold cover. The remaining quasi-etale type is a strict Calabi-Yau fourfold; no such compact realization, all-order formal system or algebraization is constructed. This author candidate awaits complete different-author mathematical bearing. Unrestricted ordinary effective absolute/relative A/B for actual faithful real-labelled groups, both unmarked C and original formulation bridges remain OPEN.','note_ref':ref(W/'informed-a/crossed_pinch_cartier_neighbourhoods_and_holonomy_r34.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_crossed_pinch_cartier_neighbourhoods_holonomy_v1.json';dump(p,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'crossed_pinch_cartier_neighbourhoods_holonomy_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'crossed_pinch_cartier_neighbourhoods_holonomy_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='informed-a' and x['round']==34);assert a['status']=='working'
a.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate exact crossed d2(1)=0, actual first/second Cartier neighbourhoods, and compact cover-type exclusions. Third overlap class, all lower-choice dependence and strict Calabi-Yau realization remain open. Full new bearing pending; B33 full bearing separately bound.')
l['completed_counts']['informed-a']=34;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
