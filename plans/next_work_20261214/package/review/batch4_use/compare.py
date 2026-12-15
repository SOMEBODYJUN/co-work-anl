"""Check the first results against all corresponding archived outputs and the raw evidence keys."""
from pathlib import Path
import json,os,hashlib,csv,ast
P,R,O=(Path(os.environ[k]).resolve() for k in ('P','R','O'))
F=O/'first'; M=P/'review/batch3_math'; C=P/'review/batch3_cold/optional'
B=R/'research/B/20261213_quant_study'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def rows(p):return list(csv.DictReader(p.read_text().split('\n')))
def lines(p):return [json.loads(x) for x in p.read_text().split('\n') if x]
def inventory(d):return {p.name:sha(p) for p in sorted(d.glob('*')) if p.is_file()}
def compare(folder,ref):
 a=inventory(folder); b=inventory(ref)
 return {'ref':str(ref.relative_to(P)) if ref.is_relative_to(P) else ('R/'+str(ref.relative_to(R)) if ref.is_relative_to(R) else 'O/'+str(ref.relative_to(O))),'byte_identical':a==b,'file_count':len(a),'sha256':a}
calls=lines(F/'commands.jsonl')
assert len(calls)==10 and all(r['exit']==0 and r['stderr_bytes']==0 for r in calls)
assert sum(r['as_written'] for r in calls)==8
outputs=[compare(F/'target-checks',M/'verification'),compare(F/'rules',M/'conditions_replay'),compare(F/'options',M/'options_replay'),compare(F/'rules',B/'final_conditions/results'),compare(F/'options',B/'continuation/options_joint_next/results'),compare(F/'target-checks',O/'boundary/stdlib/target-checks')]
assert [r['file_count'] for r in outputs]==[9,6,11,6,11,9] and all(r['byte_identical'] for r in outputs)
assert sha(F/'targets.out')==sha(M/'targets.log')==sha(O/'boundary/target-no-site-packages.out')
assert sha(F/'near-build.out')==sha(C/'prep_near.out')
a=read(F/'near-query.out'); b=read(C/'recovered.out')
near={'time_this':a.pop('seconds'),'time_previous':b.pop('seconds'),'matching_except_seconds':a==b,'sources':a['total_sources'],'threads':a['total_threads'],'preview':[r['source_id'] for r in a['hits']],'cache_build_byte_identical':True}
assert a==b and (a['total_sources'],a['total_threads'],a['origin'],a['operator'])==(1067,737,'guided','similarity')
cache=F/'near.sqlite.extra'
if cache.exists():
 assert not (cache/'pairs.json').exists() and read(cache/'manifest.json')['scope']=='near_only'
 archive={p.relative_to(F).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in [F/'near.sqlite',*sorted(cache.iterdir())]}
 (O/'cache_fingerprints.json').write_text(json.dumps(archive,indent=2)+'\n')
claims=P/'evidence/experiments/reading/logs/claim_versions.json'
data=read(claims); versions={x['id']:x for x in data['claim_versions']}
comments={}
with (R/'data/sources/comments.jsonl').open('rb') as stream:
 for line in stream:
  item=json.loads(line)
  if item['source_id'] in near['preview']+['XH-8240A32266:comment-0029','XH-4C3C501884:comment-0004']:comments[item['source_id']]=item
for x in a['hits']:
 raw=comments[x['source_id']]
 assert x['sha']==raw['sha'] and x['thread_id']==raw['thread_id']
 for e in x['evidence']:assert raw[e['field']][e['start']:e['end']]==e['match']
for e in data['evidence']:
 if e['key'] in ('P03','P09'):
  raw=comments[e['id']]
  assert e['sha']==raw['sha'] and raw[e['field']][e['start']:e['end']]==e['quote']
claim_results={}
for k,key,cur,route in [('old','P03','K1.2',['K1.1','K1.2']),('p09','P09','K2.1',['K2.1']),('current',None,'K1.2',[])]:
 d=read(F/('claim-'+k+'.out')); hit,=d['candidate_current_versions']
 assert sha(claims)==d['input_sha256'] and hit['current']==cur
 assert d['matching_evidence']==([key] if key else []) and hit['literal_in_current_statement']==(key is None)
 assert hit['statement']==versions[cur]['claim'] and hit['consumer']==versions[cur].get('consumer')
 if key:assert hit['routes']==[dict(matched_version=route[0],matched_evidence=[key],route_to_current=route)]
 else:assert not hit['routes']
 claim_results[d['query']]={'current':cur,'path':route,'evidence':key,'literal':hit['literal_in_current_statement'],'consumer_present':bool(hit['consumer'])}
d=read(F/'targets.out'); v=d['direction']; old=v['old']; bc=v['plus_BC_only']
assert [v['dev_used'],v['dev_with_contrast'],old['people'],old['strata'],old['events']]==[684,471,18,23,231]
assert [v['old_full_model_accuracy_delta']['pairs'],old['all_discordant'],old['cross_pairs'],old['cross_discordant'],v['old_weak_or_strong_track_only']['pairs']]==[1502,571,336,115,26]
assert [bc['people'],bc['strata'],bc['events'],bc['cross_discordant']]==[19,24,236,115]
assert d['measurement']['shared_application_ids']==[] and d['measurement']['candidate_family_cross_products']==14
assert [d['scope'][k][n] for k in ['exact_only','all_rows'] for n in ['K','N']]==[37,110,38,112]
assert ast.literal_eval((F/'rules-check.out').read_text())=={'worlds':262688,'groups':313,'profiles':48}
assert '216 source spans' in (F/'options-check.out').read_text()
assert rows(F/'rules/rank_scores.csv')[0]['add_E']=='16'
assert [r['relative_minutes'] for r in rows(F/'target-checks/clock_check.csv') if r['buffer']=='0']==['-30','90','120']
logs=lines(O/'boundary/commands.jsonl')
assert [r['exit'] for r in logs]==[1,0] and 'FileNotFoundError' in (O/'boundary/near-missing-parent.err').read_text()
summary={'first_calls':len(calls),'first_elapsed_seconds_sum':round(sum(c['elapsed_seconds'] for c in calls),6),'near':near,'claims':claim_results,'comparison':outputs,'B_distinct_files':sum(a['file_count'] for a in outputs[:3]),'targets_stdout_equal':True,'options_and_rules_checked':True,'stdlib_target_no_site_packages_equal':True,'isolated_near_without_parent_exit':1,'archive_cache_required_for_result_comparison':False}
(O/'comparisons.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in summary.items() if k!='comparison'})
