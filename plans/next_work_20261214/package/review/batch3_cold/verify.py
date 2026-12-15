from pathlib import Path
import os, json, csv, sys, hashlib, re, collections, importlib.util
root=Path(__file__).resolve().parent
os.chdir(root)
P=Path(sys.argv[1]).resolve()
F=Path('first/view')
T=Path('run/input/repository')
A=T/'research/A/20261212_language_study'
B=T/'research/B/20261213_quant_study'
E=P/'evidence/experiments'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open('r',encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def j(p):return json.loads(Path(p).read_text())
def jl(p):
 with p.open(encoding='utf8',newline='\n') as f:return [json.loads(l) for l in f]
def dump(p,o):Path(p).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def compact(x,except_key):
 if isinstance(x,dict):return {k:compact(v,except_key) for k,v in x.items() if k!=except_key}
 if isinstance(x,list):return [compact(v,except_key) for v in x]
 return x
result={}
hist=rows(P/'evidence/history/history_trace.csv')
out={}
for r in hist:
 p=(P/'archive/design' if r['source']=='SHARED_CONTEXT_v1.md' else T)/r['source']
 out[r['id']]=p.exists() and sha(p)==r['source_sha256']
result['history']={'source_sha_matches':sum(out.values()),'mismatch':[k for k in out if not out[k]],'total':len(hist),'counts':dict(collections.Counter(i['kind'] for i in hist))}
repo_files=rows(T.parent/'FILES.csv')
allfiles={str(p.relative_to(T.parent)) for p in T.rglob('*') if p.is_file()}
result['repo']={'count':len(allfiles),'bad_entries':[r['path'] for r in repo_files if (p:=T.parent/r['path']).stat().st_size!=int(r['bytes']) or sha(p)!=r['sha256']],'extra':sorted(allfiles-{r['path'] for r in repo_files}),'is_git_checkout':(T/'.git').exists()}
result['replay']={}
for f,ref in [('direction/direction_strata.csv','direction/probe/direction_strata.csv'),('direction/direction_probe.json','direction/probe/direction_probe.json'),('retrieval/metrics.csv','retrieval/measured/metrics.csv'),('retrieval/ranks.json','retrieval/measured/ranks.json'),('workload.json','workload/corpus_load_result.json')]:
 a=Path('run')/f;b=E/ref;record={'sha256':sha(a),'frozen_sha256':sha(b),'byte_match':a.read_bytes()==b.read_bytes()}
 if f.endswith('ranks.json') or f=='workload.json':
  k='query_seconds' if f.endswith('ranks.json') else 'elapsed_seconds'
  record.update(ignore_for_additional_check=k,field_count=a.read_text().count('"'+k+'"'),same_after_omitting_only_that_key=compact(j(a),k)==compact(j(b),k))
 result['replay'][f]=record
ids=[r['thread_id'] for r in j('log/search.out')['hits']]
sources={};threads=collections.defaultdict(list)
for raw in ['articles','comments']:
 for n,r in enumerate(jl(T/('data/sources/'+raw+'.jsonl')),1):
  sources[r['source_id']]=(raw,n,r)
  threads[r['thread_id']].append(r['source_id'])
result['thread_checks']={}
for name in ids+['thread']:
 entry=j('log/'+name+'.out');docs=entry['documents'];tid=entry['thread_id']
 z=[]
 for doc in docs:
  raw,n,d=sources[doc['source_id']]
  z.append(dict(source_id=doc['source_id'],line=n,raw=raw,raw_sha=d['sha'],chars=len(d['title'])+len(d['text']),equal=all(v==d[k] for k,v in doc.items())))
 result['thread_checks'][tid]={'rank':1+ids.index(tid) if tid in ids else None,'full_match':threads[tid]==[d['source_id'] for d in docs] and all(i['equal'] for i in z),'documents':z}
ev=jl(P/'teaching/evidence.jsonl')
checks={}
for e in ev:
 d=sources[e['source_id']][2]
 checks[e['teaching_id']]={'raw_sha':d['sha']==e['source_sha'],'text_sha':hashlib.sha256(d['text'].encode()).hexdigest()==e['text_sha256'],'range':d['text'][e['start']:e['end']]==e['text'],'anchor':d['text'].startswith(e['anchor'],e['anchor_start'])}
result['teaching']=checks
result['links']={}
for d in sorted(list(F.glob('*.md'))+list((F/'prompts').glob('*.md'))+[A/'RESUME.md',A/'README_TOOLS.md',B/'RESUME.md',B/'TECHNICAL_STATUS.md',B/'MEASUREMENTS.md']):
 for ref in re.findall(r'\[[^\]]+\]\(([^\)]+)\)',d.read_text()):
  if '://' not in ref:result['links'][str(d)+'=>'+ref]=(d.parent/ref.split('#')[0]).exists()
paths='''joint_followup/structure/transfer/results/ledger.csv joint_followup/structure/measure.py joint_followup/conditional/src/entryconditional/data.py joint_followup/conditional/results/coverage.csv joint_followup/conditional/results/direction_switches.csv joint_followup/conditional/src/entryconditional/run.py continuation/interaction_next/results/units.csv continuation/interaction_next/results/cells.csv continuation/interaction_next/results/predictions.csv continuation/interaction_next/results/coverage.csv joint_followup/credentials/results/matrix.csv continuation/interaction_next/assemble_next.py continuation/interaction_next/compare.py continuation/interaction_next/attribution.py continuation/structure_transfer/assemble.py attendance/compare.py final_joint/results/matrix.csv continuation/gate_contrast_next/results/paths.csv final_conditions/inputs/rank_inputs.csv final_conditions/results/rank_groups.csv final_conditions/evaluate.py final_conditions/check.py final_decision/results/cases.csv final_decision/results/overlap.csv final_decision/results/slot_scenarios.csv continuation/gate_requirements/results/carry.csv continuation/naming_selection/results/naming_by_scope.csv reporting/initial/matrix.csv reporting/initial/loadings.csv reporting/initial/exposures.csv continuation/grouped_factor_followup/results/cases.csv'''.split()
result['B_paths']={path:(B/path).is_file() for path in paths}
result['P_references']={path:(P/path).exists() for path in '''archive/design/BATCH2_SYNTHESIS.md evidence/prior_review/A_B_Review_20261214.md evidence/history/b_research_cards.md evidence/history/history_trace.csv evidence/history/coverage.json evidence/experiments/reading/reader evidence/experiments/reading/runs/U evidence/experiments/reading/runs/V evidence/experiments/reading/runs/judge evidence/experiments/retrieval/replay.py evidence/experiments/direction/direction_probe.py evidence/experiments/workload/corpus_load_probe.py tools/replay.py inputs/01-College_Analysis_AB_20261214.zip teaching/CASEBOOK.md teaching/evidence.jsonl'''.split()}
def as_ids(m):return [x['task_id'] for x in m]
tasks=rows(F/'TASK_CLAIMS.csv')
index=j(F/'TASK_INDEX.json')
accept=re.findall(r'^\| ([ABCG]\d\d) \|', (F/'ACCEPTANCE.md').read_text(),re.M)
result['tasks']={'ids':as_ids(tasks),'index_match':[{k:t[k] for k in index[0]} for t in tasks]==index,'acceptance_match':sorted(accept)==sorted(as_ids(tasks)),'missing_prompt':[s for x in tasks for s in x['prompts'].split('; ') if not (F/s).is_file()],'unknown_history_job_ids':list({i['job'] for i in hist}-set(as_ids(tasks))),'initial_ready':[x['task_id'] for x in tasks if x['status']=='ready'],'claimed_initially':[x['task_id'] for x in tasks if x['claimed_by']]}
result['run_timing']=[]
with open('log/calls.tsv') as f:
 for s in f:
  name,t1,cmd,rc,t2=s.strip().split('\t')
  result['run_timing'].append({'step':name,'exit':int(rc),'wall_seconds':round((int(t2)-int(t1))*1e-9,5),'stderr_bytes':(Path('log')/(name+'.err')).stat().st_size})
result['totals']=dict(search_chars=sum(d['chars'] for tid in ids for d in result['thread_checks'][tid]['documents']),teaching_count=len(checks),teaching_errors=[k for k,d in checks.items() if not all(d.values())],B_path_count=len(paths),B_paths_missing=[p for p,v in result['B_paths'].items() if not v],link_count=len(result['links']),links_missing=[p for p,v in result['links'].items() if not v])
dump('checks.json',result)
plain=j('run/input/SNAPSHOT.json')
env=j('run/retrieval/run.json')
record={'scope':'批3本地接手试验。归档重放，非外部正式认领。','plan_root':str(P),'trial_base':str(root),'R':str(T.resolve()),'current_worktree_HEAD':None,'archive':plain,'verified_repo_files':result['repo'],'input_sha256':{'inputs/01-College_Analysis_AB_20261214.zip':sha(P/'inputs/01-College_Analysis_AB_20261214.zip'),'FILES.csv':sha(T.parent/'FILES.csv'),'SNAPSHOT.json':sha(T.parent/'SNAPSHOT.json'),**j('run/workload.json')['input_sha256'],**j('run/direction/direction_probe.json')['inputs'],**{str(x.relative_to(T)):sha(x) for x in [A/'RESUME.md',A/'README_TOOLS.md',A/'tools/corpus.py',B/'RESUME.md',B/'entry/initial/matrix.csv',B/'TECHNICAL_STATUS.md',B/'MEASUREMENTS.md']}},'preview_files':{k:v for v,k in (row.split('  ',1) for row in Path('first/preview.sha256').read_text().splitlines())},'runtime':{k:env[k] for k in ['python','numpy','scipy','sklearn','sqlite']},'additional_locally_discoverable_modules_not_executed':{m:importlib.util.find_spec(m)!=None for m in ['qlib','recordlinkage']}}
dump('trial/input_manifest.json',record)
print(json.dumps({k:v for k,v in result.items() if k not in ['links','B_paths','P_references','thread_checks','teaching']},ensure_ascii=False,indent=2))
print(record['additional_locally_discoverable_modules_not_executed'])
