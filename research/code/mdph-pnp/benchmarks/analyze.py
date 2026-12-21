"""Aggregate the planned runs without access to images or model weights."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
from statistics import mean, median

from .audit_guard import check

BUDGETS = (5, 8, 12, 16, 25, 50)
ORDER = ['dpir','drs1.0','drs1.6','drs1.8','drs2.2','drs2.5','aa3','aa5',
         'hybrid','mdph','cap2','guard_off']
LABEL = dict(dpir='HQS', mdph='MDPH', cap2='Cap 2', guard_off='No guard',
             aa3='AA3', aa5='AA5', hybrid='AA5 + MDPH')
LABEL.update({m:'DRS '+m[3:] for m in ORDER if m.startswith('drs')})
KEYS = ('psnr','ssim','lpips','measurement_rms','elapsed_ms')


def rows(path):
    return [json.loads(s) for s in path.read_text().splitlines()]


def write_csv(path, data):
    if not data:
        return
    with path.open('w',newline='',encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


def read(root):
    all_runs=[]
    stats=Counter()
    for folder in sorted((root/'runs').iterdir()):
        if not folder.is_dir():
            continue
        if not (folder/'complete').exists():
            raise RuntimeError('Incomplete run '+folder.name)
        plan=json.loads((folder/'plan.json').read_text())
        samples=list(range(plan['begin'],plan['begin']+plan['count']))
        if plan['phantom']:
            samples.append(0)
        methods=plan['methods'][:]
        if plan['rerun_hqs'] and 'dpir' in methods:
            methods.extend('dpir@'+str(k) for k in BUDGETS if k<plan['nfe'])
        expected={(i,m) for i in samples for m in methods}
        for r in rows(folder/'raw.jsonl'):
            expected.remove((r['index'],r['method']))
            if not all(r[k]==plan[k] for k in ('tag','size','task','noise','prior','sigma')):
                raise ValueError(f'run metadata changed: {folder}')
            if r['limit']!=int(r['method'].partition('@')[2] or plan['nfe']):
                raise ValueError('incorrect budget')
            stats.update(check(r))
            all_runs.append(r)
        if expected:
            raise ValueError(f'{folder}: missing {expected}')
    if not all_runs:
        raise ValueError('No measurements')
    return all_runs,stats


def group(r):
    if r['family']=='phantom':
        return r['tag']+'-phantom'
    if r['tag'] in ('ab4','ab8','paired4','paired8'):
        return 'brain'+r['tag'][-1]
    return r['tag']


def valid(r):
    return r['history'][:r['nfe']-int(r['status']!='budget')]


def avg(seq,keys):
    return {k:mean(s[k] for s in seq) if seq else None for k in keys}


def calc(data):
    runs={(group(r),r['index'],r['method']):r for r in data}
    if len(runs)!=len(data):
        raise ValueError('Duplicate key')
    fixed=defaultdict(list)
    tails=defaultdict(list)
    hits=[]
    for (tag,i,m),r in sorted(runs.items()):
        if '@' in m:
            continue
        tails[tag,m].append(r)
        for k in BUDGETS:
            if k<=r['limit']:
                fixed[tag,k,m].append(runs.get((tag,i,m+'@'+str(k)),r))
        ref=runs.get((tag,i,'drs1.6'))
        if ref is None or ref['status']!='budget':
            continue
        for key in ('initial','noise','task','prior','size','limit'):
            if ref[key]!=r[key]:
                raise ValueError(f'Unpaired sample {tag}, {key}')
        for gap in (.5,.2):
            threshold=ref['history'][-1]['psnr']-gap
            h=next((s for s in valid(r) if s['psnr']>=threshold),None)
            hits.append(dict(tag=tag,index=i,method=m,gap=gap,threshold=threshold,limit=r['limit'],
                             nfe=h['nfe'] if h else None,ms=h['elapsed_ms'] if h else None,
                             status=r['status']))
    records=[]
    for (tag,k,m),rr in sorted(fixed.items(),key=lambda t:(t[0][0],t[0][1],ORDER.index(t[0][2]))):
        seq=[valid(r)[k-1] for r in rr if len(valid(r))>=k]
        row=rr[0]
        records.append(dict(tag=tag,k=k,method=m,n=len(rr),ok=len(seq),
            prior=row['prior'],size=row['size'],task=row['task'],noise=row['noise'],
            schedule='prefix' if m=='dpir' and row['limit']!=k else 'full',**avg(seq,KEYS)))
    stability=[]
    for (tag,m),rr in sorted(tails.items()):
        charged=sum(r['nfe'] for r in rr)
        bad=sum(r['status']!='budget' for r in rr)
        drops=sum(r['status']=='budget' and max(s['psnr'] for s in valid(r))-valid(r)[-1]['psnr']>3 for r in rr)
        net=sum(s['net_ms'] for r in rr for s in r['history'])
        update=sum(s['update_ms'] for r in rr for s in r['history'])
        stability.append(dict(tag=tag,method=m,n=len(rr),limit=rr[0]['limit'],
            noise=rr[0]['noise'],failed=bad,failed_pct=100*bad/len(rr),drop3=drops,
            bad_or_drop_pct=100*(bad+drops)/len(rr),calls=charged,
            validated_over2=sum(check(r)['validated_over2'] for r in rr),
            rollbacks=sum(check(r)['rejected'] for r in rr),update_pct_net=100*update/net))
    return records,stability,hits


def compare(hits):
    lookup={(h['tag'],h['index'],h['method'],h['gap']):h for h in hits}
    targets=defaultdict(list)
    for h in hits:
        targets[h['tag'],h['gap'],h['method']].append(h)
    comparisons=[]
    for (tag,gap,m),rr in sorted(targets.items()):
        reached=[h for h in rr if h['nfe'] is not None]
        base=[lookup[tag,h['index'],'drs1.6',gap] for h in reached]
        row=dict(tag=tag,gap=gap,method=m,n=len(rr),hit=len(reached))
        for key in ('nfe','ms'):
            value=mean(h[key] for h in reached) if reached else None
            baseline=mean(h[key] for h in base) if base else None
            row[key]=value
            row['drs16_'+key]=baseline
            row[key+'_saved_pct']=100*(1-value/baseline) if baseline else None
        comparisons.append(row)
    return comparisons


def tune_table(root):
    tests=defaultdict(list)
    for r in rows(root/'tuned.jsonl'):
        if r['part']=='test':
            tests[r['task'],r['method']].append(r)
    out=[]
    for (task,m),rr in sorted(tests.items()):
        ok=[r for r in rr if r['status']=='budget']
        out.append(dict(task=task,method=m,n=len(rr),ok=len(ok),lam=rr[0]['lam'],
                        **avg(ok,('psnr','ssim','lpips','elapsed_ms'))))
    return out


def time_table(root):
    grouped=defaultdict(list)
    for r in rows(root/'timing.jsonl'):
        grouped[r['method']].append(r)
    out=[]
    for m,rr in grouped.items():
        net=sum(s['net_ms'] for r in rr for s in r['history'])
        updates=sum(s['update_ms'] for r in rr for s in r['history'])
        out.append(dict(method=m,n=len(rr),median_ms=median(r['wall_ms'] for r in rr),
                        psnr=mean(r['psnr'] for r in rr),update_pct=100*updates/net,
                        avg_update_ms=updates/sum(r['nfe'] for r in rr),
                        avg_net_ms=net/sum(r['nfe'] for r in rr),
                        rss_after_mib=median(r['rss_after'] for r in rr)/2**20))
    return sorted(out,key=lambda x: ORDER.index(x['method']))


def tex(root,result):
    def table(title,columns,values):
        lines.extend([r'\begin{table}[htbp]\centering\small',r'\caption{'+title+'}',
                      r'\begin{tabular}{l'+'r'*(len(columns)-1)+r'}\hline',
                      ' & '.join(columns)+r' \\ \hline'])
        for row in values:
            lines.append(' & '.join(row)+r' \\')
        lines.extend([r'\hline\end{tabular}',r'\end{table}',''])
    lines=['% Generated by benchmarks.analyze. No packages required.','% Simulated measurements on public reference images.']
    for tag in sorted(set(r['tag'] for r in result['fixed'])):
        rr=[r for r in result['fixed'] if r['tag']==tag]
        k=max(r['k'] for r in rr)
        title=tag.replace('_',r'\_')+f", {rr[0]['prior']}, {rr[0]['size']} px, {k} evaluations. Means over completed trials."
        fmt=lambda x:'--' if x is None else f'{x:.4f}'
        table(title,['Method','Valid','PSNR','SSIM','LPIPS','ms'],
             [[LABEL[r['method']],f"{r['ok']}/{r['n']}"]+[fmt(r[j]) for j in ('psnr','ssim','lpips','elapsed_ms')]
              for r in rr if r['k']==k])
        lines.append(r'\clearpage')
    if result['tuned']:
        tasks=sorted(set(r['task'] for r in result['tuned']))
        lookup={(r['method'],r['task']):r for r in result['tuned']}
        table('Independent tuning on two validation images. Test PSNR at eight calls.',
               ['Method']+tasks,[[LABEL[m]]+[f"{lookup[m,t]['psnr']:.2f}" if lookup[m,t]['ok'] else '--' for t in tasks]
                                 for m in ORDER if (m,tasks[0]) in lookup])
    (root/'tables.tex').write_text('\n'.join(lines).rstrip()+'\n')


def analyze(root):
    data,stats=read(root)
    records,stability,hits=calc(data)
    result=dict(audit=dict(stats),fixed=records,stability=stability,targets=compare(hits),
                tuned=tune_table(root) if (root/'tuned.jsonl').exists() else [],
                timing=time_table(root) if (root/'timing.jsonl').exists() else [])
    for name in ('fixed','stability','targets','tuned','timing'):
        write_csv(root/(name+'.csv'),result[name])
    write_csv(root/'first_hits.csv',hits)
    (root/'summary.json').write_text(json.dumps(result,indent=1,allow_nan=False)+'\n')
    tex(root,result)
    return stats


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path('results'))
    print(analyze(parser.parse_args().root))
