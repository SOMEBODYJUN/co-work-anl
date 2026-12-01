"""Record and pin only completed work for the ordinary 109-return checkpoint."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129';RUN='ultimate-boss1-20261129'
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(p,d):
 assert not p.exists(),p
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
lp=W/'main/execution_ledger.json';l=json.loads(lp.read_text())
assert l['completed_counts']=={'independent':38,'informed-a':35,'informed-b':36,'total':109}
reg=json.loads((W/'records/reviewed_r34_r38_four_publications_registration.json').read_text())
assert reg['registry_after']['sha256']==sha((R/'research/registry.json').read_bytes())
plans=[x['promote']['path'] for x in reg['packages']];assert len(plans)==4
note=W/'main/round036_109_completed_four_publications_checkpoint.md'
l['latest_main_note']=str(note.relative_to(R))
l['latest_local_publications']['r36_four_awaiting_editor']['status']='comparison-approved-and-normal-registration-complete'
lp.write_text(json.dumps(l,ensure_ascii=False,indent=2)+'\n')
p=R/'archives/morrison-kawamata-cone/workspaces/Boss1/README.md';s=p.read_text();old='## 当前最新断点（108 次实际返回）';assert old in s
new='''## 当前最新断点（109 次实际返回）

独立38轮、informed-a35轮、informed-b36轮实际返回，完整 MKC-ULTIMATE 仍 **OPEN**。I37／I38／A34／B34 四份完整出版稿已经准确异作者比对并正常登记，477项有序引用、173358字节完整源和32项新归属全部保留；check/build=3995对象、2817边、零pending。B36新互补核98靶与同椭圆E^4后继已按原作者冻结，待完整承重。见[本批准确范围与提交断点](../../../../research/workspaces/ultimate-boss1-20261129/main/round036_109_completed_four_publications_checkpoint.md)。

新的I39／A36／B37以gpt-6.2-astra/max/fork-none继续原始数学；A36全文复核B35，B37全文复核A35。独立线只接自身史和原题。最后已核实推送仍为 `fe15f1fca617b323a5acb44fda67faae16838d57`，本批实际推送待回执。以下保留前次断点。

## 历史断点（108 次实际返回）'''
p.write_text(s.replace(old,new,1))
with (W/'main/journal.md').open('a') as f:
 f.write('\n## 109 actual returns and four normal publication registrations\n\nB36 completed5c99a5acbdc64a79bb7c3596ce317e99, exact freeze1bb7f23475e4dc0ceaa60a76a24f7d61e9d206ef5d47f70a7c5f302124323cee. Count38/35/36=109. Fresh B37 launch0c4aa9f21a574283bc02c2beec524966 continues same-E ranks2/3 and separately fully bears A35. Four I37/I38/A34/B34 exact comparisons were read/replayed by Main and normally promoted/registered; check/build3995objects2817edges0pending10oldunregistered. Snapshot includes only completed sources and immutable comparisons, no unfinished current proof. I39 journal append temporarily held during submission, then release; B36 append was already completed and is included. Complete details and next work: main/round036_109_completed_four_publications_checkpoint.md. Parent OPEN; publication/review count0.\n')
o=W/'records/main_round036_109_checkpoint_event.json';e=W/'records/main_round036_109_checkpoint_event_stderr.txt';assert not o.exists() and not e.exists()
c=subprocess.run([sys.executable,'work.py','research','studio','line',RUN,'--line','main','--note',str(note.relative_to(R)),'--next','Submit the four reviewed complete publications and109 actual returns, verify exact remote and archived sources, release I39 journal append, then continue I39/A36/B37 and their next original tasks.','--agent-id','/root','--session-tag','boss1-resume-20261130-current','--state','working'],cwd=R,capture_output=True)
o.write_bytes(c.stdout);e.write_bytes(c.stderr);assert c.returncode==0,c.stderr.decode()
# Keep only immutable completed line files, plus their live dispatch instructions.
line_files={
 'independent':{'journal.md','round038.md','round038_offsets.py','round038_receipt.json','round039_dispatch.md'},
 'informed-a':{'journal.md','round035.md','round035_journal_receipt.json','round036_dispatch.md',
  'crossed_quartic_ambient_and_third_cartier_defect_r35.md','crossed_quartic_chart_and_residue_checks_r35.py','crossed_quartic_chart_and_residue_checks_r35.json',
  'review_four_complete_publications_r36.md','four_publication_comparison_r36.py','four_publication_comparison_r36.json',
  *[f'publication_comparison_{x}_r36.json' for x in ['i37','i38','a34','b34']]},
 'informed-b':{'journal.md','round035.md','round035_journal_receipt.json','round036.md','round036_journal_receipt.json','round036_dispatch.md','round037_dispatch.md',
  'doubly_sheared_original_targets_and_finite_tails_r35.md','doubly_sheared_period_targets_r35.py','doubly_sheared_period_targets_r35.json',
  'complementary_kernel_original_targets_and_character_fields_r36.md','complementary_kernel_period_targets_r36.py','complementary_kernel_period_targets_r36.json',
  'review_crossed_cartier_neighbourhoods_holonomy_r36.md','review_crossed_cartier_neighbourhoods_holonomy_r36.json','crossed_cartier_hyperelliptic_bearing_r36.py','crossed_cartier_hyperelliptic_bearing_r36.json'}
}
base=f'research/workspaces/{RUN}/';runbase=f'research/runs/{RUN}/'
excluded_exact={base+'independent/round028.md',runbase+'notes/da03f0eaf5ff4669ba950be365d4e88e.md',
 runbase+'studio/artifact-notes/5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d.md',
 base+'records/round035_105_completed_checkpoint_receipt.json',base+'records/round035_105_completed_checkpoint_stderr.txt'}
canonical={x['canonical_ref']['path'] for x in json.loads((W/'records/reviewed_r34_r38_publications_freezes.json').read_text())['packages']}
edges={x['edge'] for x in json.loads((W/'records/reviewed_r34_r38_publications_freezes.json').read_text())['packages']}
status=subprocess.check_output(['git','status','--porcelain=v1','-z','--untracked-files=all'],cwd=R).split(b'\0')
files=[];excluded=[]
for item in status:
 if not item:continue
 kind=item[:2].decode();path=item[3:].decode();assert not any(x in kind for x in ['R','C','D']),item
 if path in excluded_exact:excluded.append(path);continue
 line=next((k for k in line_files if path.startswith(base+k+'/')),None)
 if line:
  if path[len(base+line+'/'):] not in line_files[line]:
   assert kind=='??',('Unexpected mutation of completed source',path)
   excluded.append(path);continue
 elif not (path in canonical|edges|{'research/registry.json','archives/morrison-kawamata-cone/workspaces/Boss1/README.md'} or
           path.startswith(runbase) or any(path.startswith(base+k+'/') for k in ['main','records','backflow'])):
  raise AssertionError(('Unexpected changed path',kind,path))
 data=(R/path).read_bytes();files.append({'path':path,'bytes':len(data),'sha256':sha(data)})
files.sort(key=lambda x:x['path'])
assert not set(excluded_exact)&{x['path'] for x in files}
for line,n,h in [('independent',103435,'4100d181e150de2e4b4934b1a83a242873895d8cac23056e98daaa3a201c5053'),('informed-a',93356,'5550b317aefcd1711de9c64304386567ad052a3223035556a82a62e885a843c7'),('informed-b',109702,'f08fead3a6032b5c1f3a3c8240be8c32a33aec2a3065b7dba9485d06ad52bff3')]:
 b=(W/line/'journal.md').read_bytes();assert len(b)==n and sha(b)==h,line
manifest=W/'records/round036_109_completed_checkpoint_paths.json'
dump(manifest,{'completed_counts':l['completed_counts'],'base_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),'publication_plans':plans,'files':files,'excluded_active_and_exact_raw_paths':sorted(excluded),'raw_source_archive':'research/workspaces/ultimate-boss1-20261129/records/round028_frozen_trailing_newline_exact_sources.tar.gz','parent_status':'OPEN','rounds_added_by_checkpoint':0})
print(json.dumps({'manifest_paths':len(files)+1,'review_plans':len(plans),'excluded':sorted(excluded),'event':json.loads(c.stdout)},ensure_ascii=False,indent=2))
