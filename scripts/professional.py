"""Install unchanged upstream methods and register native discovery paths."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'delivery/professional.json'


def digest(path: Path) -> str:
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read_json(path: Path, default=None):
    return json.loads(path.read_text(encoding='utf-8-sig')) if path.exists() else default


def atomic_bytes(path: Path, data: bytes) -> None:
    if path.is_file() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        pending = Path(stream.name)
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    try:
        os.replace(pending, path)
    finally:
        pending.unlink(missing_ok=True)


def atomic_json(path: Path, value) -> None:
    atomic_bytes(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))


def verify_tree(root: Path, hashes: dict[str, str], *, reject_extra=False) -> None:
    for name, expected in hashes.items():
        file = root.joinpath(*PurePosixPath(name).parts)
        if not file.is_file() or file.is_symlink() or digest(file) != expected:
            raise ValueError(f'资源已缺失或被修改，保留现场：{file}')
    if reject_extra:
        actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
        if actual != set(hashes):
            raise ValueError(f'目录含非本发行文件，保留原目录：{root}')


def install(skills_root: Path, payloads: Path) -> dict:
    catalog = read_json(LOCK)
    archive = payloads / catalog['file']
    if not archive.is_file() or archive.stat().st_size != catalog['bytes'] or digest(archive) != catalog['sha256']:
        raise ValueError(f'专业方法发行包缺失或校验失败：{archive}')
    skills_root.mkdir(parents=True, exist_ok=True)
    receipt = skills_root / '.personal-proxy-methods.json'
    old = read_json(receipt, {})
    with zipfile.ZipFile(archive) as package:
        hashes = json.loads(package.read('FILES.sha256.json'))
        names = [i.filename for i in package.infolist()]
        if len(names) != len(set(names)) or set(names) != set(hashes) | {'FILES.sha256.json'}:
            raise ValueError('发行包文件索引不一致')
        for item in package.infolist():
            parts = PurePosixPath(item.filename).parts
            if not parts or item.filename.startswith('/') or '..' in parts or '\\' in item.filename or ':' in item.filename:
                raise ValueError('发行包含无效路径')
            if (item.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError('发行包不能包含符号链接')
        roots = {f'upstream/{s["id"]}' for s in catalog['sources']} | {'runtime'}
        if any(not any(n.startswith(r + '/') for r in roots) for n in hashes):
            raise ValueError('资源超出已声明上游目录')
        if old.get('artifactSha256') == catalog['sha256']:
            verify_tree(skills_root, hashes)
            return catalog
        reuse = set()
        for name in roots:
            target = skills_root / name
            previous = target.with_name(target.name + '.pp-replacing')
            if previous.exists() and not target.exists():
                previous.rename(target)
            if target.exists():
                current = {n[len(name)+1:]: h for n, h in hashes.items() if n.startswith(name + '/')}
                try:
                    verify_tree(target, current, reject_extra=True)
                    reuse.add(name)
                    if previous.exists():
                        expected = {n[len(name)+1:]: h for n, h in old.get('files', {}).items() if n.startswith(name + '/')}
                        verify_tree(previous, expected, reject_extra=True)
                        shutil.rmtree(previous)
                    continue
                except ValueError:
                    pass
                subset = {n[len(name)+1:]: h for n, h in old.get('files', {}).items() if n.startswith(name + '/')}
                if not subset:
                    raise ValueError(f'此目录不属于本安装器，保留原文：{target}')
                verify_tree(target, subset, reject_extra=True)
        with tempfile.TemporaryDirectory(prefix='methods-', dir=skills_root) as scratch:
            stage = Path(scratch)
            for name in hashes:
                target = stage / name
                target.parent.mkdir(parents=True, exist_ok=True)
                with package.open(name) as source, target.open('wb') as output:
                    shutil.copyfileobj(source, output)
                if os.name != 'nt':
                    target.chmod((package.getinfo(name).external_attr >> 16) & 0o777 or 0o644)
            verify_tree(stage, hashes)
            for name in sorted(roots):
                if name in reuse:
                    continue
                target = skills_root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                previous = target.with_name(target.name + '.pp-replacing')
                if target.exists():
                    target.rename(previous)
                shutil.move(str(stage / name), target)
                if previous.exists():
                    shutil.rmtree(previous)
            atomic_json(receipt, {'artifactSha256': catalog['sha256'], 'files': hashes})
    return catalog


def selected(skills_root: Path, *, obsidian_plugin=False) -> list[Path]:
    result = []
    for source in read_json(LOCK)['sources']:
        if obsidian_plugin and source['id'] == 'obsidian-skills':
            continue
        for skill in source['skills']:
            if skill['selected']:
                folder = skills_root / 'upstream' / source['id'] / skill['path']
                if not (folder / 'SKILL.md').is_file() or digest(folder / 'SKILL.md') != skill['sha256']:
                    raise ValueError(f'上游方法未正确安装：{folder}')
                result.append(folder.resolve())
    return result


def merge_entry(manifest: Path, key: str, entry: dict) -> None:
    obj = read_json(manifest, {})
    if not isinstance(obj, dict) or not isinstance(obj.get(key, []), list):
        raise ValueError(f'保留现有无效配置，请修复后重试：{manifest}')
    entries = obj.setdefault(key, [])
    canonical = str(Path(entry['path']).resolve()).casefold()
    for current in entries:
        if not isinstance(current, dict) or not isinstance(current.get('path'), str):
            raise ValueError(f'保留现有非标准条目：{manifest}')
        if Path(current['path']).is_absolute() and str(Path(current['path']).resolve()).casefold() == canonical:
            return
    entries.append(entry)
    if manifest.is_file():
        recovery = manifest.with_name(manifest.name + '.before-personal-proxy')
        if not recovery.exists():
            shutil.copy2(manifest, recovery)
    atomic_json(manifest, obj)


def has_obsidian_plugin(config: Path) -> bool:
    candidates = list((config / 'plugins').glob('*/plugin.json'))
    candidates += list((config / 'plugins').glob('*/.antigravity-plugin/plugin.json'))
    return any(read_json(path, {}).get('name') == 'obsidian' for path in candidates)


def configure(skills_root: Path, config: Path) -> dict:
    paths = selected(skills_root, obsidian_plugin=has_obsidian_plugin(config))
    manifest = skills_root / 'antigravity.json'
    rule = skills_root / 'workstation-principles.md'
    content = ('---\ntrigger: always_on\n---\n'
               '# 个人工作站协作原则\n\n'
               '以当前用户原话和最新修正为准，保留目标、限制、排除项与未决问题；不要把以前的建议当作用户批准。\n'
               '先按任务检索实际可用方法，读取完整方法与必要引用，再执行；普通应用通过原生界面或真实 CLI 操作。\n'
               '已明确授权的本任务工程继续完成，不重复请求普通实施确认；费用、账户授权与任务范围依用户实际指令。\n'
               '使用 Superpowers 等方法时，按用户的实际授权判断设计和计划审批是否已经满足；已满足则保留专业设计、计划及审查过程并接着执行，不能只因方法默认要求确认而重复停工。\n'
               '任务中断时保留已验证结果、失败、下一步和成果位置；新约束及时落实到正在做的工作。\n'
               '上游专业方法和私人方法保持原文，只有明确授权才改写。私人方法按需读取，不复制进项目仓库。\n'
               '本机已装工具的绝对路径从 %LOCALAPPDATA%\\PersonalProxy\\install.json 的 paths 读取。使用套件隔离 Python/Node；OfficeCLI、Skills CLI 等先查已装版本，不因原作者文档的首次安装示例重复安装。\n'
               f'完整方法的原生发现清单：{manifest.resolve()}。使用 /skills 查看当前宿主实际加载情况。\n')
    generated = {
        manifest: (json.dumps({'entries': [{'path': str(p)} for p in paths]}, ensure_ascii=False, indent=2) + '\n').encode('utf-8'),
        rule: content.encode('utf-8'),
    }
    receipt = skills_root / '.personal-proxy-discovery.json'
    previous = read_json(receipt, {})
    if not isinstance(previous, dict):
        raise ValueError(f'保留现有非标准登记记录：{receipt}')
    # Check every destination before changing any discovery or host configuration.
    # A managed, unchanged file can upgrade; a personal edit is never overwritten.
    for path, data in generated.items():
        if path.is_symlink() or getattr(path, 'is_junction', lambda: False)():
            raise ValueError(f'保留现有链接，请选择独立的方法目录：{path}')
        if path.exists() and (not path.is_file() or
                (path.read_bytes() != data and digest(path) != previous.get(path.name))):
            raise ValueError(f'保留现有自定义配置，请核对或选择独立的方法目录：{path}')
    for path, data in generated.items():
        atomic_bytes(path, data)
    atomic_json(receipt, {p.name: hashlib.sha256(data).hexdigest() for p, data in generated.items()})
    merge_entry(config / 'skills.json', 'inherits', {'path': str(manifest.resolve())})
    merge_entry(config / 'rules.json', 'entries', {'path': str(rule.resolve())})
    return {'registered': len(paths), 'manifest': str(manifest), 'validation': '已登记原生发现；实际会话加载以宿主 /skills 为准'}


def hermes_link(cli: Path, folders: list[Path]) -> None:
    if not cli.is_absolute() or not cli.is_file():
        raise ValueError('请提供官方 Hermes CLI 的实际绝对路径')
    got = subprocess.run([str(cli), 'config', 'get', 'skills.external_dirs', '--json'],
                         capture_output=True, text=True, encoding='utf-8')
    if got.returncode:
        if 'Config key not set: skills.external_dirs' not in got.stdout + got.stderr:
            raise RuntimeError('Hermes 未能读取外部方法配置，请先完成原生初始化')
        values = []
    else:
        values = json.loads(got.stdout)
    if not isinstance(values, list) or any(not isinstance(p, str) for p in values):
        raise ValueError('Hermes 已有 skills.external_dirs 不是路径列表，未修改')
    before = values[:]
    for folder in folders:
        value = str(folder.resolve())
        if value.casefold() not in {p.casefold() for p in values}:
            values.append(value)
    if before != values:
        subprocess.run([str(cli), 'config', 'set', 'skills.external_dirs', json.dumps(values, ensure_ascii=False)],
                       check=True, stdout=subprocess.DEVNULL)
    confirm = subprocess.check_output([str(cli), 'config', 'get', 'skills.external_dirs', '--json'], text=True, encoding='utf-8')
    if json.loads(confirm) != values:
        raise RuntimeError('Hermes 未保留所提交的发现路径')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['install', 'configure', 'link', 'hermes', 'list'])
    parser.add_argument('--skills-root', type=Path, required=True)
    parser.add_argument('--payloads', type=Path)
    parser.add_argument('--config-root', type=Path, default=Path.home() / '.gemini/config')
    parser.add_argument('--path', type=Path)
    parser.add_argument('--hermes-cli', type=Path)
    args = parser.parse_args()
    if args.action == 'install':
        if args.payloads is None:
            parser.error('install requires --payloads')
        install(args.skills_root, args.payloads)
        print(json.dumps(configure(args.skills_root, args.config_root), ensure_ascii=False))
    elif args.action == 'configure':
        print(json.dumps(configure(args.skills_root, args.config_root), ensure_ascii=False))
    elif args.action == 'hermes':
        if args.hermes_cli is None:
            parser.error('hermes requires --hermes-cli')
        hermes_link(args.hermes_cli, selected(args.skills_root))
        print('Hermes 原生外部方法路径已核对；下次会话按需读取。')
    elif args.action == 'link':
        if args.path is None or not (args.path / 'SKILL.md').is_file():
            parser.error('--path must be the actual Skill folder containing SKILL.md')
        source = args.path.resolve()
        before = digest(source / 'SKILL.md')
        merge_entry(args.config_root / 'skills.json', 'entries', {'path': str(source)})
        if args.hermes_cli:
            hermes_link(args.hermes_cli, [source])
        if digest(source / 'SKILL.md') != before:
            raise RuntimeError('外部方法被其他进程同时改写，请核对')
        print('已登记原生路径。原文及相对资源未复制、未修改；宿主按名称优先级选择。')
    else:
        print(json.dumps([str(p) for p in selected(args.skills_root)], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
