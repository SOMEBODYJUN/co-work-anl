"""Public audit of one source-bounded comparison. Run from the study folder."""
import json, hashlib, sys, datetime
from pathlib import Path
base=Path('analysis/dev1_eval_current')
logs=Path('logs/evaluator_current')
rows=[row for row in json.load(open('protocol/materials.json'))['materials'] if row['batch']=='dev1-01']
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
def stamp(f):
 t=Path(f).read_text()
 return {'path':str(f),'chars':len(t),'sha256':sha(t)}
def log(row):
 with (logs/'reads.jsonl').open('a') as out:print(json.dumps(dict(utc=now(),command='python3 logs/evaluator_current/audit.py '+' '.join(sys.argv[1:]),**row),ensure_ascii=False),file=out)
def read(f):
 t=f.read_text()
 log(dict(op='show_full',**stamp(f)));print(t)
def lock(f,o):
 with f.open('x') as out:print(json.dumps(o,ensure_ascii=False,indent=2),file=out)
 log(dict(op='exclusive_write',**stamp(f)));print(f,stamp(f)['sha256'])
mode=sys.argv[1]
if mode=='intro':
 log(dict(op='background_and_preview',elapsed_start_first_clock_observed='2026-12-12T16:14:55Z',agent='/root/a_dev1_evaluator_current',role='dev1-01 material-only evaluator',baseline_git_head='11dd37e4110e3475d0d771866db3b6e179a88aa1',tokens=None,price=None,files=[stamp(f) for f in ['../../../AGENTS.md','protocol/READER_ENTRY.md','protocol/CONTEXT.md','../../knowledge_transfer/01_研究认知传承.md','../../../verification/READING_REVIEW.md','../round01/OPERATIONS_ACTUALLY_USED.md','protocol/READING_CONTRACT.md','protocol/EXPERIMENT.md','protocol/FUSION_CONTRACT.md','protocol/RESUMPTION_AND_PUBLICATION.md','tools/publish_progress.py','inputs/XH-E00120D9BF.json']],actions=['cat entry and shared material (01 head -c 23000 + tail -c 22600); inspect script, git rev-parse HEAD','filter protocol/materials.json by batch=dev1-01 only; previews cat XH-E00120D9BF + head -c 1600 ZH-B84C9CCF97; reread below','ledger records emitted file sizes, repeats separately; clock starts just after entry read. No token or cost inference.']))
for n in sys.argv[2:]:
 row=rows[int(n)-1]; sid=row['source_id']; path=Path('inputs')/(sid+'.json')
 ref=base/('reference_'+sid+'.json'); verdict=base/('verdict_'+sid+'.json')
 paths=[Path('outputs')/k/(sid+('.first' if k in ('primary','independent') else '')+'.json') for k in ('primary','independent','m0','m1','m2')]
 if mode=='input':read(path)
 elif mode=='ref':
  data=json.loads(path.read_text()); src={v['source_id']:v for v in [data['article'],*data['comments']]}
  lines=sys.stdin.read().strip().splitlines(); distinctions=[];qs=[]
  for line in lines:
   if line.startswith('?'):qs.append(line[1:]);continue
   item,*quotes=line.split('|'); supports=[]
   for quote in quotes:
    tag,quote=quote.split(':',1); field='title' if tag=='T' else 'text'; key=sid if tag in ('T','A') else sid+':comment-'+tag.zfill(4)
    assert quote and quote in src[key][field],(tag,quote)
    supports.append(dict(source_id=key,field=field,offset=src[key][field].index(quote),quote=quote))
   assert supports
   distinctions.append(dict(id='R'+str(len(distinctions)+1),distinction=item,evidence=supports))
  lock(ref,dict(source_id=sid,family=row['family'],source_sha=data['article']['sha'],input=stamp(path),reader='/root/a_dev1_evaluator_current',locked_utc=now(),scope='只据给定篇内材料，比较前独立列有限参照，不是穷尽标签或外部核实。',distinctions=distinctions,questions=qs))
 elif mode=='sizes':
  assert ref.is_file()
  print(sid,[p.stat().st_size for p in paths])
 elif mode.startswith('arm'):
  assert ref.is_file()
  for i in mode[3:]: read(paths[int(i)])
 elif mode.startswith('show'):
  assert ref.is_file()
  seen={}
  dat=json.load(open(path)); docs={v['source_id']:v for v in [dat['article'],*dat['comments']]}
  def local(q):
   if not isinstance(q,dict) or not {'source_id','field','quote','start'}<=set(q) or set(q)-{'source_id','source_year','source_sha','field','quote','start','end'}: return False
   doc=docs[q['source_id']]; start=q['start']; end=start+len(q['quote'])
   return q.get('source_sha',doc['sha'])==doc['sha'] and q.get('source_year',doc['year'])==doc['year'] and end==q.get('end',end) and doc[q['field']][start:end]==q['quote']

  def flat(k,v):
   if k=="evidence" and isinstance(v,list) and all(local(q) for q in v):
    return ' | '.join(f"{q['source_id'].replace(sid+':comment-','C').replace(sid,'A')}/{q['field'][0]}{q['start']}={q['quote']}" for q in v)
   if k=='read_sources' and v==[sid]+[f"{sid}:comment-{i:04d}" for i in range(1,row['comments']+1)]:return f"A+all {row['comments']} comments"
   if isinstance(v,dict):return ' '.join(f"{name}={flat(name,val)}" for name,val in v.items())
   if isinstance(v,list):return '['+' / '.join(flat('',z) for z in v)+']'
   return str(v)
  for i in mode[4:]:
   f=paths[int(i)]
   d=json.loads(f.read_text()); a='PI012'[int(i)]
   lines=[a+' '+str(f)]
   for k,v in d.items():
    if k=='claims':
     for c in v:
      x=flat('',c)
      lines.append(('= '+seen[x]) if x in seen else x)
      seen.setdefault(x,a+'/'+c['id'])
    else:
     x=k+' '+flat(k,v)
     lines.append((k+' = '+seen[x]) if x in seen and len(x)>65 else x)
     seen.setdefault(x,a+'/'+k)
   full='\n'.join(lines)
   log(dict(op='deterministic_full_view',rendered_chars=len(full),**stamp(f)))
   print(full)
 elif mode=='judge':
  r=json.load(open(ref)); data=json.load(open(path))
  docs={v['source_id']:v for v in [data['article'],*data['comments']]}
  arms=['primary','independent','m0','m1','m2']
  logs_read=[json.loads(l) for l in (logs/'reads.jsonl').read_text().splitlines()]
  for p in paths:
   assert any(rec.get('path')==str(p) and rec['sha256']==stamp(p)['sha256'] and rec['utc']>r['locked_utc'] for rec in logs_read)
  ids=[{c['id'] for c in json.load(open(p))['claims']} for p in paths]
  items=[]; cover=[]; summary={}
  for l in sys.stdin.read().strip().splitlines():
   if l.startswith('@'):
    key,s=l[1:].split(' ',1);summary[key]=s
   elif l.startswith('>'):
    topic,quotes,*cells,verdict_text=l[1:].split('|')
    assert len(cells)==5
    evidence=[]
    for token in quotes.split('/'):
     tag,q=token.split(':',1)
     key=sid if tag in ('A','T') else sid+':comment-'+tag.zfill(4)
     field='title' if tag=='T' else 'text'
     evidence.append(dict(source_id=key,field=field,offset=docs[key][field].index(q),quote=q))
    items.append(dict(topic=topic,evidence=evidence,actual=dict(zip(arms,cells)),ruling_and_impact=verdict_text))
   else:
    k,*cells,why=l.split('|'); assert len(cells)==5
    cov={}
    for i,c in enumerate(cells):
     status=c[0]; assert status in '+~?-!'
     links=c[1:].split(',') if len(c)>1 else []
     links=[sid+'-'+id if id.startswith('I') else id for id in links]
     for id in links:assert id in ids[i] or id in ['questions','process','research_value','uncertainties','fusion_decisions'],(i,id)
     cov[arms[i]]={'status':status,'links':links}
    cover.append(dict(id=k,by_arm=cov,grounding=why))
  assert [v['id'] for v in cover]==[v['id'] for v in r['distinctions']]
  assert set(summary)=={'gains','losses_or_risks','retained_inference','common_check','limits'}
  lock(verdict,dict(source_id=sid,family=row['family'],reader='/root/a_dev1_evaluator_current',compared_utc=now(),reference=stamp(ref),arms=dict(zip(arms,map(stamp,paths))),scope='篇内语义判断。参照编号见同篇锁稿。P为primary，I为independent，I后编号省略篇号。M0/M1/M2共用P起点。各项为证据导航，不折成总分。',legend={'+':'核心区别成立，可含隐含边界','~':'部分或含范围风险','-':'未表达','?':'仅待查','!':'有相反断言'},coverage=cover,issues=items,assessment=summary))
