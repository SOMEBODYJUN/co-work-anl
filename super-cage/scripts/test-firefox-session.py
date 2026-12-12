#!/usr/bin/env python3
"""Exercise the shipped Firefox session against a local HTTPS fixture in Docker."""
import array
import ctypes
import http.server
import os
from pathlib import Path
import pwd
import queue
import select
import signal
import socket
import sqlite3
import ssl
import subprocess
import tempfile
import threading


def serve_flow(request):
    """Both sites are loopback-only. The browser must perform every navigation."""
    path, _, query = request.path.partition('?')
    route = request.headers.get('Host'), path
    content_type = 'text/html; charset=utf-8'
    cookie = None
    if route == ('auth.openai.com', '/flow/start'):
        cookie = 'original=first'
        body = b'''<!doctype html><script defer src="https://identity.test/flow/start.js"></script>'''
    elif route == ('identity.test', '/flow/start.js'):
        content_type = 'text/javascript; charset=utf-8'
        body = b'''
sessionStorage.setItem('roundtrip', location.search);
location.replace('https://identity.test/flow/visit' + location.search);
'''
    elif route == ('identity.test', '/flow/visit'):
        cookie = 'provider=second'
        body = b'''<!doctype html><script>
const isolated = !sessionStorage.getItem('roundtrip') && !localStorage.getItem('fixture');
location.replace((isolated ? '/flow/confirm' : '/flow/not-isolated') + location.search);
</script>'''
    elif route == ('identity.test', '/flow/confirm') and query == 'state=roundtrip':
        request.send_response(302)
        request.send_header('Location', 'https://auth.openai.com/flow/return?' + query)
        request.send_header('Cache-Control', 'no-store')
        request.end_headers()
        return
    elif route == ('auth.openai.com', '/flow/return'):
        body = b'''<!doctype html><script>
const sameTab = sessionStorage.getItem('roundtrip') === location.search;
const hidden = !document.cookie.includes('original=');
fetch('/flow/done' + location.search + '&sameTab=' + sameTab + '&httpOnly=' + hidden);
</script>'''
    elif route == ('auth.openai.com', '/flow/done'):
        request.send_response(204)
        request.end_headers()
        return
    else:
        request.send_error(404)
        return
    request.send_response(200)
    request.send_header('Content-Type', content_type)
    request.send_header('X-Content-Type-Options', 'nosniff')
    request.send_header('Cache-Control', 'no-store')
    if cookie:
        request.send_header('Set-Cookie', cookie + '; Path=/flow/; Secure; HttpOnly; SameSite=Lax')
    request.end_headers()
    request.wfile.write(body)


def main():
    if os.getuid() != 0 or not Path('/.dockerenv').exists():
        raise SystemExit('Run as root in the disposable Debian 13 test container.')
    ctypes.CDLL('libEGL.so.1')
    source = Path(__file__).resolve().parents[1] / 'internal/cage'
    account = pwd.getpwnam('cage-firefox')
    browser_home = Path(account.pw_dir)
    runtime = Path('/run/cage-firefox')
    for directory in (browser_home, runtime):
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        os.chown(directory, account.pw_uid, account.pw_gid)

    for name in ('session', 'control'):
        destination = Path(f'/usr/local/bin/cage-firefox-{name}')
        destination.write_bytes((source / f'firefox-{name}.sh').read_bytes())
        destination.chmod(0o755)
    # Install the actual MIME handler from provisioning. The test receives its
    # callback through the same user-only socket used by systemd in a guest.
    provision = (source / 'firefox.go').read_text()
    for name, marker, destination in (
        ('entry', 'CAGE_FIREFOX_DESKTOP', '/usr/local/share/applications/cage-firefox-codex.desktop'),
        ('opener', 'CAGE_FIREFOX_RETURN', '/usr/local/bin/cage-firefox-return'),
    ):
        content = provision.split(f"<<'{marker}'\n", 1)[1].split(f'\n{marker}', 1)[0]
        path = Path(destination)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content + '\n')
        path.chmod(0o755 if name == 'opener' else 0o644)

    env = {key: value for key, value in os.environ.items() if not key.lower().endswith('_proxy')}
    env.update(HOME=str(browser_home), XDG_CONFIG_HOME=str(browser_home / '.config'),
               XDG_RUNTIME_DIR=str(runtime), DISPLAY=':79',
               XAUTHORITY=str(runtime / 'Xauthority'), NOTIFY_SOCKET=str(runtime / 'notify'))

    def user_command(*args, **options):
        return subprocess.run([*user_prefix(), *map(str, args)],
                              env=env, check=True, timeout=15, **options)

    def user_prefix():
        return ['runuser', '-u', account.pw_name, '--', '/usr/bin/env',
                *[f'{key}={env[key]}' for key in ('HOME', 'XDG_CONFIG_HOME', 'XDG_RUNTIME_DIR',
                                                 'DISPLAY', 'XAUTHORITY', 'NOTIFY_SOCKET')]]

    reports = queue.Queue()
    documents = queue.Queue()
    flow = queue.Queue()
    callbacks = queue.Queue()
    threads_done = threading.Event()
    notifications = queue.Queue()
    handshakes = []

    class FixtureServer(http.server.ThreadingHTTPServer):
        def finish_request(self, request, client_address):
            # Perform TLS in the worker. A speculative connection must not
            # stall the accept loop, or hide a certificate rejection.
            request.settimeout(10)
            try:
                with context.wrap_socket(request, server_side=True) as connection:
                    handshakes.append('accepted')
                    super().finish_request(connection, client_address)
            except ssl.SSLError as error:
                handshakes.append(error.reason)
            except (TimeoutError, ConnectionError) as error:
                handshakes.append(type(error).__name__)

    class Website(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path.startswith('/flow/'):
                cookies = {part.strip() for part in self.headers.get('Cookie', '').split(';') if part.strip()}
                flow.put((self.headers.get('Host'), self.path, cookies))
                return serve_flow(self)
            if self.headers.get('Host') != 'auth.openai.com':
                self.send_error(404)
                return
            if self.path.startswith('/proof?'):
                reports.put((self.path, self.headers.get('Cookie', '')))
                self.send_response(204)
                self.end_headers()
                return
            if self.path != '/reopen' and not self.path.startswith('/oauth/authorize?'):
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            if self.path == '/reopen':
                # This probe only reads storage. The page's load event waits
                # for the image request, so screenshot mode can exit normally.
                self.wfile.write(b'''<!doctype html><img id="result"><script>
document.getElementById('result').src = '/proof?reopened=' + localStorage.getItem('fixture');
</script>''')
                return
            documents.put((self.path, self.headers.get('Cookie', '')))
            self.wfile.write(b'''<!doctype html><meta charset="utf-8"><title>Local authorization fixture</title>
<script>
const retained = localStorage.getItem('fixture');
if (!sessionStorage.getItem('refreshed')) {
  sessionStorage.setItem('initial', retained || 'fresh');
  localStorage.setItem('fixture', 'persisted');
  sessionStorage.setItem('refreshed', 'yes');
  document.cookie = 'fixture=kept; Secure; SameSite=Lax; Path=/; Max-Age=3600';
  location.reload();
} else {
  fetch('/proof?secure=' + isSecureContext + '&local=' + retained +
        '&session=' + sessionStorage.getItem('refreshed') + '&state=' + new URL(location.href).searchParams.get('state') +
        '&initial=' + sessionStorage.getItem('initial'));
}
</script>''')

        def log_message(self, *_args):
            pass

    # A fresh private CA signs only the loopback fixture. It is installed only
    # in this container's throwaway Firefox profile, never in a user's browser.
    with tempfile.TemporaryDirectory(prefix='firefox-compat-') as temporary:
        fixture = Path(temporary)
        def openssl(*args):
            subprocess.run(['openssl', *args], cwd=fixture, check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        openssl('req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1',
                '-subj', '/CN=Cage local fixture CA', '-addext', 'basicConstraints=critical,CA:TRUE',
                '-addext', 'keyUsage=critical,keyCertSign,cRLSign', '-keyout', 'ca.key', '-out', 'ca.crt')
        openssl('req', '-new', '-newkey', 'rsa:2048', '-nodes', '-subj', '/CN=auth.openai.com',
                '-keyout', 'server.key', '-out', 'server.csr')
        (fixture / 'server.extensions').write_text(
            'basicConstraints=critical,CA:FALSE\nextendedKeyUsage=serverAuth\n'
            'subjectAltName=DNS:auth.openai.com,DNS:identity.test\n')
        openssl('x509', '-req', '-in', 'server.csr', '-CA', 'ca.crt', '-CAkey', 'ca.key',
                '-CAcreateserial', '-days', '1', '-extfile', 'server.extensions', '-out', 'server.crt')
        # -CreateProfile registers a name but need not select it as this
        # installation's default. Let Firefox choose the profile first.
        user_command('/usr/bin/firefox-esr', '--headless', '--screenshot', runtime / 'blank.png', 'about:blank',
                     stdout=subprocess.DEVNULL)
        profiles = [path.parent for path in browser_home.rglob('compatibility.ini')]
        assert len(profiles) == 1, f'Expected one initialized Firefox profile, found {len(profiles)}'
        profile = profiles[0]
        certdb = 'sql:' + str(profile)
        if not (profile / 'cert9.db').exists():
            user_command('certutil', '-N', '--empty-password', '-d', certdb)
        # Read the certificate from stdin so the browser user needs no access
        # to the root-only fixture directory and its private key.
        user_command('certutil', '-A', '-a', '-d', certdb, '-n', 'Cage local fixture CA', '-t', 'C,,',
                     input=(fixture / 'ca.crt').read_bytes())
        persistent = profile / 'storage'

        with FixtureServer(('127.0.0.1', 443), Website) as server, \
                socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as notify, \
                socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as callback:
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(fixture / 'server.crt', fixture / 'server.key')
            notify.bind(env['NOTIFY_SOCKET'])
            os.chown(env['NOTIFY_SOCKET'], account.pw_uid, account.pw_gid)
            callback.bind('/run/cage-firefox-return.sock')
            os.chmod('/run/cage-firefox-return.sock', 0o600)
            os.chown('/run/cage-firefox-return.sock', account.pw_uid, account.pw_gid)
            callback.listen(2)
            callback.settimeout(.2)

            def receive_notify():
                while not threads_done.is_set():
                    if not select.select([notify], [], [], .2)[0]:
                        continue
                    data, ancillary, _flags, _address = notify.recvmsg(8192, socket.CMSG_SPACE(16))
                    for level, kind, payload in ancillary:
                        if level == socket.SOL_SOCKET and kind == socket.SCM_RIGHTS:
                            descriptors = array.array('i')
                            descriptors.frombytes(payload[:len(payload) - len(payload) % descriptors.itemsize])
                            for fd in descriptors:
                                os.close(fd)
                    if b'READY=1' in data.splitlines():
                        notifications.put([(runtime / name).is_socket() for name in ('vnc.sock', 'oauth.sock')])

            def receive_callback():
                while not threads_done.is_set():
                    try:
                        connection, _address = callback.accept()
                    except socket.timeout:
                        continue
                    with connection:
                        connection.settimeout(4)
                        data = b''
                        while b'\n' not in data:
                            part = connection.recv(8193)
                            if not part:
                                break
                            data += part
                        callbacks.put(data)

            workers = [threading.Thread(target=task, daemon=True) for task in
                       (server.serve_forever, receive_notify, receive_callback)]
            for worker in workers:
                worker.start()
            session = subprocess.Popen([*user_prefix(), '/usr/local/bin/cage-firefox-session'], env=env, start_new_session=True)
            try:
                assert notifications.get(timeout=35) == [True, True], 'Browser reported ready before its sockets'
                with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as display:
                    display.settimeout(4)
                    display.connect(str(runtime / 'vnc.sock'))
                    assert display.recv(12).startswith(b'RFB '), 'VNC display did not complete initialization'

                for state in ('first', 'retry'):
                    if state == 'retry':
                        # Slow guests can take longer than socat's default
                        # half-close wait to acknowledge the tab. Delay only
                        # the listener's child, then run the shipped handler.
                        control = Path('/usr/local/bin/cage-firefox-control')
                        control.rename(control.with_suffix('.real'))
                        control.write_text('#!/bin/sh\nif [ "$1" = oauth ]; then sleep 1; fi\nexec "$0.real" "$@"\n')
                        control.chmod(0o755)
                    url = f'https://auth.openai.com/oauth/authorize?state={state}&code_challenge=local-fixture'
                    opened = user_command('/usr/local/bin/cage-firefox-control', 'open',
                                          input=(url + '\n').encode(), capture_output=True)
                    assert opened.stdout.strip() == b'ok', opened.stdout
                    try:
                        path, cookies = reports.get(timeout=25)
                    except queue.Empty:
                        profile_count = len(list(browser_home.rglob('compatibility.ini')))
                        raise AssertionError(
                            f'No JavaScript proof on {state} request. Initialized profiles={profile_count}, '
                            f'TLS outcomes={handshakes}, pending documents={documents.qsize()}, '
                            f'session exit code={session.poll()}') from None
                    initial = 'fresh' if state == 'first' else 'persisted'
                    assert path == f'/proof?secure=true&local=persisted&session=yes&state={state}&initial={initial}', path
                    assert 'fixture=kept' in cookies, cookies
                    request, existing_cookie = documents.get(timeout=1)
                    assert request == url.removeprefix('https://auth.openai.com'), request
                    if state == 'retry':
                        assert 'fixture=kept' in existing_cookie, existing_cookie
                    assert documents.get(timeout=1)[0] == request, 'Reload changed the OAuth request'
                assert persistent.exists(), 'Firefox website storage was not persisted to its profile'

                # One open, one tab. The return must carry the original site's
                # Lax cookie even though its HttpOnly value is hidden from JS.
                opened = user_command('/usr/local/bin/cage-firefox-control', 'open',
                                      input=b'https://auth.openai.com/flow/start?state=roundtrip\n',
                                      capture_output=True)
                assert opened.stdout.strip() == b'ok', opened.stdout
                original = {'fixture=kept', 'original=first'}
                for expected in (
                    ('auth.openai.com', '/flow/start?state=roundtrip', {'fixture=kept'}),
                    ('identity.test', '/flow/start.js', set()),
                    ('identity.test', '/flow/visit?state=roundtrip', set()),
                    ('identity.test', '/flow/confirm?state=roundtrip', {'provider=second'}),
                    ('auth.openai.com', '/flow/return?state=roundtrip', original),
                    ('auth.openai.com', '/flow/done?state=roundtrip&sameTab=true&httpOnly=true', original),
                ):
                    try:
                        observed = flow.get(timeout=15)
                    except queue.Empty:
                        raise AssertionError(f'Missing request for {expected[:2]}, TLS outcomes={handshakes}') from None
                    assert observed == expected, (observed, expected)

                # Test the native handler separately from Firefox's user
                # confirmation prompt, with the same synthetic state.
                callback_url = 'codex://login?code=synthetic-fixture&state=roundtrip'
                user_command('gio', 'open', callback_url, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                assert callbacks.get(timeout=10) == (callback_url + '\n').encode(), 'OAuth callback changed in transit'
                user_command('/usr/local/bin/cage-firefox-control', 'stop', stdout=subprocess.DEVNULL)
                assert session.wait(timeout=12) == 0, 'The browser session did not close cleanly'
                assert flow.empty(), 'Unexpected repeat navigation after the cross-site return'
                with sqlite3.connect(f'file:{profile}/cookies.sqlite?mode=ro', uri=True) as database:
                    cookie = database.execute(
                        'select value, isSecure from moz_cookies where host=? and name=?',
                        ('auth.openai.com', 'fixture')).fetchone()
                    assert cookie == ('kept', 1), 'Firefox did not save the fixture cookie on shutdown'
                user_command('/usr/bin/firefox-esr', '--headless', '--screenshot', runtime / 'reopen.png',
                             'https://auth.openai.com/reopen', stdout=subprocess.DEVNULL)
                path, cookies = reports.get(timeout=5)
                assert path == '/proof?reopened=persisted', 'Firefox did not reload localStorage after restart'
                assert 'fixture=kept' in cookies, 'Firefox did not send the saved cookie after restart'
                print('PASS: Firefox graphical readiness, exact OAuth handoff, HTTPS, external JavaScript, '
                      'single-tab cross-site return and cookie isolation, '
                      'Secure Cookie, storage across reload/new tab/restart, and native scheme return', flush=True)
            finally:
                try:
                    os.killpg(session.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    session.wait(timeout=12)
                except subprocess.TimeoutExpired:
                    os.killpg(session.pid, signal.SIGKILL)
                    session.wait(timeout=5)
                server.shutdown()
                threads_done.set()
                for worker in workers:
                    worker.join(timeout=3)


if __name__ == '__main__':
    main()
