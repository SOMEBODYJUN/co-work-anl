"""Two checks separate from the documented first run. Preserve successful and failing output."""
from pathlib import Path
import json,os,subprocess,time
P,R,O=(Path(os.environ[x]).resolve() for x in ['P','R','O'])
B=O/'boundary'
B.mkdir()
calls={r['call']:r['command'] for r in map(json.loads,(O/'first/commands.jsonl').read_text().splitlines())}
for key,c,d in [('near-missing-parent',calls['near-build'],B/'not-created'),('target-no-site-packages',calls['targets'].replace('python3 -B ','python3 -B -S '),B/'stdlib')]:
 assert not d.exists()
 env={k:os.environ[k] for k in ('HOME','PATH','LANG') if k in os.environ}
 env.update(PLAN_ROOT=str(P),REPO_ROOT=str(R),RUN_ROOT=str(d))
 t=time.monotonic()
 p=subprocess.run(['/bin/bash','-c',c],env=env,cwd=P,capture_output=True)
 delta=time.monotonic()-t
 (B/(key+'.out')).write_bytes(p.stdout)
 (B/(key+'.err')).write_bytes(p.stderr)
 record={'label':key,'command':c,'paths':{k:env[k] for k in ('PLAN_ROOT','REPO_ROOT','RUN_ROOT')},'elapsed_seconds':round(delta,6),'exit':p.returncode,'stderr_bytes':len(p.stderr)}
 with (B/'commands.jsonl').open('a') as f:f.write(json.dumps(record,ensure_ascii=False)+'\n')
 print(record,p.stderr.decode())
