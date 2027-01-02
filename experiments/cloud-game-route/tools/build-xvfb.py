from pathlib import Path
import subprocess, os, json

ROOT = Path(__file__).resolve().parent
env = dict(os.environ)
env.update(json.loads((ROOT / 'xorg-build-env.json').read_text()))
sysroot = ROOT / 'tools/sysroot'
env['LIBRARY_PATH'] = str(sysroot / 'usr/lib/x86_64-linux-gnu')
for path in (sysroot / 'usr/lib/x86_64-linux-gnu').glob('*.so'):
    if path.is_symlink() and not path.exists():
        target = path.resolve(strict=False)
        runtime = Path('/usr/lib/x86_64-linux-gnu') / target.name
        if runtime.exists() and target.is_relative_to(sysroot):
            target.symlink_to(runtime)
build = ROOT / 'tools/xorg-build'
options = {
    'xorg': 'false', 'xnest': 'false', 'xwin': 'false', 'xquartz': 'false',
    'xephyr': 'false', 'xvfb': 'true', 'glamor': 'false', 'glx': 'true',
    'dri1': 'false', 'dri2': 'false', 'dri3': 'false', 'secure-rpc': 'false',
    'udev': 'false', 'udev_kms': 'false', 'systemd_logind': 'false',
    'xselinux': 'false', 'docs': 'false', 'devel-docs': 'false', 'ipv6': 'false',
    'listen_unix': 'false', 'listen_local': 'false', 'listen_tcp': 'true',
    'mitshm': 'false', 'default_font_path': 'built-ins',
    'xkb_dir': '/usr/share/X11/xkb', 'xkb_bin_dir': '/usr/bin',
    'xkb_output_dir': str(ROOT / 'xkb-output'),
}
args = ['python', '-m', 'mesonbuild.mesonmain', 'setup', '--wipe', str(build),
        str(ROOT / 'tools/xorg-server-21.1.16'), '--buildtype=release']
args += ['-D' + key + '=' + value for key, value in options.items()]
with (ROOT / 'evidence/xorg-configure.log').open('w') as log:
    result = subprocess.run(args, env=env, stdout=log, stderr=subprocess.STDOUT)
print('Configure', result.returncode, flush=True)
if result.returncode:
    print('\n'.join((ROOT / 'evidence/xorg-configure.log').read_text().splitlines()[-22:]))
    raise SystemExit(result.returncode)
with (ROOT / 'evidence/xorg-build.log').open('w') as log:
    result = subprocess.run(['ninja', '-C', str(build), '-j4', 'hw/vfb/Xvfb'], env=env, stdout=log, stderr=subprocess.STDOUT)
print('Build', result.returncode, flush=True)
print('\n'.join((ROOT / 'evidence/xorg-build.log').read_text().splitlines()[-18:]))
raise SystemExit(result.returncode)
