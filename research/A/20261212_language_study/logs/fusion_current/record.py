"""M2 read log and transcription only. All substantive judgments and source spans chosen by the reader.
From study directory: python3 logs/fusion_current/record.py read 2
                      python3 logs/fusion_current/record.py write 2 < reader-transcript
Transcript: process, value, uncertainty, one line each. Then claim lines with subject|object|stage|layer|claim|quotes|scope.
Quote delimiter ~, optional numeric comment index or t for title, followed by @. Q|question|discriminator|query.
D|comma-separated claim numbers|first references P and I by order, or new|decision and reasons.
"""
from pathlib import Path
import sys,json,hashlib,datetime
here=Path(__file__).resolve().parent
S=here.parents[1]
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def compact(o):return json.dumps(o,ensure_ascii=False,separators=(',',':'))
def full(o):return json.dumps(o,ensure_ascii=False,indent=2)+'\n'
def log(o):
 with (here/'calls.jsonl').open('a') as f:f.write(compact(o)+'\n')
def load(p):return json.loads(p.read_text())
def run():
 start=now()
 _,mode,num=sys.argv; i=int(num)
 mats=sorted((x for x in load(S/'protocol/materials.json')['materials'] if x['phase']=='dev1'),key=lambda x:x['batch'])
 assert 1<=i<=len(mats);m=mats[i-1];s=m['source_id']
 paths={r:S/'outputs'/r/(s+'.first.json') for r in ('primary','independent')}
 firsts={k:load(p) for k,p in paths.items()}
 refs={k:{'path':str(p.relative_to(S)),'sha256':digest(p),'file_chars':len(p.read_text())} for k,p in paths.items()}
 inp=S/'inputs'/(s+'.json');d=load(inp);a=d['article'];rows=[a,*d['comments']]
 assert all(x['source_sha']==a['sha'] and x['source_id']==s for x in firsts.values())
 sha=digest(inp)
 rec=dict(index=i,source_id=s,mode=mode,command='python3 logs/fusion_current/record.py '+mode+' '+num,utc=start)
 if mode in ('read','raw1'):
  if mode=='raw1':
   assert i==1
   rec.update(utc='2026-12-12T16:06:29.254050+00:00',command='cat outputs/{primary,independent}/ZH-B84C9CCF97.first.json then python3 stdin (article and enumerated comments)',read_calls=2,presented_first_chars={k:v['file_chars'] for k,v in refs.items()},view='raw first files')
  else:
   sizes={}
   for role,v in firsts.items():
    # Exact statements, reasons and quotes. Compact repeated evidence IDs and omit repeated hashes/coordinate metadata.
    segments=[compact({k:y for k,y in v.items() if k not in ('read_sources','claims','source_sha','article_sha256','input_file_sha256','input_sha256','cost','questions','uncertainties','research_value')})]
    for j,c in enumerate(v['claims'],1):
     c=dict(c);ev=c.pop('evidence');segments.append(str(j)+' '+compact(c)+' '+compact([[e['source_id'].replace(s,'').replace(':comment-','') or 'A',e.get('field','text'),e['quote']] for e in ev]))
    segments.extend(compact(v[k]) for k in ('questions','uncertainties','research_value','cost'))
    block='\n'.join(segments);sizes[role]=len(block); print(role,block,sep='\n')
   print('SOURCE',s,a['title'],a['year'],a['text'],sep='\n')
   for j,r in enumerate(rows[1:],1):print('COMMENT',j,r['text'],r['meta'])
   rec.update(presented_first_chars=sizes,read_calls=1,view='Full semantic text and quotes in source order per first. Repeated IDs/hashes/offsets compacted. Article title, year, full text and all comment texts.')
  log({**rec,'first':refs,'input_sha256':sha})
  return
 calls=[x for l in (here/'calls.jsonl').read_text().splitlines() if (x:=json.loads(l))['index']==i]
 reads=[r for r in calls if r['mode'] in ('read','raw1')]
 assert reads and all(r['first']==refs and r['input_sha256']==sha for r in reads)
 if mode=='check':
  p=S/'outputs/m2'/(s+'.json');v=load(p)
  assert v['input_first_refs']==refs and v['source_sha']==a['sha'] and len(p.read_text())==v['cost']['output_chars'] and v['read_sources']==[r['source_id'] for r in rows]
  for c in v['claims']:
   for e in c['evidence']:
    r=next(r for r in rows if r['source_id']==e['source_id'])
    assert e['quote']==r[e['field']][e['start']:e['end']] and r['sha']==e['source_sha']
  print(s,'OK',digest(p));return
 assert mode=='write'
 rec.update(command=rec['command']+' < manually authored stdin')
 log(rec)
 def locate(q):
  key,sep,t=q.partition('@')
  if not sep:key,t='0',q
  field='title' if key=='t' else 'text';row=rows[0 if key=='t' else int(key)]
  body=row[field]
  if not t or t not in body:raise ValueError('inexact quote '+q)
  return dict(source_id=row['source_id'],source_sha=row['sha'],field=field,start=body.index(t),end=body.index(t)+len(t),quote=t)
 process,value,uncertainty,*other=sys.stdin.read().strip().splitlines()
 claims=[];qs=[];dec=[]
 for line in other:
  if not line:continue
  v=line.split('|')
  if v[0]=='Q':
   _,q,b,t=v;qs.append(dict(question=q,change_evidence=b,query=t,executed=False))
  elif v[0]=='D':
   _,targets,source,reason=v
   ns=[int(n) for n in targets.split(',')];assert all(0<n<=len(claims) for n in ns)
   origins=[]
   for entry in source.split(','):
    if entry=='new':origins.append('fusion_reread');continue
    role={'P':'primary','I':'independent'}[entry[0]]
    origins.append({'role':role,'id':firsts[role]['claims'][int(entry[1:])-1]['id'] if entry[1:].isdigit() else entry[1:]})
   dec.append(dict(evidence_in_claims=['f'+str(n) for n in ns],origins=origins,decision=reason))
  else:
   sub,obj,stage,layer,statement,ev,scope=v
   claims.append(dict(id='f'+str(len(claims)+1),subject=sub,object=obj,stage=stage,kind=layer,statement=statement,evidence=[locate(q) for q in ev.split('~')],basis_and_scope=scope))
 assert claims and qs and dec and {x['id'] for x in claims}=={y for x in dec for y in x['evidence_in_claims']}
 end=now();t0=reads[0]['utc']
 cost=dict(article_chars=len(a['text']),title_chars=len(a['title']),comments=len(rows)-1,comment_chars=sum(len(r['text']) for r in rows[1:]),first_file_chars={k:x['file_chars'] for k,x in refs.items()},first_presented_chars={k:sum(r['presented_first_chars'][k] for r in reads) for k in refs},first_view=reads[0]['view'],commands=[r['command'] for r in [*calls,rec]],started_utc=t0,completed_utc=end,wall_seconds=(datetime.datetime.fromisoformat(end)-datetime.datetime.fromisoformat(t0)).total_seconds(),tool_calls_through_record=sum(r.get('read_calls',1) for r in [*calls,rec]),scope='本篇显示两稿及原文至准备写入的读写命令，重试包含在内。建工具、事后校验及推送另计。墙钟包含期间其他活动，并非独占工时。',tokens=None,amount=None,output_chars=0)
 out=dict(source_id=s,source_sha=a['sha'],input_sha256=sha,batch=m['batch'],reader=dict(agent='/root/a_m2_fusion_current',model='gpt-6.3-astra',effort='xhigh',channel='m2'),input_first_refs=refs,read_sources=[r['source_id'] for r in rows],process=process,claims=claims,questions=qs,uncertainties=uncertainty.split('~'),research_value=value,fusion_decisions=dec,cost=cost)
 while len(full(out))!=cost['output_chars']:cost['output_chars']=len(full(out))
 dst=S/'outputs/m2'/(s+'.json')
 with dst.open('x') as f:f.write(full(out))
 print(s,len(claims),len(dec),cost['output_chars'],digest(dst))
if __name__=='__main__':run()
