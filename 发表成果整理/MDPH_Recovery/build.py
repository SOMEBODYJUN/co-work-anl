#!/usr/bin/env python3
"""Offline, three-pass PDFLaTeX builds; no Python third-party dependency."""
from pathlib import Path
import argparse,subprocess,shutil,sys,json,re,hashlib
BASE=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--edition',choices=['both','redesigned','original'],default='both');args=ap.parse_args()
engine=shutil.which('pdflatex')
if not engine:raise SystemExit('Install a conventional TeX Live or MiKTeX distribution with pdfLaTeX, lmodern, AMS, hyperref, booktabs, enumitem and mathtools.')
out=BASE/'output';out.mkdir(exist_ok=True)
names={'redesigned':'metric_distance_profile','original':'metric_distance_profile_original_figures'}
manifest={'engine':subprocess.run([engine,'--version'],capture_output=True,text=True).stdout.splitlines()[0],'builds':[]}
for edition,name in names.items():
 if args.edition!='both' and args.edition!=edition:continue
 for passnum in range(1,4):
  entry='main.tex' if edition=='redesigned' else 'main_original_figures.tex'
  cmd=[engine,'-interaction=nonstopmode','-halt-on-error','-file-line-error','-jobname='+name,'-output-directory='+str(out),entry]
  r=subprocess.run(cmd,cwd=BASE,capture_output=True,text=True)
  (out/(name+f'.pass{passnum}.txt')).write_text(r.stdout+r.stderr)
  if r.returncode:
   print(r.stdout[-7000:],r.stderr);raise SystemExit(r.returncode)
 log=(out/(name+'.log')).read_text(errors='replace')
 fatal=[line for line in log.splitlines() if 'undefined' in line.lower() or 'multiply defined' in line.lower() or 'Missing character:' in line or line.startswith('!')]
 if fatal:raise SystemExit('\n'.join(fatal))
 pdf=out/(name+'.pdf');assert pdf.is_file() and pdf.stat().st_size>10000
 manifest['builds'].append({'edition':edition,'pdf':pdf.name,'bytes':pdf.stat().st_size,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'passes':3,'fatal_or_undefined_reference_messages':fatal,'overfull_boxes':re.findall(r'Overfull \\[hv]box[^\n]*',log)})
 if any(line.startswith('Overfull ') for line in log.splitlines()):raise SystemExit('Overfull box found; inspect '+str(out/(name+'.log')))
 print(edition+': compiled successfully ('+str(pdf.stat().st_size)+' bytes)')
(out/'build_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
