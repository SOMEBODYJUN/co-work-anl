"""Run only the additions to REPLAY.md. Set P, R, O to plan, existing read-only frozen repo, new evidence directory. No unpack."""
from pathlib import Path
import os,subprocess,time,sys,hashlib,sqlite3,importlib.metadata as meta,json,datetime,shutil
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,data):p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
P,R,O=(Path(os.environ[v]).resolve() for v in ('P','R','O'))
dst=O/'first'
dst.mkdir()
lines=(P/'REPLAY.md').read_text().splitlines()
cmds=[(i,c) for i,c in enumerate(lines,1) if c.startswith('python3 -B ') and any(a in c for a in ('near_only.py','--channel near','check_targets.py','final_conditions/','options_joint_next/','claim_lookup.py'))]
assert len(cmds)==8
names=['near-build','near-query','targets','rules-evaluate','rules-check','options-run','options-check','claim-old']
spec=[(k,i,c) for (i,c),k in zip(cmds,names)]
i,c=cmds[-1]
spec.extend([(label,i,c.replace('就业推荐表',q)) for label,q in (('claim-p09','P09'),('claim-current','确认可去'))])
info={}
for pkg in ('numpy','scipy','scikit-learn','recordlinkage'):
 try: info[pkg]=meta.version(pkg)
 except meta.PackageNotFoundError:info[pkg]=None
env={k:v for k,v in os.environ.items() if k in ('PATH','LANG','LC_ALL','HOME','TMPDIR')}
env.update(PLAN_ROOT=str(P),REPO_ROOT=str(R),RUN_ROOT=str(dst))
write(dst/'environment.json',{'python3':shutil.which('python3'),'version':sys.version,'sqlite':sqlite3.sqlite_version,'dependencies':info,'cwd':str(P),'replay_sha':sha(P/'REPLAY.md'),'paths':{k:env[k] for k in ('PLAN_ROOT','REPO_ROOT','RUN_ROOT')},'cache_expected_absent':not (dst/'near.sqlite').exists(),'has_pythonpath_override':'PYTHONPATH' in env,'has_search_db_override':'A_SEARCH_DB' in env})
for key,i,c in spec:
 st=datetime.datetime.now(datetime.timezone.utc).isoformat()
 start=time.monotonic()
 r=subprocess.run(['/bin/bash','-c',c],env=env,cwd=P,capture_output=True)
 dt=time.monotonic()-start
 stdout=dst/(key+'.out');stderr=dst/(key+'.err')
 stdout.write_bytes(r.stdout);stderr.write_bytes(r.stderr)
 row={'call':key,'replay_line':i,'as_written':c==lines[i-1],'command':c,'start_utc':st,'elapsed_seconds':round(dt,6),'exit':r.returncode,'stdout_bytes':len(r.stdout),'stderr_bytes':len(r.stderr),'stdout_sha256':sha(stdout),'stderr_sha256':sha(stderr)}
 with (dst/'commands.jsonl').open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
 print(key,r.returncode,round(dt,2),r.stderr.decode()[:512],flush=True)
