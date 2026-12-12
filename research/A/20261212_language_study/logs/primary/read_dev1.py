import json, pathlib, sys, hashlib, datetime
P=pathlib.Path
def now(): return datetime.datetime.now(datetime.timezone.utc)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dumps(a):return json.dumps(a,ensure_ascii=False,separators=(',',':'))
def load(p):return json.loads(p.read_text())
m=sorted([v for v in load(P('protocol/materials.json'))['materials'] if v['phase']=='dev1'],key=lambda v:v['batch'])
def files(j):
 v=m[int(j)-1];sid=v['source_id']; p=P('inputs')/(sid+'.json');d=load(p)
 return v,sid,p,[d['article'],*d['comments']],P('outputs/primary')/(sid+'.first.json'),P('outputs/m0')/(sid+'.json')
r=P('logs/primary');r.mkdir(parents=True,exist_ok=True)
task='/root/a_dev1_primary_retry2'

mode=sys.argv[1]
assert mode in ('first','m0')
start=now().isoformat()
cmd='python3 '+' '.join(sys.argv)
print(cmd,start)
for j in sys.argv[2:]:
 v,sid,p,src,first,m0=files(j)
 assert (mode=='first' and not first.exists()) or (mode=='m0' and first.exists() and not m0.exists())
 print(j,sid,src[0]['title'],src[0]['year'],src[0]['meta'])
 if mode=='m0':
  f=load(first)
  print(dumps({k:f[k] for k in ['process','claims','questions','uncertainties','research_value']}))
  print('FIRST META',dumps({k:b for k,b in f.items() if k not in ('process','claims','questions','uncertainties','research_value')}))
 for i,a in enumerate(src):
  print(i,a['source_id'] if i else '',a['meta'] if i else '',a['text'])
 with (r/'reads.jsonl').open('a') as z:z.write(dumps(dict(reader=task,attempt=2,mode=mode,source_id=sid,cmd=cmd,started_utc=start,loaded_utc=now().isoformat(),input_sha256=sha(p),first_sha256=sha(first) if mode=='m0' else None,chars=[len(a['text']) for a in src]))+'\n')
