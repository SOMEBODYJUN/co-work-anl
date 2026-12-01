"""Preserve and freeze the isolated I37 return; full mathematical bearing is pending."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4];W=R/'research/workspaces/ultimate-boss1-20261129'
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
 o.write_bytes(c.stdout);e.write_bytes(c.stderr);assert c.returncode==0,c.stderr.decode()
 return json.loads(c.stdout)
receipt=W/'independent/round037_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_independent_moving_cusp_r37'
for f in [*d['original_inputs'],*d['own_inputs']]:
 b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['sha256'],f
for key in ['commission','dispatch','source','checker']:
 f=d[key];b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['sha256'],key
jd=d['journal'];j=(R/jd['path']).read_bytes();n=jd['incoming']['bytes']
for key,b in [('incoming',j[:n]),('append',j[n:]),('outgoing',j)]:
 assert len(b)==jd[key]['bytes'] and sha(b)==jd[key]['sha256'],key
out=W/'records/independent_round037_checker_output.txt';err=W/'records/independent_round037_checker_stderr.txt'
assert out.stat().st_size>0 and err.read_bytes()==b''
v=W/'records/independent_round037_completion_verification.json'
dump(v,{'machine_receipt':ref(receipt),'source':d['source'],'checker':d['checker'],'commission':d['commission'],'dispatch':d['dispatch'],'journal':jd,'root_replay':{'exit_code':0,'stdout':ref(out),'stderr':ref(err)},'read_scope':'Full checker and machine receipt, source opening and complete next first-order-system/triple-point section read. Intake is not independent full bearing.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','independent','--note',d['source']['path'],'--next','Freeze original moving-cusp all32-coefficient exclusion, then continue only own section7 with G1=2Ws, the fixed UV^2 term and the actual triple-point stationary value.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'independent_round037_completion_event')
oldp=W/'records/artifact_k3_stationary_quartic_moving_cusp_obstructions_v1.json';old=json.loads(oldp.read_text());oldf=json.loads((W/'records/k3_stationary_quartic_moving_cusp_obstructions_v1_freeze_receipt.json').read_text());refs=list(old['evidence_refs'])
for p in [oldp,old['note_ref']['path'],oldf['path'],receipt,v,out,err,d['checker']['path'],d['commission']['path'],d['dispatch']['path']]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-K3-MOVING-CUSP-ALL-COEFFICIENTS-AND-FIRST-JET-TRIPLE-POINT-V1'
record={'artifact_id':artifact,'line':'independent','state':'candidate','kind':'Original moving-cusp all-coefficient exclusion, sharp stationary order eight and an actual first-jet triple-point successor','statement':'On the original conditional rank-two Chern-null square-ten K3 pencil interface, with fixed split V5 hull, original primitive cubic parameter, smooth geometric generic fibre and original trace volume, retain W=s+h and M=b+27x/2-243f/2+729h/8 with G1=0. On the commissioned26-space the original moving flags have stationary order at most8 because of the fixed1458 final transverse square. A primitive cubic with projective smooth-fibre certificate modulo13 attains8 and has a nonsplit reduced lift of volume order2. A finite original-field lift rule excludes every deeper reduced zero in the preceding chart. Restoring all32 original G2,G3 coefficients and the whole one-parameter translated cusp family, including its zero-curvature member, still excludes every reduced order-zero prime; no required7/22 section lattice is reached. Three projective smooth-fibre certificates support the actual original examples. The explicitly changed first jet G1=2Ws yields the fixed cubic term minus3888 U V^2 in a quartic residual, and an actual primitive smooth-generic member has a triple point with next stationary coefficient minus1/4. Classification of all such triple offsets, original competitors and any required section lattices is the next open obligation, not a completed compact realization. This candidate awaits complete different-author bearing. Unrestricted ordinary effective absolute/relative A/B for actual faithful real-labelled groups, both unmarked C and formulation bridges remain OPEN.','note_ref':ref(d['source']['path']),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_k3_moving_cusp_all_coefficients_first_jet_triple_point_v1.json';dump(p,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'k3_moving_cusp_all_coefficients_first_jet_triple_point_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'k3_moving_cusp_all_coefficients_first_jet_triple_point_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='independent' and x['round']==37);assert a['status']=='working'
a.update(status='returned',result=d['source']['path'],result_sha256=d['source']['sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate all32 moving-cusp and translated-family reduced-zero exclusion, sharp attained stationary order8. Own next G1=2Ws original triple offsets, fields and lattices remain open. Full new bearing pending.')
l['completed_counts']['independent']=37;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
