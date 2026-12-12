"""Display the full thread or lock a manually authored first reading. Run from study root."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys, time
def utc():
    return datetime.now(timezone.utc).isoformat()
def digest(b):
    return hashlib.sha256(b).hexdigest()
def raw(obj):
    return json.dumps(obj,ensure_ascii=False)
def log(file, row):
    with (logroot / file).open('a',encoding='utf-8') as f:
        print(raw(row),file=f,flush=True)
logroot=Path('logs/independent')
events='attempt2_reads.jsonl'
role='/root/a_dev1_independent_retry2'
mode=sys.argv[1]
mats=sorted([m for m in json.load(open('protocol/materials.json'))['materials'] if m['phase']=='dev1'],key=lambda x:x['batch'])
assert len(mats)==24
cmd="python3 logs/independent/attempt2.py "+' '.join(sys.argv[1:])
now=utc()
if mode=='read':
    numbers=[int(i) for i in sys.argv[2:]]
elif mode=='lock':
    submissions=json.load(sys.stdin)
    numbers=[int(i) for i in submissions]
else:
    raise ValueError(mode)
queue=[]
for n in numbers:
    assert 1<=n<=24
    m=mats[n-1]
    sid=m['source_id']
    path=Path('inputs')/(sid+'.json')
    b=path.read_bytes()
    pack=json.loads(b)
    a=pack['article']
    docs=[a,*pack['comments']]
    assert a['source_id']==sid
    assert m['article_sha256']==digest(json.dumps(a,ensure_ascii=False,sort_keys=True).encode())
    assert len(a['text'])==m['article_chars'] and len(docs)-1==m['comments'] and sum(len(x['text']) for x in docs[1:])==m['comment_chars']
    ids=[x['source_id'] for x in docs]
    if mode=='read':
        print(n,sid,a['year'],a['title'],a['meta'],a['sha'],sep=' | ')
        print(a['text'])
        for j,x in enumerate(docs[1:],1):
            print(j,x['source_id'],x['meta'],x['text'],sep=' | ')
        log(events,dict(agent=role,utc=now,command=cmd,shared_call_indices=numbers,source_id=sid,read_sources=ids,input_path=str(path),input_file_sha256=digest(b),article_chars=m['article_chars'],comments=m['comments'],comment_chars=m['comment_chars']))
        continue
    read=[r for r in map(json.loads,(logroot/events).read_text().splitlines()) if r['source_id']==sid]
    assert read and all(r['input_file_sha256']==digest(b) for r in read)
    p,items,questions,unknown,value=submissions[str(n)]
    claims=[]
    for k,(target,phase,kind,stmt,evidence,limit) in enumerate(items,1):
        cites=[]
        for j,q in evidence:
            field='title' if j==-1 else 'text'
            doc=docs[max(j,0)]
            first=doc[field].find(q)
            if first<0 or not q:
                raise ValueError((sid,k,j,q))
            cites.append(dict(source_id=doc['source_id'],source_sha=doc['sha'],field=field,start=first,end=first+len(q),quote=q))
        assert cites
        claims.append(dict(id=sid+'-I'+str(k).zfill(2),subject_object=target,stage=phase,kind=kind,statement=stmt,evidence=cites,basis_and_scope=limit))
    start=read[0]['utc']
    cost=dict(article_chars=m['article_chars'],comment_chars=m['comment_chars'],comments=m['comments'],read_commands=[r['command'] for r in read],shared_read_indices=[r['shared_call_indices'] for r in read],write_command=cmd+' < manual JSON via stdin',shared_write_indices=numbers,study_start_utc='2026-12-12T11:33:13+00:00',start_utc=start,record_utc=now,read_to_record_wall_s=(datetime.fromisoformat(now)-datetime.fromisoformat(start)).total_seconds(),timing_scope='首次显示至本次锁定请求，各篇窗口重叠，不累加。study_start为首个UTC实测时点，之前已开始读背景。',tokens=None,amount=None)
    obj=dict(source_id=sid,source_sha=a['sha'],article_sha256=m['article_sha256'],input_file_sha256=digest(b),batch=m['batch'],attempt='attempt2',reader=dict(agent=role,model='gpt-6.3-astra',effort='xhigh',channel='independent'),read_sources=ids,process=p,claims=claims,questions=[dict(question=q,change_evidence=e,query=query) for q,e,query in questions],uncertainties=unknown,research_value=value,cost=cost)
    out=Path('outputs/independent')/(sid+'.first.json')
    assert not out.exists()
    queue.append((out,obj))
for out,obj in queue:
    with out.open('x',encoding='utf-8') as f:
        print(json.dumps(obj,ensure_ascii=False,indent=2),file=f)
    record=out.read_bytes()
    row=dict(source_id=obj['source_id'],batch=obj['batch'],attempt='attempt2',agent=role,file=str(out),sha256=digest(record),source_sha=obj['source_sha'],article_sha256=obj['article_sha256'],input_file_sha256=obj['input_file_sha256'],utc=utc(),input_read_log=str(logroot/events),output_chars=len(record.decode()),output_bytes=len(record),command=cmd)
    log('ledger.jsonl',row)
    print(row['source_id'],row['sha256'],row['utc'])
