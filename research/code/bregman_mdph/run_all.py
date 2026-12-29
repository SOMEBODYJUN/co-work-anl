#!/usr/bin/env python3
"""Run the finite verification suite and retain exact stdout and source hashes."""
from pathlib import Path
import subprocess,sys,json,hashlib,platform
ROOT=Path(__file__).resolve().parent
scripts=['kernels_verify.py','models_verify.py','calculus_verify.py','ppa_verify.py','games_verify.py','splitting_verify.py']
results=[]
for name in scripts:
 p=ROOT/name
 result=subprocess.run([sys.executable,str(p)],cwd=ROOT,text=True,capture_output=True,check=False)
 (ROOT/(p.stem+'.log')).write_text(result.stdout+result.stderr)
 results.append({'script':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'exit_code':result.returncode,'stdout_file':p.stem+'.log'})
 print(name, 'PASS' if result.returncode==0 else 'FAIL')
 if result.returncode:print(result.stdout,result.stderr)
manifest={'python':platform.python_version(),'scope':'Finite identity, inequality, and counterexample checks; general theorems require the accompanying proofs.','scripts':results}
(ROOT/'verification_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
if any(x['exit_code'] for x in results):raise SystemExit(1)
print('ALL SIX VERIFIERS PASSED')
