"""Display assigned originals, check literal evidence, serialize human readings and log actual costs. Run from study dir."""
from pathlib import Path as P
import json,hashlib,sys,datetime,subprocess
here=P('logs/dev2_primary')
def dump(d):return json.dumps(d,ensure_ascii=False,separators=(',',':'))
def tm():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def log(name,obj):
 with (here/(name+'.jsonl')).open('a') as h:h.write(dump(obj)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(p):return json.loads(p.read_text())
def ledger(name):return [json.loads(s) for s in (here/(name+'.jsonl')).read_text().splitlines()]
def check(p):
 r=next(r for r in ledger('locks') if r['path']==str(p))
 assert sha(p)==r['sha256']
 return get(p)
def validate(out,src):
 assert out['source_sha']==src[0]['sha'] and out['read_sources']==[a['source_id'] for a in src]
 assert len({row['id'] for row in out['claims']})==len(out['claims'])
 for row in out['claims']:
  assert row['evidence']
  for q in row['evidence']:
   a=next(a for a in src if a['source_id']==q['source_id'])
   assert a[q['field']][q['start']:q['end']]==q['quote'] and q['quote']
def fmt(row):
 def ref(q):
  pref='t' if q['field']=='title' else q['source_id'].split('-')[-1].lstrip('0') if ':comment-' in q['source_id'] else ''
  return pref+'@'+q['quote'] if pref else q['quote']
 return '|'.join([row['id'],row['subject_stage'],row['type'],row['statement'],*map(ref,row['evidence'])])
def display(o):
 return '\n'.join([o['process'],*map(fmt,o['claims']),dump(o['questions']),dump(o['uncertainties']),o['research_value'],dump(o.get('revision_delta',[]))])+'\n'
def make(row,src):
 i,sub,typ,s,*ev=row.split('|')
 quotes=[]
 for e in ev:
  pre,sep,q=e.partition('@')
  if not sep or (pre!='t' and not pre.isdigit()):q=e;pre=''
  a=src[int(pre) if pre.isdigit() else 0]
  field='title' if pre=='t' else 'text'
  assert q and q in a[field],(i,e)
  ix=a[field].index(q)
  quotes.append(dict(source_id=a['source_id'],field=field,quote=q,start=ix,end=ix+len(q)))
 assert quotes
 return dict(id=i,subject_stage=sub,type=typ,statement=s,evidence=quotes)
cmd='python3 '+' '.join(sys.argv)
action=sys.argv[1]
ix=int(sys.argv[2])
m=[r for r in get(P('protocol/materials.json'))['materials'] if r['phase']=='dev2']
arms=['primary','m0','m0_extra']
def path(s,k):return P('outputs')/arms[k]/(s+('.first' if k==0 else '')+'.json')
def load(s):
 a=get(P('inputs')/(s+'.json'))
 return [a['article']]+a['comments']
if action=='push':
 paths=[]
 for j in [ix,ix+1]:
  s=m[j]['source_id']
  for k in range(3):
   p=path(s,k);validate(check(p),load(s));paths.append(p)
 paths.append(here);rcpt=P('logs/publications/dev2_primary')
 if rcpt.exists():paths.append(rcpt)
 base=P('research/A/20261212_language_study')
 raise SystemExit(subprocess.run(['python3','tools/publish_progress.py','--actor','dev2_primary','-m',sys.argv[3],*[str(base/p) for p in paths]]).returncode)
sid=m[ix]['source_id'];src=load(sid);a=src[0]
assert hashlib.sha256(json.dumps(a,ensure_ascii=False,sort_keys=True).encode()).hexdigest()==m[ix]['article_sha256']
k=int(sys.argv[3]);arm=arms[k];p=path(sid,k);assert not p.exists()
prior=path(sid,k-1) if k else None
if action=='read':
 start=tm()
 raw=''.join(f"{n} {x['source_id']} {x['year']} {x['title']} {x['meta']}\n{x['text']}\n" for n,x in enumerate(src))
 if len(src)>1:
  meta=[json.loads(x['meta']) for x in src[1:]]
  if (ix>5 or (ix>=4 and k)) and all(x['source_id']==f'{sid}:comment-{n:04}' and not x['year'] and not x['title'] and m==dict(parent_comment_id=None,speaker_metadata=dict(is_author=None,masked_nickname_hash=None,sub_comment_count=m.get('speaker_metadata',{}).get('sub_comment_count'))) for n,(x,m) in enumerate(zip(src[1:],meta),1)):
   raw=raw.split('\n1 '+sid+':comment-0001 ')[0]+'\n评论序号=ID后缀，均无作者、昵称、父评论、年度或标题，下列[n]是sub_comment_count。\n'+''.join(f"{n}[{m['speaker_metadata']['sub_comment_count']}] {x['text']}\n" for n,(x,m) in enumerate(zip(src[1:],meta),1))
 draft=display(check(prior)) if k else ''
 chunk=int(sys.argv[4]) if len(sys.argv)>4 else 0
 size=9500 if ix==0 else 30000
 text=(raw+draft)[size*chunk:size*(chunk+1)]
 assert text
 log('reads',dict(command=cmd,source_id=sid,arm=arm,started_utc=start,article_chars=len(a['text']),comments=len(src)-1,comment_chars=sum(len(s['text']) for s in src[1:]),raw_display_chars=len(raw),draft_display_chars=len(draft),chunk=chunk,chunks=(len(raw+draft)+size-1)//size,displayed_chars=len(text)))
 print(text,end='')
elif action=='write':
 data=sys.stdin.read().strip()
 rs=[r for r in ledger('reads') if r['source_id']==sid and r['arm']==arm]
 r=rs[0];assert set(range(r['chunks']))=={v['chunk'] for v in rs}
 old=check(prior) if k else {}
 claims={v['id']:v for v in old.get('claims',[])};process=old.get('process');q=old.get('questions',[]);u=old.get('uncertainties',[]);v=old.get('research_value');delta=[]
 log('writes',dict(utc=tm(),command=cmd,stdin_chars=len(data),source_id=sid,arm=arm))
 for line in data.splitlines():
  if not line.strip():continue
  mark,_,val=line.partition('|')
  if mark=='P':process=val
  elif mark=='Q':
   query,change=val.split('|');q.append(dict(query=query,discriminator=change))
  elif mark=='U':u.append(val)
  elif mark=='V':v=val
  elif mark=='D':delta.append(val)
  elif mark=='-':del claims[val]
  else:
   if not k:assert mark not in claims
   claims[mark]=make(line,src)
 assert process and v and (not k or delta)
 out=dict(source_id=sid,source_sha=a['sha'],reader=dict(agent='/root/dev2_primary',model='gpt-6.3-astra',effort='xhigh'),arm=arm,read_sources=[x['source_id'] for x in src],process=process,claims=list(claims.values()),questions=q,uncertainties=u,research_value=v)
 if k:out.update(revision_delta=delta,previous_sha256=sha(prior))
 out['cost']=dict(started_utc=r['started_utc'],completed_utc=tm(),article_chars=r['article_chars'],comments=r['comments'],comment_chars=r['comment_chars'],original_display_chars=r['raw_display_chars'],draft_display_chars=r['draft_display_chars'],displayed_chars=sum(v['displayed_chars'] for v in rs),commands=[v['command'] for v in rs]+[v['command'] for v in ledger('writes') if v['source_id']==sid and v['arm']==arm],tokens=None,price=None,scope='完整原文及现存评论，后读另展示上版全部实质内容含引文和差异。仅本次篇内读写，含同批交错用时，开销不含共同背景、脚本准备和发布。输出字符见locks。')
 validate(out,src)
 p.parent.mkdir(exist_ok=True)
 with p.open('x') as f:f.write(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
 digest=sha(p);log('locks',dict(path=str(p),source_id=sid,arm=arm,sha256=digest,utc=tm(),output_chars=len(p.read_text())))
 print(sid,arm,digest)
