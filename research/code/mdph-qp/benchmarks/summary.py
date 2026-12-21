"""Rebuild comparisons from raw logs. Reject dropped or duplicated benchmark keys."""
import json
import math
from pathlib import Path
import itertools
from statistics import median, fmean
from collections import Counter

R=Path('results')


def read(name):
    return list(map(json.loads,(R/(name+'.jsonl')).read_text().splitlines()))


def validate(data,keys,values):
    observed=Counter(tuple(x[k] for k in keys) for x in data)
    target=Counter(itertools.product(*values))
    if target!=observed:
        raise RuntimeError(f'coverage mismatch, missing: {list(target-observed)[:4]}, extra: {list(observed-target)[:4]}')


def group(rows,key):
    return [r for r in rows if all(r[k]==v for k,v in key.items())]


def summarize(rows,t=None):
    good=[x for x in rows if x["passed"]]
    out=dict(total=len(rows),passed=len(good),timeout=sum(r["status"]=="timeout" for r in rows),
             statuses=dict(Counter(r["status"] for r in rows)),over2=sum(r.get("over2",0) for r in rows),
             calls=sum(r.get('iterations',r.get('iter',0)) for r in rows),
             total_recorded_s=sum(r.get("wall",0) for r in rows),
             max_rss_mib=max((r.get('peak_process_rss',r.get('rss_kib',0)*1024)/2**20 for r in rows),default=0) or None)
    if good:
        times=sorted(x['wall'] for x in good)
        out.update(median_s=median(times),p95_s=times[math.ceil(.95*len(times))-1],
                   median_iterations=median(r.get('iterations',r.get('iter')) for r in good))
    if t is not None:
        out['penalized_SGM_s']=math.expm1(fmean(math.log1p(x['wall'] if x['passed'] else 2*t) for x in rows))
    return out


def build():
    base=['osqp','clarabel','highs','scs']
    native=['mdph-fixed','mdph-cert','mdph-trial']
    mm=read('maros_screen')
    names=base+['mdph-cert']
    label=[x['name'] for x in read('maros_manifest')]
    if len(set(label))!=138:
        raise ValueError('invalid Maros manifest')
    validate(mm,['case','name','tol'],[label,names,[1e-4,1e-6]])
    out={'maros_screen':{str(t):{name:summarize(group(mm,dict(tol=t,name=name)),3)
                     for name in names} for t in [1e-4,1e-6]}}
    for filename,methods,sizes,tols,days,reps in [
        ('cold',base+native,[500,2000],[1e-4,1e-6],1,1),
        ('large',base+['mdph-cert','border-cert'],[5000,10000,20000],[1e-4],1,1),
        ('repeats',['osqp','clarabel','scs','mdph-fixed','mdph-cert','border-cert'],[5000,20000],[1e-4],1,3),
        ('rolling',base+native+['border-cert'],[500],[1e-4],250,1)]:
        rows=read(filename)
        validate(rows,['case','name','tol','day','rep'],
                 [['p:'+str(n) for n in sizes],methods,tols,range(days),range(reps)])
        out[filename]={f'{n}_{t}':{name:summarize(group(rows,dict(case='p:'+str(n),name=name,tol=t)))
                                    for name in methods} for t in tols for n in sizes}
    for f,methods,sizes in [
        ('paired',['mdph-fixed','mdph-cert','border-fixed','border-cert','osqp'],[5000,20000]),
        ('path',['border-fixed','border-cert','osqp'],[500,2000,5000,10000,20000])]:
        rows=read(f)
        validate(rows,['n','name','rep' if f=='paired' else 'day'],
                 [sizes,methods,range(3 if f=='paired' else 250)])
        out[f]={str(n):{name:summarize(group(rows,dict(n=n,name=name))) for name in methods} for n in sizes}
    # Read the diagnostic subset from the original holdings, not the retry log.
    flagged = {(r['n'],r['name'],r['day']):r['turnover'] for r in read('path')
               if r['name'] in ('osqp','border-cert') and r['turnover']>.2001}
    retries=read('refine')
    for r in retries:
        key=r['n'],r['name'],r['day']
        if r['tol']!=1e-6 or flagged.pop(key,None)!=r['prior']:
            raise ValueError(f'unexpected or duplicate retry: {key}')
        ok=r['status']=='solved' and r['passed'] and r['turnover']<=.2001
        if r['accepted']!=ok:
            raise ValueError(f'inconsistent turnover decision: {key}')
    if flagged:
        raise ValueError(f'missing {len(flagged)} turnover retries')
    out['refine']={}
    for name in ('border-cert','osqp'):
        rows=group(retries,dict(name=name))
        out['refine'][name]=dict(flagged=len(rows),accepted=sum(r['accepted'] for r in rows),
                               total_recorded_s=sum(r['wall'] for r in rows),
                               above_exact_limit=sum(r['turnover']>.20 for r in rows))
    return out


if __name__=='__main__':
    table=build()
    (R/'summary.json').write_text(json.dumps(table,indent=2,allow_nan=False)+'\n')
    for k in ('maros_screen','paired','path'):
        for i,names in table[k].items():
            for name,row in names.items():
                print(k,i,name,row['passed'],row['timeout'],round(row['total_recorded_s'],4),
                       round(row.get('median_s',0),4),round(row.get('penalized_SGM_s',0),3),row['calls'],row['over2'])
