"""Integrity check for an extracted release, Python standard library only."""
import hashlib
import json
from pathlib import Path

def main():
    root=Path(__file__).resolve().parents[1]
    files=json.loads((root/'MANIFEST.json').read_text())['files']
    for item in files:
        path=(root/item['name']).resolve()
        if root not in path.parents or not path.is_file():
            raise ValueError('Missing file '+item['name'])
        body=path.read_bytes()
        if len(body)!=item['bytes'] or hashlib.sha256(body).hexdigest()!=item['sha256']:
            raise ValueError('Changed file '+item['name'])
    print(len(files),'files match manifest')

if __name__=='__main__':
    main()
