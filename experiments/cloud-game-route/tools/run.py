from pathlib import Path
import os, json, subprocess, sys, urllib.parse, secrets, time, socket, select, shlex

ROOT = Path(__file__).resolve().parent
state = json.loads((ROOT / 'runtime.json').read_text())
env = dict(os.environ)
env.update(state['environment'])
for name, folder in [('TMPDIR', 'tmp'), ('XDG_CONFIG_HOME', 'config'), ('XDG_DATA_HOME', 'data'), ('XDG_CACHE_HOME', 'cache')]:
    directory = ROOT / folder
    directory.mkdir(exist_ok=True)
    env[name] = str(directory)
proxy = urllib.parse.urlsplit(os.environ.get('HTTPS_PROXY', os.environ.get('https_proxy', '')))
options = '-Djava.net.preferIPv4Stack=true -Djava.io.tmpdir=' + str(ROOT / 'tmp') + ' -Djava.util.prefs.userRoot=' + str(ROOT / 'prefs') + ' -Djavax.net.ssl.trustStore=' + str(ROOT / 'cacerts') + ' -Djavax.net.ssl.trustStorePassword=changeit'
if proxy.hostname:
    options += (' -Dhttps.proxyHost=' + proxy.hostname + ' -Dhttps.proxyPort=' + str(proxy.port or 80)
                + ' -Dhttp.proxyHost=' + proxy.hostname + ' -Dhttp.proxyPort=' + str(proxy.port or 80)
                + ' -Dhttp.nonProxyHosts=localhost|127.*|[::1]')
env['JAVA_TOOL_OPTIONS'] = options
old_gradle = shlex.split(os.environ.get('GRADLE_OPTS', ''))
old_gradle = [part for part in old_gradle if not part.startswith(('-Dhttp.proxy', '-Dhttps.proxy', '-Dhttp.nonProxy', '-Dhttps.nonProxy'))]
env['GRADLE_OPTS'] = shlex.join(old_gradle) + ' ' + options
args = sys.argv[1:]
server = None
if args and args[0] == '--graphics':
    args.pop(0)
    auth = ROOT / ('display-' + secrets.token_hex(6) + '.xauth')
    subprocess.run([str(ROOT / 'tools/sysroot/usr/bin/xauth'), '-f', str(auth), 'add', '127.0.0.1:97', 'MIT-MAGIC-COOKIE-1', secrets.token_hex(16)], env=env, check=True, capture_output=True)
    env['XAUTHORITY'] = str(auth)
    log = (ROOT / 'evidence/xvfb.log').open('a')
    read_fd, write_fd = os.pipe()
    display_server = ROOT / 'tools/xorg-build/hw/vfb/Xvfb'
    server = subprocess.Popen([str(display_server), ':97', '-screen', '0', '1280x720x24', '-displayfd', str(write_fd), '-auth', str(auth), '-fp', 'built-ins'], env=env, stdout=log, stderr=subprocess.STDOUT, pass_fds=(write_fd,))
    os.close(write_fd)
    ready = bool(select.select([read_fd], [], [], 20)[0]) and os.read(read_fd, 64) == b'97\n'
    os.close(read_fd)
    if not ready:
        if server.poll() is None:
            server.terminate()
            server.wait(timeout=10)
        raise SystemExit('Virtual display did not open its TCP endpoint; inspect evidence/xvfb.log')
try:
    result = subprocess.call(args, env=env)
finally:
    if server:
        server.terminate()
        server.wait(timeout=10)
        auth.unlink(missing_ok=True)
raise SystemExit(result)
