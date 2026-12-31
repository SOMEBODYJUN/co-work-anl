"""Native learning applications. Launched by the workstation's isolated CPython."""
from __future__ import annotations

import argparse
import contextlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'scripts'))
from environment import file_sha, run as venv
from professional import atomic_json, merge_entry, read_json

MANIFEST = json.loads((ROOT / 'delivery/learning.json').read_text(encoding='utf-8'))
FILES = {item['id']: item for item in MANIFEST['files']}
ACTIONS = ('install', 'obsidian', 'notes', 'officecli', 'pandoc', 'pdf4qt', 'pdf', 'pdftool',
           'ocr', 'data', 'data-file', 'query', 'colab', 'qlib', 'notebook', 'check')


def ps(script, *, args=None):
    exe = Path(os.environ['SystemRoot']) / 'System32/WindowsPowerShell/v1.0/powershell.exe'
    code = '[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false);$ErrorActionPreference="Stop";' + script
    return subprocess.check_output([exe, '-NoProfile', '-STA', '-Command', code],
                                   env={**os.environ, **(args or {})}, encoding='utf-8').strip()


def find_obsidian():
    import winreg
    for folder in ('LOCALAPPDATA', 'ProgramFiles', 'ProgramFiles(x86)'):
        base = os.environ.get(folder)
        if not base:
            continue
        for part in ('Obsidian/Obsidian.exe', 'Programs/Obsidian/Obsidian.exe'):
            exe = Path(base) / part
            if exe.is_file():
                return exe
    for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        for key in (r'Software\Classes\obsidian\shell\open\command',
                    r'Software\Microsoft\Windows\CurrentVersion\App Paths\Obsidian.exe'):
            with contextlib.suppress(OSError):
                raw = winreg.QueryValue(hive, key)
                exe = Path(raw.split('"')[1] if raw.startswith('"') else raw)
                if exe.is_absolute() and exe.is_file() and exe.name.lower() == 'obsidian.exe':
                    return exe
    return None


def obsidian(root):
    existing = find_obsidian()
    if existing:
        return existing
    meta = FILES['obsidian']
    installer = root / meta['file']
    if not installer.is_file() or file_sha(installer) != meta['sha256']:
        partial = installer.with_suffix('.part')
        for attempt in range(5):
            start = partial.stat().st_size if partial.exists() else 0
            if start >= meta['bytes']:
                if start == meta['bytes'] and file_sha(partial) == meta['sha256']:
                    break
                partial.unlink()
                start = 0
            request = urllib.request.Request(meta['source'], headers={'Range': f'bytes={start}-'} if start else {})
            try:
                with urllib.request.urlopen(request, timeout=90) as response:
                    resume = response.status == 206
                    if resume and not response.headers.get('Content-Range', '').startswith(f'bytes {start}-'):
                        raise ValueError('Obsidian 范围响应错误')
                    with partial.open('ab' if resume else 'wb') as output:
                        shutil.copyfileobj(response, output)
                if partial.stat().st_size == meta['bytes'] and file_sha(partial) == meta['sha256']:
                    break
            except OSError:
                if attempt == 4:
                    raise
            time.sleep(2**attempt)
        else:
            raise ValueError('Obsidian 原版下载不完整，可重运行续接。')
        partial.replace(installer)
    ps("""$s=Get-AuthenticodeSignature -LiteralPath $env:PP_SETUP
if ($s.Status -ne 'Valid') { throw 'Obsidian publisher verification failed' }
$s.SignerCertificate.Subject""", args={'PP_SETUP': str(installer)})
    subprocess.run([installer, '/S'], check=True, timeout=600)
    installed = find_obsidian()
    if installed:
        return installed
    raise RuntimeError('请核对 Obsidian 安装器返回的宿主路径。')


def archive(assets, key):
    item = FILES[key]
    path = assets / item['file']
    if not path.is_file() or path.stat().st_size != item['bytes'] or file_sha(path) != item['sha256']:
        raise ValueError(f'发行资源缺失或完整性错误，重新取得对应文件后可继续装配 {path}')
    return path


def verify_installed(dest, item):
    def check(path, sha):
        if not path.is_file() or file_sha(path) != sha:
            raise ValueError(f'装配校验失败，已保留现有文件 {path}')
    if 'lockSha256' in item:
        check(dest / 'requirements.txt', item['lockSha256'])
    for wheel in item.get('wheels', []):
        if wheel['name'] == 'pip':
            seeds = list(dest.glob('pip-*.whl'))
            if len(seeds) != 1:
                raise ValueError(f'无法确认安装器 {dest}')
            check(seeds[0], wheel['sha256'])
    for skill in item.get('skills', []):
        check(dest / skill['path'] / 'SKILL.md', skill['sha256'])
    for model in item.get('models', []):
        check(dest / 'public' / model['file'], model['sha256'])
    if item['id'] == 'officecli':
        check(dest / 'officecli.exe', item['sha256'])


def unpack(assets, root, key):
    item = FILES[key]
    dest = root / key
    marker = dest / '.pp-release'
    if marker.is_file() and marker.read_text(encoding='ascii') == item['sha256']:
        verify_installed(dest, item)
        return dest
    if dest.exists():
        raise ValueError(f'保留已有未托管或不同版本目录，请选择独立装配位置 {dest}')
    src = archive(assets, key)
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp) / key
        stage.mkdir()
        if key == 'officecli':
            shutil.copyfile(src, stage / 'officecli.exe')
        else:
            with zipfile.ZipFile(src) as package:
                package.extractall(stage)
        if key == 'ocr':
            with zipfile.ZipFile(stage / 'public/source.zip') as source:
                for model in item['models']:
                    source.extract(model['file'], stage / 'public')
        verify_installed(stage, item)
        (stage / '.pp-release').write_text(item['sha256'], encoding='ascii')
        stage.rename(dest)
    return dest


def install(args, root):
    for key in ('officecli', 'pdf4qt', 'pandoc', 'methods', 'ocr', 'data'):
        unpack(args.assets, root, key)
    python = venv(root / 'data-env', root / 'data')
    subprocess.run([python, '-I', '-X', 'utf8', HERE.parent / 'data/explore.py', '--query'], check=True)
    manifest = root / 'office-skills.json'
    entries = [{'path': str(root / 'methods' / x['path'])}
               for x in FILES['methods']['skills'] if x['selected']]
    plugins = args.config_root / 'plugins'
    manifests = [*plugins.glob('*/plugin.json'), *plugins.glob('*/.antigravity-plugin/plugin.json')]
    entries.append({'path': str(HERE / 'methods/antv-g2-chart')})
    if not any(read_json(path, {}).get('name') == 'drawio' for path in manifests):
        entries.append({'path': str(HERE / 'methods/drawio-plugin/skills/drawio')})
    for row in entries:
        if not (Path(row['path']) / 'SKILL.md').is_file():
            raise ValueError(f"原版 Skill 缺失 {row['path']}")
    atomic_json(manifest, {'entries': entries})
    merge_entry(args.config_root / 'skills.json', 'inherits', {'path': str(manifest)})
    if not args.no_obsidian:
        print(obsidian(root))
    print(f'已装配学习组件，登记文档及绘图方法 {len(entries)} 项。实际加载以宿主会话为准。')


def colab(args, root):
    wheels = unpack(args.assets, root, 'colab')
    base = [Path(os.environ['SystemRoot']) / 'System32/wsl.exe', '-d', args.distro, '--exec']
    def linux(path):
        return subprocess.check_output([*base, 'wslpath', '-u', str(Path(path).resolve())],
                                       encoding='utf-8').strip()
    argv = list(args.rest or ['--help'])
    if argv[0] == 'example':
        argv = ['run', linux(HERE / 'bootstrap_mean.py')]
    else:
        for i, param in enumerate(argv):
            if i > 0 and Path(param).is_absolute() and Path(param).drive:
                argv[i] = linux(param)
    return subprocess.call([*base, '/usr/bin/python3.12', '-I', '-X', 'utf8',
                            linux(HERE / 'environment.py'), linux(wheels), *argv])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home', type=Path, required=True)
    parser.add_argument('--packages', type=Path, required=True)
    parser.add_argument('--assets', type=Path, required=True)
    parser.add_argument('--node', type=Path)
    parser.add_argument('--config-root', type=Path, default=Path.home() / '.gemini/config')
    parser.add_argument('--distro', default='Ubuntu-24.04')
    parser.add_argument('--no-obsidian', action='store_true', help='For isolated assembly and CI')
    parser.add_argument('action', choices=ACTIONS)
    parser.add_argument('rest', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    act = args.action
    root = args.packages.resolve() / 'learning-33'
    root.mkdir(exist_ok=True, parents=True)
    if act == 'check':
        for key, obj in FILES.items():
            if not obj.get('online'):
                print(archive(args.assets, key).name)
        return 0
    if act == 'install':
        install(args, root)
        return 0
    if act in ('obsidian', 'notes'):
        exe = obsidian(root)
        if act == 'notes':
            folder = args.home / 'Bootstrap 阅读样例'
            if not folder.exists():
                shutil.copytree(HERE / 'vault', folder)
            if not (folder / '均值的不确定性.md').is_file():
                raise ValueError(f'示例目录已存在，保留原文件 {folder}')
            print(f'在 Obsidian 中打开此文件夹 {folder}')
            os.startfile(folder)
        subprocess.Popen([exe])
        return 0
    if act == 'notebook':
        os.startfile('https://colab.research.google.com/')
        subprocess.Popen([Path(os.environ['SystemRoot']) / 'explorer.exe', '/select,', str(HERE / 'bootstrap_mean.ipynb')])
        return 0
    if act == 'colab':
        return colab(args, root)
    if act == 'qlib':
        wheelhouse = unpack(args.assets, root, 'qlib')
        python = venv(root / 'qlib-env', wheelhouse, unpack(args.assets, root, 'data'))
        if args.rest and args.rest[0] == 'lab':
            folder = args.home / 'Qlib'
            folder.mkdir(exist_ok=True, parents=True)
            book = folder / 'risk.ipynb'
            if not book.exists():
                shutil.copyfile(HERE.parent / 'data/risk.ipynb', book)
            return subprocess.call([python, '-I', '-m', 'jupyterlab', '--ServerApp.ip=127.0.0.1',
                                    '--ServerApp.root_dir=' + str(folder.resolve()), str(book)], cwd=folder)
        return subprocess.call([python, '-I', '-X', 'utf8', HERE.parent / 'data/risk.py'])
    if act in ('data', 'data-file', 'query'):
        rest = args.rest
        if act == 'data-file' and not rest:
            chosen = ps("""Add-Type -AssemblyName System.Windows.Forms
$d=New-Object System.Windows.Forms.OpenFileDialog
$d.Filter='CSV & Parquet|*.csv;*.parquet'
if ($d.ShowDialog() -eq 'OK') { $d.FileName }""")
            if not chosen:
                return 0
            rest = [chosen]
        command = [root / 'data-env/Scripts/python.exe', '-I', '-X', 'utf8', HERE.parent / 'data/explore.py',
                   '--home', args.home, *rest]
        if act == 'query':
            command.append('--query')
        return subprocess.call(command)
    if act == 'ocr':
        command = [sys.executable, '-I', '-X', 'utf8', HERE.parent / 'ocr/texo.py', '--dir', root / 'ocr']
        if args.node:
            command += ['--node', args.node]
        return subprocess.call([*command, *args.rest])
    if act in ('pdf', 'pdf4qt'):
        subprocess.Popen([root / 'pdf4qt/Pdf4QtEditor.exe', *args.rest])
        return 0
    tools = {'officecli': 'officecli/officecli.exe', 'pandoc': 'pandoc/pandoc-3.15/pandoc.exe',
             'pdftool': 'pdf4qt/PdfTool.exe'}
    return subprocess.call([root / tools[act], *(args.rest or ['--help'])])


if __name__ == '__main__':
    raise SystemExit(main())
