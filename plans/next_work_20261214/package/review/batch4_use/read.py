from pathlib import Path
import os, sys, hashlib,json
O=Path(os.environ['O'])
f=O/'read_log.json'
out=json.loads(f.read_text()) if f.exists() else []
for r in sys.argv[1:]:
 p=Path(r)
 data=p.read_bytes()
 d={'file':p.relative_to(Path.cwd()).as_posix(),'sha256':hashlib.sha256(data).hexdigest(),'size':len(data),'lines':len(data.splitlines())}
 print(f"\n===== {d['file']} =====\n",data.decode())
 if d not in out:out.append(d)
f.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
