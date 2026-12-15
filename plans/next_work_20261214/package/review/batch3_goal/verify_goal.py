"""Third design review, read-only diagnosis of the pre-revision snapshot.
Usage: python3 -B verify_goal.py /path/to/repository /path/to/plan > goal_checks.json
No full research run, refits, or re-labels to production inputs.
"""
import sys,hashlib,json,csv,re,collections,itertools,math,statistics
from pathlib import Path
from fractions import Fraction
R,P=map(Path,sys.argv[1:3])
def rows(f):
    with f.open(encoding='utf-8-sig',newline='') as fp: return list(csv.DictReader(fp))
def lines(f):
    with f.open(encoding='utf-8',newline='\n') as fp: return [json.loads(l) for l in fp if l.strip()]
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def counts(data):return dict(collections.Counter(data))
tr=rows(P/'evidence/history/history_trace.csv')
h=lines(R/'research/synthesis/history_disposition.jsonl')
tk=rows(P/'TASK_CLAIMS.csv')
idx=json.loads((P/'TASK_INDEX.json').read_text())
rids={p.stem for p in (R/'prompts/history/user').glob('R*.md')}
jobs={d['task_id'] for d in tk}
summary={'scope':'Third review of a local snapshot. No launch of A/B production. Static table checks, corpus metadata scan, one author reread, and limited counterfactual calculations.'}
hist={'by_kind':counts(d['kind'] for d in tr),'by_classification':counts(d['classification'] for d in tr if d['id'].startswith('H')),
      'source_path_mismatches_before_archive_map':[],'source_sha_or_line_errors_after_archive_map':[],'ledger_mismatches':[], 'unknown_jobs':[],
      'existing_user_files':len(rids),'user_id_difference':sorted(rids.symmetric_difference({d['id'] for d in tr if d['id'].startswith('R')})),
      'absent_R_count':len({f'R{i:03d}' for i in range(1,97)}-rids),
      'unique_entries':len({d['id'] for d in tr}),'H_ids_in_work':[d['id'] for d in tr if d['classification']=='在办'],
      'withdrawn':[d['id'] for d in tr if d['classification']=='撤回']}
for d in tr:
    if d['source']=='SHARED_CONTEXT_v1.md':
        if not (P/d['source']).is_file():hist['source_path_mismatches_before_archive_map'].append(d['id'])
        f=P/'archive/design'/d['source']
    else:
        f=R/d['source']
    limits=list(map(int,d['lines'].split('-')))
    if not f.is_file() or sha(f)!=d['source_sha256'] or not (0<min(limits)<=max(limits)<=len(f.read_text().split('\n'))):hist['source_sha_or_line_errors_after_archive_map'].append(d['id'])
    tags={d['job'],*d['related_jobs'].split(',')}-{''}
    if tags-jobs:hist['unknown_jobs'].append([d['id'],sorted(tags-jobs)])
    if d['id'].startswith('H'):
        old=h[int(d['ledger_line'])-1]
        for k,v in {'id':'ledger_id','original_doc':'source_doc_id','original_anchor':'source_section_or_lines',
                    'original_sha256':'source_sha256','historical_status':'current_disposition_status',
                    'historical_disposition':'disposition','lesson':'specific_lesson_or_error'}.items():
            if d[k]!=old[v]:hist['ledger_mismatches'].append([d['id'],k])
summary['history']=hist
summary['tickets']={'rows':len(tk),'distinct_ids':len(jobs),'status':counts(d['status'] for d in tk),
 'index_matches':len(idx)==len(tk) and all(all(a[k]==v for k,v in b.items()) for a,b in zip(tk,idx)),
 'missing_prompt_links':[s for d in tk for s in d['prompts'].split('; ') if not (P/s).is_file()],
 'initially_available':[d['task_id'] for d in tk if d['status']=='ready'],
 'one_row_for_two_sides':[d['task_id'] for d in tk if d['task_id'] in ('G00','G01')]}
A=lines(R/'data/sources/articles.jsonl')
C=lines(R/'data/sources/comments.jsonl')
sizes={a['thread_id']:len(a['title'] or '')+len(a['text']) for a in A}
for c in C:sizes[c['thread_id']]+=len(c['text'])
# Reproduce only the grouping logic of the legacy A corpus masking function, not people.
parents={k:k for k in sizes}
def root(x):
    if parents[x]!=x: parents[x]=root(parents[x])
    return parents[x]
keys={}
for a in A:
    m=json.loads(a['meta']);sid=a['thread_id']
    tags=[]
    if m.get('platform') and m.get('author_key_hash'):tags.append(('author',m['platform'],m['author_key_hash']))
    if a['text'].strip():tags.append(('body',hashlib.sha256(re.sub(r'\s+','',a['text']).encode()).hexdigest()))
    for k in tags:
        prev=keys.setdefault(k,sid)
        parents[root(sid)]=root(prev)
fam=collections.defaultdict(list)
for k,n in sizes.items():fam[root(k)].append(n)
def pack(lengths):
    out=[];n=0;total=0
    for x in lengths:
        if n>0 and (total+x>12000 or n==8):
            out.append((n,total));n=0;total=0
        n+=1;total+=x
    if n:out.append((n,total))
    return out
ordered=[sizes[s] for s in sorted(sizes)]
pks=pack(ordered)
ws=[ordered[i:i+32] for i in range(0,len(ordered),32)]
summary['workload']={'unit':'Unicode code points of title, article text, collected comments. Not token count or time.',
 'article_count':len(A),'comment_count':len(C),'sum_chars':sum(sizes.values()),'largest_thread':max(sizes.values()),
 'oversized':sum(n>12000 for n in ordered),'packs_in_id_order':len(pks),'zero_body':sum(not a['text'].strip() for a in A),
 'family_by_A_frozen_mask_logic':{'families':len(fam),'multi_thread_families':sum(len(ns)>1 for ns in fam.values()),
 'max_threads_in_one_family':max(map(len,fam.values())),'max_threads_in_eight_families':sum(sorted(map(len,fam.values()),reverse=True)[:8]),
 'max_chars_in_eight_families':sum(sorted(map(sum,fam.values()),reverse=True)[:8]),'max_chars_in_eight_single_seeds_from_different_families':sum(sorted(map(max,fam.values()),reverse=True)[:8])},
 'sensitivity_if_32_per_window_in_id_order':{'windows':len(ws),'last_threads':len(ws[-1]),
 'minimum_full_chars':min(sum(w) for w in ws if len(w)==32),'maximum_chars':max(sum(w) for w in ws),
 'maximum_untriggered_draw_if_no_triggers_all_windows':sum(min(len(w),8) for w in ws),
 'stress_test_only':'No routing or review policy imposed. Windows may cut a reading pack.'},
 'sampling_sanity':{'setup':'Hypothetical 32 nontriggered threads with one particular member of the preexisting agreement stratum, not covered by zero/new extra selection. Uniform draw of eight without replacement.', 'chance_of_missing_that_one':math.comb(31,8)/math.comb(32,8)}}
b=R/'research/B/20261213_quant_study/joint_followup/structure/transfer/results/ledger.csv'
ledger=rows(b); wide=rows(R/'data/current/application_analysis_wide.csv')
pid='R02:ZH-BC82B0150B:author'
sid='ZH-BC82B0150B'
ln,art=next((i,a) for i,a in enumerate(A,1) if a['source_id']==sid)
def anchor(phrase):
    start=art['text'].index(phrase)
    return [start,start+len(phrase),phrase]
def calculate(use_program):
    blocks=collections.defaultdict(lambda:{'CS':[],'STAT':[]})
    changes=[]
    eligible=[r for r in ledger if r['used']=='True' and r['partition']=='development']
    for r in eligible:
        side={'CS':'CS','AI':'CS','math':'STAT','stats':'STAT'}.get(r['direction'])
        if use_program and r['person_id']==pid and r['stage']=='pre' and r['direction']=='':
            side={'计算机':'CS','应用统计':'STAT'}.get(r['program']);changes.append(r['application_id'])
        if side:blocks[r['person_id'],r['stage']][side].append(int(r['y']))
    paired={k:d for k,d in blocks.items() if d['CS'] and d['STAT']}
    vals=collections.defaultdict(list)
    for (p,t),d in paired.items():
        vals[p].append(Fraction(sum(d['CS']),len(d['CS']))-Fraction(sum(d['STAT']),len(d['STAT'])))
    cs=[v for d in paired.values() for v in d['CS']]
    st=[v for d in paired.values() for v in d['STAT']]
    return {'people':len(vals),'person_stages':len(paired),'events':len(cs)+len(st),'prestage_author_included':(pid,'pre') in paired,
     'CS':[sum(cs),len(cs)],'math_or_stats':[sum(st),len(st)], 'person_delta_pp':float(100*statistics.mean(statistics.mean(v) for v in vals.values())),
     'pooled_delta_pp':100*(statistics.mean(cs)-statistics.mean(st)),'rows_reconsidered':changes,
     'eligible_prior_to_direction':len(eligible),'all_eligible_person_stages':len({(r['person_id'],r['stage']) for r in eligible}),
     'eligible_with_unrecognized_direction':sum(r['direction'] not in ('CS','AI','math','stats') for r in eligible)}
summary['b02']={'scope':'Illustrative one-source perturbation holding old endpoints and remaining labels. No correction of the old benchmark, causal interpretation, or new-person validation.',
 'source':sid,'article_LF_line':ln,'sha_of_article_record':art['sha'],'comments':sum(c['thread_id']==sid for c in C),
 'anchors_unicode_zero_based_in_text':[anchor(s) for s in ['投学校的时候投了两个方向，应用统计和计算机方向','预推免湖南大学（计算机~海群）','上海大学-计算机（未交材料）','苏州大学-计算机（机试过了，导师推荐制）','南航计算机是否获得推免资格','湖南大学-计算机','重庆大学-应统群面','中南财-应统没有问什么专业问题']],
 'ledger':[{**{'line':i},**{k:r[k] for k in ['application_id','stage','program','direction','contrast','used','partition','y','evidence_level']}} for i,r in enumerate(ledger,2) if r['person_id']==pid],
 'wide_pre':[{k:r[k] for k in ['application_id','submission_states','program','include','activity_entry_value','activity_entry_inferred','activity_entry_observed','include_current_supported_inference']} for r in wide if r['person_id']==pid and r['phase']=='pre_recommendation'],
 'old':calculate(False),'if_only_five_programs_accepted_for_old_endpoint':calculate(True)}
summary['inputs_sha256']={str(f.relative_to(root)):sha(f) for root,files in ((P,['TASK_CLAIMS.csv','TASK_INDEX.json','evidence/history/history_trace.csv','archive/design/SHARED_CONTEXT_v1.md']),(R,['data/sources/articles.jsonl','data/sources/comments.jsonl','data/current/application_analysis_wide.csv','research/synthesis/history_disposition.jsonl',str(b.relative_to(R)), 'research/A/20261212_language_study/tools/corpus.py'])) for name in files for f in [root/name]}
# Small known-answer checks demand neither fresh NLP nor background services.
summary['workload']['title_only_examples']=[{k:r[k] for k in ('source_id','title')} for r in A if not r['text'].strip() and sizes[r['thread_id']]==len(r.get('title') or '')]
f=P/'evidence/experiments/reading/logs/claim_versions.json'
cv=json.loads(f.read_text())
docs={x['source_id']:x for x in A+C}
for e in cv['evidence']:
    d=docs[e['id']]
    assert d[e['field']][e['start']:e['end']]==e['quote'] and d['sha']==e['sha']
versions={x['id']:x for x in cv['claim_versions']}
heads=set(versions)-{x.get('prior') for x in versions.values()}
def ancestors(i):
    while i:
        yield i
        i=versions[i].get('prior')
def findclaims(word):
    snippets=[e['key'] for e in cv['evidence'] if word in e['quote']]
    return {'matching_evidence':snippets,
       'literal_in_current_statement':sorted(i for i in heads if word in versions[i]['claim']),
       'direct_current_evidence_only':sorted(i for i in heads if set(snippets)&set(versions[i]['evidence'])),
       'candidate_current_versions_via_ancestor_evidence':sorted(i for i in heads if any(set(snippets)&set(versions[j]['evidence']) for j in ancestors(i)))}
summary['claim_lookup']={'scope':'Known examples. For this check heads of the three-version chain are treated as current. Candidate link only. Do not blindly transfer old support to new versions.',
    'source':str(f.relative_to(P)),'versions':list(versions),'quotes_confirmed':len(cv['evidence']),
    'queries':{term:findclaims(term) for term in ['就业推荐表','秋招','换导师']}}
summary['inputs_sha256'][str(f.relative_to(P))]=sha(f)
table_paths=['final_joint/results/matrix.csv','continuation/gate_contrast_next/results/paths.csv','joint_followup/credentials/results/matrix.csv']
tables={}
for f in table_paths:
    path=R/'research/B/20261213_quant_study'/f
    summary['inputs_sha256'][str(path.relative_to(R))]=sha(path)
    tables[f]=rows(path)
def unique(t,n):
    return {r[n] for r in tables[t]}-{'','?','NA','None','unknown'}
summary['b03']={'scope':'Existing table IDs only. Source cooccurrence is a search lead. Neither IDs nor family count verifies co-observation.',
    'tables':[{'name':f,'rows':len(tables[f]),'family_count':len(unique(f,'family'))} for f in tables],
    'pairs':[{'a':i,'b':j,'common_family_ids':sorted(unique(i,'family')&unique(j,'family')),'common_explicit_app_ids':sorted(unique(i,'application_id')&unique(j,'application_id'))}
             for i,j in itertools.combinations(tables,2)]}
print(json.dumps(summary,ensure_ascii=False,indent=2))
