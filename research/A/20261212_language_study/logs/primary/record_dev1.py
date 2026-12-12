import json, pathlib, sys, hashlib, datetime
P=pathlib.Path
def now(): return datetime.datetime.now(datetime.timezone.utc)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dumps(a):return json.dumps(a,ensure_ascii=False,separators=(',',':'))
def load(p):return json.loads(p.read_text())
m=sorted([v for v in load(P('protocol/materials.json'))['materials'] if v['phase']=='dev1'],key=lambda v:v['batch'])
def files(j):
 v=m[int(j)-1];sid=v['source_id']; p=P('inputs')/(sid+'.json');d=load(p)
 return v,sid,p,[d['article'],*d['comments']],P('outputs/primary')/(sid+'.first.json'),P('outputs/m0')/(sid+'.json')
r=P('logs/primary');r.mkdir(parents=True,exist_ok=True)
task='/root/a_dev1_primary_retry2'

mode=sys.argv[1]
assert mode in ('first','m0')
ledger=r/'primary.ledger.jsonl'
def claim(k,s):
 subject,obj,stage,t,statement,*ee=s.split('|')
 ev=[]
 for q in ee:
  i,q=(q.split('~',1) if '~' in q else ('0',q));a=src[int(i)];field='text' if q in a['text'] else 'title'
  assert q and q in (a[field] or ''),(sid,k,q)
  ev.append(dict(source_id=a['source_id'],quote=q,field=field,start=a[field].index(q)))
 assert ev
 return dict(id='c'+str(k),subject=subject,object=obj,stage=stage,type=t,statement=statement,evidence=ev)
def question(s):
 q,c,x=s.split('|')
 return dict(question=q,discriminator=c,query=x,executed=False)
records=[]
for b in sys.stdin.read().strip().split('\n\n'):
 lines=b.strip().splitlines(); j=lines.pop(0);v,sid,p,src,first,m0=files(j)
 read=[x for x in map(json.loads,(r/'reads.jsonl').read_text().splitlines()) if x['source_id']==sid and x['mode']==mode][-1]
 assert sha(p)==read['input_sha256']
 if mode=='first':
  d=dict(source_id=sid,attempt=2,source_sha=src[0]['sha'],source_sha_scope='inputs.article.sha',article_sha256=v['article_sha256'],input_sha256=sha(p),batch=v['batch'],reader=dict(agent=task,model='gpt-6.3-astra',effort='xhigh'),read_sources=[a['source_id'] for a in src],process=lines.pop(0),claims=[],questions=[],uncertainties=[],research_value='')
  dst=first
 else:
  assert read['first_sha256']==sha(first)
  d=load(first);d['revision_delta']=[];d['primary_sha256']=sha(first);d['first_cost']=d.pop('cost');dst=m0
 for l in lines:
  if l.startswith('?'):d['questions'].append(question(l[1:]))
  elif l.startswith('!'):d['uncertainties'].append(l[1:])
  elif l.startswith('*'):d['research_value']=l[1:]
  elif l.startswith('@'):d['process']=l[1:]
  elif l.startswith('#'):
   act,ids,detail=l[1:].split('|')
   d['revision_delta'].append(dict(action=act,claims=ids.split(','),detail=detail))
  elif l.startswith('='):
   k,cs=l[1:].split(' ',1);d['claims'][int(k)-1]=claim(k,cs)
  else:d['claims'].append(claim(len(d['claims'])+1,l))
 assert all(d[a] for a in ('claims','questions','uncertainties','research_value','process'))
 if mode=='m0':
  assert d['revision_delta']
  for delta in d['revision_delta']:
   delta['evidence']=[e for c in d['claims'] if c['id'] in delta['claims'] for e in c['evidence']]
   assert delta['evidence']
 end=now()
 d['mode']=mode
 d['cost']=dict(article_chars=len(src[0]['text']),comment_chars=sum(len(a['text']) for a in src[1:]),comments=len(src)-1,first_reread_chars=len(first.read_text().strip()) if mode=='m0' else 0,read_command=read['cmd'],write_command='python3 '+' '.join(sys.argv)+' < author judgments (stdin)',started_utc=read['started_utc'],completed_utc=end.isoformat(),shared_batch_seconds_to_prepare=(end-datetime.datetime.fromisoformat(read['started_utc'])).total_seconds(),time_note='从本次共读命令至准备写入，组内区间重叠，不能累加。调用和输出字符见日志。',tokens=None,amount=None)
 assert not dst.exists()
 records.append((dst,d))
for dst,d in records:
 data=json.dumps(d,ensure_ascii=False,indent=2)+'\n'
 with dst.open('x') as z:z.write(data)
 row=dict(source_id=d['source_id'],mode=mode,attempt=2,reader=task,path=str(dst),sha256=sha(dst),locked_utc=now().isoformat(),output_chars=len(data),claims=len(d['claims']),references=sum(len(c['evidence']) for c in d['claims']),queries=len(d['questions']))
 with ledger.open('a') as z:z.write(dumps(row)+'\n')
 print(dumps(row))
