"""Summarize archived cases and enforce release/optimality scope."""
from pathlib import Path
from statistics import median
import csv
import json
import math

root=Path(__file__).resolve().parent/'results'
def rows(name):
    with (root/(name+'.csv')).open() as f:return list(csv.DictReader(f))
cases=[r for key in ['sweep','replay'] for r in rows(key) if r['attack'] not in ('cut','shared_cut')]
cases+=rows('cut')
wits=[r for r in cases if r['method']=='replay']
print('mode | cases | caught/corrupt | certified | accepted | unsafe_accepted_P95>2deg | median_P95_deg | median_fast_check_ms')
for a,pct in [('haar',.10),('haar',.20),('haar',.30),('haar',.40),('alias',.10),('alias',.20),('alias',.30),('cut',0.),('shared_cut',0.)]:
    rs=[r for r in wits if r['attack']==a and float(r['requested'])==pct]
    assert len(rs)==(24 if a in ('haar','alias') else 2)
    accepted=[r for r in rs if r['status']=='accepted']
    assert all(r['certificate']=='True' and r['bridge_free']=='True' for r in accepted)
    print(a,pct,len(rs),f"{sum(int(r['caught']) for r in rs)}/{sum(int(r['corrupt']) for r in rs)}",
          sum(r['certificate']=='True' for r in rs),len(accepted),
          sum(float(r['rotation_p95_deg'])>2 for r in accepted),
          round(median(float(r['rotation_p95_deg']) for r in accepted),4) if accepted else '—',
          round(median(float(r['cert_ms']) for r in accepted),3) if accepted else '—')
for r in wits:
    if r['attack'] in ('cut','shared_cut'):assert r['status']=='disconnected' and r['caught']==r['corrupt']
print('Full COLMAP with pristine and corrupted records [separate from frozen-camera trials]')
for f in sorted(root.glob('stock-*.json')):
    for r in json.loads(f.read_text()):
        if r['attack']=='cut0' and 'actual_corrupt' not in r:continue
        print(f.stem,r['attack'],r['method'],r['status'],r.get('caught'),r.get('actual_corrupt'),
              *(round(r[key],4) if key in r else '—' for key in ('angular_p95','rmse_pct','wall_ms')))
with (root/'interval.jsonl').open() as f:
    proofs=[json.loads(s) for s in f if s.strip()]
assert len(proofs)==10 and all(r['proved'] and math.isfinite(r['upper_gap']) and r['upper_gap']<1e-6 for r in proofs)
print('Interval proofs',len(proofs),'wall_ms_minmax',
      [round(f(r['ms'] for r in proofs),2) for f in (min,max)],'max_gap',max(p['upper_gap'] for p in proofs))
print('PASS')
