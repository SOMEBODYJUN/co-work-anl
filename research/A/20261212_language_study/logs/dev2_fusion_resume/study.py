"""dev2 M2. Human-authored fusion via stdin, exact source anchors, exclusive files.
From 20261212_language_study use python3 logs/dev2_fusion_resume/study.py read N [P|I|S|...] or preview/lock N with same stdin.
N = 1-based dev2 order. Display saves every substantive first field and compacts repetitive evidence metadata. Offsets are zero-based Unicode, end exclusive.
"""
import json,sys,hashlib,datetime
from pathlib import Path
def utc(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def j(v): return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
t=utc()
log=Path('logs/dev2_fusion_resume')
arm,num=sys.argv[1:3]
sid=[m for m in json.loads(Path('protocol/materials.json').read_text())['materials'] if m['phase']=='dev2'][int(num)-1]['source_id']
fg=Path('outputs/m2')/(sid+'.json')
assert not fg.exists()
first={k:Path('outputs',v,sid+'.first.json') for k,v in [('P','primary'),('I','independent')]}
assert all(p.is_file() for p in first.values())
refs={k:{'path':str(p),'sha256':sha(p),'file_chars':len(p.read_text())} for k,p in first.items()}
data=json.loads(Path('inputs',sid+'.json').read_text())
a=data['article'];cs=data['comments'];src=[a]+cs
states=log/(sid+'.jsonl')
history=[json.loads(l) for l in states.read_text().splitlines()] if states.exists() else []
cmd='python3 '+' '.join(sys.argv)
op={'utc':t,'cmd':cmd,'sha256':[r['sha256'] for r in refs.values()]}
assert all(h['sha256']==op['sha256'] for h in history)
def save():
 with states.open('a') as f: f.write(j(op)+'\n')
def compact(k):
 d=json.loads(first[k].read_text());assert d['source_id']==sid and d['source_sha']==a['sha']
 out=['【'+k+'】'+j({n:v for n,v in d.items() if n not in ('process','claims','questions','uncertainties','research_value','cost')})+'\n'+d['process']]
 for c in d['claims']:
  ev=c.get('evidence',[])
  line=' | '.join(str(v) for n,v in c.items() if n!='evidence')
  for e in ev:
   id=next(i for i,x in enumerate(src) if x['source_id']==e['source_id'])
   line+=' ［'+str(id)+('/'+e['field'] if e['field']!='text' else '')+'@'+str(e.get('start',''))+'-'+str(e.get('end',''))+' '+e['quote']+'］'
  out.append(line)
 for n in ['questions','uncertainties','research_value']:out.append(n+' '+j(d[n]))
 return '\n'.join(out)+'\n'
def source():
 return ''.join(f'【{i} {s["source_id"]} {s.get("title","")} {s.get("year","")}】\n'+s['text']+'\n' for i,s in enumerate(src))
if arm=='read':
 shows={}
 for k in sys.argv[3:] or ['P','I','S']:
  x=source() if k=='S' else compact(k)
  print(x,end=''); shows[k]=len(x)
 op['display']=shows;save();sys.exit()
assert arm in ['preview','lock']
raw=sys.stdin.read().strip()
pro,cspec,qspec,unc,val,dec=raw.split('\n\n')
def anchor(q):
 i=0;fld='text';pos=0
 if q.startswith('~'): fld='title';q=q[1:]
 elif q.startswith('#'): n,q=q[1:].split(':',1);i=int(n)
 elif q.startswith('@'): n,q=q[1:].split(':',1);pos=int(n)
 obj=src[i];start=obj[fld].index(q,pos)
 return dict(source_id=obj['source_id'],field=fld,quote=q,start=start,end=start+len(q),source_sha=obj['sha'])
claims=[]
for n,line in enumerate(cspec.splitlines(),1):
 subject,kind,statement,*ev=line.split('|')
 if not ev:raise ValueError(line)
 try: anchors=[anchor(q) for q in ev]
 except Exception:
  print('evidence error:',line);raise
 claims.append(dict(id='F'+str(n),subject_stage=subject,type=kind,statement=statement,evidence=anchors))
questions=[dict(zip(['question','change_evidence','query'],l.split('|'),strict=True)) for l in qspec.splitlines()]
out=dict(source_id=sid,source_sha=a['sha'],arm='m2',reader=dict(agent='/root/dev2_fusion_resume',model='gpt-6.3-astra',effort='xhigh'),read_sources=[x['source_id'] for x in src],input_first_refs={r:refs[k] for k,r in [('P','primary'),('I','independent')]},process=pro,claims=claims,questions=questions,uncertainties=unc.splitlines(),research_value=val,fusion_decisions=dec.splitlines())
if arm=='preview':
 print(raw);op['display']={'review':len(raw)+1};save();sys.exit()
counts={k:sum(h.get('display',{}).get(k,0) for h in history) for k in ['P','I','S','review']}
assert all(counts.values())
finish=utc()
out['cost']=dict(started_utc=history[0]['utc'],completed_utc=finish,article_chars=len(a['text']),comments=len(cs),comment_chars=sum(len(c['text']) for c in cs),primary_display_chars=counts['P'],independent_display_chars=counts['I'],original_display_chars=counts['S'],review_display_chars=counts['review'],displayed_chars=sum(counts.values()),commands=[h['cmd'] for h in history]+[cmd],tokens=None,price=None,scope='篇内从展示到锁定，含交错等待，未含协议、预检及脚本准备。P/I展示完整实质字段，证据压缩为来源序号/字段与起止引文，省略两稿成本，文件原长另见refs。S含标题、正文及现存评论，review为末读稿。锁定SHA与输出字符见'+str(states))
s=json.dumps(out,ensure_ascii=False,indent=2)+'\n'
with fg.open('x') as f:f.write(s)
op.update(completed_utc=finish,output_chars=len(s),output_sha256=sha(fg),path=str(fg))
save();print(j(op))
