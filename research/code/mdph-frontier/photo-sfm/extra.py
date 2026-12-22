import csv
import numpy as np
from experiment import evaluate_once, load_scene,make_tracks
r=[]
for name in ['fountain','herzjesu']:
    with np.load('data/'+name+'.npz') as x:
        data={k:x[k] for k in x.files}
    _,_,R,C=load_scene('data/'+name+'_dense/urd',max(data['images'].shape[1:3]))
    tracks=make_tracks(data)
    for k, f in [('none',0),('haar',.1),('haar',.2),('haar',.3),('haar',.4),('alias',.1),('alias',.2),('alias',.3),('cut',0),('shared_cut',0)]:
        print(name,k,f,flush=True)
        seeds=(31,113,227,449,881,1093,1889,2221,3203,4441,5471,6653) if k in ('haar','alias') else (31,)
        for seed in seeds:
            q,_=evaluate_once(data,R,C,tracks,name,k,f,seed,('replay',))
            r.extend(q)
out=csv.DictWriter(__import__('sys').stdout,fieldnames=list(dict.fromkeys(k for row in r for k in row)))
with open('results/replay.csv','w') as stream:
    out=csv.DictWriter(stream,fieldnames=out.fieldnames,lineterminator='\n')
    out.writeheader();out.writerows(r)
