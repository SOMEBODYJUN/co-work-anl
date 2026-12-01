"""Preserve and freeze the isolated I38 original return; no full bearing yet."""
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
receipt=W/'independent/round038_receipt.json';d=json.loads(receipt.read_text())
assert d['author']=='/root/mkc_independent_first_jet_triple_offsets_r38'
for f in [*d['original_inputs'],*d['own_inputs'],d['launch_record']]:
 b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['sha256'],f
for key in ['commission','dispatch','source','checker']:
 f=d[key];b=(R/f['path']).read_bytes();assert len(b)==f['bytes'] and sha(b)==f['sha256'],key
jd=d['journal'];j=(R/jd['path']).read_bytes();n=jd['incoming']['bytes']
for key,b in [('incoming',j[:n]),('append',j[n:]),('outgoing',j)]:
 assert len(b)==jd[key]['bytes'] and sha(b)==jd[key]['sha256'],key
out=W/'records/independent_round038_checker_output.txt';err=W/'records/independent_round038_checker_stderr.txt'
assert out.stat().st_size>0 and err.read_bytes()==b''
v=W/'records/independent_round038_completion_verification.json'
dump(v,{'machine_receipt':ref(receipt),'source':d['source'],'checker':d['checker'],'commission':d['commission'],'dispatch':d['dispatch'],'journal':jd,'root_replay':{'exit_code':0,'stdout':ref(out),'stderr':ref(err)},'read_scope':'Full checker and machine receipt, source opening and entire exceptional two-parameter continuation section6 and evidence section7 read. Intake is not full independent mathematical bearing.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','independent','--note',d['source']['path'],'--next','Freeze original first-jet all32-coefficient triple-offset exclusion, then continue own section6 exceptional c=-27/8,gamma=-1/3, simultaneous axis identities and true next quadratic at multiple roots.','--agent-id',d['author'],'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'independent_round038_completion_event')
oldp=W/'records/artifact_k3_moving_cusp_all_coefficients_first_jet_triple_point_v1.json';old=json.loads(oldp.read_text());oldf=json.loads((W/'records/k3_moving_cusp_all_coefficients_first_jet_triple_point_v1_freeze_receipt.json').read_text());refs=list(old['evidence_refs'])
for p in [oldp,old['note_ref']['path'],oldf['path'],receipt,v,out,err,d['checker']['path'],d['commission']['path'],d['dispatch']['path']]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-K3-FIRST-JET-TRIPLE-OFFSETS-AND-EXCEPTIONAL-DOUBLE-AXIS-V1'
record={'artifact_id':artifact,'line':'independent','state':'candidate','kind':'Original first-jet triple-offset all-coefficient exclusion and exceptional two-parameter fourth-power successor','statement':'On the original conditional smooth rank-two Chern-null square-ten K3 pencil interface with fixed split V5 hull, original primitive cubic parameter, trace volume and smooth integral geometric generic fibre, fix W=s+h,c=27/8,M_c and G1=2Ws, with all13+19 original G2,G3 coefficients. The weight-five residual has eight independent variable coefficients and, at its possible triple point, the next true stationary value ranges over all complex numbers while that residual is fixed. The complete original reduced-centre and plane-contact argument excludes every reduced volume-zero prime of this commissioned family. Three primitive smooth-generic examples realize first simultaneous point-chart orders6,7,8 with positive volume orders2,4,1, and the last order is sharp. Unequal moving flags and their original lifts retain the exact conditions; the displayed last-row interpolation is persistently singular and is not promoted to an admissible pencil. In the original two-parameter family varying c and G1=2gamma Ws, the exclusion covers every pair except the exceptional(-27/8,-1/3), with the previously treated(0,0) retained. At the exceptional pair an actual primitive smooth-generic member has fourth-power residual64(V+9/4)^4, an identically zero axis cubic and transverse slope, then I(U)=243(U-1)^3(U+2)(3U^2-2); its next actual quadratic has two simple roots and still gives no reduced zero. Four complete projective smooth-fibre certificates support the examples. General simultaneous exceptional identities, higher cuts at vanishing quadratics, other first-order quadrics/normals/hulls, original competitors and any surviving full7/22 lattices, and compact realization remain unpaid. This candidate awaits full different-author bearing. Unrestricted ordinary effective absolute/relative A/B for actual faithful real-labelled groups, both unmarked C and formulation bridges remain OPEN.','note_ref':ref(d['source']['path']),'evidence_refs':refs,'authors':[d['author']],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_k3_first_jet_triple_offsets_exceptional_double_axis_v1.json';dump(p,record)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'k3_first_jet_triple_offsets_exceptional_double_axis_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'k3_first_jet_triple_offsets_exceptional_double_axis_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='independent' and x['round']==38);assert a['status']=='working'
a.update(status='returned',result=d['source']['path'],result_sha256=d['source']['sha256'],completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate original G1=2Ws all32-coefficient reduced-zero exclusion, sharp simultaneous order8 and all-depth plane contact bound. Own exceptional two-parameter fourth-power/zero-axis triple stratum remains open. Full new bearing pending.')
l['completed_counts']['independent']=38;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
