"""Submit the exact completed-work manifest through the ordinary checkpoint."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4];W=R/'research/workspaces/ultimate-boss1-20261129'
manifest=W/'records/round036_109_completed_checkpoint_paths.json';d=json.loads(manifest.read_text())
assert d['completed_counts']=={'independent':38,'informed-a':35,'informed-b':36,'total':109}
for x in d['files']:
 b=(R/x['path']).read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'],x['path']
out=W/'records/round036_109_completed_checkpoint_receipt.json';err=W/'records/round036_109_completed_checkpoint_stderr.txt'
assert not out.exists() and not err.exists()
args=[sys.executable,'work.py','checkpoint',*[x['path'] for x in d['files']],str(manifest.relative_to(R)),'-m','MKC Boss1: publish four complete reviewed proofs and preserve109 actual returns']
for p in d['publication_plans']:args.extend(['--review-plan',p])
with out.open('wb') as o,err.open('wb') as e:c=subprocess.run(args,cwd=R,stdout=o,stderr=e)
print(json.dumps({'exit_code':c.returncode,'receipt':str(out.relative_to(R)),'stderr':str(err.relative_to(R)),'manifest_paths':len(d['files'])+1,'review_plans':len(d['publication_plans'])}),flush=True)
sys.exit(c.returncode)
