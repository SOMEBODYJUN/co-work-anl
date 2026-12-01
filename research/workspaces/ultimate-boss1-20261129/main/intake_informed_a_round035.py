"""Freeze one original A35 return; its new mathematics awaits full bearing."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129';RUN='ultimate-boss1-20261129'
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
receipt=W/'informed-a/round035_journal_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_third_cartier_overlap_and_joint_theta_audit_r35'
j=(R/d['journal_path']).read_bytes();n=d['incoming']['bytes']
for key,b in [('incoming',j[:n]),('single_append',j[n:]),('outgoing',j)]:
 assert len(b)==d[key]['bytes'] and sha(b)==d[key]['raw_sha256'],key
files=[d['round_receipt'],*d['own_mathematics_and_replays'],*d['fixed_inputs']]
for f in files:
 b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['raw_sha256'],f
for frozen in d['frozen_input_manifests']:
 for f in [frozen['manifest'],*frozen['ordered_input_references']]:
  b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['raw_sha256'],f
out=W/'records/crossed_quartic_chart_and_residue_checks_r35_root_output.json';err=W/'records/crossed_quartic_chart_and_residue_checks_r35_root_stderr.txt'
assert err.read_bytes()==b'' and out.read_bytes()==(W/'informed-a/crossed_quartic_chart_and_residue_checks_r35.json').read_bytes()
v=W/'records/informed_a_round035_completion_verification.json'
dump(v,{'machine_receipt':ref(receipt),'files':files,'journal_incoming':d['incoming'],'journal_append':d['single_append'],'journal_outgoing':d['outgoing'],'frozen_input_counts':[len(x['ordered_input_references']) for x in d['frozen_input_manifests']],'root_replay':{'checker':ref(W/'informed-a/crossed_quartic_chart_and_residue_checks_r35.py'),'stdout':ref(out),'stderr':ref(err),'exit_code':0,'byte_exact':True},'read_scope':'Complete round receipt and new checker, exact machine inventory, full compact section7 and exact successor section8 read. All fixed inputs and both ordered manifests verified. Fujino original Theorem1.1 and Corollary2.6 opened by Main and hypotheses checked. This intake is not a complete bearing of the new proof. Separate B34 bearing already read, replayed and bound.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','informed-a','--note',d['round_receipt']['path'],'--next','Freeze exact crossed quartic ambient, complete third Cartier obstruction and conditional abelian-surface fibration. Continue the nonreference opposite ramification jets at fourth order with all third-choice dependence, and the original compact existence constraints.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'informed_a_round035_completion_event')
oldp=W/'records/artifact_crossed_pinch_cartier_neighbourhoods_holonomy_v1.json';old=json.loads(oldp.read_text());oldf=json.loads((W/'records/crossed_pinch_cartier_neighbourhoods_holonomy_v1_freeze_receipt.json').read_text());review=json.loads((W/'records/crossed_cartier_neighbourhoods_holonomy_r36_review_receipt.json').read_text())
refs=list(old['evidence_refs'])
for p in [oldp,old['note_ref']['path'],oldf['path'],review['path'],W/'informed-b/review_crossed_cartier_neighbourhoods_holonomy_r36.md',receipt,v,out,err,*[x['path'] for x in files]]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-CROSSED-QUARTIC-AMBIENT-THIRD-CARTIER-DEFECT-AND-ABELIAN-FIBRATION-V1'
record={'artifact_id':artifact,'line':'informed-a','state':'candidate','kind':'Original crossed quartic ambient, all lower-choice third Cartier defects and conditional compact abelian-surface contraction','statement':'For the exact projective crossed cubic ordinary-double pinch from w^3=z-1/z with its actual elliptic translations, distinct orderings, evaluated ruled normalization, marked blowups and dz/z conormal unit, an explicit algebraic quartic and its full local resolutions realize every marked first Cartier neighbourhood. The first choices form an affine line; each has an algebraic reference compatible in all orders. The ordered ambient is smooth algebraic and its free elliptic descent is an algebraic space; all finite Cartier neighbourhoods descend as schemes. For each first choice the marked second differences form an affine six-space. The actual third obstruction has three coordinates; its tangent quintic and one conductor cubic vanish for all such differences, while the other is the stated normal-product residue variation of rank one. Exactly an affine five-plane of second choices extends to third order, and the single-centre motion has coordinates(27,0,0) in the exact source normalization. Kunneth proves these are all original first and second choices and detects the nonzero third defect after descent. Separately, any actual projective terminal Q-factorial Cartier-rank-two compact fourfold X with K_X linearly trivial, this nef Cartier prime T of numerical dimension2 and the original smooth double centre has q(X)=0 and strict Calabi-Yau covering type from the preceding source; its original cubic and quartic sections lift globally, force kappa(T)=nu(T)=2 and hence make the actual T semiample. Its connected surface contraction has Picard-rank-one base and smooth abelian-surface general fibre, by the original transverse flat-family multiplicity and Euler calculation. This does not construct a compact model. The explicitly chosen opposite ramification jets have zero third defect and an unpaid fourth overlap against the quartic1 and sextic1-z^4, including all third-choice dependence. Compact abelian-fibration existence, other conductor configurations and complete unrestricted MKC-ULTIMATE A/B/C and representation bridges remain OPEN. Full different-author bearing of this new source is pending.','note_ref':ref(W/'informed-a/crossed_quartic_ambient_and_third_cartier_defect_r35.md'),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_crossed_quartic_ambient_third_cartier_abelian_fibration_v1.json';dump(p,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'crossed_quartic_ambient_third_cartier_abelian_fibration_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'crossed_quartic_ambient_third_cartier_abelian_fibration_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='informed-a' and x['round']==35);assert a['status']=='working'
a.update(status='returned',result=d['round_receipt']['path'],result_sha256=d['round_receipt']['raw_sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate exact algebraic crossed quartic, all first and second choices, rank-one third obstruction with five-plane of compatible second choices, reference all-order towers, and conditional original compact semiample abelian-surface fibration. Full new bearing pending; fourth nonreference choices and compact existence remain open. B34 separate full bearing already bound.')
l['completed_counts']['informed-a']=35;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
