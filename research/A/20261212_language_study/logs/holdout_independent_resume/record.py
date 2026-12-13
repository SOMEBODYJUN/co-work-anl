"""I v3. Run under research/A/20261212_language_study. Exact excerpts indexed by Unicode [start,end)."""
from pathlib import Path
from datetime import datetime,timezone
import json,sys,hashlib,re,traceback
D=Path('logs/holdout_independent_resume')
def now(): return datetime.now(timezone.utc).isoformat()
def dump(a):return json.dumps(a,ensure_ascii=False)
def sha(a):return hashlib.sha256(a).hexdigest()
def log(f,v):
    with (D/f).open('a') as stream:print(dump(v),file=stream)
begin=now()
mode,num=sys.argv[1:]; n=int(num); assert 3<=n<=24
cmd='python3 '+' '.join(sys.argv)
item=[i for i in json.load(open('protocol/materials.json'))['materials'] if i['phase']=='holdout'][n-1]
sid=item['source_id']
data=Path(f'inputs/{sid}.json').read_bytes()
raw=json.loads(data)
A=raw['article']; C=raw['comments']; docs=[A,*C]
ids=[i['source_id'] for i in docs]
assert sid==ids[0] and len(A['text'])==item['article_chars'] and len(C)==item['comments'] and sum(len(i['text']) for i in C)==item['comment_chars']
logdata=dict(n=n,source_id=sid,utc=begin,command=cmd,input_sha256=sha(data))
reader=dict(agent='/root/holdout_independent_resume',model='gpt-6.3-astra',effort='xhigh',configuration_source='Main派工',role='independent',handoff='第1、2篇由前次同臂研究者锁定，仅历史交接，未读其原文或判断。第3至24篇由本次独立新会话首读。')
if mode=='read':
    view='\n'.join(f"[{k}] {dump({u:v for u,v in i.items() if u not in ('text','sha')})}\n{i['text']}" for k,i in enumerate(docs))+'\n'
    log('reads.jsonl',dict(**logdata,read_sources=ids,display_chars=len(view),article_chars=item['article_chars'],comment_count=len(C),comment_chars=item['comment_chars']))
    print(view,end='');sys.exit()
assert mode=='lock'
def cite(ref):
    match=re.fullmatch(r'(?:(\d+|t):)?(.+)',ref,flags=re.S)
    key,val=match.groups(); doc=docs[0 if key in (None,'t') else int(key)]
    field='title' if key=='t' else 'text'; val=val.replace('↵','\n')
    off=doc[field].find(val)
    assert off>=0,ref
    return dict(source_id=doc['source_id'],field=field,start=off,end=off+len(val),quote=val)
def build():
    reads=[e for e in map(json.loads,(D/'reads.jsonl').read_text().splitlines()) if e['source_id']==sid]
    assert reads and all(r['input_sha256']==sha(data) for r in reads)
    cost=dict(start_utc=reads[0]['utc'],end_utc=begin,elapsed_seconds=(datetime.fromisoformat(begin)-datetime.fromisoformat(reads[0]['utc'])).total_seconds(),article_chars=item['article_chars'],comment_chars=item['comment_chars'],comment_count=len(C),display_chars=sum(i['display_chars'] for i in reads),commands=[i['command'] for i in reads]+[cmd],tokens=None,amount=None,scope='首次完整展示至提交首读判断。字符为展示的完整输入（含元信息），不含共同背景和调用命令本身。失败另记。')
    claims=[]; questions=[]; unc=[]; value=[]; proc=[]
    for l in sys.stdin.read().splitlines():
        if not l: continue
        k,*a=l.split('|')
        if k=='P':proc.append(a[0]); assert len(a)==1
        elif k=='U':unc.append(a[0]); assert len(a)==1
        elif k=='V':value.append(a[0]); assert len(a)==1
        elif k=='Q':
            q,ev,query=a
            questions.append(dict(question=q,change_evidence=ev,query=query,executed=False))
        else:
            sub,obj,stage,st,refs,bound=a
            claims.append(dict(id=f'I{len(claims)+1:02}',subject=sub,object=obj,stage=stage,kind=k,statement=st,evidence=[cite(i) for i in refs.split('~')],basis_and_limits=bound))
    assert proc and claims and questions and unc and value
    return dict(source_id=sid,source_sha=A['sha'],materials_article_sha256=item['article_sha256'],input_sha256=sha(data),reader=reader,read_sources=ids,read_sha={d['source_id']:d['sha'] for d in docs},citation_index='Unicode, 0-based, [start,end), in indicated input field',process='\n'.join(proc),claims=claims,questions=questions,uncertainties=unc,research_value='\n'.join(value),cost=cost)
try:
    payload=build()
    dest=Path(f'outputs/independent/{sid}.first.json')
    content=json.dumps(payload,ensure_ascii=False,indent=2)+'\n'
    with dest.open('x') as f:f.write(content)
    digest=sha(dest.read_bytes())
    assert digest==sha(content.encode())
    result=dict(**logdata,path=str(dest),sha256=digest,locked_utc=now(),chars=len(content),claims=len(payload['claims']),quotes=sum(len(c['evidence']) for c in payload['claims']))
    log('ledger.jsonl',result);print(dump(result))
except Exception as e:
    log('failures.jsonl',dict(**logdata,failure=repr(e)))
    raise
