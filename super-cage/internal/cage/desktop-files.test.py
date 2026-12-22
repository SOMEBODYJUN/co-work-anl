import importlib.util
import io
import os
from pathlib import Path
import queue
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('desktop_files', Path(__file__).with_name('desktop-files.py'))
files = importlib.util.module_from_spec(spec)
spec.loader.exec_module(files)


class FileBrokerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.delivered = []
        self.broker = files.Broker(self.temp.name, lambda request, paths: self.delivered.append((request, paths)))

    def test_original_bytes_names_and_lazy_reads(self):
        key = self.broker.start('chooser', multiple=True)['id']
        for name, data in [('视频 #+%.mp4', bytes(range(256)) * 32768), ('空文档.txt', b'')]:
            self.broker.receive(key, name, iter(lambda: stream.read(65536), b'') if (stream := io.BytesIO(data)) else [])
        self.assertEqual(self.broker.snapshot()['uploads'][0]['target'], 'desktop')
        self.broker.finish(key)
        paths = self.delivered[0][1]
        self.assertEqual(Path(paths[0]).name, '视频 #+%.mp4')
        self.assertEqual(Path(paths[0]).read_bytes(), bytes(range(256)) * 32768)
        self.assertEqual(Path(paths[1]).read_bytes(), b'')
        self.assertEqual(self.broker.snapshot()['uploads'], [])

    def test_single_selection_invalid_names_and_cancel_midstream(self):
        key = self.broker.start('chooser', multiple=False)['id']
        for name in ['../secret', 'a/b', 'a\\b', '..', 'a\x00b']:
            with self.assertRaises(ValueError): self.broker.receive(key, name, [b'bad'])
        self.broker.receive(key, 'one.txt', [b'one'])
        with self.assertRaises(ValueError): self.broker.receive(key, 'two.txt', [b'two'])
        self.broker.cancel(key)
        self.assertIsNone(self.delivered[-1][1])
        key = self.broker.start('paste')['id']
        def chunks():
            yield b'partial'
            self.broker.cancel(key)
            yield b'rejected'
        with self.assertRaises(ValueError): self.broker.receive(key, 'video.mp4', chunks())
        self.assertFalse((Path(self.temp.name) / key).exists())
        with self.assertRaises(ValueError): self.broker.finish(key)

    def test_failed_delivery_cleans_batch(self):
        key = self.broker.start('drop')['id']
        self.broker.receive(key, 'video.mp4', [b'content'])
        def fail(*_): raise ValueError('target closed')
        self.broker.deliver = fail
        with self.assertRaisesRegex(ValueError, 'target closed'): self.broker.finish(key)
        self.assertFalse((Path(self.temp.name) / key).exists())

    def test_image_preparation_retains_focus_and_releases_received_bytes(self):
        context = 'a' * 32
        received = []
        def paste(paths, expected_context=None):
            received.append((Path(paths[0]).read_bytes(), expected_context))
        with patch.object(files, 'image_context', lambda: context), patch.object(files, 'paste_files', paste):
            key = self.broker.start('image')['id']
            self.broker.receive(key, 'image.png', [b'PNG fixture'])
            with self.assertRaises(ValueError):
                self.broker.finish(key)
            self.broker.finish_image(key)
            self.assertEqual(received, [(b'PNG fixture', 'a' * 32)])
            self.assertFalse((Path(self.temp.name) / key).exists())
            key = self.broker.start('image')['id']
            self.broker.receive(key, 'image.png', [b'old image'])
            context = 'b' * 32
            with self.assertRaisesRegex(ValueError, '接收位置已变化'):
                self.broker.finish_image(key)
            self.assertEqual(len(received), 1)
            self.assertFalse((Path(self.temp.name) / key).exists())

    def test_directory_selection_returns_live_directory_without_copying(self):
        project = Path(self.temp.name) / '项目 #+%'
        project.mkdir()
        (project / 'keep.txt').write_text('project data')
        key = self.broker.start('chooser', multiple=False, directory=True)['id']
        self.assertTrue(self.broker.snapshot()['uploads'][0]['directory'])
        with self.assertRaises(ValueError): self.broker.receive(key, 'file.txt', [b'wrong mode'])
        with self.assertRaises(ValueError): self.broker.choose_directory(key, str(project / 'missing'))
        with self.assertRaises(ValueError): self.broker.choose_directory(key, 'relative')
        self.broker.choose_directory(key, str(project))
        self.assertEqual(self.delivered[-1][1], [str(project)])
        self.assertEqual(self.broker.snapshot()['uploads'], [])
        self.assertEqual((project / 'keep.txt').read_text(), 'project data')
        key = self.broker.start('chooser', multiple=False, directory=True)['id']
        self.broker.cancel(key)
        self.assertIsNone(self.delivered[-1][1])
        self.assertTrue(project.is_dir())
        key = self.broker.start('chooser')['id']
        with self.assertRaises(ValueError): self.broker.choose_directory(key, str(project))

    def test_completed_directory_choosers_release_slots_without_removing_staged_files(self):
        staged = self.broker.start('chooser')['id']
        self.broker.receive(staged, 'empty.txt', [])
        self.broker.finish(staged)
        path = Path(self.delivered[-1][1][0])
        for _ in range(33):
            key = self.broker.start('chooser', multiple=False, directory=True)['id']
            self.broker.choose_directory(key, self.temp.name)
            self.assertNotIn(key, self.broker.requests)
            self.broker.cancel(key)
        self.assertEqual(len(self.delivered), 34)
        self.assertEqual(self.broker.cancel(staged), {'ok': True, 'retained': True})
        self.assertEqual(path.read_bytes(), b'')

    def test_local_file_uri_and_relative_folder_become_single_use_requests(self):
        document = Path(self.temp.name) / '报告 #+%.docx'
        document.write_bytes(b'document')
        key = self.broker.open_path(document.as_uri(), 'reveal')['id']
        self.assertEqual(self.broker.snapshot()['opens'], [{'id': key}])
        # Two native windows must not launch the same action twice.
        results = []
        threads = [threading.Thread(target=lambda: results.append(self.broker.claim_open(key))) for _ in range(2)]
        for thread in threads: thread.start()
        for thread in threads: thread.join()
        self.assertEqual(sum(r.get('handled', False) for r in results), 1)
        self.assertIn({'id': key, 'path': str(document.resolve()), 'action': 'reveal'}, results)
        self.broker.complete_open(key)
        self.assertEqual(self.broker.snapshot()['opens'], [])
        self.assertEqual(self.broker.claim_open(key), {'handled': True})
        for path in ['', 'file://remote-host/etc/passwd', document.as_uri() + '?invalid', 'https://example.com']:
            with self.assertRaises((ValueError, OSError)):
                self.broker.open_path(path)

    def test_portal_failure_timeout_and_close_release_requests(self):
        chooser = self.broker.start('chooser')['id']
        self.broker.complete_open(chooser)
        self.assertIn(chooser, self.broker.requests)
        self.broker.cancel(chooser)
        key = self.broker.open_path(self.temp.name, 'reveal', handle='/request/test')['id']
        self.broker.claim_open(key)
        self.broker.complete_open(key, 'permission denied')
        self.assertIsNone(self.delivered[-1][1])
        key = self.broker.open_path(self.temp.name, handle='/request/timeout')['id']
        self.broker.requests[key]['created'] -= 61
        self.assertEqual(self.broker.snapshot()['opens'], [])
        self.assertNotIn(key, self.broker.requests)
        self.assertIsNone(self.delivered[-1][1])

    def test_global_staging_quota_releases_after_cancel(self):
        clock = [0]
        broker = files.Broker(self.temp.name, now=lambda: clock[0], global_limit=5, request_ttl=10)
        first = broker.start('paste')['id']
        broker.receive(first, 'first.txt', [b'1234'])
        second = broker.start('paste')['id']
        with self.assertRaisesRegex(ValueError, '暂存空间已满'):
            broker.receive(second, 'second.txt', [b'12'])
        broker.cancel(first)
        broker.receive(second, 'second.txt', [b'12'])
        self.assertEqual(Path(broker.get(second)['files'][0]).read_bytes(), b'12')

    def test_unfinished_and_finished_uploads_expire(self):
        clock = [0]
        broker = files.Broker(self.temp.name, self.broker.deliver, now=lambda: clock[0], request_ttl=10)
        pending = broker.start('chooser')['id']
        clock[0] = 11
        self.assertEqual(broker.snapshot()['uploads'], [])
        self.assertNotIn(pending, broker.requests)
        retained = broker.start('paste')['id']
        broker.receive(retained, 'retained.txt', [b'bytes'])
        broker.finish(retained)
        path = Path(self.delivered[-1][1][0])
        self.assertTrue(path.exists())
        clock[0] = 22
        broker.snapshot()
        self.assertFalse(path.exists())
        self.assertNotIn(retained, broker.requests)

    def test_late_cancel_keeps_finished_delivery_source_until_expiry(self):
        clock = [0]
        broker = files.Broker(self.temp.name, self.broker.deliver, now=lambda: clock[0], request_ttl=10)
        key = broker.start('chooser')['id']
        broker.receive(key, 'delivered.txt', [b'keep me'])
        broker.finish(key)
        path = Path(self.delivered[-1][1][0])
        self.assertEqual(broker.cancel(key), {'ok': True, 'retained': True})
        self.assertTrue(path.exists())
        self.assertEqual(path.read_bytes(), b'keep me')
        clock[0] = 10
        broker.snapshot()
        self.assertFalse(path.exists())


@unittest.skipUnless(sys.platform == 'linux' and os.environ.get('DBUS_SESSION_BUS_ADDRESS'),
                     'requires an isolated Linux D-Bus session')
class DesktopFileDBusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import gi
        gi.require_version('Gio', '2.0')
        from gi.repository import Gio
        directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.broker = files.Broker(Path(directory.name) / 'uploads')
        cls.portal = files.Portal(cls.broker)
        cls.broker.deliver = cls.portal.deliver
        threading.Thread(target=cls.portal.run, daemon=True).start()
        cls.client = Gio.DBusConnection.new_for_address_sync(os.environ['DBUS_SESSION_BUS_ADDRESS'],
            Gio.DBusConnectionFlags.AUTHENTICATION_CLIENT | Gio.DBusConnectionFlags.MESSAGE_BUS_CONNECTION, None, None)

    def test_chatgpt_open_uri(self):
        from gi.repository import Gio, GLib
        responses = queue.Queue()
        def response(_connection, _sender, path, _interface, _signal, parameters):
            responses.put((path, parameters.unpack()))
        subscription = self.client.signal_subscribe(None, 'org.freedesktop.portal.Request', 'Response', None,
                                                  None, Gio.DBusSignalFlags.NONE, response)
        self.addCleanup(self.client.signal_unsubscribe, subscription)

        def open_uri(uri, token='login', ask=False, parent='x11:123'):
            options = {'handle_token': GLib.Variant('s', token), 'ask': GLib.Variant('b', ask)}
            result = self.client.call_sync('org.freedesktop.portal.Desktop', files.ROOT,
                'org.freedesktop.portal.OpenURI', 'OpenURI', GLib.Variant('(ssa{sv})', (parent, uri, options)),
                GLib.VariantType.new('(o)'), Gio.DBusCallFlags.NONE, 3000, None)
            handle = result.unpack()[0]
            caller = self.client.get_unique_name().lstrip(':').replace('.', '_')
            self.assertEqual(handle, f'{files.ROOT}/request/{caller}/{token}')
            return handle

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            opener = root / 'cage-open'
            opener.write_text('''#!/bin/sh
set -eu
test "$#" -eq 1
case "$1" in */wait) exec sleep 30 ;; esac
printf '%s\\n' "$1" >> "$0.log"
case "$1" in http://*) exit 1 ;; esac
''')
            opener.chmod(0o700)
            url = 'https://auth.openai.com/oauth/authorize?state=fixture%2B%23&redirect_uri=codex%3A%2F%2Flogin'
            google = 'https://accounts.google.com/o/oauth2/v2/auth?state=fixture'
            rejected = 'http://auth.openai.com/login'
            with patch.object(files, 'WEB_OPENER', str(opener)), patch.dict(os.environ,
                    XDG_CURRENT_DESKTOP='CageChatGPT:Openbox', XDG_RUNTIME_DIR='/run/cage-desktop'):
                # A slow opener cannot block the portal, including Close. The
                # same token can be used again without receiving a stale reply.
                handle = open_uri('https://example.invalid/wait')
                process = self.portal.web_requests[handle]['process']
                self.assertEqual(self.broker.snapshot()['opens'], [])
                with self.assertRaises(GLib.Error):
                    open_uri(url)
                self.client.call_sync('org.freedesktop.portal.Desktop', handle, 'org.freedesktop.portal.Request',
                                      'Close', None, None, Gio.DBusCallFlags.NONE, 3000, None)
                self.assertNotEqual(process.wait(timeout=3), 0)
                for uri, expected in ((url, 0), (google, 0), (rejected, 2)):
                    handle = open_uri(uri, parent='' if uri == google else 'x11:123')
                    self.assertEqual(responses.get(timeout=4), (handle, (expected, {})))
                handle = open_uri('https://example.invalid/wait', token='slow')
                self.portal.web_requests[handle]['deadline'] = 0
                self.assertEqual(responses.get(timeout=4), (handle, (2, {})))
                for uri in ('file:///tmp/test', 'codex://login', 'https://', 'https://user@example.invalid/',
                            'https://example.invalid:bad', url + '\n', url + 'x' * 8192):
                    with self.assertRaises(GLib.Error):
                        open_uri(uri)
                with self.assertRaises(GLib.Error):
                    open_uri(url, ask=True)
                with patch.dict(os.environ, XDG_CURRENT_DESKTOP='Openbox'), self.assertRaises(GLib.Error):
                    open_uri(url)
                with patch.dict(os.environ, XDG_RUNTIME_DIR='/run/other'), self.assertRaises(GLib.Error):
                    open_uri(url)
                self.assertEqual((root / 'cage-open.log').read_text().splitlines(), [url, google, rejected])
                self.assertEqual(self.portal.web_requests, {})
                self.assertEqual(self.portal.objects, {})
                self.assertEqual(self.broker.requests, {})
                self.assertTrue(responses.empty())

    def test_real_filemanager_portal_fd_and_xdg_open(self):
        from gi.repository import Gio, GLib
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            document = root / 'Word 报告 #+%.docx'
            document.write_bytes(b'generated document')
            broker, client = self.broker, self.client
            responses, received = [], threading.Event()
            def response(_connection, _sender, _path, _interface, _signal, parameters):
                responses.append(parameters.unpack())
                received.set()
            client.signal_subscribe(None, 'org.freedesktop.portal.Request', 'Response', None, None,
                                    Gio.DBusSignalFlags.NONE, response)
            client.call_sync('org.freedesktop.FileManager1', '/org/freedesktop/FileManager1',
                'org.freedesktop.FileManager1', 'ShowItems', GLib.Variant('(ass)', ([document.as_uri()], '')),
                None, Gio.DBusCallFlags.NONE, 5000, None)
            key = broker.snapshot()['opens'][0]['id']
            self.assertEqual(broker.claim_open(key)['path'], str(document))
            broker.complete_open(key)

            for failure in (False, True):
                descriptors = Gio.UnixFDList.new()
                with document.open('rb') as source:
                    index = descriptors.append(source.fileno())
                result, _ = client.call_with_unix_fd_list_sync('org.freedesktop.portal.Desktop', files.ROOT,
                    'org.freedesktop.portal.OpenURI', 'OpenDirectory',
                    GLib.Variant('(sha{sv})', ('', index, {'handle_token': GLib.Variant('s', 'reveal_' + str(failure))})),
                    GLib.VariantType.new('(o)'), Gio.DBusCallFlags.NONE, 5000, descriptors, None)
                key = broker.snapshot()['opens'][0]['id']
                request = broker.claim_open(key)
                self.assertEqual(request['path'], str(document))
                self.assertEqual(request['action'], 'reveal')
                self.assertEqual(broker.requests[key]['handle'], result.unpack()[0])
                received.clear()
                broker.complete_open(key, 'test denied' if failure else '')
                self.assertTrue(received.wait(5))
                self.assertEqual(responses[-1], (2 if failure else 0, {}))

            # Run the actual shell and Python entry points against their private
            # Unix socket. This also exercises Electron's relative `.` fallback.
            socket = Path('/run/cage-desktop/files.sock')
            server = files.FileServer(str(socket), files.Handler)
            server.broker = broker
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                for argument, want in ((document.as_uri(), str(document)), ('.', str(root))):
                    subprocess.run(['sh', str(Path(__file__).with_name('guest-open.sh').resolve()), argument],
                                   cwd=root, check=True, timeout=10)
                    key = broker.snapshot()['opens'][0]['id']
                    self.assertEqual(broker.claim_open(key)['path'], want)
                    broker.complete_open(key)
            finally:
                server.shutdown()
                server.server_close()
                socket.unlink(missing_ok=True)


if __name__ == '__main__':
    unittest.main()
