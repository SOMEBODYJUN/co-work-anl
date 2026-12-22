"""Refresh replay arm and both coordinated cuts without rerunning unchanged imagery."""
import csv,json
from pathlib import Path
import numpy as np
from experiment import evaluate_once,load_scene,make_tracks,CASES
p=Path('results')
f=p/'viewer.json'
demo=json.loads(f.read_text())
with (p/'demo.csv').open() as stream:
    rows=[r for r in csv.DictReader(stream) if r['attack'] not in ('cut','shared_cut')]
test=[]
for name, entry in demo.items():
    with np.load('data/'+name+'.npz') as x:
        data={k:x[k] for k in x.files}
    _,_,R,C=load_scene('data/'+name+'_dense/urd',max(data['images'].shape[1:3]))
    tracks=make_tracks(data)
    for key,records in entry['frames'].items():
        kind=key.rstrip('0123456789')
        if kind not in ("cut","shared_cut"):continue
        rate={'haar10':.1,'haar30':.3,'alias':.2}.get(key,0.)
        print(name,key,flush=True)
        if kind in ('cut','shared_cut'):
            methods=('raw','shonan','cycle','hybrid','replay')
        else:
            methods=('replay',)
        r,c=evaluate_once(data,R,C,tracks,name,kind,rate,623,methods,True)
        records.update(c);rows.extend(r)
    for kind in ('cut','shared_cut'):
        r,_=evaluate_once(data,R,C,tracks,name,kind,0,31,CASES)
        test.extend(r)

def save(name,result):
    with (p/name).open('w') as stream:
        w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for r in result for k in r)),lineterminator='\n')
        w.writeheader();w.writerows(result)
save('demo.csv',rows)
save('cut.csv',test)
f.write_text(json.dumps(demo,separators=(',',':'),allow_nan=False))
