"""Create four read-only A00 batch 2 first judgments. Never rewrites a lock."""
from run import *
seed_manifest=D.parents[2]/'seed_manifest.json'
assert sha(seed_manifest.read_bytes())=='34680f9aff248c59e2c25b12a71762ae358814838b26241d9b10f8422a4d4d5c'
seeds=[s for s in json.loads(seed_manifest.read_text())['seeds'] if s['batch']==2]
def anchor(row,quote,field="text"):
    start=row[field].index(quote)
    return dict(source_id=row['source_id'],source_sha=row['sha'],field=field,start=start,end=start+len(quote),quote=quote)
def save(i,process,claims,questions,unknown,value,check):
    s=seeds[i-1]
    t=s['thread_id']
    docs=read(t)
    cost=next(json.loads(l) for l in (D/'commands.jsonl').read_text().splitlines() if json.loads(l)['id']=='s'+str(i))
    assert s['evidence']==cost['read_sources']=={x['source_id']:x['sha'] for x in docs}
    cost.pop('read_sources')
    result=dict(task='A00/batch2',input_commit='292b5c78a8db503e1d27160662e30bcdcfc10497',source_id=t,source_sha=docs[0]['sha'],
        title=docs[0]['title'],source_year=docs[0]['year'],reader=dict(agent='/root/a_batch2_reader',model='gpt-6.3-astra',effort='xhigh',configuration_source='Main 派工'),
        read_sources=list(s['evidence']),source_hashes=s['evidence'],coverage='标题、正文和现存评论全文，评论序号按采集行序，不推定说话者身份或回复顺序',
        process=process,claims=[],questions=[],uncertainties=unknown,research_value=value,pre_lock_summary_audit=check,
        cost=dict(**cost,tokens=None,amount=None,wall_scope='起止为 thread 工具调用，批次墙钟另计'))
    for label,when,typ,statement,*quotes in claims:
        result['claims'].append(dict(id=label,subject_stage=when,evidence_type=typ,statement=statement,
            evidence=[anchor(docs[x[0]],*x[1:]) if isinstance(x,tuple) else anchor(docs[0],x) for x in quotes]))
    for label,q,change,queries in questions:
        result['questions'].append(dict(id=label,question=q,discriminating_evidence=change,queries=queries))
    path=D/(t+'.first.json')
    with path.open('x') as f:
        print(json.dumps(result,ensure_ascii=False,indent=2),file=f)
    lock=dict(file=path.name,sha256=sha(path.read_bytes()),chars=len(path.read_text()),agent=result['reader'],locked=now())
    append('locks.jsonl',lock)
    print(lock)
