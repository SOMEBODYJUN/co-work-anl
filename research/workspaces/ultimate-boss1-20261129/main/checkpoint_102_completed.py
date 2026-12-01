"""Submit the exact completed-work manifest through the normal checkpoint gate."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
W = ROOT / 'research/workspaces/ultimate-boss1-20261129'
MANIFEST = W / 'records/round034_102_completed_checkpoint_paths.json'

def main():
    d = json.loads(MANIFEST.read_text())
    assert d['completed_counts'] == {'independent': 36, 'informed-a': 33, 'informed-b': 33, 'total': 102}
    for r in d['files']:
        raw = (ROOT / r['path']).read_bytes()
        assert len(raw) == r['bytes'] and hashlib.sha256(raw).hexdigest() == r['sha256'], r['path']
    out = W / 'records/round034_102_completed_checkpoint_receipt.json'
    err = W / 'records/round034_102_completed_checkpoint_stderr.txt'
    assert not out.exists() and not err.exists()
    args = [sys.executable, 'work.py', 'checkpoint', *[r['path'] for r in d['files']],
            str(MANIFEST.relative_to(ROOT)), '-m',
            'MKC Boss1: publish eight complete reviewed proofs and preserve 102 actual returns']
    for plan in d['publication_plans']:
        args.extend(['--review-plan', plan])
    with out.open('wb') as stdout, err.open('wb') as stderr:
        c = subprocess.run(args, cwd=ROOT, stdout=stdout, stderr=stderr)
    print(json.dumps({'exit_code': c.returncode, 'receipt': str(out.relative_to(ROOT)),
                      'stderr': str(err.relative_to(ROOT)), 'manifest_paths': len(d['files']) + 1,
                      'review_plans': len(d['publication_plans'])}), flush=True)
    sys.exit(c.returncode)

if __name__ == '__main__': main()
