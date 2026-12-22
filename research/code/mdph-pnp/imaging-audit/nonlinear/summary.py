"""Check paired outputs and summarize, using only the Python standard library."""
import csv
import math
from pathlib import Path
from statistics import mean, median
from collections import defaultdict

ROOT = Path(__file__).resolve().parent
METHODS = ('drs1.6','drs1.95','guard2.2','aa5','aa5fixed',
           'mdph@2','mdph','hybrid@2','hybrid','dpir')
SCENES = ('Damoh_21','DesMoines_21','Rennes_26')

def read(name):
    with (ROOT/f'{name}.csv').open() as handle:
        return list(csv.DictReader(handle))

def write(name,rows):
    with (ROOT/f'{name}.csv').open('w',newline='') as handle:
        writer = csv.DictWriter(handle,fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def summarize(dataset):
    real = dataset=='test'
    tiles = [(s,str(t)) for s in SCENES for t in range(3 if real else 2)]
    fields = ('gamma','mae_db','bias_db','init_gamma','init_mae_db') if real else (
        'psnr','ssim','center_psnr','rmse_db','init_psnr','init_ssim')
    data = read(dataset)
    by = {(r['scene'],r['tile'],r['method'],int(r['nfe'])):r for r in data}
    assert len(by)==len(data)==len(tiles)*len(METHODS)*10
    assert all(r['status']=='budget' and all(math.isfinite(float(r[k])) for k in fields) for r in data)
    for t in tiles:
        for name in METHODS:
            for k in range(1,11):
                row = by[(*t,name,k)]
                if row['rejected']=='True':
                    assert k>1 and all(row[m]==by[(*t,name,k-1)][m] for m in fields)
        assert len({by[(*t,m,1)][fields[0]] for m in METHODS if m!='dpir'})==1
    summaries = []
    scene_rows = []
    for k in (4,6,8,10):
        for m in METHODS:
            last = [by[(*t,m,k)] for t in tiles]
            allpaid = [by[(*t,m,j)] for t in tiles for j in range(1,k+1)]
            # If the last trial was rejected, account for the residual of the retained output.
            accepted = [next(by[(*t,m,j)] for j in range(k,0,-1)
                             if by[(*t,m,j)]['rejected']=='False') for t in tiles]
            md = lambda key: mean(float(r[key]) for r in last)
            row = dict(dataset=dataset,nfe=k,method=m,n=len(last),**{f:md(f) for f in fields},
                       median_relres='' if m=='dpir' else median(float(r['residual'])/
                         float(by[(*t,m,1)]['residual']) for t,r in zip(tiles,accepted)),
                       rejected=sum(r['rejected']=='True' for r in allpaid),
                       kept_coeff_gt2=sum(float(r['trial_alpha'] or 0)>2 and
                                          r['rejected']=='False' for r in allpaid),
                       elapsed_ms=md('elapsed_ms'))
            summaries.append(row)
            if k==10:
                for scene in SCENES:
                    scene_rows.append(dict(scene=scene,method=m,**{f:mean(
                      float(r[f]) for r in last if r['scene']==scene) for f in fields}))
    write(dataset+'_summary',summaries)
    write(dataset+'_by_scene',scene_rows)
    print(dataset)
    for r in summaries[-10:]:
        print(r['method'],*(f"{r[k]:.6f}" for k in fields),r['median_relres'],r['rejected'],r['kept_coeff_gt2'])
    for m,b in (('mdph','mdph@2'),('hybrid','hybrid@2'),('mdph','aa5fixed'),('hybrid','aa5fixed')):
        ds = [float(by[(*t,m,10)][fields[0]])-float(by[(*t,b,10)][fields[0]]) for t in tiles]
        print(m,b,'delta',mean(ds),'wins',sum((d<0 if real else d>0) for d in ds))
    if real:
        probe = read('probe')
        assert len(probe)==27
        for r in probe:
            assert abs(float(r['alpha'])-float(by[(r['scene'],r['tile'],'mdph',2)]['alpha']))<1e-5
        for eps in ('0.0001','0.001','0.01'):
            sub = [r for r in probe if r['eps']==eps]
            assert len(sub)==9
            print('probe',eps,'expansions',sum(float(r['observed_gain'])>1 for r in sub),
                  'median',median(float(r['observed_gain']) for r in sub))

if __name__=='__main__':
    summarize('test')
    summarize('sim')
