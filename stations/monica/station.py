"""On-demand Windows / Linux entry point for the three native life applications."""
import argparse
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess as sp
import sys
import tempfile
import time
import urllib.request
import webbrowser
import zipfile

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'finance'), str(HERE.parent / 'information')]
import account
import bills
import reader
from oci import LOCK, checked, images, desktops, docker

BASE = 'http://127.0.0.1:18065'
HTTP = urllib.request.build_opener(urllib.request.ProxyHandler({}))
NAMES = {'bookkeeping': 'Bookkeeping', 'trendradar': 'TrendRadar', 'monica': 'Monica'}


def reading(args):
    item = next(f for f in LOCK['files'] if f['id'] == 'reading')
    app = args.packages / 'ArticleReader'
    marker = app / '.pp33-source'
    if marker.exists() and marker.read_text() == item['sha256']:
        return
    if app.exists():
        raise RuntimeError(f'保留已有目录 {app}，请核对安装路径和版本')
    app.parent.mkdir(parents=True, exist_ok=True)
    path = checked(args.payloads / item['file'], item)
    with tempfile.TemporaryDirectory(dir=app.parent) as tmp:
        stage = Path(tmp) / 'app'
        with zipfile.ZipFile(path) as source:
            source.extractall(stage)
        (stage / marker.name).write_text(item['sha256'])
        stage.rename(app)


def install(args, data):
    entry = next(f for f in LOCK['files'] if f['id'] == args.id)
    app = args.packages / NAMES[args.id]
    state = {'source': entry['sha256'], 'data': str(data), 'adapter': 1}
    marker = app / '.pp33-install.json'
    if marker.is_file() and json.loads(marker.read_text(encoding='utf-8')) == state:
        return app
    if app.exists():
        raise RuntimeError(f'保留现有目录 {app}，安装位置或版本不同，请核实原路径。')
    path = checked(args.payloads / entry['file'], entry)
    app.parent.mkdir(parents=True, exist_ok=True)
    data.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.TemporaryDirectory(dir=app.parent) as tmp:
        stage = Path(tmp) / 'app'
        with zipfile.ZipFile(path) as f:
            f.extractall(stage)
        if args.id == 'bookkeeping':
            account.protect(stage, data)
        else:
            # Keep all original auxiliaries, but never overwrite personal subscriptions.
            config = data / 'config'
            reader.configure(config, [reader.DEFAULT])
            for item in (stage / 'config').rglob('*'):
                target = config / item.relative_to(stage / 'config')
                if item.is_file() and not target.exists():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(item, target)
            (data / 'output').mkdir(exist_ok=True)
        (stage / marker.name).write_text(json.dumps(state), encoding='utf-8')
        stage.rename(app)
    return app


def engine(start=True):
    os.environ['PP_DOCKER_EXE'] = docker()
    def available():
        return sp.run([docker(), 'info', '--format', '{{.OSType}}'],
                      capture_output=True).stdout.strip() == b'linux'
    if start and not available() and os.name == 'nt':
        desktop = next((p for p in desktops() if p.is_file()), None)
        if desktop:
            os.startfile(desktop)
            for _ in range(60):
                time.sleep(2)
                if available():
                    break
    if not available():
        if not start:
            return False
        raise RuntimeError('Docker Linux 引擎未就绪。请检查 Docker Desktop 和 WSL 后重试')
    sp.run([docker(), 'compose', 'version'], check=True, stdout=sp.DEVNULL)
    return True


def monica(args):
    if args.action == 'prepare':
        return
    if not engine(start=args.action != 'stop'):
        return
    if args.action == 'stop':
        # No credential access needed to stop the project. Compose still requires placeholders.
        env = dict(os.environ, **{k: 'unused' for k in ('DB_PASSWORD', 'DB_ROOT_PASSWORD', 'APP_KEY', 'HASH_SALT')})
        sp.run([docker(), 'compose', '-f', str(HERE / 'compose.yml'), 'down'], env=env, check=True)
        return
    images(['monica', 'mariadb'], args.payloads)
    private = Path(os.environ.get('LOCALAPPDATA') or Path.home() / '.local/share') / 'PersonalProxy/Monica'
    private.mkdir(mode=0o700, exist_ok=True, parents=True)
    if os.name == 'nt':
        # User-only storage, independent of synced project and application data.
        sid = sp.check_output(['whoami', '/user', '/fo', 'csv', '/nh'], text=True).strip().split(',')[-1].strip('"')
        sp.run(['icacls', str(private), '/inheritance:r', '/grant:r', f'*{sid}:(OI)(CI)F'],
               check=True, stdout=sp.DEVNULL)
    vault = private / 'instance.json'
    if not vault.exists():
        volumes = sp.check_output([docker(), 'volume', 'ls', '-q', '--filter',
                                   'label=com.docker.compose.project=pp33-monica'])
        if volumes.strip():
            raise RuntimeError(f'保留原卷，请先恢复对应密钥 {vault}')
        with vault.open('x', encoding='utf-8') as f:
            json.dump({k: secrets.token_hex(16) for k in ('DB_PASSWORD', 'DB_ROOT_PASSWORD', 'APP_KEY', 'HASH_SALT')}, f)
    keys = json.loads(vault.read_text(encoding='utf-8'))
    env = dict(os.environ, **{key: keys[key] for key in ('DB_PASSWORD', 'DB_ROOT_PASSWORD', 'APP_KEY', 'HASH_SALT')})
    cmd = [docker(), 'compose', '-f', str(HERE / 'compose.yml')]
    sp.run(cmd + ['up', '-d'], env=env, check=True)
    for _ in range(150):
        try:
            with HTTP.open(BASE + '/login', timeout=4) as res:
                if b'name="password"' in res.read():
                    try:
                        with HTTP.open(BASE + '/register', timeout=4) as reg:
                            if b'name="password_confirmation"' in reg.read():
                                return BASE + '/register'
                    except urllib.error.HTTPError as e:
                        if e.code != 403:
                            raise
                    return BASE + '/login'
        except OSError:
            pass
        time.sleep(2)
    raise RuntimeError('Monica 初始化超时。保留数据卷，检查容器健康与本地端口后重试')


def finance(args, data):
    if args.action == 'stop':
        return account.dashboard(data, [], True)
    app = install(args, data)
    if args.action == 'prepare':
        return
    if args.action == 'open':
        return account.dashboard(data, [str(Path(__file__).resolve()), 'bookkeeping', 'serve',
                                '--life', str(args.life), '--packages', str(args.packages),
                                '--payloads', str(args.payloads)], False)
    book = account.native(app)
    if args.action == 'serve':
        account.serve(book, data)
        return
    if args.action not in ('preview', 'apply') or not all((args.file, args.source, args.format)):
        raise ValueError('需要 preview 或 apply，以及 --file、--source、--format')
    if bool(args.approve) != (args.action == 'apply'):
        raise ValueError('仅 apply 且必须提供本次预览的 --approve')
    decisions = json.loads(args.decisions.read_text(encoding='utf-8-sig')) if args.decisions else None
    report = bills.reconcile(book, args.source, args.file.read_bytes(), args.format,
                             decisions=decisions, approve=args.approve)
    print(json.dumps(report, indent=2, ensure_ascii=False))


def information(args, data):
    if args.action == 'stop':
        if not engine(start=False):
            return
        sp.run(reader.command(data) + ['down'], check=True)
        return
    app = install(args, data)
    if args.action == 'prepare':
        reading(args)
        return
    if args.action == 'edit':
        if os.name == 'nt':
            os.startfile(data / 'config')
        return (app / 'editor/index.html').as_uri() + '?lang=zh&section=sources&tab=rss'
    if args.file:
        if args.action not in ('refresh', 'apply'):
            raise ValueError('仅 refresh 或 apply 可接收订阅文件')
        reader.import_subscriptions(data, app, args.file)
        if args.action == 'apply':
            return
    if args.action == 'history':
        return (data / 'output/html').as_uri()
    if args.action == 'status':
        print(reader.latest(data / 'output'))
        return
    if args.action == 'open' and (data / 'output/index.html').is_file():
        return (data / 'output/index.html').as_uri()
    engine()
    images(['trendradar-mcp'], args.payloads)
    if args.action == 'mcp':
        raise SystemExit(sp.call(reader.mcp(data)))
    if args.action not in ('refresh', 'open'):
        raise ValueError('该操作不适用于信息站')
    images(['rsshub'], args.payloads)
    return reader.collect(data).as_uri()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('id', choices=tuple(NAMES))
    parser.add_argument('action', choices=('open', 'stop', 'prepare', 'serve', 'preview', 'apply',
                                          'edit', 'history', 'refresh', 'status', 'mcp'))
    for key in ('life', 'packages', 'payloads'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--headless', action='store_true')
    parser.add_argument('--file', type=Path)
    parser.add_argument('--format', choices=('wechat', 'alipay', 'autoaccounting', 'standard'))
    parser.add_argument('--source')
    parser.add_argument('--decisions', type=Path)
    parser.add_argument('--approve')
    args = parser.parse_args()
    if not all(p.is_absolute() for p in (args.life, args.packages, args.payloads)):
        parser.error('请指定完整宿主目录')
    data = args.life / NAMES[args.id]
    if args.id == 'monica':
        if args.action not in ('open', 'stop', 'prepare'):
            parser.error('Monica 只支持 open、stop 或 prepare')
        destination = monica(args)
    else:
        destination = (finance if args.id == 'bookkeeping' else information)(args, data)
    if destination:
        if args.headless:
            print(destination)
        elif not webbrowser.open(destination):
            raise RuntimeError(f'请用本机浏览器打开 {destination}')


if __name__ == '__main__':
    main()
