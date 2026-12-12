"""Count durable study artifacts; this is not a semantic quality verdict."""
import argparse,hashlib,json
from collections import defaultdict
from pathlib import Path
STUDY=Path(__file__).resolve().parents[1]
def status():
    manifest=json.loads((STUDY/'protocol/materials.json').read_text())
    phases={r['source_id']:r['phase'] for r in manifest['materials']}
    out={};invalid=[];files=[]
    for arm in ('primary','independent','m0','m0_extra','m1','m2','reference'):
        counts=defaultdict(int)
        pattern='*.first.json' if arm in ('primary','independent') else '*.json'
        seen=set()
        for p in sorted((STUDY/'outputs'/arm).glob(pattern)):
            try:
                raw=p.read_bytes();r=json.loads(raw);sid=r['source_id']
                if sid not in phases:raise ValueError('unregistered source')
                if sid not in seen:counts[phases[sid]]+=1;seen.add(sid)
                files.append({'path':str(p.relative_to(STUDY)),'source_id':sid,'arm':arm,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)})
            except (ValueError,KeyError) as e:invalid.append({'path':str(p.relative_to(STUDY)),'error':str(e)})
        out[arm]=dict(counts)
    return {'scope':'Actual parseable files only, not semantic validation','counts':out,'invalid':invalid,'files':files}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--files',action='store_true');a=p.parse_args();r=status()
    if not a.files:r.pop('files')
    print(json.dumps(r,ensure_ascii=False,indent=2))
