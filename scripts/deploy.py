"""Deploy the declared runtime, native desktop and host registrations only."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from professional import atomic_json, digest, hermes_link, merge_entry, read_json

INDEX = 'delivery/core-files.json'
RECEIPT = '.personal-proxy-core.json'
DESKTOP = '.personal-proxy-desktop.json'


def safe_path(root, relative):
    parts = PurePosixPath(relative).parts
    if (not parts or relative.startswith('/') or '..' in parts or '\\' in relative or ':' in relative
            or any(part.endswith((' ', '.')) or PureWindowsPath(part).is_reserved() for part in parts)):
        raise ValueError(f'Invalid release path: {relative}')
    target = root.joinpath(*parts)
    if target.resolve() != root.resolve().joinpath(*parts) or target.is_symlink():
        raise ValueError(f'Linked destination preserved: {target}')
    return target


def replace_file(source, destination, expected):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as f:
        pending = Path(f.name)
    try:
        shutil.copyfile(source, pending)
        if digest(pending) != expected:
            raise ValueError(f'Release file changed: {source}')
        os.replace(pending, destination)
    finally:
        pending.unlink(missing_ok=True)


def core(source, target):
    index = safe_path(source, INDEX)
    catalog = read_json(index)
    if not catalog or catalog.get('schema') != 1 or not isinstance(catalog.get('files'), dict):
        raise ValueError('Use the complete release containing delivery/core-files.json')
    files = catalog['files']
    if not {'bootstrap_local.ps1', 'scripts/launch.ps1', 'scripts/deploy.py'} <= files.keys():
        raise ValueError('Missing entry points in release catalog')
    if (len(set(k.casefold() for k in files)) != len(files)
            or any(k.casefold() in {INDEX, RECEIPT} for k in files)):
        raise ValueError('Invalid duplicate path in release catalog')
    receipt = safe_path(target, RECEIPT)
    previous = read_json(receipt, {})
    if receipt.exists() and (previous.get('schema') != 1 or not isinstance(previous.get('files'), dict)):
        raise ValueError(f'Unmanaged receipt preserved: {receipt}')
    old = dict(previous.get('files', {}))
    old[INDEX] = previous.get('catalogSha256')
    pending = []
    catalog_hash = digest(index)
    # Preflight the entire update. Identical new files left by a power loss
    # are safe to reuse even if the previous receipt is still in place.
    for name, expected in {**files, INDEX: catalog_hash}.items():
        src = safe_path(source, name)
        dst = safe_path(target, name)
        if not src.is_file() or digest(src) != expected:
            raise ValueError(f'Release file differs: {name}')
        if dst.exists():
            if not dst.is_file():
                raise ValueError(f'Expected a file at {dst}')
            actual = digest(dst)
            if actual == expected:
                continue
            if actual != old.get(name):
                raise ValueError(f'Existing user-edited file preserved: {dst}')
        pending.append((src, dst, expected))
    if source.resolve() == target.resolve():
        if not receipt.exists():
            raise ValueError('Install into a separate directory, outside the downloaded release.')
        return
    if target.resolve().is_relative_to(source.resolve()) or source.resolve().is_relative_to(target.resolve()):
        raise ValueError('Keep the downloaded release and the installation separate.')
    for src, dst, expected in pending:
        replace_file(src, dst, expected)
    # Never sweep the install tree. Retire only byte-identical managed files.
    active = {name.casefold() for name in files} | {INDEX}
    for name, expected in old.items():
        if name.casefold() in active:
            continue
        dst = safe_path(target, name)
        if dst.is_file() and digest(dst) == expected:
            dst.unlink()
    atomic_json(receipt, {**catalog, 'catalogSha256': catalog_hash})


def verify_desktop(folder):
    if folder.is_symlink() or folder.is_junction():
        raise ValueError(f'Linked desktop folder preserved: {folder}')
    receipt = read_json(safe_path(folder, DESKTOP), {})
    files = receipt.get('files', {})
    if 'HarnessKit.exe' not in files:
        raise ValueError(f'Unmanaged desktop folder preserved: {folder}')
    actual = set()
    for path in folder.rglob('*'):
        name = path.relative_to(folder).as_posix()
        safe_path(folder, name)
        if path.is_file():
            actual.add(name)
    if actual != set(files) | {DESKTOP}:
        raise ValueError(f'Unmanaged or missing desktop files: {folder}')
    for name, expected in files.items():
        if digest(safe_path(folder, name)) != expected:
            raise ValueError(f'Modified desktop file preserved: {folder / name}')
    return receipt


def desktop(source, payloads, packages):
    rows = [x for x in read_json(source / 'delivery/native-ui.json')['files'] if x['id'] == 'harnesskit']
    if len(rows) != 1:
        raise ValueError('发行清单缺失或重复登记了 HarnessKit。请取得完整的 Windows 发行版。')
    row = rows[0]
    archive = safe_path(payloads, row.get('file') or row['filename'])
    if archive.stat().st_size != row['bytes'] or digest(archive) != row['sha256']:
        raise ValueError('HarnessKit package does not match the release')
    target = safe_path(packages, 'personal-proxy/harnesskit')
    previous = target.with_name('harnesskit.pp-replacing')
    if previous.exists():
        verify_desktop(previous)
        if not target.exists():
            previous.rename(target)
    if target.exists():
        old = verify_desktop(target)
        if previous.exists():
            shutil.rmtree(previous)
        if old['archive'] == row['sha256']:
            return target / 'HarnessKit.exe'
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='harnesskit-stage-', dir=target.parent) as temp:
        stage = Path(temp) / 'app'
        stage.mkdir()
        hashes = {}
        with zipfile.ZipFile(archive) as package:
            for item in package.infolist():
                file = safe_path(stage, item.filename)
                if item.is_dir():
                    file.mkdir(parents=True, exist_ok=True)
                    continue
                file.parent.mkdir(parents=True, exist_ok=True)
                with package.open(item) as data, file.open('xb') as out:
                    shutil.copyfileobj(data, out)
                hashes[item.filename] = digest(file)
        if 'HarnessKit.exe' not in hashes or DESKTOP in hashes:
            raise ValueError('Unexpected desktop package')
        atomic_json(stage / DESKTOP, {'archive': row['sha256'], 'files': hashes})
        if target.exists():
            target.rename(previous)
        try:
            stage.rename(target)
        except OSError:
            if previous.exists() and not target.exists():
                previous.rename(target)
            raise
        if previous.exists():
            shutil.rmtree(previous)
    return target / 'HarnessKit.exe'


def bookkeeping(args):
    # Recreate the pinned adaptation in a disposable stage to verify the
    # installed Skill and the Python module even on repeated installations.
    sys.path.insert(0, str(ROOT / 'stations/finance'))
    from account import protect
    row = next(i for i in read_json(ROOT / 'delivery/stations.json')['files'] if i['id'] == 'bookkeeping')
    archive = args.payloads / row['file']
    data = args.life / 'Bookkeeping'
    folder = args.packages / 'Bookkeeping'
    if digest(archive) != row['sha256'] or not (data / 'config.yaml').is_file():
        raise ValueError('缺少已核对的 Bookkeeping 原版包或本机配置')
    with tempfile.TemporaryDirectory(dir=args.packages) as tmp:
        with zipfile.ZipFile(archive) as src:
            src.extractall(tmp)
        protect(Path(tmp), data)
        for file in Path(tmp).rglob('*'):
            if file.is_file() and digest(file) != digest(safe_path(folder, file.relative_to(tmp).as_posix())):
                raise ValueError(f'保留已变更的账本程序，请核对 {file.name}')
    if args.hermes_cli:
        hermes_link(args.hermes_cli, [folder])
    elif args.config_root:
        merge_entry(args.config_root / 'skills.json', 'entries', {'path': str(folder.resolve())})


def obsidian(args):
    sys.path.insert(0, str(ROOT / 'stations/learning'))
    import entry
    existing = entry.find_obsidian()
    if existing:
        print(existing)
        return
    if args.existing:
        return
    spec = entry.FILES['obsidian']
    installer = args.payloads / spec['file']
    if installer.exists() and digest(installer) != spec['sha256']:
        raise ValueError(f'安装包校验失败，保留文件，请恢复后继续 {installer}')
    if args.offline and not installer.is_file():
        raise ValueError(f'离线装配缺少 {installer}')
    print(entry.obsidian(args.payloads))


def office_rule(packages, config):
    exe = packages / 'learning-33/officecli/officecli.exe'
    if not exe.is_file():
        raise ValueError('OfficeCLI is missing')
    note = exe.parent.parent / 'office-path.md'
    rule = f'---\ntrigger: always_on\n---\nOfficeCLI 已装配。需要处理 Office 文档时直接调用 `{exe}`，无需重复安装。\n'
    if note.exists() and note.read_text(encoding='utf-8') != rule:
        raise ValueError(f'保留已有规则 {note}')
    if not note.exists():
        note.write_text(rule, encoding='utf-8')
    merge_entry(config / 'rules.json', 'entries', {'path': str(note.resolve())})


def same_command(current, wanted):
    # Never re-enable an explicitly disabled MCP or erase host tool filters.
    return isinstance(current, dict) and all(current.get(k) == wanted[k] for k in ('command', 'args', 'env'))


def configure_ag(config, spec):
    path = config / 'mcp_config.json'
    obj = read_json(path, {})
    if not isinstance(obj, dict) or not isinstance(obj.get('mcpServers', {}), dict):
        raise ValueError(f'保留非标准 MCP 配置 {path}')
    servers = obj.setdefault('mcpServers', {})
    if 'trendradar' in servers:
        if same_command(servers['trendradar'], spec):
            return
        raise ValueError('Antigravity 已有不同的 trendradar 服务，原配置未修改')
    servers['trendradar'] = {**spec, 'disabled': True}
    before = path.with_name(path.name + '.before-personal-proxy')
    if path.exists() and not before.exists():
        shutil.copy2(path, before)
    atomic_json(path, obj)


def configure_hermes(cli, spec):
    # Read/write just this key. Never read or echo all other providers' headers.
    key = 'mcp_servers.trendradar'
    def get():
        value = subprocess.run([cli, 'config', 'get', key, '--json'], encoding='utf-8', capture_output=True)
        if value.returncode == 0:
            return json.loads(value.stdout)
        if f'Config key not set: {key}' in value.stdout + value.stderr:
            return None
        raise RuntimeError('请先在本机完成 Hermes 初始化，再重运行装配')
    old = get()
    if old is not None:
        if same_command(old, spec):
            return
        raise ValueError('Hermes 已有不同的 trendradar 服务，原配置未修改')
    wanted = {**spec, 'enabled': False, 'connect_timeout': 240}
    subprocess.run([cli, 'config', 'set', key, json.dumps(wanted, ensure_ascii=False)],
                   check=True, capture_output=True)
    if get() != wanted:
        raise RuntimeError('请核查 Hermes 的 trendradar 原生配置')


def mcp(args):
    if not args.docker.is_file() or not args.docker_desktop.is_file():
        raise ValueError('缺少宿主 Docker Desktop 或 Docker CLI')
    spec = {'command': sys.executable,
            'args': ['-I', '-B', '-X', 'utf8', str(ROOT / 'stations/monica/station.py'),
                     'trendradar', 'mcp', '--life', str(args.life), '--packages', str(args.packages),
                     '--payloads', str(args.payloads)],
            'env': {'PP_DOCKER_EXE': str(args.docker), 'PP_DOCKER_DESKTOP': str(args.docker_desktop)}}
    if args.hermes_cli:
        configure_hermes(args.hermes_cli, spec)
    else:
        configure_ag(args.config_root, spec)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['core', 'desktop', 'bookkeeping', 'obsidian', 'office-rule', 'mcp'])
    for arg in ('source', 'target', 'payloads', 'packages', 'life', 'config-root', 'hermes-cli', 'docker', 'docker-desktop'):
        parser.add_argument('--' + arg, type=Path)
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--existing', action='store_true')
    args = parser.parse_args()
    if args.action == 'core':
        core(args.source, args.target)
    elif args.action == 'desktop':
        print(desktop(args.source, args.payloads, args.packages))
    elif args.action == 'office-rule':
        office_rule(args.packages, args.config_root)
    else:
        {'bookkeeping': bookkeeping, 'obsidian': obsidian, 'mcp': mcp}[args.action](args)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        # subprocess arguments can include per-user config. Keep failures terse.
        if isinstance(exc, subprocess.SubprocessError):
            sys.exit('原生程序调用未完成，请核对安装和本机初始化状态。')
        sys.exit(str(exc))
