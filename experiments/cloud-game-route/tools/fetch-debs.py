from pathlib import Path
import sys, ssl, urllib.request, lzma, hashlib, subprocess, json

ROOT = Path(__file__).resolve().parent
context = ssl.create_default_context(cafile='/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem')
def get(url):
    with urllib.request.urlopen(url, context=context, timeout=90) as response:
        return response.read()
index = ROOT / 'downloads/debian-Packages.xz'
if not index.exists():
    index.write_bytes(get('https://deb.debian.org/debian/dists/trixie/main/binary-amd64/Packages.xz'))
wanted = set(sys.argv[1:])
for block in lzma.decompress(index.read_bytes()).decode().split('\n\n'):
    name = block.split('\n', 1)[0].removeprefix('Package: ')
    if name not in wanted:
        continue
    fields = {line.split(': ', 1)[0]: line.split(': ', 1)[1] for line in block.splitlines() if ': ' in line and not line.startswith(' ')}
    archive = ROOT / 'downloads' / Path(fields['Filename']).name
    if not archive.exists():
        data = get('https://deb.debian.org/debian/' + fields['Filename'])
        assert hashlib.sha256(data).hexdigest() == fields['SHA256']
        archive.write_bytes(data)
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == fields['SHA256']
    subprocess.run(['dpkg-deb', '-x', str(archive), str(ROOT / 'tools/sysroot')], check=True)
    (ROOT / 'evidence' / ('package-' + name + '.json')).write_text(json.dumps(fields, indent=2) + '\n')
    wanted.remove(name)
    print('Prepared', name, flush=True)
if wanted:
    raise SystemExit('Packages not found: ' + ', '.join(sorted(wanted)))
