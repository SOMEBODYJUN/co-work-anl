"""Aggregate paired endpoints. No imports from solver or model."""
import json
from collections import Counter
from pathlib import Path
from statistics import mean, median
here=Path(__file__).resolve().parent

def read(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s]

def motion(case):
    base=here/'motion-results'/case
    scores=read(base/'results.jsonl')
    traces=read(base/'trace.jsonl')
    expected={'holdout':(6,12),'full':(1,10),'matched':(3,8),'diffusion':(1,8),
              'diffpir':(3,8),'low-lambda':(3,8)}[case]
    assert all(len(r['history'])<=expected[1] for r in traces)
    for r in traces:
        assert [h['nfe'] for h in r['history']]==list(range(1,len(r['history'])+1))
    assert len(set((x['case'],x.get('seed',0)) for x in traces))==expected[0]
    endpoint={}
    keys=list(dict.fromkeys(r['arm'] for r in scores))
    for m in keys:
        rows=[r for r in scores if r['arm']==m and (r['nfe']==expected[1] or m=='restormer')]
        completed=[r for r in rows if r['status'] in ('budget','prefix')]
        endpoint[m]=rows
        print(f'{case:12} {m:20} {len(completed)}/{expected[0]} '
              f'{mean(r["psnr"] for r in completed):7.3f} dB '
              f'SSIM {mean(r["ssim"] for r in completed):7.4f} '
              f'{median(r["wall_ms"] for r in completed)/1000:6.3f} s '
              f'α>2 {sum(r["high"] or 0 for r in completed)}/'
              f'{sum(r["used"] or 0 for r in completed)} '
              f'rollback {sum(r["rollback"] for r in rows)}')
    if 'adaptive' in endpoint and 'cap2' in endpoint:
        m='adaptive-same-cap2' if 'adaptive-same-cap2' in endpoint else 'cap2'
        a={r['case']:r['psnr'] for r in endpoint['adaptive']}
        b={r['case']:r['psnr'] for r in endpoint[m]}
        pair=[a[k]-b[k] for k in a if k in b]
        print('  paired adaptive − cap2',round(mean(pair),5),'dB, wins',sum(v>1e-5 for v in pair),'/',len(pair))
    print(' ',Counter(x.get('status','budget') for x in traces))

if __name__=='__main__':
    for case in ('holdout','matched','full','diffusion','diffpir','low-lambda'):
        if (here/'motion-results'/case/'results.jsonl').is_file():
            motion(case)
    print('PASS')
