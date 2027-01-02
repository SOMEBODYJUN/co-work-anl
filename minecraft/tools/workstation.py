#!/usr/bin/env python3
"""Minecraft Java workstation. Python standard library; no global installs."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import contextlib
import ctypes.util
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import ssl
import stat
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import urllib.parse
import urllib.request
import urllib.error
import zipfile

REPO = Path(__file__).resolve().parents[2]
PROJECT = REPO / 'minecraft'
LOCK = json.loads((PROJECT / 'locks/environment.lock.json').read_text())


def digest(path, algorithm='sha256'):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, algorithm).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=path.name + '-', suffix='.tmp', dir=path.parent)
    temp = Path(name)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(json_bytes(value))
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def effect_objects(objects, index_sha1):
    """An audited, pinned non-musical subset, never an unrestricted audio download."""
    effects = json.loads((PROJECT / 'locks/effects.lock.json').read_text())
    if effects['indexSHA1'] != index_sha1:
        raise RuntimeError('Sound effects require the pinned asset index')
    selected = effects['objects']
    name_pattern = r'minecraft/sounds/(?:step|mob/wolf|liquid)/[a-z_]+[0-9]*\.ogg'
    for name, obj in selected.items():
        if not re.fullmatch(name_pattern, name) or objects.get(name) != obj:
            raise RuntimeError('Sound effect differs from the audited vanilla subset: ' + name)
    return selected


def client_index(assets, index, objects, effects):
    """Expose only files this profile actually restored to the client's virtual filesystem."""
    # 1.21.1 IndexedAssetSource lists paths from the index without opening them.
    # An absent virtual OGG can otherwise claim a channel before its async read fails.
    # Keep all logical paths (including aliases with identical content hashes).
    visible = dict(objects)
    source_hash = visible['minecraft/sounds.json']['hash']
    events = json.loads((assets / 'objects' / source_hash[:2] / source_hash).read_bytes())

    def available(sound):
        if isinstance(sound, dict):
            if sound.get('type') == 'event':
                return True
            sound = sound['name']
        return 'minecraft/sounds/' + sound.removeprefix('minecraft:') + '.ogg' in visible

    # Prune only unavailable file references. Preserve IDs, subtitles, event
    # aliases, weights and pitches. Never modify the verified upstream object.
    for event in events.values():
        event['sounds'] = [sound for sound in event['sounds'] if available(sound)]
    payload = json_bytes(events)
    local_hash = hashlib.sha1(payload).hexdigest()
    path = assets / 'objects' / local_hash[:2] / local_hash
    if not path.is_file() or path.read_bytes() != payload:
        write_json(path, events)
    visible['minecraft/sounds.json'] = {'hash': local_hash, 'size': len(payload)}
    name = index['id'] + ('-pineapple-effects' if effects else '-pineapple-base')
    target = assets / 'indexes' / (name + '.json')
    write_json(target, {'objects': visible})
    return {'clientIndex': name, 'clientIndexSHA256': digest(target),
            'clientPaths': len(visible), 'soundRegistrySHA1': local_hash}


def ca_bundle():
    for candidate in [os.environ.get('SSL_CERT_FILE'), os.environ.get('REQUESTS_CA_BUNDLE'),
                      '/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem']:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    return None


def context():
    ca = ca_bundle()
    return ssl.create_default_context(cafile=str(ca) if ca else None)


def fetch(spec, cache, offline=False):
    """Resume interrupted downloads and verify every cache hit before reuse."""
    filename = spec['filename']
    if Path(filename).name != filename:
        raise ValueError('Invalid cache filename')
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / filename
    algorithm = 'sha256' if 'sha256' in spec else 'sha1'
    expected = spec[algorithm]
    if path.exists() and digest(path, algorithm) == expected:
        return path
    if offline:
        raise RuntimeError('Offline cache missing or corrupt: ' + filename)
    if path.exists():
        path.unlink()
    partial = path.with_name(filename + '.part')
    urls = spec.get('urls') or [spec['url']]
    failure = None
    for url in urls:
        for attempt in range(3):
            try:
                offset = partial.stat().st_size if partial.exists() else 0
                if offset and digest(partial, algorithm) == expected:
                    partial.replace(path)
                    return path
                headers = {'User-Agent': 'PineappleWorkstation/0.1'}
                if offset:
                    headers['Range'] = 'bytes=' + str(offset) + '-'
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers),
                                            context=context(), timeout=45) as response:
                    append = offset > 0 and response.status == 206
                    with partial.open('ab' if append else 'wb') as output:
                        shutil.copyfileobj(response, output, length=1024 * 1024)
                if digest(partial, algorithm) != expected:
                    partial.unlink()
                    raise RuntimeError('Checksum mismatch: ' + filename)
                partial.replace(path)
                return path
            except Exception as exc:
                if isinstance(exc, urllib.error.HTTPError) and exc.code == 416:
                    partial.unlink(missing_ok=True)
                failure = exc
                if attempt < 2:
                    time.sleep(1)
    raise RuntimeError('Could not restore ' + filename + ': ' + str(failure)) from failure


def extract_tar(path, destination):
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(path) as archive:
        if any(Path(member.name).is_absolute() or '..' in Path(member.name).parts for member in archive.getmembers()):
            raise RuntimeError('Unsafe tar member path')
        archive.extractall(destination, filter='data')


def extract_zip(path, destination):
    destination.mkdir(parents=True, exist_ok=True)
    base = destination.resolve()
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise RuntimeError('ZIP CRC failed')
        for entry in archive.infolist():
            target = (base / entry.filename).resolve()
            if not target.is_relative_to(base) or stat.S_ISLNK(entry.external_attr >> 16):
                raise RuntimeError('Unsafe archive member: ' + entry.filename)
        archive.extractall(base)
        for entry in archive.infolist():
            mode = entry.external_attr >> 16
            target = base / entry.filename
            if target.is_file() and mode & 0o111:
                target.chmod(0o755)


def properties_value(value):
    """java.util.Properties.load uses Latin-1, including for Unicode paths."""
    result = []
    raw = str(value).encode('utf-16-be')
    for i in range(0, len(raw), 2):
        n = int.from_bytes(raw[i:i + 2], 'big')
        c = chr(n)
        result.append('\\' + c if c in '\\ :=#!' else c if 32 <= n < 127 else '\\u%04x' % n)
    return ''.join(result)


class Workstation:
    def __init__(self, root, offline=False):
        requested = Path(root).absolute()
        resolved = requested.resolve()
        if not str(resolved).isascii() or any(c.isspace() for c in str(resolved)):
            if requested.is_symlink():
                raise RuntimeError('External state alias still resolves to an incompatible runtime path')
            # FancyModLoader 4.0.46 rejects some escaped classpath URIs. Keep
            # real runtime paths ASCII; the requested directory remains usable.
            anchor = requested.parent
            while not str(anchor).isascii() or any(c.isspace() for c in str(anchor)):
                anchor = anchor.parent
            canonical = anchor / '.state' / ('pineapple-runtime-' + hashlib.sha256(str(requested).encode()).hexdigest()[:12])
            canonical.parent.mkdir(parents=True, exist_ok=True)
            if requested.exists():
                if canonical.exists():
                    raise RuntimeError('Both requested and canonical runtime folders exist; refusing to merge saves')
                if not ((requested / 'toolchain/READY.json').is_file() or (requested / '.pineapple-state.json').is_file()):
                    raise RuntimeError('Nonempty external directory is not a recognized workstation state')
                requested.rename(canonical)
            else:
                if canonical.exists():
                    marker = canonical / '.pineapple-state.json'
                    if not marker.is_file() or json.loads(marker.read_text()).get('project') != 'pineapple-minecraft-workstation':
                        raise RuntimeError('Canonical state is not a recognized managed directory')
                canonical.mkdir(exist_ok=True)
            requested.parent.mkdir(parents=True, exist_ok=True)
            requested.symlink_to(canonical, target_is_directory=True)
            resolved = canonical.resolve()
        self.root = resolved
        self.offline = offline
        self.cache = self.root / 'downloads'
        self.runtime = self.root / 'toolchain'
        self.run = self.root / 'run'
        self.evidence = self.root / 'evidence'
        self.build_dir = self.root / 'build'
        self.root.mkdir(parents=True, exist_ok=True)
        self.evidence.mkdir(exist_ok=True)
        write_json(self.root / '.pineapple-state.json', {'schema': 1, 'project': 'pineapple-minecraft-workstation'})

    @contextlib.contextmanager
    def operation(self):
        """One owner for this profile and its Gradle caches, also across PID namespaces."""
        owner = threading.get_ident()
        if getattr(self, '_operation_owner', None) == owner:
            yield
            return
        control = self.root / 'control'
        if control.is_symlink():
            raise RuntimeError('Session paths must stay inside the workstation')
        control.mkdir(mode=0o700, exist_ok=True)
        def private(path, flags):
            return os.open(path, flags | os.O_NOFOLLOW, 0o600)
        with open(control / 'play.lock', 'a', opener=private) as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise RuntimeError('This workstation is in use by a client or build. '
                                   'Finish that operation or use a separate --state-dir.') from exc
            self._operation_owner = owner
            try:
                yield
            finally:
                self._operation_owner = None

    @property
    def jdk(self):
        return self.runtime / 'tools' / LOCK['toolchain']['jdk']['directory']

    @property
    def gradle(self):
        return self.runtime / 'tools' / LOCK['toolchain']['gradle']['directory'] / 'bin/gradle'

    def critical_files(self, directory):
        """Hash only known paths. The local READY file cannot choose what to read."""
        jdk = directory / self.jdk.relative_to(self.runtime)
        gradle = directory / self.gradle.relative_to(self.runtime)
        executables = [jdk / 'bin/java', jdk / 'bin/javac', gradle]
        executables.extend(directory / 'display/bin' / name for name in ('Xvfb', 'xauth', 'glxinfo', 'xclip'))
        version = LOCK['toolchain']['gradle']['version']
        libraries = [jdk / 'lib/server/libjvm.so', jdk / 'lib/modules',
                     gradle.parents[1] / f'lib/gradle-launcher-{version}.jar']
        files = {}
        for path in executables + libraries:
            if not path.is_file() or path.resolve() != path:
                raise RuntimeError(f'Missing or linked toolchain file: {path}')
            if path in executables and not os.access(path, os.X_OK):
                raise RuntimeError(f'Tool is not executable: {path}')
            files[path.relative_to(directory).as_posix()] = digest(path)
        return files

    def restore_tools(self, bundle=None):
        libc = platform.libc_ver()
        required = tuple(map(int, LOCK['supportedHost']['minimumLibc'].split('.')))
        actual = tuple(map(int, libc[1].split('.'))) if libc[0] == 'glibc' and libc[1] else ()
        if platform.system() != 'Linux' or platform.machine() != 'x86_64' or actual < required:
            raise RuntimeError('This prebuilt environment requires Linux x86_64 / glibc >= ' + LOCK['supportedHost']['minimumLibc'])
        expected = LOCK.get('bundle')
        ready = self.runtime / 'READY.json'
        if ready.is_file() and not ready.is_symlink():
            try:
                data = json.loads(ready.read_text())
                matching = (isinstance(data, dict) and data.get('schema') == 1
                            and (not expected or data.get('bundleSHA256') == expected['sha256'])
                            and data.get('jdk') == LOCK['toolchain']['jdk']['version']
                            and data.get('gradle') == LOCK['toolchain']['gradle']['version']
                            and data.get('files') == self.critical_files(self.runtime))
            except (ValueError, OSError, RuntimeError):
                matching = False
            if matching:
                self.configure_machine()
                return
        if bundle:
            archive = Path(bundle).resolve()
            if expected and digest(archive) != expected['sha256']:
                raise RuntimeError('Environment bundle checksum mismatch')
        elif expected:
            archive = fetch(expected, self.cache, self.offline)
        else:
            raise RuntimeError('No published environment bundle. Maintainer must finish the environment lock.')
        print('Restoring prebuilt tools', flush=True)
        stage = Path(tempfile.mkdtemp(prefix='toolchain-', dir=self.root))
        try:
            extract_tar(archive, stage)
            for name, spec in LOCK['toolchain'].items():
                source = stage / 'archives' / spec['filename']
                if digest(source) != spec['sha256']:
                    raise RuntimeError('Nested tool archive checksum mismatch: ' + name)
                tools = stage / 'tools'
                if name == 'jdk':
                    extract_tar(source, tools)
                else:
                    extract_zip(source, tools)
            # Reject a damaged replacement before touching the installed tools.
            write_json(stage / 'READY.json', {'schema': 1, 'bundleSHA256': digest(archive),
                                             'jdk': LOCK['toolchain']['jdk']['version'],
                                             'gradle': LOCK['toolchain']['gradle']['version'],
                                             'files': self.critical_files(stage)})
            if self.runtime.exists():
                shutil.rmtree(self.runtime)
            stage.replace(self.runtime)
        finally:
            if stage.exists():
                shutil.rmtree(stage)
        self.configure_machine()

    def configure_machine(self):
        """Generate host-specific trust state; never serialize proxy credentials."""
        machine = self.root / 'machine'
        machine.mkdir(mode=0o700, exist_ok=True)
        ca = ca_bundle()
        store = machine / 'cacerts'
        signature = digest(ca) if ca else 'jdk-default'
        marker = machine / 'ca.sha256'
        if not store.exists() or not marker.exists() or marker.read_text() != signature:
            shutil.copy2(self.jdk / 'lib/security/cacerts', store)
            if ca:
                certificates = re.findall(b'-----BEGIN CERTIFICATE-----.*?-----END CERTIFICATE-----', ca.read_bytes(), re.S)
                for number, certificate in enumerate(certificates):
                    cert = machine / ('ca-' + str(number) + '.crt')
                    cert.write_bytes(certificate + b'\n')
                    try:
                        subprocess.run([str(self.jdk / 'bin/keytool'), '-importcert', '-noprompt',
                                        '-alias', 'pineapple-environment-' + str(number), '-file', str(cert),
                                        '-keystore', str(store), '-storepass', 'changeit'],
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
                                       env={k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', 'JDK_JAVA_OPTIONS')})
                    finally:
                        cert.unlink(missing_ok=True)
            marker.write_text(signature)
            store.chmod(0o600)

    def env(self):
        env = dict(os.environ)
        env['JAVA_HOME'] = str(self.jdk)
        env['GRADLE_USER_HOME'] = str(self.root / 'gradle-home')
        env['PATH'] = os.pathsep.join([str(self.jdk / 'bin'), str(self.runtime / 'display/bin'), env.get('PATH', '')])
        for variable, folder in [('TMPDIR', 'tmp'), ('XDG_CONFIG_HOME', 'config'),
                                 ('XDG_CACHE_HOME', 'cache'), ('XDG_DATA_HOME', 'data')]:
            p = self.root / folder
            p.mkdir(exist_ok=True)
            env[variable] = str(p)
        options = ['-Djava.net.preferIPv4Stack=true', '-Djava.io.tmpdir=' + str(self.root / 'tmp'),
                   '-Djava.util.prefs.userRoot=' + str(self.root / 'prefs'),
                   '-Djavax.net.ssl.trustStore=' + str(self.root / 'machine/cacerts'),
                   '-Djavax.net.ssl.trustStorePassword=changeit']
        proxy = urllib.parse.urlsplit(os.environ.get('HTTPS_PROXY', os.environ.get('https_proxy', '')))
        if proxy.hostname:
            options.extend(['-Dhttps.proxyHost=' + proxy.hostname, '-Dhttps.proxyPort=' + str(proxy.port or 80),
                            '-Dhttp.proxyHost=' + proxy.hostname, '-Dhttp.proxyPort=' + str(proxy.port or 80),
                            '-Dhttp.nonProxyHosts=localhost|127.*|[::1]'])
        env['JAVA_TOOL_OPTIONS'] = shlex.join(options)
        previous = [x for x in shlex.split(env.get('GRADLE_OPTS', ''))
                    if not x.startswith(('-Dhttp.proxy', '-Dhttps.proxy', '-Dhttp.nonProxy', '-Dhttps.nonProxy'))]
        env['GRADLE_OPTS'] = shlex.join(previous + options)
        env['LIBGL_ALWAYS_SOFTWARE'] = '1'
        env['GALLIUM_DRIVER'] = 'llvmpipe'
        env['LIBGL_DRIVERS_PATH'] = '/usr/lib/x86_64-linux-gnu/dri'
        env['ALSOFT_DRIVERS'] = 'null'
        return env

    def game_resources(self, effects=False):
        self.run.mkdir(exist_ok=True)
        mods = self.run / 'mods'
        mods.mkdir(exist_ok=True)
        for entry in json.loads((PROJECT / 'locks/mods.lock.json').read_text())['mods']:
            file = entry['file']
            spec = {'filename': file['filename'], 'sha1': file['hashes']['sha1'], 'url': file['url']}
            cached = fetch(spec, self.cache, self.offline)
            if digest(cached, 'sha512') != file['hashes']['sha512']:
                raise RuntimeError('Mod SHA512 mismatch: ' + entry['project'])
            target = mods / file['filename']
            if not target.exists() or digest(target, 'sha512') != file['hashes']['sha512']:
                shutil.copy2(cached, target)
        assets = self.root / 'assets'
        (assets / 'indexes').mkdir(parents=True, exist_ok=True)
        asset_lock = json.loads((PROJECT / 'locks/assets.lock.json').read_text())
        index = asset_lock['index']
        source = fetch({'filename': 'assets-index-' + index['id'] + '.json', 'sha1': index['sha1'],
                        'url': index['url']}, self.cache, self.offline)
        shutil.copy2(source, assets / 'indexes' / (index['id'] + '.json'))
        objects = json.loads(source.read_text())['objects']
        visible = {name: obj for name, obj in objects.items()
                   if not name.startswith('minecraft/sounds/')
                   and not name.lower().endswith(tuple(asset_lock['excludeExtensions']))}
        audio = effect_objects(objects, index['sha1']) if effects else {}
        visible.update(audio)
        selected = {obj['hash']: (name, obj) for name, obj in visible.items()}

        def obtain(pair):
            name, obj = pair
            h = obj['hash']
            target = assets / 'objects' / h[:2] / h
            cache = target.parent
            fetch({'filename': h, 'sha1': h, 'url': 'https://resources.download.minecraft.net/' + h[:2] + '/' + h},
                  cache, self.offline)
        print('Checking assets:', len(selected), 'including vetted sound effects:', len(audio), flush=True)
        with ThreadPoolExecutor(max_workers=6) as pool:
            for _ in pool.map(obtain, selected.values()):
                pass
        local = client_index(assets, index, visible, effects)
        write_json(self.evidence / 'assets.json', {'count': len(selected), 'audioDownloaded': bool(audio),
                                                 'musicDownloaded': False, 'effectFiles': sorted(audio),
                                                 'indexSHA1': index['sha1'], **local})
        if not (self.run / 'options.txt').exists():
            (self.run / 'options.txt').write_text('version:3955\nonboardAccessibility:false\ntutorialStep:none\nrenderDistance:3\nsimulationDistance:5\nmaxFps:30\nguiScale:2\nsoundCategory_master:0.0\nsoundCategory_music:0.0\nsoundCategory_records:0.0\n')
        props = self.build_dir / 'moddev/minecraft_assets.properties'
        props.parent.mkdir(parents=True, exist_ok=True)
        props.write_text('assets_root=' + properties_value(assets) + '\nasset_index=' + local['clientIndex'] + '\n', encoding='ascii')

    def gradle_args(self, tasks):
        return [str(self.gradle), '--no-daemon', *(['--offline'] if self.offline else []),
                '--project-cache-dir', str(self.root / 'gradle-project'), '-p', str(PROJECT / 'mod'),
                '-PworkstationBuildDir=' + str(self.build_dir),
                '-PworkstationGameDir=' + str(self.run), *tasks]

    def build(self, extra=()):
        with self.operation():
            self.prepare_content()
            self.configure_machine()
            result = subprocess.run(self.gradle_args(['build', *extra]), env=self.env())
            if result.returncode:
                raise RuntimeError('Gradle build failed; workspace and log are retained')
            jars = sorted((self.build_dir / 'libs').glob('*.jar'))
            write_json(self.evidence / 'build.json', {'success': True, 'jars': [
                {'name': p.name, 'sha256': digest(p), 'bytes': p.stat().st_size} for p in jars]})

    def prepare_content(self):
        from prepare_doggy import prepare
        prepare(self.root, self.offline)

    def doctor(self, graphics=False):
        report = {'os': platform.system(), 'machine': platform.machine(), 'libc': platform.libc_ver(),
                  'python': platform.python_version(), 'pythonSupported': sys.version_info >= (3, 12),
                  'screenshotLibrary': importlib.util.find_spec('PIL') is not None,
                  'xkbCompiler': Path('/usr/bin/xkbcomp').is_file(),
                  'xkbDefinitions': Path('/usr/share/X11/xkb').is_dir(),
                  'jdk': self.jdk.is_dir(), 'gradle': self.gradle.is_file(),
                  'display': (self.runtime / 'display/bin/Xvfb').is_file(),
                  'worlds': sorted(p.name for p in (self.run / 'saves').glob('*') if p.is_dir())}
        for name in ['X11', 'Xtst', 'Xfont2', 'pixman-1', 'GL', 'Xdmcp', 'Xmu']:
            report['library_' + name] = bool(ctypes.util.find_library(name))
        if self.jdk.is_dir():
            for executable in ['java', 'javac']:
                r = subprocess.run([str(self.jdk / 'bin' / executable), '-version'],
                                   env=self.env(), text=True, capture_output=True)
                lines = [line for line in (r.stdout + r.stderr).splitlines() if not line.startswith('Picked up ')]
                report[executable] = {'exitCode': r.returncode, 'version': lines}
        if graphics:
            import display
            with display.virtual_display(self.runtime, self.evidence, env=self.env()) as env:
                report['graphics'] = display.check_glx(env)
        report['ready'] = (all(report[k] for k in ['jdk', 'gradle', 'display', 'pythonSupported', 'screenshotLibrary', 'xkbCompiler', 'xkbDefinitions'])
                           and all(report.get(name, {}).get('exitCode') == 0 for name in ['java', 'javac'])
                           and all(report[key] for key in report if key.startswith('library_'))
                           and all(os.access(self.runtime / 'display/bin' / name, os.X_OK)
                                   for name in ['Xvfb', 'xauth', 'glxinfo', 'xclip']))
        write_json(self.evidence / 'doctor.json', report)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return report

    def demo(self):
        """Install the existing authored technical fixture, never overwrite a world."""
        source = REPO / 'experiments/cloud-game-route/deliverables/pineapple-cloud-probe.mrpack'
        world = self.run / 'saves/Pineapple Cloud Probe'
        stage = Path(tempfile.mkdtemp(prefix='demo-', dir=self.root))
        try:
            extract_zip(source, stage)
            authored = stage / 'overrides'
            for group in ['mods', 'resourcepacks']:
                for path in (authored / group).rglob('*'):
                    if path.is_file():
                        target = self.run / path.relative_to(authored)
                        if not target.exists():
                            target.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(path, target)
            if not world.exists():
                world.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(authored / 'saves/Pineapple Cloud Probe'), world)
            else:
                print('Existing demo world retained')
            options = self.run / 'options.txt'
            if not options.exists():
                shutil.copy2(authored / 'options.txt', options)
            elif not any(line.startswith('resourcePacks:') for line in options.read_text().splitlines()):
                with options.open('a') as f:
                    f.write('resourcePacks:["vanilla","file/PineappleProbe"]\n')
        finally:
            shutil.rmtree(stage)
        print('Technical demo restored; this is not the final home design')

    def backup(self, world):
        if Path(world).name != world or world in ('.', '..', '') or (self.run / 'saves' / world).is_symlink():
            raise RuntimeError('World must be a single directory name, without links')
        source = (self.run / 'saves' / world).resolve()
        if not source.is_relative_to((self.run / 'saves').resolve()) or not source.is_dir():
            raise RuntimeError('World must be inside the workstation saves directory')
        lock_path = source / 'session.lock'
        with contextlib.ExitStack() as stack:
            if lock_path.exists():
                handle = stack.enter_context(lock_path.open('r+b'))
                try:
                    fcntl.lockf(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError as exc:
                    raise RuntimeError('World is running. Save and exit before backup.') from exc
            folder = self.root / 'world-backups'
            folder.mkdir(exist_ok=True)
            path = folder / (world + '-' + time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()) + '-' + str(time.time_ns())[-6:] + '.zip')
            partial = path.with_suffix('.zip.part')
            try:
                with zipfile.ZipFile(partial, 'w', zipfile.ZIP_DEFLATED) as z:
                    for p in sorted(source.rglob('*')):
                        if p.is_symlink():
                            raise RuntimeError('World contains a symlink; backup aborted')
                        if p.is_file() and p.name != 'session.lock':
                            z.write(p, p.relative_to(source).as_posix())
                with zipfile.ZipFile(partial) as z:
                    if z.testzip() is not None:
                        raise RuntimeError('Backup CRC failed')
                partial.replace(path)
            finally:
                partial.unlink(missing_ok=True)
            write_json(path.with_suffix('.json'), {'world': world, 'sha256': digest(path), 'bytes': path.stat().st_size})
        print('World backup:', path)
        return path

    def restore_world(self, archive, world):
        if Path(world).name != world or world in ('.', '..', ''):
            raise RuntimeError('World must be a single directory name')
        metadata = Path(archive).with_suffix('.json')
        if metadata.exists() and digest(archive) != json.loads(metadata.read_text())['sha256']:
            raise RuntimeError('Backup checksum mismatch')
        target = (self.run / 'saves' / world).resolve()
        if (self.run / 'saves' / world).is_symlink() or not target.is_relative_to((self.run / 'saves').resolve()) or target.exists():
            raise RuntimeError('Restore requires a new world name; existing worlds are never overwritten')
        stage = Path(tempfile.mkdtemp(prefix='restore-', dir=self.root))
        try:
            extract_zip(archive, stage)
            if not (stage / 'level.dat').is_file():
                raise RuntimeError('Archive does not contain a Minecraft world')
            target.parent.mkdir(parents=True, exist_ok=True)
            stage.replace(target)
        finally:
            if stage.exists():
                shutil.rmtree(stage)
        print('World restored:', world)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state-dir', type=Path, default=REPO / '.state/minecraft-workstation')
    p.add_argument('--offline', action='store_true')
    sub = p.add_subparsers(dest='command', required=True)
    boot = sub.add_parser('bootstrap', help='restore the pinned prebuilt environment')
    boot.add_argument('--bundle', type=Path)
    boot.add_argument('--tools-only', action='store_true')
    doc = sub.add_parser('doctor'); doc.add_argument('--graphics', action='store_true')
    build = sub.add_parser('build'); build.add_argument('--lock-dependencies', action='store_true')
    resources = sub.add_parser('resources')
    resources.add_argument('--effects', action='store_true', help='fetch the pinned vanilla non-musical effects subset')
    sub.add_parser('demo')
    play = sub.add_parser('play')
    play.add_argument('--mix', help='capture the native OpenAL mix for original-audio acceptance')
    play.add_argument('--effects', action='store_true', help='restore vetted footsteps, wolf and liquid effects')
    ui = sub.add_parser('ui', help='send native input or capture to the active cloud client')
    ui.add_argument('json', help='JSON request, for example {"action":"capture","name":"live.png"}')
    smoke = sub.add_parser('smoke'); smoke.add_argument('--world', action='store_true')
    smoke.add_argument('--lock-dependencies', action='store_true')
    backup = sub.add_parser('backup'); backup.add_argument('world')
    restore = sub.add_parser('restore-world'); restore.add_argument('archive', type=Path); restore.add_argument('world')
    args = p.parse_args()
    ws = Workstation(args.state_dir, args.offline)
    if args.command in ('bootstrap', 'resources', 'demo', 'build', 'play', 'smoke'):
        with ws.operation():
            return execute(args, ws)
    return execute(args, ws)


def execute(args, ws):
    if args.command == 'bootstrap':
        ws.restore_tools(args.bundle)
        if not args.tools_only:
            ws.game_resources()
            ws.prepare_content()
        print('Workstation restored:', ws.root)
    elif args.command == 'doctor':
        if not ws.doctor(args.graphics)['ready']:
            raise RuntimeError('Run bootstrap to restore the prebuilt environment')
    elif args.command == 'resources':
        ws.game_resources(effects=args.effects)
    elif args.command == 'demo':
        ws.demo()
    elif args.command == 'build':
        ws.build(['--write-verification-metadata', 'sha256'] if args.lock_dependencies else [])
    elif args.command == 'backup':
        ws.backup(args.world)
    elif args.command == 'restore-world':
        ws.restore_world(args.archive, args.world)
    elif args.command == 'ui':
        from client_session import send_command
        result = send_command(ws, json.loads(args.json), timeout=30)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result.get('ok'):
            raise SystemExit(1)
    else:
        ws.game_resources(effects=getattr(args, 'effects', False))
        ws.prepare_content()
        ws.configure_machine()
        import display
        with display.virtual_display(ws.runtime, ws.evidence, env=ws.env()) as env:
            if args.command == 'smoke':
                from client_probe import run_probe
                run_probe(ws, env, args.world, args.lock_dependencies)
            else:
                from client_session import run_interactive
                raise SystemExit(run_interactive(ws, env, mix=args.mix))


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, OSError, subprocess.CalledProcessError) as exc:
        print('Workstation:', str(exc), file=sys.stderr)
        raise SystemExit(1)
