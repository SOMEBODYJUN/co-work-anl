"""Publish exactly the completed99-return manifest through the normal gate."""
import hashlib,json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[4]
W=R/'research/workspaces/ultimate-boss1-20261129'
P=W/'records/round033_99_completed_checkpoint_paths.json'

def main():
 d=json.loads(P.read_text())
 assert d['completed_counts']=={'independent':35,'informed-a':32,'informed-b':32,'total':99}
 for f in d['files']:
  b=(R/f['path']).read_bytes()
  assert len(b)==f['bytes'] and hashlib.sha256(b).hexdigest()==f['sha256'],f['path']
 o=W/'records/round033_99_completed_checkpoint_receipt.json'
 e=W/'records/round033_99_completed_checkpoint_stderr.txt'
 assert not o.exists() and not e.exists()
 args=[sys.executable,'work.py','checkpoint',*[f['path'] for f in d['files']],str(P.relative_to(R)),
       '-m','MKC Boss1: preserve 99 actual returns and four complete bearing reviews']
 with o.open('wb') as out,e.open('wb') as err:
  c=subprocess.run(args,cwd=R,stdout=out,stderr=err)
 print(json.dumps({'exit_code':c.returncode,'receipt':str(o.relative_to(R)),'stderr':str(e.relative_to(R)),'selected_paths':len(d['files'])+1}),flush=True)
 sys.exit(c.returncode)

if __name__=='__main__':main()
