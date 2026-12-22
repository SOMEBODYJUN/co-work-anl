"""Interleave all three configurations with one CPU affinity and rotate first place."""
import sys
import os
import csv
import subprocess
import json
from pathlib import Path
from panel import SCENES

core=min(os.sched_getaffinity(0))
os.sched_setaffinity(0,{core})
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('data method rep n m kernel_ms check_ms total_ms steps loss grad_inf gap stage raw_rss_MiB python_rss_MiB status'.split())
for i,scene in enumerate(SCENES):
    if os.getenv("GRID_ONLY") and scene!="grid3D_SO3":continue
    for rep in range(3):
        names=['tree','MAKS','MAKS8']
        if os.getenv('BACKEND_TRIAL'):names=['tree','pardiso','MAKS8']
        shift=(i+rep)%3
        for mode in names[shift:]+names[:shift]:
            try:
                cmd=[sys.executable,str(Path(__file__).with_name('duel.py')),scene,mode,str(rep)]
                r=subprocess.run(cmd,capture_output=True,text=True,timeout=60,check=True)
                out.writerow(json.loads(r.stdout))
            except (subprocess.TimeoutExpired,subprocess.CalledProcessError) as exc:
                print(scene,mode,str(exc),file=sys.stderr)
                out.writerow([scene,mode,rep]+[None]*12+[type(exc).__name__])
            sys.stdout.flush()
