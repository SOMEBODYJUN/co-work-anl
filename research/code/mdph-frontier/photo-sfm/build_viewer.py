"""Build the offline WebGL viewer from measured graph and cloud data."""
import json
import base64
from pathlib import Path
import numpy as np
from reconstruct_scene import encode
from frontend import load_scene
results=Path('results')
scenes=json.loads((results/'viewer.json').read_text())
def compact(rec):
    a=rec.get('graphics')
    if not a:return
    for j,cap in [(0,10000),(2,16000)]:
        X=np.frombuffer(base64.b64decode(a[j]),dtype='<f4').reshape(-1,3)
        RGB=np.frombuffer(base64.b64decode(a[j+1]),dtype='u1').reshape(-1,3)
        assert len(X)==len(RGB)
        if len(X)>cap:
            sample=np.linspace(0,len(X)-1,cap,dtype=int)
            a[j],a[j+1]=encode(X[sample]),encode(RGB[sample])
for name,entry in scenes.items():
    _,_,refR,refC=load_scene('data/'+name+'_dense/urd',max(entry['photo_size']))
    center=refC.mean(0)
    span=np.linalg.norm(np.ptp(refC,axis=0))
    models=json.loads((results/f'colmap-{name}.json').read_text())
    entry['native']={}
    for r in models:
        n=r['arm']
        cases={'none0':'none','haar10':'haar10','haar30':'haar30','alias20':'alias'}
        label=cases[r['attack']]
        base=entry['frames'][label].get('replay') or entry['frames'][label]['hybrid']
        rec={'result':dict(r,corrupt=base['result']['corrupt'],status=base['result']['status'] if n=='hybrid' else '',
                           cert_ms=base['result'].get('cert_ms') if n=='hybrid' else None)}
        model=results/'colmap'/f'{name}-{r["attack"]}-{n}'/'view.npz'
        if model.exists() and 'reprojection' in r:
            with np.load(model) as v:
                xyz=((v['X']-center)/span).astype('<f4')
                C=((v['C']-center)/span).tolist()
                rec['graphics']=[encode(xyz),encode(v['rgb']), '', '', C,v['R'].tolist()]
                if n=='hybrid':rec['edge_state']=base['edge_state']
        compact(rec)
        entry['native'].setdefault(label,{})['replay' if n=='hybrid' else n]=rec
    entry['stock']={}
    for suffix in ('','-records'):
        stock_file=results/f'stock-{name}{suffix}.json'
        if not stock_file.exists():continue
        labels={'none0':'none','haar10':'haar10','haar30':'haar30','alias20':'alias',
                'records20':'records20','records40':'records40'}
        for r in json.loads(stock_file.read_text()):
            label=labels.get(r['attack'])
            if not label:continue
            arm=r['method']
            result=dict(r,rotation_p95_deg=r.get('angular_p95'),
                        camera_rmse_pct=r.get('rmse_pct'),corrupt=r.get('actual_corrupt'),
                        false_reject=(r.get('rejected') or 0)-(r.get('caught') or 0))
            record={'result':result}
            model=results/'stock'/f'{name}-{r["attack"]}-{arm}'/'view.npz'
            if r['status']=='done' and model.exists():
                with np.load(model) as v:
                    xyz=((v['X']-center)/span).astype('<f4')
                    record['graphics']=[encode(xyz),encode(v['rgb']),'','',((v['C']-center)/span).tolist(),v['R'].tolist()]
            compact(record)
            entry['stock'].setdefault(label,{})[arm]=record
    for condition, group in entry['frames'].items():
        for name2 in list(group):
            if name2 not in ('raw','shonan','cycle','hybrid','replay'):del group[name2]
            elif name2 in ('hybrid','cycle'):group[name2].pop('graphics',None)
            else:compact(group[name2])
        # Two graphical backends must be available for the same half of the comparison.
        if 'replay' not in group:raise ValueError(condition)
import gzip
encoded=base64.b64encode(gzip.compress(json.dumps(scenes,separators=(',',':'),allow_nan=False).encode(),compresslevel=7)).decode()
text=Path('viewer.html').read_text().replace('__RESULTS__',encoded)
Path('../Photo-Sync-3D.html').write_text(text)
print('viewer bytes',len(text.encode()))
