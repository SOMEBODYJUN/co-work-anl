"""From study root: python3 logs/holdout_primary_resume/record.py read|lock N p|m|e. lock consumes JSON stdin.
Stage read displays each text uncut and all previous semantic content, excluding ledger/cost metadata.
'+' takes [kind, subject & stage, claim, exact excerpt(s), optional boundary]. No automatic research."""
from pathlib import Path
import json,sys,datetime,hashlib,traceback
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def encode(d):return json.dumps(d,ensure_ascii=False,separators=(',',':'))
def load(p):return json.loads(p.read_text())
def log(f,d):
 with (root/f).open('a') as h:h.write(encode(d)+'\n')
root=Path('logs/holdout_primary_resume')
def run():
 t=now()
 op,k,s=sys.argv[1:]; ix=int(k)-1; a='pme'.index(s)
 items=[x for x in load(Path('protocol/materials.json'))['materials'] if x['phase']=='holdout']
 assert len(items)==24 and 2<=ix<24
 item=items[ix]; sid=item['source_id']
 p=Path('inputs',sid+'.json'); inp=load(p); art=inp['article']; com=inp['comments']; docs=[art]+com
 paths=[Path('outputs/primary',sid+'.first.json'),Path('outputs/m0',sid+'.json'),Path('outputs/m0_extra',sid+'.json')]
 out=paths[a]; prev=paths[a-1] if a else None; stage=out.parent.name
 assert hashlib.sha256(json.dumps(art,ensure_ascii=False,sort_keys=True).encode()).hexdigest()==item['article_sha256'] and len(art['text'])==item['article_chars'] and len(com)==item['comments'] and sum(len(c['text']) for c in com)==item['comment_chars']
 assert not out.exists()
 history=[json.loads(z) for z in (root/'locks.jsonl').read_text().splitlines()] if (root/'locks.jsonl').exists() else []
 assert len(history)==(ix-2)*3+a
 if prev:assert history[-1]['sha256']==sha(prev)
 cm='python3 '+' '.join(sys.argv)
 if op=='read':
  lines=[]
  for n,d in enumerate(docs):
   lines.append(str(n)+' '+encode({i:j for i,j in d.items() if i not in ['sha','text']}));lines.append(d['text'])
  source='\n'.join(lines)+'\n'; print(source,end='')
  draft=''
  if prev:
   old=load(prev)
   draft=encode({key:v for key,v in old.items() if key not in ['cost','reader','source_sha','previous_sha','read_sources','claims']})+'\n'
   for c in old['claims']:draft+=encode([c['id'],c['kind'],c['scope'],c['statement'],[(e['source_id'],e['quote']) for e in c['evidence']],c.get('basis','')])+'\n'
   print(draft,end='')
  log('reads.jsonl',dict(source_id=sid,stage=stage,started_utc=t,command=cm,source_display_chars=len(source),draft_display_chars=len(draft),previous_sha=sha(prev) if prev else None,source_file_sha256=sha(p)))
  return
 assert op=='lock'
 reads=[z for z in map(json.loads,(root/'reads.jsonl').read_text().splitlines()) if z['source_id']==sid and z['stage']==stage]
 assert reads and reads[-1]['source_file_sha256']==sha(p)
 request=sys.stdin.read()
 x=json.loads(request)
 if prev:
  d=load(prev)
  for i in ('cost','revision_delta'):d.pop(i,None)
  d.update(previous_sha=sha(prev),previous_path=str(prev),revision_delta=x.pop('d'))
 else:
  d=dict(source_id=sid,source_sha=art['sha'],manifest_article_sha256=item['article_sha256'],reader={'agent':'/root/holdout_primary_resume','model':'gpt-6.3-astra','effort':'xhigh','config_source':'Main assignment / protocol, runtime metadata not exposed'},read_sources=[z['source_id'] for z in docs],claims=[],queries_executed=[],question_status='proposed only')
 d['stage']=stage
 for key,col in [('p','process'),('v','research_value'),('u','uncertainties')]:
  if key in x:d[col]=x.pop(key)
  assert d[col]
 def qs(ar):return [dict(question=q,evidence_to_change=b,query=w) for q,b,w in ar]
 if 'q' in x:d['questions']=qs(x.pop('q'))
 assert 'questions' in d
 if 'q+' in x:d['questions']+=qs(x.pop('q+'))
 def claim(n,r):
  kind,scope,st,quotes,*reason=r
  ev=[]
  for q in ([quotes] if isinstance(quotes,str) else quotes):
   m,b=q if isinstance(q,list) else (0,q)
   assert b and b in docs[m]['text'],[m,b]
   ev.append(dict(source_id=docs[m]['source_id'],quote=b))
  c=dict(id=n,kind=kind,scope=scope,statement=st,evidence=ev)
  if reason:c['basis']=reason[0]
  return c
 for n,r in x.pop('~',{}).items():d['claims'][int(n)-1]=claim(int(n),r)
 for c in x.pop('+',[]):d['claims'].append(claim(len(d['claims'])+1,c))
 assert not x
 end=now();dt=datetime.datetime.fromisoformat(end)-datetime.datetime.fromisoformat(reads[0]['started_utc'])
 cost=dict(started_utc=reads[0]['started_utc'],ended_utc=end,wall_seconds=dt.total_seconds(),article_chars=len(art['text']),comments=len(com),comment_chars=sum(len(c['text']) for c in com),commands=[r['command'] for r in reads]+[cm+' < JSON stdin'],source_display_chars=sum(r['source_display_chars'] for r in reads),draft_display_chars=sum(r['draft_display_chars'] for r in reads),input_file_sha256=sha(p),stdin_chars=len(request),tokens=None,price=None)
 cost.update(completed_utc=end,displayed_chars=cost['source_display_chars']+cost['draft_display_chars'])
 d['cost']=cost
 txt=json.dumps(d,ensure_ascii=False,indent=1)+'\n'
 out.parent.mkdir(parents=True,exist_ok=True)
 with out.open('x') as h:h.write(txt)
 z=dict(source_id=sid,stage=stage,path=str(out),sha256=sha(out),output_chars=len(txt),locked_utc=now(),previous_sha=sha(prev) if prev else None,**cost)
 log('locks.jsonl',z)
 print(sid,stage,z['sha256'],len(txt),dt.total_seconds())
try:run()
except Exception:
 log('errors.jsonl',dict(utc=now(),argv=sys.argv,error=traceback.format_exc()))
 raise
