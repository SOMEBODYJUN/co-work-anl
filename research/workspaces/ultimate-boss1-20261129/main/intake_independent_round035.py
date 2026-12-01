"""Preserve and freeze the real isolated round 035; no mathematical approval."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129'
RUN='ultimate-boss1-20261129'
AUTHOR='/root/mkc_independent_changed_central_hyperplane_r35'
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
source=W/'independent/round035.md';checker=W/'independent/round035_stationary.py'
assert len(source.read_bytes())==35204 and sha(source.read_bytes())=='05a0964da2385b079e5efa46a1c32fd82d39729b6f676e14c700705859ce1cde'
assert len(checker.read_bytes())==12827 and sha(checker.read_bytes())=='e9ea955829984364a5819ae7cd644ff9e9dad947713e25355e4202d6a8d8f282'
j=(W/'independent/journal.md').read_bytes();n=91666
expected=[(n,'3a61dfffc9bd96509d7aa5d660e7d8dafe2cead01c115764844ab4c6e0236ad3'),(3103,'1136b4a72390c95997a554bd62d9440befa7aeb9be5bb3f328bc8f66df3c14c1'),(94769,'76e94ad93d536d0ccf4afb9ecf625c435bf8edb1ec8caa110a5776335ab06055')]
for b,(sz,h) in zip([j[:n],j[n:],j],expected):assert len(b)==sz and sha(b)==h
out=W/'records/independent_round035_checker_output.txt';err=W/'records/independent_round035_checker_stderr.txt'
assert out.stat().st_size>0 and err.read_bytes()==b''
assert 'changed M=h+a at p: original t^6 and t^7 columns, fixed t^8 quartic' in out.read_text()
v=W/'records/independent_round035_completion_verification.json'
dump(v,{'source':ref(source),'checker':ref(checker),'incoming':{'bytes':expected[0][0],'raw_sha256':expected[0][1]},'single_append':{'bytes':expected[1][0],'raw_sha256':expected[1][1]},'outgoing':{'bytes':expected[2][0],'raw_sha256':expected[2][1]},'root_replay':{'exit_code':0,'stdout':ref(out),'stderr':ref(err)},'read_scope':'Full checker, source opening, complete next section and evidence, and the full original-lattice/restored-coefficient sections read. This is candidate intake; complete different-author mathematical bearing remains pending.','counted_dispatches':1,'parent_status':'OPEN'})
e=cmd(['research','studio','line',RUN,'--line','independent','--note',str(source.relative_to(R)),'--next','Freeze the returned full W=s+h,M=h all-coefficient exclusion, then continue solely from own section7 to M=a+h, its exact29-parameter stationary quartic and exterior u=6 centres.','--agent-id',AUTHOR,'--session-tag','boss1-resume-20261130-current','--state','candidate','--model','gpt-6.2-astra','--reasoning-effort','max','--fork-turns','none'],'independent_round035_completion_event')
oldp=W/'records/artifact_k3_second_x5_lattices_central_hyperplane_exclusion_v1.json';old=json.loads(oldp.read_text());refs=list(old['evidence_refs'])
oldf=json.loads((W/'records/k3_second_x5_lattices_central_hyperplane_exclusion_v1_freeze_receipt.json').read_text())
for p in [oldp,old['note_ref']['path'],oldf['path'],checker,W/'main/independent_round035_task.md',W/'independent/round035_dispatch.md',out,err,v]:
 r=ref(p)
 if r not in refs:refs.append(r)
artifact='MKC-K3-CHANGED-CENTRAL-HYPERPLANE-STATIONARY-LATTICES-V1'
d={'artifact_id':artifact,'line':'independent','state':'candidate','kind':'Original changed central hyperplane, uniform stationary residue bound and complete nonsplit/split original section lattices','statement':'In the exact original rank-two Chern-null threefold conditional square-ten K3-pencil interface on the fixed smooth split V5 hull, retain the primitive cubic parameter, original point, all38 jet-kernel coefficients, actual smooth geometric generic fibre, original function field and required unique reduced trace-zero prime. For W=s+h and M=h, every original reduced zero prime dominates the central hyperplane. If the first exterior coefficient is nonzero there is no such prime; after its identical cancellation the nonsquare discriminant has one prime with full original lattice lengths1/6, and the square discriminant has two distinct primes, each with lengths2/13. Uniform stationary volume estimates exclude all finite and infinite line centres and all other competitors, including restored coefficients; none of these lattices satisfies a common integral lift(7(n-1),44n-25). The split-branch proof uses the original quadratic relation and its unique simple-pole overlap, proving saturation under all base-series cancellations. Three actual rational primitive cubic pencils have smooth geometric generic K3 fibres with stated finite-field Jacobian certificates; no compact original threefold is constructed. A separate new M=a+h family leaves an exact29-parameter stratum at p with a fixed degree-four stationary leading part and a further exterior u=6 condition. Its complete stationary quartic, original lifts, competitors, lattice and contact obligations remain open. Complete different-author bearing of the new exclusion is pending. All other original presentations, unrestricted ordinary absolute/relative A/B, both unmarked C and formulation bridges remain OPEN.','note_ref':ref(source),'evidence_refs':refs,'authors':[AUTHOR],'applications':[],'unpaid_obligation_ids':[],'publication_refs':[]}
p=W/'records/artifact_k3_changed_central_hyperplane_stationary_lattices_v1.json';dump(p,d)
cmd(['research','studio','artifact',RUN,'--record-file',str(p.relative_to(R))],'k3_changed_central_hyperplane_stationary_lattices_v1_artifact_receipt')
f=cmd(['research','studio','freeze',RUN,'--artifact',artifact,'--freeze-id',artifact+'-REV1'],'k3_changed_central_hyperplane_stationary_lattices_v1_freeze_receipt')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text());a=next(x for x in l['launches'] if x['line']=='independent' and x['round']==35);assert a['status']=='working'
a.update(status='returned',result=str(source.relative_to(R)),result_sha256=sha(source.read_bytes()),completion_event=e['event_id'],new_freeze_revision_pin=f['revision_pin'],mathematical_status='Candidate all38 W=s+h,M=h reduced-zero classification and saturated1/6 or2/13 lattices. Own next29-parameter M=a+h stationary quartic and exterior u=6 remain open. Full bearing pending.')
l['completed_counts']['independent']=35;l['completed_counts']['total']=sum(l['completed_counts'][k] for k in ['independent','informed-a','informed-b']);lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'completion':e,'freeze':f,'counts':l['completed_counts']},ensure_ascii=False,indent=2))
