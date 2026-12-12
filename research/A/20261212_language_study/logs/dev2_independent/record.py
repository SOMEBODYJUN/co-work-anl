"""From study root. Direct text display, quote coordinates and lock for manually authored records only."""
import sys, json, datetime as dt, hashlib, shlex
from pathlib import Path
root=Path(__file__).resolve().parents[2]
assert Path.cwd()==root
log=Path("logs/dev2_independent")
rows=[a for a in json.loads(Path('protocol/materials.json').read_text())['materials'] if a['phase']=='dev2']
utc=lambda:dt.datetime.now(dt.timezone.utc).isoformat()
def dump(d):return json.dumps(d,ensure_ascii=False)
def sha(b):return hashlib.sha256(b).hexdigest()
def append(path,d):
 with path.open('a') as f:f.write(dump(d)+'\n')
def readlog(p):
 return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []
def show(n,part):
 a,ds=load(n)
 t=utc(); sid=a['source_id']
 start,end=(map(int,part.split("-")) if part else (0,len(ds[0]['text'])))
 assert 0<=start<end<=len(ds[0]['text'])
 shown=[]
 for i,d in enumerate(ds):
  txt=d['text'] if i else d['text'][start:end]
  h=' '.join([str(n)+'#'+str(i),d['source_id'],str(d['year']),str(d['title']) if not i else '',d['meta']])
  shown.append(h+'\n'+txt+'\n')
 out=''.join(shown)
 print(out,end='')
 append(log/'display.jsonl',dict(source_id=sid,started_utc=t,cmd=cmd,article_slice=[start,end],comments=len(ds)-1,display_chars=len(out),text_chars=(end-start)+sum(len(d['text']) for d in ds[1:])))
def load(n):
 assert 1<=n<=len(rows)
 a=rows[n-1]; f=json.loads(Path('inputs',a['source_id']+'.json').read_text())
 ds=[f['article']]+f['comments']
 assert sha(json.dumps(ds[0],ensure_ascii=False,sort_keys=True).encode())==a['article_sha256']
 assert len(ds[0]['text'])==a['article_chars'] and len(ds)-1==a['comments'] and sum(len(d['text']) for d in ds[1:])==a['comment_chars']
 return a,ds
def evidence(q,ds):
 num,sep,rest=q.partition(':')
 if not sep or not (num.isdigit() or num=='T'):num,rest='0',q
 d=ds[0 if num=='T' else int(num)]
 field='title' if num=='T' else 'text'
 assert rest and rest in d[field],(num,rest)
 start=d[field].index(rest)
 return dict(source_id=d['source_id'],field=field,quote=rest,start=start,end=start+len(rest),source_sha=d['sha'])
def record(n,lines):
 a,ds=load(n); sid=a['source_id']
 reads=[d for d in readlog(log/'display.jsonl') if d['source_id']==sid]
 assert set(range(a['article_chars']))==set(i for d in reads for i in range(*d['article_slice']))
 claims=[]; questions=[]; misc={};unc=[]
 for line in lines.splitlines():
  if not line:continue
  parts=line.split('|')
  if parts[0] in ('P','V','U'):
   assert len(parts)==2
   if parts[0]=='U':unc.append(parts[1])
   else:misc[parts[0]]=parts[1]
  elif parts[0]=='Q':
   _,q,change,query=parts
   questions.append(dict(question=q,change_evidence=change,query=query,executed=False))
  else:
   obj,stage,kind,statement,*quotes=parts
   assert quotes
   claims.append(dict(id='I%02d'%(len(claims)+1),subject=obj,stage=stage,kind=kind,statement=statement,evidence=[evidence(q,ds) for q in quotes]))
 assert claims and questions and unc
 end=utc()
 cost=dict(started_utc=reads[0]['started_utc'],completed_utc=end,article_chars=a['article_chars'],comment_chars=a['comment_chars'],comments=a['comments'],source_text_display_chars=sum(d['text_chars'] for d in reads),display_chars=sum(d['display_chars'] for d in reads),draft_display_chars=0,display=reads,write_command=cmd+' (stdin: agent text)',tokens=None,price=None)
 d=dict(source_id=sid,source_sha=ds[0]['sha'],reader=dict(agent='/root/dev2_independent',model='gpt-6.3-astra',effort='xhigh'),read_sources=[x['source_id'] for x in ds],process=misc['P'],claims=claims,questions=questions,uncertainties=unc,research_value=misc['V'],cost=cost)
 path=Path('outputs/independent',sid+'.first.json')
 data=json.dumps(d,ensure_ascii=False,indent=2)+'\n'
 with path.open('x') as f:f.write(data)
 lock=dict(path=str(path),source_id=sid,sha256=sha(path.read_bytes()),locked_utc=utc(),artifact_chars=len(data),claims=len(claims),evidence_refs=sum(len(c['evidence']) for c in claims))
 append(log/'ledger.jsonl',lock)
 print(dump(lock))
def verify():
 locks=readlog(log/'ledger.jsonl')
 for lock in locks:
  path=Path(lock['path']);assert sha(path.read_bytes())==lock['sha256']
  d=json.loads(path.read_text())
  a,ds=load(next(i for i,r in enumerate(rows,1) if r['source_id']==d['source_id']))
  assert d['source_sha']==ds[0]['sha'] and d['read_sources']==[x['source_id'] for x in ds]
  for c in d['claims']:
   for e in c['evidence']:
    s=ds[d['read_sources'].index(e['source_id'])]
    assert s['sha']==e['source_sha'] and s[e['field']][e['start']:e['end']]==e['quote']
 print('verified',len(locks),'dev2 independent snapshots,',sum(r['evidence_refs'] for r in locks),'citations')
cmd=shlex.join(['python3']+sys.argv)
op=sys.argv[1]
if op=='show':
 for s in sys.argv[2:]:
  n,_,part=s.partition(':');show(int(n),part)
elif op=='lock':
 n=int(sys.argv[2]); inp=sys.stdin.read()
 try:record(n,inp)
 except Exception as e:
  append(log/'failed_checks.jsonl',dict(at=utc(),command=cmd,error=str(e)))
  raise
elif op=='verify':verify()
