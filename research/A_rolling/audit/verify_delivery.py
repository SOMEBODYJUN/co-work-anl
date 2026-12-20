from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib, json, re, sqlite3, subprocess, sys
ROOT=Path(__file__).resolve().parents[3]
M=ROOT/'research/A_rolling'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check_file(p,expected):
    if not p.is_file():return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'error':'missing'}
    actual=sha(p)
    if actual!=expected:return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p), 'expected':expected,'actual':actual}
    return None
records=[json.loads(line) for line in (M/'evidence/agent_calls.jsonl').read_text().splitlines() if line.strip()]
archive_errors=[];archived_locations={};archive_files_checked=0
for e in records:
    if e.get('event')!='unaccepted_attempt_archived':continue
    folder=M/e['archive'];manifest=folder/'archive_manifest.json'
    err=check_file(manifest,e['manifest']['sha256'])
    if err:archive_errors.append(err);continue
    data=json.loads(manifest.read_text())
    for name,meta in data['files'].items():
        p=folder/name;archive_files_checked+=1
        archived_locations[(str(Path(e['run'])/name),meta['sha256'])]=p
        err=check_file(p,meta['sha256'])
        if err:archive_errors.append(err)
archived_outputs={}
for e in records:
    for name,meta in e.get('outputs',{}).items():
        if isinstance(meta,dict) and meta.get('sha256'):
            saved=meta.get('delivery_snapshot') or meta.get('delivery_path') or meta.get('snapshot')
            if saved:archived_outputs[(e.get('task_name'),name,meta['sha256'])]=saved
packet_errors=[];output_errors=[];fork_errors=[];artifact_events_without_fork=[];completed=defaultdict(list);dispatched={};delivery_binding_errors=[]
for n,e in enumerate(records):
    if e.get('event') in ('dispatched','completed','observed_running') or e.get('tool')=='collaboration.spawn_agent' or 'fork_turns' in e:
        if e.get('fork_turns')!='none':fork_errors.append({'line':n+1,'task':e.get('task_name'),'fork_turns':e.get('fork_turns')})
    else:
        artifact_events_without_fork.append({'line':n+1,'event':e.get('event'),'task':e.get('task_name')})
    if e.get('execution_scope')=='isolated_acceptance':
        missing=[k for original,k in [('run','delivery_run'),('input','delivery_input'),('snapshot','delivery_snapshot')] if e.get(original) and not e.get(k)]
        if missing:delivery_binding_errors.append({'line':n+1,'task':e.get('task_name'),'missing':missing})
    if e.get('snapshot') and e.get('sha256'):
        p=M/e.get('delivery_snapshot',e['snapshot'])
        if not p.is_file():p=archived_locations.get((e['snapshot'],e['sha256']),p)
        err=check_file(p,e['sha256'])
        if err:output_errors.append({'line':n+1,'task':e.get('task_name'),**err})
    run=M/e.get('delivery_run',e.get('run',''))
    input_path=e.get('delivery_input',e.get('input'))
    p=M/input_path if input_path else run/'packets'/e.get('role','')/'context.md'
    if e.get('packet_sha256'):
        err=check_file(p,e['packet_sha256'])
        if err:packet_errors.append({'line':n+1,**err})
    for name,meta in e.get('outputs',{}).items():
        if not isinstance(meta,dict) or not meta.get('sha256'):continue
        snapshot=meta.get('delivery_snapshot') or meta.get('delivery_path') or archived_outputs.get((e.get('task_name'),name,meta['sha256'])) or meta.get('snapshot')
        file_path=meta.get('delivery_path') or meta.get('path')
        p=M/snapshot if snapshot else (M/file_path if file_path else run/name)
        err=check_file(p,meta['sha256'])
        if err:output_errors.append({'line':n+1,'task':e.get('task_name'),**err})
    if e.get('event')=='dispatched':dispatched[e['task_name']]=(n,e)
    if e.get('event')=='completed':completed[e['task_name']].append((n,e))
role_sequence_errors=[]
byrun=defaultdict(dict)
for n,e in enumerate(records):
    if e.get('role') in ('research','review') and e.get('event') in ('dispatched','completed'):
        byrun[e['run']][e['role']+'_'+e['event']]=n
for run,state in byrun.items():
    keys=['research_dispatched','research_completed','review_dispatched','review_completed']
    if all(k in state for k in keys):
        indices=[state[k] for k in keys]
        if indices!=sorted(indices):role_sequence_errors.append({'run':run,'order':state})
    else:role_sequence_errors.append({'run':run,'incomplete':state})
cross_round_sequence_errors=[]
ordered_runs=sorted(((run,state) for run,state in byrun.items() if 'research_dispatched' in state),key=lambda pair:pair[1]['research_dispatched'])
for (previous,ps),(current,cs) in zip(ordered_runs,ordered_runs[1:]):
    if ps.get('review_completed',len(records))>=cs['research_dispatched']:
        cross_round_sequence_errors.append({'previous':previous,'current':current,'previous_review_completed_line':ps.get('review_completed'),'current_research_dispatched_line':cs['research_dispatched']})
unit=json.loads((M/'evidence/unit_tests.json').read_text())
unit_hash_errors=[x for name,h in unit['files'].items() if (x:=check_file(ROOT/name,h))]
prompt_manifest=json.loads((M/'evidence/prompt_manifest.json').read_text())
prompt_hash_errors=[x for meta in prompt_manifest.values() if (x:=check_file(ROOT/meta['file'],meta['sha256']))]
compiled_prompts=dict(re.findall(r'^## ([^\n]+)\n\n````markdown\n(.*?)^````\n',(ROOT/'PROMPTS.md').read_text(),re.M|re.S))
compiled_prompt_errors=[name for name,meta in prompt_manifest.items() if compiled_prompts.get(name)!=(ROOT/meta['file']).read_text()]
if set(compiled_prompts)!=set(prompt_manifest):compiled_prompt_errors.append('prompt_name_set_mismatch')
source_evidence=json.loads((M/'evidence/corpus_rebuild.json').read_text())
source_file_hash_errors=[x for name,meta in source_evidence['input_files'].items() if (x:=check_file(ROOT/name,meta['sha256']))]
plan=json.loads((M/'pilot/sample_plan.json').read_text())
semantic={};category={};pilot_stats=[];duplicate_delta_ids=[]
for i,sample in enumerate(plan['threads'],1):
    run=M/'pilot/articles'/f'{i:02d}'
    p=run/'decision.json'
    if not p.exists():continue
    d=json.loads(p.read_text())
    ids=[x['id'] for x in d.get('semantic_records',[])]
    duplicates=[k for k,v in Counter(ids).items() if v>1]
    if duplicates:duplicate_delta_ids.append({'article':i,'ids':duplicates})
    before=set(semantic)
    for x in d.get('semantic_records',[]):semantic[x['id']]=x
    for c in d.get('categories',[]):category.setdefault(c['ref'],{}).update(c)
    pilot_stats.append({'index':i,'thread':sample['id'],'semantic_delta':len(ids),'new_records':len(set(ids)-before),'updated_records':len(set(ids)&before),'cumulative_records':len(semantic),'category_delta':len(d.get('categories',[])),'cumulative_categories':len(category)})
consolidation_input={}
cr=M/'pilot/consolidation'
if (cr/'input/semantic_records_latest.json').is_file():
    latest=json.loads((cr/'input/semantic_records_latest.json').read_text())
    latest_map={r['id']:r for r in latest}
    ix=json.loads((cr/'input/semantic_batches/index.json').read_text())
    batched=[];batch_errors=[]
    for b in ix['batches']:
        data=json.loads((cr/b['file']).read_text())
        batched.extend(data)
        if len(data)!=b['count'] or [r['id'] for r in data]!=b['ids']:
            batch_errors.append(b['file'])
    copies=json.loads((cr/'input/pilot_articles_index.json').read_text())['copies']
    copy_errors=[]
    for c in copies:
        for p in (M/c['source'],cr/c['copy']):
            err=check_file(p,c['sha256'])
            if err:copy_errors.append(err)
    cats=json.loads((cr/'input/categories.json').read_text())
    provenance=json.loads((cr/'input/semantic_record_provenance.json').read_text())
    provenance_errors=[];versions_checked=0
    for record in provenance['records']:
        for v in record['versions']:
            d=json.loads((M/v['original_decision']).read_text())
            actual=d['semantic_records'][v['record_index_zero_based']]
            versions_checked+=1
            if actual['id']!=record['id']:
                provenance_errors.append(record['id'])
        v=record['latest']
        actual=json.loads((M/v['original_decision']).read_text())['semantic_records'][v['record_index_zero_based']]
        if actual!=latest_map.get(record['id']):
            provenance_errors.append(record['id'])
    consolidation_input={
        'latest_records':len(latest),'exact_latest_records_match':latest_map==semantic,
        'no_duplicate_latest_ids':len(latest_map)==len(latest),
        'batches':len(ix['batches']),'batch_metadata_errors':batch_errors,
        'batches_equal_latest_in_order':batched==latest,
        'categories_match_per_article_merge':{c['ref']:c for c in cats}==category,
        'copied_files':len(copies),'copy_hash_errors':copy_errors,
        'provenance_versions_checked':versions_checked,'provenance_errors':provenance_errors,
    }
consolidation_path=M/'pilot/consolidation/decision.json'
consolidation={}
if consolidation_path.is_file():
    consolidated=json.loads(consolidation_path.read_text())
    final_ids=[x['id'] for x in consolidated.get('semantic_records',[])]
    final_records={x['id']:x for x in consolidated.get('semantic_records',[])}
    revised=[]
    for rid in sorted(set(semantic)&set(final_records)):
        before=semantic[rid];after=final_records[rid]
        fields=[key for key in sorted(set(before)|set(after)) if before.get(key)!=after.get(key)]
        if fields:revised.append({'id':rid,'changed_fields':fields})
    consolidation={'records':len(final_ids),'duplicate_ids':[k for k,v in Counter(final_ids).items() if v>1],'pilot_ids_not_in_consolidation':sorted(set(semantic)-set(final_ids)),'consolidation_added_ids':sorted(set(final_ids)-set(semantic)),'categories':len(consolidated.get('categories',[])),'revised_pilot_records':revised}
statuses={}
for label,db in [('production',M/'state/knowledge.sqlite'),('validation',M/'validation/knowledge.sqlite')]:
    if not db.exists():statuses[label]={'missing':True};continue
    proc=subprocess.run([sys.executable,str(M/'knowledge.py'),'--db',str(db),'status'],capture_output=True,text=True)
    statuses[label]={'status':json.loads(proc.stdout) if proc.returncode==0 else {'error':proc.stderr},'exit_code':proc.returncode}
    con=sqlite3.connect('file:'+str(db)+'?mode=ro',uri=True)
    statuses[label]['integrity_check']=[row[0] for row in con.execute('pragma integrity_check')]
    statuses[label]['foreign_key_violations']=[list(r) for r in con.execute('pragma foreign_key_check')]
    rounds=[{'seq':r[0],'kind':r[1],'thread':r[2]} for r in con.execute('select seq,kind,thread from rounds order by seq')]
    statuses[label]['rounds']=rounds
    source_tables={}
    for table,expected in source_evidence['table_comparisons'].items():
        where=''
        if table in ('claims','reports'):where=' WHERE seq < 0'
        if table=='evidence':
            where=" WHERE (kind='report' AND EXISTS (SELECT 1 FROM reports r WHERE r.id=evidence.id AND r.version=evidence.version AND r.seq<0)) OR (kind='claim' AND EXISTS (SELECT 1 FROM claims c WHERE c.id=evidence.id AND c.version=evidence.version AND c.seq<0))"
        sql='SELECT '+','.join(expected['columns'])+' FROM '+table+where+' ORDER BY '+','.join(expected['primary_key_order'])
        digest=hashlib.sha256();n=0
        for row in con.execute(sql):
            digest.update((json.dumps(list(row),ensure_ascii=False,separators=(',',':'))+'\n').encode());n+=1
        actual={'rows':n,'sha256':digest.hexdigest()}
        source_tables[table]={'actual':actual,'expected':expected['production'],'exact_match':actual==expected['production']}
    statuses[label]['preserved_initial_assets']=source_tables
    if label=='validation':
        articles=[r for r in rounds if r['kind']=='article']
        syntheses=[r for r in rounds if r['kind']=='synthesis']
        expected=[r[0] for r in con.execute("select id from sources where kind='article' order by ordinal limit ?",(len(articles),))]
        statuses[label]['article_queue_matches_source_order']=[r['thread'] for r in articles]==expected
        statuses[label]['article_after_synthesis']=bool(articles and syntheses and max(r['seq'] for r in articles)>max(r['seq'] for r in syntheses))
        statuses[label]['synthesis_rounds']=len(syntheses)
        chain=[];chain_errors=[]
        for r in rounds:
            if r['seq']<=0:continue
            folder=M/'validation/rounds'/f"K{r['seq']:06d}"
            paths=[folder/'input.json',folder/'receipt.json',folder/'input/previous.json']
            if not all(p.is_file() for p in paths):
                chain_errors.append({'seq':r['seq'],'missing':[str(p.relative_to(ROOT)) for p in paths if not p.is_file()]});continue
            inp,receipt,previous=(json.loads(p.read_text()) for p in paths)
            older=[x for x in rounds if x['seq']==r['seq']-1]
            ok=inp.get('seq')==r['seq'] and inp.get('base')==r['seq']-1 and inp.get('kind')==r['kind'] and inp.get('thread')==r['thread'] and receipt.get('seq')==r['seq'] and receipt.get('kind')==r['kind'] and previous.get('seq')==r['seq']-1 and bool(older) and previous.get('kind')==older[0]['kind']
            prior_articles=[x for x in articles if x['seq']<r['seq']]
            last_article=None
            if prior_articles:
                lap=folder/'input/last_article.json'
                if not lap.is_file():ok=False
                else:
                    last_article=json.loads(lap.read_text());expected_last=prior_articles[-1]
                    ok=ok and last_article.get('seq')==expected_last['seq'] and last_article.get('thread')==expected_last['thread']
            item={'seq':r['seq'],'kind':r['kind'],'thread':r['thread'],'base':inp.get('base'),'previous_seq':previous.get('seq'),'previous_kind':previous.get('kind'),'last_article_seq':last_article.get('seq') if last_article else None,'last_article_thread':last_article.get('thread') if last_article else None,'matched':bool(ok)}
            chain.append(item)
            if not ok:chain_errors.append(item)
        statuses[label]['prepared_round_chain']=chain
        statuses[label]['prepared_round_chain_errors']=chain_errors
    con.close()
counts=Counter((items[-1][1].get('stage'),items[-1][1].get('role')) for items in completed.values())
result={'checked_utc':datetime.now(timezone.utc).isoformat(),'packet_hash_errors':packet_errors,'output_hash_errors':output_errors,'fork_errors':fork_errors,'delivery_binding_errors':delivery_binding_errors,'artifact_events_without_fork_metadata':artifact_events_without_fork,'archived_attempt_files_checked':archive_files_checked,'archived_attempt_hash_errors':archive_errors,'role_sequence_errors':role_sequence_errors,'cross_round_sequence_errors':cross_round_sequence_errors,'central_runs_checked':len(ordered_runs),'unit_code_hash_errors':unit_hash_errors,'prompt_hash_errors':prompt_hash_errors,'compiled_prompt_errors':compiled_prompt_errors,'current_prompt_files_checked':len(prompt_manifest),'source_file_hash_errors':source_file_hash_errors,'duplicate_delta_ids':duplicate_delta_ids,'completed_task_counts':[{'stage':s,'role':r,'count':n} for (s,r),n in sorted(counts.items(),key=str)],'planned_pilot_articles':len(plan['threads']),'observed_pilot_decisions':len(pilot_stats),'pilot_stats':pilot_stats,'consolidation_input':consolidation_input,'consolidation':consolidation,'databases':statuses}
print(json.dumps(result,ensure_ascii=False,indent=2))
