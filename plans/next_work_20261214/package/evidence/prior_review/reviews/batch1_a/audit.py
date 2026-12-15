"""Read-only inspection of the 20261212 A artifacts. All results go to this script's folder."""
from pathlib import Path
import json,hashlib,collections,ast,csv,sys,subprocess,re,datetime,itertools
sys.dont_write_bytecode=True
from brief import A,M,ARMS
D=Path(__file__).resolve().parent
R=A.parents[2]
def j(p):return json.loads(p.read_text())
def jl(p):
 with p.open() as f:return [json.loads(s) for s in f if s.strip()]
def save(name,d): (D/name).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
articles=jl(R/'data/sources/articles.jsonl');comments=jl(R/'data/sources/comments.jsonl')
sources={s['source_id']:s for s in [*articles,*comments]}
threads=collections.defaultdict(list)
for c in comments:threads[c['thread_id']].append(c)
readall={}
for s in ['./REPORT.md','./RESUME.md','./README_TOOLS.md','protocol/*.md','analysis/DEV2_RESULTS_v5.md','analysis/EVALUATION_RULES.md','analysis/main_v8/*.md','analysis/dev1_eval_completion/RESULTS.md','analysis/dev2_eval_v5_group*/*.md','outputs/holdout_connections_v*/RESULTS.md','outputs/connections_follow_v5/README.md','analysis/main_v9/FINANCE_TERM_CHECK.md','analysis/main_v9/TEXT_OVERLAP.md','logs/holdout_connections_v9/README.md','tools/select_materials.py','logs/main_v5/compile_dev2.py','logs/main_v6/holdout_snapshot.py','logs/main_v7/verify_lineage.py','logs/main_v8/summarize_holdout.py','logs/main_v7/recovery.json','logs/main_v9/recovery.json','analysis/exposure_log.jsonl','outputs/main_connections/diary_connection.json','outputs/main_connections_v4/two_source_review.json','outputs/holdout_connections_v9/current.json']:
 for p in A.glob(s):readall[p]='全文核读'
for sid in ('XH-73E5D2F5F5','ZH-2864BF9523','ZH-2A2362F913','ZH-91A3B44E4F','ZH-8CF1AC61BC','ZH-DC46797FD0','XH-4C3C501884','ZH-E4E692B6F5','ZH-CA95434B15','ZH-43C5CFC49E','ZH-3F74B4A3BD','XH-CDDC89993D','ZH-647BA97D3D','XH-BEDDBBA115'):
 readall[A/f'inputs/{sid}.json']='正文与现存评论完整回读（不指逐字段核读元数据）'
for s in ('analysis/main_v7/*.md','analysis/main_v9/CHALLENGE.md','outputs/holdout_connections_v*/*.json','outputs/tool_user/vacancy.*.decisions.json','outputs/thread_retrieval/RESULTS.md','outputs/autonomous_connections_v3/questions.lock.json','outputs/autonomous_connections_v3/d.lock.json','outputs/autonomous_connections_v3/d2.lock.json','outputs/connection_continue/REPLAY.md','tools/phase_costs.py','analysis/dev1_eval_completion/*.py','logs/holdout_m2_v9/channel.py'):
 for p in A.glob(s):readall.setdefault(p,'定向查看内容')
for d in ('analysis/main_v*/adjudication','analysis/holdout_eval_v8'):
 for p in A.glob(d+'/*.json'):readall[p]='核查有限裁决标记、评价者和字段，重点案例定向回读'
for p in (A/'inputs').glob('*.json'):readall.setdefault(p,'题目、正文开头及部分重点内容')
for sid in ('XH-73E5D2F5F5','ZH-2864BF9523','ZH-2A2362F913','ZH-91A3B44E4F','ZH-8CF1AC61BC','ZH-DC46797FD0','XH-4C3C501884','ZH-E4E692B6F5','ZH-CA95434B15','ZH-43C5CFC49E','ZH-3F74B4A3BD','XH-CDDC89993D','ZH-647BA97D3D','XH-BEDDBBA115','ZH-CAC8C8604B','ZH-33446EB3F6','ZH-5A222D53F4'):
 for p in (A/'outputs/m2').glob(sid+'*.json'):readall[p]='定向核读概述、主张或相关具体字段'
for sid in ('XH-73E5D2F5F5','ZH-2864BF9523','ZH-2A2362F913','ZH-DC46797FD0','ZH-CA95434B15','XH-CDDC89993D','XH-BEDDBBA115'):
 for arm in ('primary','independent'):
  for p in (A/'outputs'/arm).glob(sid+'*.json'):readall[p]='定向核读首稿语义字段'
for sid in ('XH-73E5D2F5F5','ZH-CA95434B15'):
 for arm in ('m0','m0_extra','m1'):
  for p in (A/'outputs'/arm).glob(sid+'*.json'):readall[p]='定向核读修订字段'
for i in (4,5,7,8,13,15,16,17,18,23,24):
 sid=[r['source_id'] for r in M if r['phase']=='holdout'][i-1]
 readall[A/'outputs/reference'/(sid+'.json')]='定向回看参照主张/边界'
def objiter(o):
 if isinstance(o,list):
  for v in o: yield from objiter(v)
 elif isinstance(o,dict):
  yield o
  for v in o.values():yield from objiter(v)
for pattern in ('logs/main_v5/holdout_dispatch.json','logs/main_v6/recovery.json','logs/holdout_primary_resume/SESSION.md','analysis/main_v6/EVIDENCE_UNITS_REPLAY.md','outputs/thread_retrieval/RESULTS.md','logs/holdout_primary_resume/record.py'):
 for p in A.glob(pattern):readall[p]='全文核读'
for pattern in ('logs/holdout_independent_resume/record.py','logs/holdout_primary_v7/manifest_hash_correction.json','logs/holdout_primary_resume/reads.jsonl','logs/holdout_primary_v7/reads.jsonl','logs/holdout_independent_resume/reads.jsonl','analysis/main_v6/first_two_informed_notes.md','logs/tools/upstream.log','outputs/connections_follow_v5/update_01.json','protocol/HOLDOUT_FREEZE_v3.json','outputs/independent/XH-8240A32266*.json','outputs/m2/XH-8240A32266.json','outputs/reference/ZH-8636B35D72.json','outputs/m2/ZH-8636B35D72.json'):
 for p in A.glob(pattern):readall[p]='定向查看字段'
for p in A.glob('outputs/holdout_connections_v*/*.json'):
 if p.name in ['overlap.json','queries.json']:readall.pop(p,None)
readall[A/'inputs/ZH-8636B35D72.json']='正文与现存评论完整回读（不指逐字段核读元数据）'
rows=[];errors=[];summary=collections.Counter();evidence=collections.Counter();quotes_mismatch=[]
for p in sorted(A.rglob('*')):
 if not p.is_file():continue
 raw=p.read_bytes(); text=raw.decode();rel=str(p.relative_to(A));r=dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),review=readall.get(p,'全文件程序核读'))
 if p.suffix in ('.json','.jsonl'):
  o=j(p) if p.suffix=='.json' else jl(p)
  r['method']='完整解析 JSON/JSONL，递归比对有来源编号和 quote 的引文原句及所给区间'
  n=found=anchored=0
  for a in objiter(o):
   if not isinstance(a.get('quote'),str) or not a['quote']:continue
   sid=a.get('source_id',a.get('id'))
   if not isinstance(sid,str) or sid not in sources:continue
   src=sources[sid];f=a.get('field','text');body=src.get(f) if isinstance(f,str) else None; q=a['quote'];n+=1
   if not isinstance(body,str):continue
   lo=a.get('start'); hi=a.get('end')
   if isinstance(lo,int):good=body[lo:hi if isinstance(hi,int) else lo+len(q)]==q;anchored+=1
   else:good=q in body
   if good:found+=1
   else:quotes_mismatch.append([rel,sid,f,lo,hi,q[:40]])
  if n:r.update(quote_objects=n,quote_ok=found,quote_offsets=anchored)
 elif p.suffix=='.py':
  r['method']='Python AST 解析，提取函数和导入'
  asts=list(ast.walk(ast.parse(text)));r['functions']=sum(isinstance(a,ast.FunctionDef) for a in asts);r['imports']=sum(isinstance(a,(ast.ImportFrom,ast.Import)) for a in asts)
 elif p.suffix=='.tsv':
  r['method']='TSV 逐行解析';r['rows']=len(list(csv.DictReader(p.open(),delimiter='\t')))
 else:r['method']='UTF-8 全文解码、计行和散列';r['lines']=text.count('\n')+int(not text.endswith('\n'))
 if rel.startswith('inputs/'):
  x=o['article'];assert sources[x['source_id']]==x and threads[x['thread_id']]==o['comments'];r['method']+='，核对源库正文及全串现存评论'
 if rel.split('/')[0]=='outputs' and rel.split('/')[1] in ARMS and 'revision' not in p.name:
  sid=o['source_id']; arm=rel.split('/')[1];src=sources[sid];marks=next(v for v in M if v['source_id']==sid);phase=marks['phase']
  claims=o.get('claims',o.get('important_distinctions',[]))
  r['claims']=len(claims);r['questions']=len(o['questions'])
  summary[(phase,arm)]+=1;evidence[(phase,arm)]+=n
  if set(o['read_sources'])!={sid,*[c['source_id'] for c in threads[sid]]}:errors.append((rel,'scope'))
  if o['source_sha']!=src['sha']:errors.append((rel,'source_sha field differs'))
  r['method']+='，比对源 SHA 与所称阅读范围、主张和问题计数'
 if rel.startswith('logs/publications/'):r['receipt_status']=o.get('status','unknown')
 rows.append(r)
save('coverage.json',{'scope':'research/A/20261212_language_study 内全部文件。程序检查层次与逐件语义回读分开，未声称人工逐字读过全量日志、输出或脚本。跨目录补读另列。','count':len(rows),'files':rows,'other_reads':{'full':['AGENTS.md','README.md','HANDOFF.md','prompts/CURRENT_DECISIONS.md','prompts/WORK_A_DRAFT.md','research/knowledge_transfer/01_研究认知传承.md','verification/READING_REVIEW.md','research/A/round01/OPERATIONS_ACTUALLY_USED.md','research/review/20261214_AB/REVIEW.md'],'program':['data/sources/articles.jsonl','data/sources/comments.jsonl'],'targeted':['research/B/20261213_quant_study/final_joint/results/matrix.csv J01/J02','research/B/20261213_quant_study/final_joint/results/evidence.csv J01/J02','data/sources/articles.jsonl 和 comments.jsonl 中按报告所列编号回查源文相关片段，见 evidence.json 与 report.md']}})
print('files',len(rows),'scope errors',len(errors),errors[:3],'quotes discrepancies',len(quotes_mismatch),quotes_mismatch[:3],summary)
hold=sorted([j(p) for d in ('analysis/main_v*/adjudication','analysis/holdout_eval_v8') for p in A.glob(d+'/*.json')],key=lambda x:x['position'])
for a in hold:
 for x in a['locked_artifacts']:
  assert hashlib.sha256((A/x['path']).read_bytes()).hexdigest()==x['sha256']
 sid=a['source_id'];v=j(A/'outputs/reference'/(sid+'.json'))
 assert len(v.get('claims',v.get('important_distinctions',[])))==a['targets']
 r=next(t for t in M if t['source_id']==sid)
 a['raw_chars']=r['article_chars']+r['comment_chars']
pair=[a for a in hold if a['coverage'].get('m0')]
def group(g):
 full={arm:sum(a['coverage'][arm]['targets'].count('1') for a in g) for arm in ARMS[1:]}
 return dict(n=len(g),positions=[a['position'] for a in g],targets=sum(a['targets'] for a in g),raw_chars=sum(a['raw_chars'] for a in g),full=full,assessors=collections.Counter(a['evaluator'] for a in g),reference_readers=collections.Counter(v['actor'] for a in g for v in a['locked_artifacts'] if v['arm']=='reference'))
groups={k:group([a for a in pair if lo<=a['position']<=hi]) for k,lo,hi in [('all',1,24),('first18',1,18),('last6',19,24),('first12',1,12),('second6',13,18),('comments',5,8)]}
print(groups)
groups['M2_nonunique']=all(sum(t=='1' for t in v)>=2 for a in pair for v in zip(*(a['coverage'][arm]['targets'] for arm in ARMS[1:])))
rows2=[]
for d in pair:
 for i in range(d['targets']):
  missing=[arm for arm in ARMS[1:] if d['coverage'][arm]['targets'][i]!='1']
  if missing:rows2.append({'source':d['source_id'],'position':d['position'],'index':i+1,'partial_or_missing':missing})
print(rows2)
phase_totals={}
for phase in ('dev1','dev2','holdout'):
 phase_totals[phase]={arm:dict(files=summary[phase,arm],quote_objects=evidence[phase,arm],questions=sum(r['questions'] for r in rows if r.get('questions')!=None and '/outputs/'+arm+'/' in r['path'] and any(s['source_id'] in r['path'] and s['phase']==phase for s in M))) for arm in ARMS}
V=A/'outputs/holdout_connections_v9'
v9=j(V/'initial.json'); rr=[]
for ab in 'AB':
 t=j(V/(ab+'.json'));v9.update(t['iterated']);rr+=t['readback']
for r in rr:
 assert set([s['id'] for s in r['sources']])=={r['thread'],*[c['source_id'] for c in threads[r['thread']]]}
 for s in r['sources']:assert s['sha']==sources[s['id']]['sha'] and len(sources[s['id']]['text'])==s['text_chars']
qpos=[h['thread_id'] for z in v9.values() for h in z['result']['hits']]
v9out=dict(searches=len(v9),zero=sum(not t['result']['hits'] for t in v9.values()),slots=len(qpos),distinct=len(set(qpos)),reread=len(rr),comments=sum(len(x['sources'])-1 for x in rr),items={k:[h['thread_id'] for h in z['result']['hits']] for k,z in v9.items()},reread_ids=[r['thread'] for r in rr])
print({k:v for k,v in v9out.items() if k!='items'})
sources_clips={
'ZH-2864BF9523':('P5–6、8；I06–07、09；M2-5、6、8、9',['我成功提取考官问到的关键词，加以融合我所准备的问题','专业面试抽到的恰好都是自己准备过的内容','专业面试和英语面试的成绩都比较高']),
'ZH-2A2362F913':('P b、c、f、g、h、i、l；I02、04–07；F02、04–06',['因为自我介绍里说了我想做动力系统','你修过动力系统这门课是吧','圆周上的有理旋转和无理旋转','这个系统有什么性质','如何证明','推无理旋转的时候推着推着时间到了','最后拿了优营']),
'XH-73E5D2F5F5':('P1–4；I01–04；extra 4；F1–4',['你说过你学过矩阵不等式','这我真忘了，我就描述了一下，之后道歉','什么是希尔伯特空间','你说说内积和范数的关系吧','结果候补第四']),
'XH-BEDDBBA115':('P4、5；I05、06；F6–8',['讲的时候努力引导老师提问你熟悉内容','千万不要说','昨天作为考研复试学生助理']),
'ZH-91A3B44E4F':('dev1 M2 F01',['推免系统开放之后到整个系统关闭']),
'ZH-8CF1AC61BC':('dev2 M2 F03',['等国家系统开放之后','少部分高校只有九推']),
'ZH-5344221920':('outputs/tool_user/vacancy.old.decisions.json index 4',['国家推免系统开放前后，一些学校还在继续招生或者补录']),
'ZH-DC46797FD0':('I08、F7；P10、M0 10、F11–F14',['特别是九月份的推免，也叫九推','你的系统填满了的话此时还处于锁定状态','我都操作过还没留机动志愿','或者只能拿到一个offer，那就不存在鸽与被鸽了']),
'XH-CDDC89993D':('I02.basis_boundary；P2；P4；F2、F4',['数学专业计划 52 人，推免录取 40 人，统考只剩 12 人','把统考名额扣掉推免算一遍']),
'ZH-CA95434B15':('P6；I、M2 F6；M0、extra 6；M1 7',['论文一律是学生第一作者，他自己永远最后作者']),
}
clips={}
for sid,(loc,quotes) in sources_clips.items():
 s=sources[sid]; clips[sid]=dict(locator=loc,source_sha=s['sha'],evidence=[])
 for q in quotes:
  lo=s['text'].index(q)
  clips[sid]['evidence'].append(dict(field='text',start=lo,end=lo+len(q),quote=q))
save('evidence.json',clips)
save('findings.json',dict(tags='源文检查为复算与定向回读，未重做新实验。',phase_totals=phase_totals,groups=groups,issues=rows2,v9=v9out,source_field_differences=errors,quote_mismatch=quotes_mismatch))
sys.path.insert(0,str(A/'logs/main_v6'))
from holdout_snapshot import snapshot, summary as cost_summary
rec=snapshot()['records']
def budget(lo,hi):
 ids=[r['source_id'] for r in pair if lo<=r['position']<=hi]
 out={}
 for arm in ['primary','independent','m0','m0_extra','m1','m2']:
  cells=[x for x in rec if x['arm']==arm and x['source_id'] in ids]; subset=[j(A/x['path']) for x in cells]
  c=cost_summary(cells);cs=[i for s in subset for i in s['claims']]
  c['n_claims']=len(cs)
  c['process_statement_chars']=sum(len(i['process']) for i in subset)+sum(len(y['statement'])for y in cs)
  fields=('basis','basis_and_limits','basis_boundary','basis_and_scope','boundary','support')
  c['claims_with_boundary_field']=sum(any(bool(y.get(k)) for k in fields) for y in cs)
  c['boundary_chars']=sum(len(y.get(k,'')) for y in cs for k in fields)
  c['cited_title']=sum(e.get('field')=='title' for y in cs for e in y['evidence'])
  c['full']=sum(r['coverage'][arm]['covered'] for r in pair if lo<=r['position']<=hi)
  out[arm]=c
 return out
budgets={f'{lo}-{hi}':budget(lo,hi) for lo,hi in [(1,24),(1,12),(3,12),(13,14),(15,24),(19,24)]}
for name,arr in budgets.items():
 print(name,[(arm, *(round(x,1) if isinstance(x,float) else x for x in [a['full'],a['n_claims'],a['claims_with_boundary_field'],a['process_statement_chars'],a['boundary_chars'],a['cited_title'],a['actor_interval_union_seconds_sum']])) for arm,a in arr.items() if arm in ('primary','independent')])
save('role_comparison.json',budgets)
for p in ('analysis/dev1_eval_completion/replay.py','analysis/dev1_eval_completion/audit.py','logs/main_v7/verify_lineage.py','logs/main_v8/summarize_holdout.py'):
 run=subprocess.run([sys.executable,'-B',str(A/p),*(['--check'] if 'dev1' in p else [])],cwd=A,text=True,capture_output=True,check=True)
 if 'summarize' in p:assert json.loads(run.stdout)==j(A/'analysis/main_v9/holdout_comparison.json')
 print(p,run.stdout[:400])
sys.path.insert(0,str(A/'logs/main_v5'))
from compile_dev2 import compile_results
c=compile_results()
assert c['rows']==j(A/'analysis/dev2_comparison_v5.json')['rows']
print('dev2',c['finite_reference_counts'])
