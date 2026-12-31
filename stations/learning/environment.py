"""Install a hashed wheel set offline, for CPython 3.12 on Windows or Ubuntu 24.04."""
import hashlib
from pathlib import Path
import subprocess
import sys


def file_sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def run(env, wheelhouse, seed=None):
    if sys.version_info[:2] != (3, 12) or sys.maxsize < 2**32:
        raise RuntimeError('An isolated x64 CPython 3.12 is required.')
    wheels = Path(wheelhouse).resolve()
    lock = wheels / 'requirements.txt'
    seed = next(Path(seed or wheels).glob('pip-*.whl'))
    root = Path(env).resolve()
    python = root / ('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python')
    marker = root / '.pp-learning'
    expected = file_sha(lock) + '\n' + str(Path(sys.executable).resolve())
    if marker.is_file() and marker.read_text(encoding='utf-8') == expected and python.exists():
        return python
    if root.exists() and any(root.iterdir()) and not marker.exists():
        raise RuntimeError(f'Refusing to replace an unmanaged environment: {root}')
    root.mkdir(parents=True, exist_ok=True)
    marker.write_text('installing', encoding='utf-8')
    subprocess.run([sys.executable, '-I', '-m', 'venv', '--without-pip', root], check=True)
    # The wheel supplied by the bundle bootstraps pip even on stock WSL without ensurepip.
    bootstrap = "import runpy,sys;sys.path.insert(0,sys.argv.pop(1));runpy.run_module('pip',run_name='__main__')"
    command = [python, '-I', '-X', 'utf8', '-c', bootstrap, seed, '--isolated', '--disable-pip-version-check']
    subprocess.run([*command, 'install', '--no-index', '--no-cache-dir', '--no-compile', '--only-binary=:all:',
                    '--find-links', wheels, '--require-hashes', '-r', lock], check=True, stdout=sys.stderr)
    subprocess.run([*command, 'check'], check=True, stdout=sys.stderr)
    marker.write_text(expected, encoding='utf-8')
    return python


if __name__ == '__main__':
    # Linux path in the actual WSL distribution. This does not touch its default Python.
    venv = Path.home() / '.local/share/personal-proxy/colab-0.8.1'
    run(venv, sys.argv[1])
    raise SystemExit(subprocess.call([str(venv / 'bin/colab'), *sys.argv[2:]]))
