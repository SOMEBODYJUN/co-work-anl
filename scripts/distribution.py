"""Make a deterministic starter from the locked component catalogs and core ZIP.

This is a maintainer command. It never reads credentials, downloads, or publishes.
The generated starter verifies its embedded catalog before any installation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TAG = 'personal-proxy-v3.3.0'
CORE = 'PersonalProxy-3.3.0-core.zip'
STARTER = 'PersonalProxy-3.3.0-Start.zip'


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def catalog(payloads):
    records = {}
    official = []

    def add(row, group):
        name = row['file']
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.+\-]{0,150}', name):
            raise ValueError(f'Invalid asset name: {name}')
        if not re.fullmatch('[0-9a-f]{64}', row['sha256']) or not 0 < row['bytes'] < 500_000_000:
            raise ValueError(f'Invalid size or checksum: {name}')
        data = {k: row[k] for k in ('file', 'bytes', 'sha256')}
        data['group'] = group
        if name in records and records[name] != data:
            raise ValueError(f'Duplicate asset: {name}')
        records[name] = data
        local = payloads / name
        # OCI archives may exist only in the release after the Linux build.
        # release-check separately matches every server-side digest.
        if local.exists() and (local.stat().st_size != row['bytes'] or sha(local) != row['sha256']):
            raise ValueError(f'Local asset does not match its catalog: {name}')

    for filename, group in (
        ('native-packages', 'native'), ('native-ui', 'desktop'),
        ('learning', 'learning'), ('stations', 'life'), ('art', 'art'),
    ):
        value = json.loads((ROOT / 'delivery' / (filename + '.json')).read_text())
        for row in value.get('packages', value.get('files', [])) + value.get('images', []):
            if row.get('online') or row.get('delivery', 'bundled') != 'bundled':
                official.append({k: row[k] for k in ('id', 'version', 'file', 'bytes', 'sha256', 'url', 'source', 'reason') if k in row})
            else:
                add(row, group)
    add(json.loads((ROOT / 'delivery/professional.json').read_text()), 'methods')
    path = payloads / CORE
    add({'file': CORE, 'bytes': path.stat().st_size, 'sha256': sha(path)}, 'core')
    return {'schema': 1, 'version': '3.3.0', 'repository': 'SOMEBODYJUN/co-work-anl',
            'tag': TAG, 'core': CORE,
            'files': sorted(records.values(), key=lambda r: (r['group'], r['file'])),
            'officialFollowup': official}


def build(payloads, output):
    output.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(catalog(payloads), ensure_ascii=False, indent=2) + '\n').encode()
    template = (ROOT / 'delivery/Get-Workstation.template.ps1').read_text(encoding='utf-8-sig')
    if template.count('__CATALOG_SHA256__') != 1:
        raise ValueError('Expected exactly one catalog digest placeholder')
    script = template.replace('__CATALOG_SHA256__', hashlib.sha256(data).hexdigest())
    script = b'\xef\xbb\xbf' + script.replace('\r\n', '\n').replace('\n', '\r\n').encode()
    launcher = ('@echo off\r\n"%SystemRoot%\\System32\\WindowsPowerShell\\v1.0\\powershell.exe" '
                '-NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0Get-Workstation.ps1" %*\r\n'
                'set "PP_RESULT=%ERRORLEVEL%"\r\necho.\r\necho Exit code: %PP_RESULT%\r\n'
                'pause\r\nexit /b %PP_RESULT%\r\n').encode('ascii')
    readme = ('Personal Proxy 3.3\n\n解压本包，双击 Start.cmd。默认将资源校验下载到 D:\\AIOS\\packages，'
              '然后装配工作站。不要以管理员身份运行。\n需要改目录或网络路线时，打开 PowerShell 运行：\n'
              '.\\Get-Workstation.ps1 -PayloadDir D:\\AIOS\\packages -NetworkRoute System\n'
              '离线复用资源：加 -Offline。仅下载校验：加 -NoInstall。\n'
              '详细说明：https://github.com/SOMEBODYJUN/co-work-anl/blob/work/ai-workstation/docs/handbook/install.md\n'
              '无需 GitHub Token，不会使用电脑中其他项目的 Python 或 Node。\n').encode('utf-8-sig')
    members = {'Get-Workstation.ps1': script, 'Start.cmd': launcher,
               'distribution.json': data, '开始使用.txt': readme}
    for name, body in members.items():
        (output / name).write_bytes(body)
    with zipfile.ZipFile(output / STARTER, 'w') as archive:
        for name, body in members.items():
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 31, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    print(f'{output / STARTER}  {sha(output / STARTER)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--payloads', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    build(args.payloads.resolve(), args.output.resolve())
