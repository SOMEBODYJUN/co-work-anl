"""Serialize manually adjudicated statements. Verify exact quotes and read-time first hashes before exclusive creation."""
import sys,datetime,hashlib,json
from pathlib import Path
now=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
sha=lambda x: hashlib.sha256(x.read_bytes()).hexdigest()
fmt=lambda x: json.dumps(x,ensure_ascii=False,indent=2)+'\n'
d=Path('logs/dev2_fusion_finish_v3')
n=int(sys.argv[1])
sid=json.loads((d/'start.json').read_text())['sids'][n]
log=json.loads((d/(sid+'.read.json')).read_text())
files=log['ordered_files']
assert all(sha(Path(f['path']))==f['sha256'] for f in files)
pr,ind,inp=[json.loads(Path(f['path']).read_text()) for f in files]
a=inp['article']
src=[a]+inp['comments']
assert pr['source_id']==ind['source_id']==sid==a['source_id']
assert pr['source_sha']==ind['source_sha']==a['sha']
process,rows,questions,uns,value,decisions=json.load(sys.stdin)
claims=[]
for i,(who,kind,origin,wording,*qs) in enumerate(rows):
 ev=[]
 for item in qs:
  j,field,q=item if isinstance(item,list) else (0,'text',item)
  s=src[j]
  t=s[field]
  assert t.count(q)==1,(q,t.count(q))
  b=t.index(q)
  ev.append(dict(source_id=s['source_id'],source_sha=s['sha'],field=field,quote=q,start=b,end=b+len(q)))
 assert ev
 claims.append(dict(id=f'F{i+1:02}',subject_stage=who,type=kind,origin=origin,statement=wording,evidence=ev))
qq=[]
for name,reader in [('primary',pr),('independent',ind)]:
 for i,q in enumerate(reader['questions']):
  qq.append(dict(**q,first_origin=f'{name}.questions[{i}]') if isinstance(q,dict) else dict(question=q,first_origin=f'{name}.questions[{i}]'))
for q,e,t in questions:
 qq.append(dict(question=q,change_evidence=e,query=t,executed=False,origin='fusion'))
st=log['start_utc']
end=now()
cost=dict(started_utc=st,completed_utc=end,seconds=(datetime.datetime.fromisoformat(end)-datetime.datetime.fromisoformat(st)).total_seconds(),article_chars=len(a['text']),title_chars=len(a['title']),comments=len(src)-1,comment_chars=sum(len(s['text']) for s in src[1:]),primary_display_chars=files[0]['display_chars'],independent_display_chars=files[1]['display_chars'],draft_display_chars=sum(f['display_chars'] for f in files[:2]),original_display_chars=files[2]['display_chars'],displayed_chars=sum(f['display_chars'] for f in files),output_chars=0,commands=[log['command'],f'python3 {d}/lock.py {n} (agent adjudication via stdin)'],tokens=None,price=None,scope='按两份first与输入完整JSON展示字符计，含元数据，不计打印分隔符。起止为展示前至序列化前，含篇内比较、回读和期间其他操作，首篇含保存程序准备。不含共同背景、提交和另行验收。')
out=dict(source_id=sid,source_sha=a['sha'],reader=dict(agent='/root/dev2_fusion_finish_v3',model='gpt-6.3-astra',effort='xhigh'),arm='m2',read_sources=[s['source_id'] for s in src],input_first_refs=[dict(arm=k,path=f['path'],sha256=f['sha256']) for k,f in zip(('primary','independent'),files)],process=process,claims=claims,questions=qq,question_scope='P与I原问题按来源保留，重叠意图不重复计增量。本阶段未执行跨篇检索。',uncertainties=uns,research_value=value,fusion_decisions=decisions,cost=cost)
while cost['output_chars']!=len(fmt(out)):cost['output_chars']=len(fmt(out))
dest=Path(f'outputs/m2/{sid}.json')
with dest.open('x') as f:f.write(fmt(out))
assert json.loads(dest.read_text())==out
status=dict(path=str(dest),sha256=sha(dest),claims=len(claims),questions=len(qq),citations=sum(len(c['evidence']) for c in claims),chars=len(dest.read_text()),created_utc=now())
with (d/(sid+'.lock.json')).open('x') as f:f.write(fmt(status))
print(status)
