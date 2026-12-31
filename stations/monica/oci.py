"""Use only pinned linux/amd64 manifests. No ambient default image tags."""
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys

ROOT = Path(__file__).resolve().parents[2]
LOCK = json.loads((ROOT / 'delivery/stations.json').read_text(encoding='utf-8'))
IMAGES = {image['id']: image for image in LOCK['images']}


def docker():
    override = os.environ.get('PP_DOCKER_EXE')
    if override:
        if not Path(override).is_absolute() or not Path(override).is_file():
            raise RuntimeError('PP_DOCKER_EXE 必须指向宿主 docker.exe 的完整路径')
        return override
    if os.name == 'nt':
        for candidate in desktops():
            cli = candidate.parent / 'resources/bin/docker.exe'
            if cli.is_file():
                return str(cli)
    cli = shutil.which('docker')
    if not cli:
        raise RuntimeError('没有可用的 Docker CLI。请先从统一入口装配 Docker Desktop')
    return cli


def desktops():
    override = os.environ.get('PP_DOCKER_DESKTOP')
    if override:
        path = Path(override)
        if not path.is_absolute() or not path.is_file():
            raise RuntimeError('PP_DOCKER_DESKTOP 必须指向宿主 Docker Desktop.exe 的完整路径')
        return [path]
    return [Path(os.environ[env]) / suffix for env, suffix in (
        ('LOCALAPPDATA', 'Programs/DockerDesktop/Docker Desktop.exe'),
        ('ProgramFiles', 'Docker/Docker/Docker Desktop.exe')) if os.environ.get(env)]


def digest(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def checked(path, item):
    if path.stat().st_size != item['bytes'] or digest(path) != item['sha256']:
        raise ValueError(f"安装文件校验失败，需从发行套件恢复 {path.name}")
    return path


def present(item):
    result = sp.run([docker(), 'image', 'inspect', '--format', '{{.Id}}', item['tag']],
                    capture_output=True, text=True)
    return result.returncode == 0 and result.stdout.strip() in (
        item['imageId'], item['source'].split('@')[1])


def images(names, payloads=None):
    for name in names:
        item = IMAGES[name]
        if present(item):
            continue
        path = payloads / item['file'] if payloads else None
        if path and path.is_file():
            sp.run([docker(), 'load', '-i', str(checked(path, item))], check=True, stdout=sys.stderr)
        else:
            sp.run([docker(), 'pull', '--platform', 'linux/amd64', item['source']],
                   check=True, stdout=sys.stderr)
            sp.run([docker(), 'tag', item['source'], item['tag']], check=True)
        if not present(item):
            raise ValueError(f"镜像与锁定版本不同 {item['tag']}")


def export(name):
    item = IMAGES[name]
    images([name])
    target = Path('export') / item['file']
    target.parent.mkdir(exist_ok=True)
    # Serialize only the release image, never containers, databases or mounts.
    with sp.Popen([docker(), 'save', item['tag']], stdout=sp.PIPE) as proc:
        with gzip.GzipFile(target, mode='wb', mtime=0, compresslevel=3) as out:
            shutil.copyfileobj(proc.stdout, out, length=2**20)
        if proc.wait():
            raise RuntimeError('docker save failed')
    if target.stat().st_size > 500_000_000:
        raise RuntimeError('Split image into < 500MB parts before release')
    sp.run([docker(), 'image', 'rm', item['tag']], check=True)
    sp.run([docker(), 'load', '-i', str(target)], check=True)
    if not present(item):
        raise RuntimeError('Image could not be restored')
    row = dict(item, sha256=digest(target), bytes=target.stat().st_size)
    print(json.dumps(row), flush=True)
    Path('export', name + '.json').write_text(json.dumps(row) + '\n')


if __name__ == '__main__':
    for name in sys.argv[1:]:
        export(name)
