"""Compile the independent source readings, indexing each row to both texts."""
import json,hashlib,re
from pathlib import Path
p=Path(__file__).resolve().parent
ev=p.parents[1]/'evidence'
source=['# 微分几何手记 · 原序转写（第 1–7 页）','','按物理页和栏次排列。〔 〕中为图文位置或辨读提示，红字专指原稿的待填位置。','']
study=['# 微分几何 · 从等距变换到空间曲线','','原文及原图用正文排印，蓝框标补充或订正，红字标原稿待填处。','', '## 目录','']
M=['# DG 第 1–7 页首读单元索引', '', '按物理页分组。坐标为 300 dpi 整图左上起算的半开矩形。11 表示 r1c1，其余类推。T、S 为双稿行号，含首尾。图像文件和哈希见 input.sha256，定向裁图见 crops.jsonl。行级哈希与双向关系见 index.json。','','|单元|像素框|相交区|类别及短标|T|S|', '|---|---|---|---|---|---|']
rows=[];chaps=[]
for page in range(1,8):
 f=p/f'P{page}.txt'
 if not f.exists():break
 for s in f.read_text().splitlines():
  if s.startswith('## '):chaps.append(s[3:])
  if s:rows.append((page,s))
for i,c in enumerate(chaps,1):study.append(f'{i}. [[#{c}]]')
study.append('')
U=[];T=[];ids=[];sid=0
def h(s):return hashlib.sha256(s.encode()).hexdigest()
def emit(arr,body,origin,ids,why=''):
 tag='T' if arr is source else 'S'
 lines=body.replace('||','\n').splitlines()
 i=len(arr)+1
 arr.extend(lines);j=len(arr);arr.append('')
 tid=f'DG-A-{tag}{i:04}'
 T.append(dict(id=tid,artifact_id=tag,start_line=i,end_line=j,text_sha256=h('\n'.join(lines)),origin=origin,source_ids=ids,old_ids=[],explanation=why))
 return tid, str(i) if i==j else f'{i}–{j}'
for arr in (source,study):
 body='\n'.join(arr).rstrip()
 arr.clear();emit(arr,body,'editorial',[],'分册题名、体例和目录')
for page,s in rows:
 if s.startswith('#'):
  if s.startswith('## '):
   emit(source,'## 第 '+str(page)+' 页','editorial',[],'物理页分隔')
   reg=json.loads((ev/f'p{page:04}-images.json').read_text())['regions']
   sid=0
  for arr in ([study] if s.startswith('## ') else [source,study]):emit(arr,s,'editorial',[],'知识点检索题')
  ids=[]
 elif s.startswith('>'):
  lab,body=s[1:].split(' ',1)
  tid,_=emit(study,'> [!info] '+lab+'||> '+body.replace('||','||> '),'supplement',list(ids),lab)
  for u in U:
   if u['id'] in ids:u['study_targets'].append(tid)
  ids=[]
 else:
  box,label,body=s.split(' ',2)
  box=list(map(int,box.split(',')))
  x,y,a,b=box
  assert 0<=x<a<=2480 and 0<=y<b<=3509
  sid+=1;uid=f'DG-P{page:03}-U{sid:03}';pid=f'p{page:04}'
  rr=[]
  for r in reg:
   l,t,q,d=r.get('bbox_px',r.get('box'))
   if l<a and q>x and t<b and d>y:rr.append(r['file'][:-4])
  assert rr
  bodies=body.split('@@')
  t,ir=emit(source,bodies[0],'source',[uid]);u,jr=emit(study,bodies[-1],'source',[uid])
  U.append(dict(id=uid,page_id=pid,bbox_px=box,region_ids=rr,label=label,transcription_targets=[t],study_targets=[u],evidence_ids=['image:'+v for v in [pid]+rr]))
  ids.append(uid)
  M.append('|'+uid+'|'+','.join(map(str,box))+'|'+','.join(v[-3]+v[-1] for v in rr)+'|'+label+'|'+ir+'|'+jr+'|')
for name,arr in [('source-transcript',source),('study-notes',study),('source-map',M)]:
 (p/(name+'.md')).write_text('\n'.join(arr).rstrip()+'\n')
(p/'index.json').write_text(json.dumps(dict(source_units=U,target_units=T),ensure_ascii=False,indent=1)+'\n')
print(len(U),'sources',len(T),'targets')
