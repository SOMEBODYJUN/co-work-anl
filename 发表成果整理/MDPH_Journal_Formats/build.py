#!/usr/bin/env python3
"""Build each journal edition with three pdfLaTeX passes (Python stdlib only)."""
from pathlib import Path
import argparse,subprocess,shutil,json,hashlib
BASE=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--venue',choices=['all','SIAM','MOR','MP'],default='all');args=p.parse_args()
engine=shutil.which('pdflatex')
if not engine:raise SystemExit('Install TeX Live or MiKTeX with pdfLaTeX.')
results=[]
for venue in ['SIAM','MOR','MP']:
    if args.venue not in ['all',venue]:continue
    d=BASE/venue;name='MDPH_'+venue
    for passnum in range(1,4):
        entry={'MOR':'main.tex','SIAM':'main_SIAM.tex','MP':'main_MP.tex'}[venue]
        r=subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error','-file-line-error','-jobname='+name,'-output-directory='+str(d),entry],cwd=BASE,capture_output=True,text=True)
        (d/(name+'.console.txt')).write_text(r.stdout+r.stderr)
        if r.returncode:
            print(r.stdout[-5500:]);raise SystemExit(r.returncode)
    log=(d/(name+'.log')).read_text(errors='replace')
    errors=[line for line in log.splitlines() if 'undefined' in line.lower() or 'multiply defined' in line.lower() or 'Missing character:' in line or line.startswith('!')]
    if errors:raise SystemExit('\n'.join(errors))
    pdf=d/(name+'.pdf');dest=BASE/'output'/pdf.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(pdf,dest)
    entry={'venue':venue,'pdf':dest.name,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'passes':3,'reference_errors':errors,'overfull':[line for line in log.splitlines() if line.startswith('Overfull ')]}
    if entry['overfull']:raise SystemExit(venue+': overfull box found; see the log.')
    results.append(entry);print(venue+': built '+str(dest.stat().st_size)+' bytes; '+str(len(entry['overfull']))+' overfull boxes',flush=True)
report_path=BASE/'review/build_report.json'
previous=json.loads(report_path.read_text()) if report_path.exists() else []
merged={entry['venue']:entry for entry in previous}
merged.update({entry['venue']:entry for entry in results})
report_path.write_text(json.dumps([merged[v] for v in ['SIAM','MOR','MP'] if v in merged],indent=2)+'\n')
