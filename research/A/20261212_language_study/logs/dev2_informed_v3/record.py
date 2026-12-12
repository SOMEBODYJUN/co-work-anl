"""Run in the study directory. Manual semantic decisions supplied via stdin. x-mode only."""
import json, hashlib, sys, datetime
from pathlib import Path
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def dump(x): return json.dumps(x,ensure_ascii=False)
d=Path("logs/dev2_informed_v3")
action,num=sys.argv[1:3]
n=int(num)
spec=[r for r in json.load(open("protocol/materials.json"))["materials"] if r["phase"]=="dev2"][n-1]
sid=spec['source_id']
p=Path("outputs/primary",sid+".first.json")
f=Path("inputs",sid+".json")
o=Path("outputs/m1",sid+".json")
l=d/('pair%02d.jsonl'%((n+1)//2))
cmd='python3 '+' '.join(sys.argv)
def log(**kw):
 with l.open('a') as h: print(dump(dict(time=now(),sid=sid,cmd=cmd,**kw)),file=h)
def entries():
 return [r for r in map(json.loads,l.read_text().splitlines()) if r["sid"]==sid] if l.exists() else []
assert not o.exists()
if action=='p':
 start=now()
 try:
  z=json.loads(p.read_text())
  s='\n'.join([sid,z['process']]+[c['id']+' '+c['subject_stage']+' '+c['type']+' '+c['statement']+' '+dump([e['source_id']+' '+e['field']+' '+e['quote'] for e in c['evidence']]) for c in z['claims']]+[dump(z['questions']),dump(z['uncertainties']),z['research_value']])+'\n'
 except Exception: s=p.read_text()
 print(s,end='');log(kind='primary',chars=len(s),start=start,sha=sha(p))
elif action=='first':
 assert n==1
 log(kind='primary',chars=len(p.read_text()),start='2026-12-12T17:17:51+00:00',sha=sha(p),prior='date -u; cat outputs/primary/ZH-9DA43639E7.first.json')
 log(kind='preview',chars=len(f.read_bytes()[:640].decode())+len(f.read_bytes()[-300:].decode()),prior='head -c 640 inputs/ZH-9DA43639E7.json; tail -c 300 inputs/ZH-9DA43639E7.json; sha256sum inputs/ZH-9DA43639E7.json; date -u')
elif action=='r':
 assert entries() and entries()[0]['kind']=='primary'
 raw=json.loads(f.read_text())
 parts=[raw['article']]+raw['comments']
 s=''.join(str(i)+' '+r['source_id']+' '+str(r.get("year"))+' '+(r.get('title') or '')+' '+r['text']+'\n' for i,r in enumerate(parts))
 print(s,end='');log(kind='original',chars=len(s),sha=sha(f))
elif action=='w':
 ev=entries()
 assert ev and ev[0]['sha']==sha(p) and ev[-1]['kind']=='original' and ev[-1]['sha']==sha(f)
 raw=json.loads(f.read_text())
 parts=[raw['article']]+raw['comments']
 sources={r['source_id']:r for r in parts}
 first=json.loads(p.read_text())
 assert first['source_id']==sid and first['source_sha']==parts[0]['sha']
 data=json.load(sys.stdin)
 def ref(q):
  i=0;field='text'
  if isinstance(q,list):
   i,q=q
   if i=='t': i,field=0,'title'
  src=parts[i]
  pos=src[field].index(q)
  return dict(source_id=src['source_id'],field=field,start=pos,end=pos+len(q),quote=q)
 clauses={c['id']:c for c in first['claims']}
 for k,stmt,*qq in data.get('edit',[]):
  clauses[k]['statement']=stmt
  clauses[k]['evidence']+=list(map(ref,qq))
 for k,subject,typ,stmt,*qq in data['add']:
  assert k not in clauses and qq
  clauses[k]=dict(id=k,subject_stage=subject,type=typ,statement=stmt,evidence=list(map(ref,qq)))
 for c in clauses.values():
  for e in c['evidence']:
   assert sources[e['source_id']][e['field']][e['start']:e['end']]==e['quote']
 total=lambda kind:sum(r['chars'] for r in ev if r['kind']==kind)
 cost=dict(started_utc=ev[0]['start'],completed_utc=now(),article_chars=len(parts[0]['text']),comments=len(parts)-1,comment_chars=sum(len(q['text']) for q in parts[1:]),original_display_chars=total('original')+total('preview'),draft_display_chars=total('primary'),displayed_chars=sum(r['chars'] for r in ev),commands=[r.get('prior',r['cmd']) for r in ev]+[cmd],tokens=None,price=None,scope='从看P至写入，含同一时间内的操作。P展示全部语义及短引，原文展示标题正文及现存评论。首篇另含预览和脚本准备。输出字符见配对日志。')
 result=dict(source_id=sid,source_sha=parts[0]['sha'],input_sha256=sha(f),primary_sha256=sha(p),reader=dict(agent='/root/dev2_informed_v3',model='gpt-6.3-astra',effort='xhigh'),arm='m1',read_sources=list(sources),process=data['process'],claims=list(clauses.values()),questions=first['questions']+data['q'],uncertainties=data.get('u',first['uncertainties']),research_value=data['v'],revision_delta=data['delta'],cost=cost,provenance='同篇先看primary first后读原文。沿用经逐条回核的P主张、引文和问题，改写项及新增项在delta中区分。未做跨篇检索。')
 s=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
 with o.open('x') as h:h.write(s)
 assert json.loads(o.read_text())==result
 log(kind='locked',sha=sha(o),output_chars=len(s),claims=len(clauses))
 print(o,len(s),len(clauses),sha(o))
