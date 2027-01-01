"""Recompute first-reader source/target crosswalk after local editing. No review passes are added."""
import json,hashlib
from pathlib import Path
from collections import defaultdict
base=Path(__file__).parent
def read(p):return (base/p).read_text()
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def get(p):return json.loads(read(p))
def save(p,x):(base/p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def overlap(b,c):return max(b[0],c[0])<min(b[2],c[2]) and max(b[1],c[1])<min(b[3],c[3])
src,tar,pages,regions=[],[],[],[]
inv=get('evidence/inventory.json')['images']
profile=get('provenance.json')
auth=profile['session_id']
lookup={}
for rec in read('units.txt').splitlines():
 if not rec.strip():continue
 name,*box,label=rec.split(' ',5)
 key='DG-P0'+name[:2]+'-U'+name[2:].zfill(3)
 pid='p00'+name[:2];bb=list(map(int,box))
 assert 0<=bb[0]<bb[2]<=1819 and 0<=bb[1]<bb[3]<=2573
 regs=[i['path'][:-4] for i in inv if i['path'].startswith(pid+'-') and overlap(i['bbox_px'],bb)]
 assert regs and name not in lookup
 item=dict(id=key,page_id=pid,region_ids=regs,bbox_px=bb,label=label,status='unresolved' if '未决' in label else 'resolved',transcription_target_ids=[],study_target_ids=[],evidence_ids=['image:'+r for r in [pid]+regs])
 lookup[name]=item;src.append(item)
for f,kind in [('source-transcript.md','transcription'),('study-notes.md','study')]:
 lines=read(f).splitlines()
 marks=[n for n,l in enumerate(lines) if l.startswith('<!-- DG-C ')]
 assert marks[0]==0
 for a,b in zip(marks,marks[1:]+[len(lines)]):
  while not lines[b-1].strip(): b-=1
  label=lines[a][10:-4].strip()
  origin='source'
  if label.startswith('+'):origin='supplement';label=label[1:]
  if label=='E':origin='editorial';label=''
  sources=[lookup[k] for k in label.split()]
  tid='DG-C61-'+kind[0].upper()+'-'+str(a).zfill(4)
  evidence=sorted(set(x for s in sources for x in s['evidence_ids'])) or ['artifact:dg-c61-editorial']
  tar.append(dict(id=tid,artifact_id='dg-c61-'+kind,start_line=a+1,end_line=b,text_sha256=sha('\n'.join(lines[a:b])),source_ids=[s['id'] for s in sources],status='unresolved' if any(s['status']=='unresolved' for s in sources) else 'resolved',origin=origin,old_ids=[],evidence_ids=evidence,explanation={'source':'按来源编号对应原图，同一图的要素可合写。','editorial':'页序、目录及分节标题用于编排与导航。','supplement':'本段作者蓝框就近补充原稿所示的条件、检验或推导。'}[origin]))
  for s in sources:s[kind+'_target_ids'].append(tid)
for s in src:assert s['transcription_target_ids'] and s['study_target_ids'],s
observations=read('observations.txt').strip().split('\n\n')
for group in observations:
 p,layout,first,*six=group.splitlines()
 assert len(six)==6
 page='p00'+p
 regs=[i['path'][:-4] for i in inv if i['path'].startswith(page+'-')]
 for name,note in zip([page]+regs,[first]+six):
  ids=[s for s in src if name==s['page_id'] or name in s['region_ids']]
  check={'id':'DG-C61-read-'+name,'pass':1,'reviewer_id':auth,'session_id':auth,'assessment':'unresolved' if any(s['status']=='unresolved' for s in ids) else ('content' if ids else 'blank'),'source_unit_ids':[s['id'] for s in ids],'evidence_ids':['image:'+name],'observation':note}
  if name==page:
   check.update(page_id=page,layout_observation=layout,cross_region_unit_ids=[s['id'] for s in ids if len(s['region_ids'])>1])
   pages.append(check)
  else:
   check.update(region_id=name);regions.append(check)
save('source-map.json',dict(source_units=src,target_units=tar,old_units=[]))
save('page-region-checks.json',dict(page_checks=pages,region_checks=regions))
print('pages, regions, sources, targets:',len(pages),len(regions),len(src),len(tar))
