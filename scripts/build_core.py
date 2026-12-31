"""Build the Windows runtime catalog and optionally a self-verifying core ZIP.

Run on a clean release tree after materializing delivery/native-ui.json. No git
or installed workstation is needed to repeat this step on a Windows runner.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
INDEX = 'delivery/core-files.json'
# Positive selection. In particular no app sources, local build trees, build
# scripts, unrelated top-level directories, git metadata, CI files or logs.
REQUIRED = """
bootstrap_local.ps1 pp.cmd
scripts/deploy.py scripts/launch.ps1 scripts/lib/runtime.ps1 scripts/lib/native.ps1
scripts/lib/device_queries.ps1 scripts/workflows/bootstrap_review.py
scripts/professional.py scripts/devices.ps1 native/install-dock.ps1 native/install-webview.ps1
delivery/art.json delivery/learning.json delivery/stations.json delivery/professional.json
delivery/native-ui.json delivery/native-packages.json delivery/hermes-windows-autoupdate.json
stations/art/art.py stations/art/timeline.py stations/art/template.txt stations/art/NOTICE.md stations/art/README.md
stations/cloud/sync.py stations/cloud/schedule.ps1 stations/cloud/handoff.md
stations/data/explore.py stations/data/risk.py stations/data/risk.ipynb stations/data/study.csv
stations/finance/account.py stations/finance/bills.py
stations/information/reader.py stations/information/read.cjs stations/information/health.py stations/information/compose.yml
stations/monica/station.py stations/monica/oci.py stations/monica/compose.yml
stations/learning/entry.py stations/learning/ready.py stations/learning/environment.py
stations/learning/bootstrap_mean.ipynb stations/learning/bootstrap_mean.py
stations/learning/experiment.drawio stations/learning/experiment.mmd stations/learning/plot.py
stations/learning/report.docx stations/learning/report.md
stations/ocr/texo.py stations/ocr/recognize.cjs stations/ocr/document_ai.py stations/ocr/BUILD.md
stations/ocr/texo-local.patch
docs/handbook/install.md
docs/handbook/method-example.docx
""".split()
EXTRAS = (
    'stations/learning/report.pdf', 'stations/learning/proof/*.png',
    'docs/handbook/*.md', 'docs/handbook/*.html', 'docs/handbook/*.pdf',
    'docs/handbook/*.css', 'docs/handbook/images/*', 'delivery/licenses/*.txt',
    'stations/learning/methods/**/*', 'stations/learning/licenses/*',
    'stations/learning/figure/**/*', 'stations/learning/vault/*', 'stations/ocr/examples/*',
)
EXTENSIONS = {'.md', '.txt', '.license', '.js', '.html', '.css', '.png', '.tex',
              '.jpg', '.webp', '.svg', '.pdf'}
PRIVATE = re.compile(r'(^\.|token|credential|secret|password|private.key|pineapple|maodie)', re.I)


def catalog(root):
    names = set(REQUIRED)
    for pattern in EXTRAS:
        for path in root.glob(pattern):
            if not path.is_file():
                continue
            name = path.relative_to(root)
            if any(PRIVATE.search(part) or part in {'node_modules', 'dist', 'build', '__pycache__'}
                   for part in name.parts):
                continue
            if (path.suffix.lower() in EXTENSIONS or path.name in ('LICENSE', 'G2-LICENSE')
                    or name.as_posix() == 'stations/learning/methods/drawio-plugin/plugin.json'):
                names.add(name.as_posix())
    if len({n.casefold() for n in names}) != len(names):
        raise ValueError('Names collide on Windows')
    files = {}
    for name in sorted(names):
        path = root / name
        if not path.is_file() or path.resolve() != root.resolve() / name:
            raise ValueError(f'Missing or linked release file: {name}')
        files[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return {'schema': 1, 'files': files}


def build(root, archive=None):
    index = catalog(root)
    data = (json.dumps(index, ensure_ascii=False, indent=2) + '\n').encode()
    path = root / INDEX
    if not path.is_file() or path.read_bytes() != data:
        path.write_bytes(data)
    if archive is not None:
        archive.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.NamedTemporaryFile(dir=archive.parent, delete=False) as output:
            tmp = Path(output.name)
        try:
            with zipfile.ZipFile(tmp, 'w') as package:
                for name, sha in {**index['files'], INDEX: hashlib.sha256(data).hexdigest()}.items():
                    body = (root / name).read_bytes()
                    if hashlib.sha256(body).hexdigest() != sha:
                        raise ValueError(f'Input changed during packaging: {name}')
                    entry = zipfile.ZipInfo(name, date_time=(2026, 12, 31, 0, 0, 0))
                    entry.external_attr = 0o100644 << 16
                    package.writestr(entry, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
            os.replace(tmp, archive)
        finally:
            tmp.unlink(missing_ok=True)
    return index


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zip', type=Path)
    args = parser.parse_args()
    result = build(ROOT, args.zip)
    print(f"{len(result['files'])} runtime files indexed at {INDEX}")
    if args.zip:
        print(f'{args.zip}  {args.zip.stat().st_size} bytes  {hashlib.sha256(args.zip.read_bytes()).hexdigest()}')
