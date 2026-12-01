"""Preserve and freeze the isolated I36 return; full mathematical bearing is pending."""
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
receipt=W/'independent/round036_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_independent_stationary_quartic_r36'
for key in ['commission','dispatch','source','checker']:
 f=d[key];b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['sha256'],key
jd=d['journal'];j=(R/jd['path']).read_bytes();n=jd['incoming']['bytes']
for key,b in [('incoming',j[:n]),('append',j[n:]),('outgoing',j)]:
 assert len(b)==jd[key]['bytes'] and sha(b)==jd[key]['sha256'],key
out=W/'records/independent_round036_checker_output.txt';err=W/'records/independent_round036_checker_stderr.txt'
assert out.stat().st_size==675 and err.read_bytes()==b''
v=W/'records/independent_round036_completion_verification.json'
dump(v,{'machine_receipt':ref(receipt),'source':d['source'],'checker':d['checker'],'commission':d['commission'],'dispatch':d['dispatch'],'journal':jd,'root_replay':{'exit_code':0,'stdout':ref(out),'stderr':ref(err)},'read_scope':'Full checker and machine receipt, source opening and complete next cusp section read. Intake is not independent full bearing.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','independent','--note',d['source']['path'],'--next','Freeze original W=s+h,M=a+h all38 exclusion, then continue only own section7 cusp26-space, moving velocities and stationary weights12/13 in the original field.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'independent_round036_completion_event')
oldp=W/'records/artifact_k3_changed_central_hyperplane_stationary_lattices_v1.json';old=json.loads(oldp.read_text());oldf=json.loads((W/'records/k3_changed_central_hyperplane_stationary_lattices_v1_freeze_receipt.json').read_text());refs=list(old['evidence_refs'])
for p in [oldp,old['note_ref']['path'],oldf['path'],receipt,v,out,err,d['checker']['path'],d['commission']['path'],d['dispatch']['path']]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-K3-STATIONARY-QUARTIC-AND-MOVING-CUSP-OBSTRUCTIONS-V1'
record={'artifact_id':artifact,'line':'independent','state':'candidate','kind':'Original seven-parameter stationary quartic, all-coefficient reduced-zero exclusion and exact moving cusp successor','statement':'On the original conditional rank-two Chern-null square-ten K3 pencil interface, with the fixed split V5 hull, primitive original cubic parameter, smooth geometric generic fibre and original trace volume, retain W=s+h and M=a+h. Every original reduced vertical prime over the distinguished value has positive original volume order, first on the commissioned29-space and then on all38 original jet coefficients. The exact seven-parameter stationary quartic, repeated components, singular offsets, original residue fields and ramification/volume orders, finite jet bound and exceptional exterior u=6 crossing are given; therefore no prime reaches the unchanged7/22 lattice test. Three rational primitive cubic examples have projective smooth-fibre certificates modulo13. On the new original cuspidal hyperplane M=b+(27/2)x-(243/2)f+(729/8)h, the fixed(1,2,3) cusp divisor has d<=6 for every smooth-generic member; the deeper23-space has a fixed singularity in every fibre. The adjacent26-space admits a genuine smooth-generic cubic with nonzero allowed moving velocity. Its successive moving stationary obstructions through weights12/13, all original competitors/lattices and compact realization remain open. The new exclusion awaits complete different-author bearing. Unrestricted ordinary effective absolute/relative A/B for the actual real-labelled groups, both unmarked C and formulation bridges remain OPEN.','note_ref':ref(d['source']['path']),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_k3_stationary_quartic_moving_cusp_obstructions_v1.json';dump(p,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'k3_stationary_quartic_moving_cusp_obstructions_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'k3_stationary_quartic_moving_cusp_obstructions_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='independent' and x['round']==36);assert a['status']=='working'
a.update(status='returned',result=d['source']['path'],result_sha256=d['source']['sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate all38 W=s+h,M=a+h reduced-zero exclusion and full stationary quartic. Own next26-space moving cusp weight12/13, lattices and competitors remain open. Full new bearing pending.')
l['completed_counts']['independent']=36;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
