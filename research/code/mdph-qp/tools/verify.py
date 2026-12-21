"""Verify the unmodified distribution; no network or third-party modules."""
import hashlib, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'MANIFEST.json').read_text())
for file in manifest['files']:
    p=root/file['name']
    if p.stat().st_size!=file['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=file['sha256']:
        raise SystemExit('Mismatch: '+file['name'])
print('OK:',len(manifest['files']),'files')
