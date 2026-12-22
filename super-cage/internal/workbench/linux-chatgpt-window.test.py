"""Exercise actual Openbox placement with an isolated TigerVNC server."""
import os
from pathlib import Path
import subprocess
import select
import sys
import tempfile
import time
import unittest

from Xlib import X, Xatom, Xutil, display

here = Path(__file__).resolve().parent


class ChatGPTWindow(unittest.TestCase):
    def process(self, *args, **options):
        process = subprocess.Popen(args, env=self.env, **options)
        self.addCleanup(lambda: process.wait(timeout=5))
        self.addCleanup(process.terminate)
        return process

    def server(self):
        number = next(i for i in range(120, 200) if not Path(f'/tmp/.X11-unix/X{i}').exists())
        self.env['DISPLAY'] = f':{number}'
        self.env.pop('XAUTHORITY', None)
        self.process('Xtigervnc', self.env['DISPLAY'], '-geometry', '960x1094', '-depth', '24',
                     '-rfbport', '-1', '-rfbunixpath', str(self.home / 'display.sock'), '-rfbunixmode', '0600',
                     '-nolisten', 'tcp', '-SecurityTypes', 'None')
        self.wait(lambda: (self.home / 'display.sock').exists(), 'TigerVNC did not start')

    def wait(self, predicate, message):
        for _ in range(200):
            if predicate():
                return
            time.sleep(.025)
        self.fail(message() if callable(message) else message)

    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)
        self.env = dict(os.environ, HOME=home.name)
        self.server()
        # Read the same Openbox application rules as desktop-session.sh.
        source = (here.parent / 'cage' / 'claude_desktop.go').read_text()
        config = self.home / 'openbox.xml'
        config.write_text(source.split("<<'CAGE_CLAUDE_WINDOWS'\n")[1].split('\nCAGE_CLAUDE_WINDOWS')[0])
        self.process('openbox', '--config-file', str(config))
        self.conn = display.Display(self.env['DISPLAY'])
        self.addCleanup(self.conn.close)
        self.root = self.conn.screen().root
        self.atom = self.conn.intern_atom
        self.wait(lambda: self.root.get_full_property(self.atom('_NET_CLIENT_LIST'), X.AnyPropertyType) is not None,
                  'Openbox did not start')

    def window(self, *, fixed=True, pid=None, transient=None, kind='NORMAL'):
        win = self.root.create_window(0, 0, 1388, 1050, 0, X.CopyFromParent, X.InputOutput,
                                      X.CopyFromParent, background_pixel=self.conn.screen().white_pixel)
        win.set_wm_name('Desktop fixture')
        win.set_wm_class('fixture', 'Fixture')
        win.change_property(self.atom('_NET_WM_PID'), Xatom.CARDINAL, 32, [pid or os.getpid()])
        win.change_property(self.atom('_NET_WM_WINDOW_TYPE'), Xatom.ATOM, 32, [self.atom('_NET_WM_WINDOW_TYPE_' + kind)])
        if transient:
            win.set_wm_transient_for(transient)
        flags = Xutil.PMinSize | (Xutil.PMaxSize if fixed else 0)
        win.set_wm_normal_hints(flags=flags, min_width=1388, min_height=1050, max_width=1388, max_height=1050)
        win.map()
        self.conn.sync()
        def mapped():
            state = win.get_attributes().map_state
            if state == X.IsUnmapped:
                # Openbox may still be adopting its initial set of clients.
                win.map()
            return state == X.IsViewable
        self.wait(mapped, 'window was not mapped')
        return win

    def geometry(self, win):
        g = win.get_geometry()
        pos = self.root.translate_coords(win, 0, 0)
        return pos.x, pos.y, g.width, g.height

    def check(self, win, width, height):
        self.wait(lambda: self.geometry(win) == (0, 0, width, height),
                  lambda: f'wanted {width}x{height} at 0,0. Got {self.geometry(win)}, {win.get_wm_normal_hints()}')

    def resize(self, width, height):
        name = f'cage-{width}x{height}'
        def randr(*args):
            subprocess.check_call(['xrandr', *map(str, args)], env=self.env)
        randr('--newmode', name, f'{(width + 32) * (height + 8) * 60 / 1000000:.3f}',
              width, width+8, width+16, width+32, height, height+1, height+2, height+8, '+HSync', '-VSync')
        randr('--addmode', 'VNC-0', name)
        randr('--output', 'VNC-0', '--mode', name)

    def test_fit(self):
        login = self.window()
        self.assertEqual(self.geometry(login)[2:], (1388, 1050))
        # The same launch as the SSH stream, using a binary echo as relay.
        # EOF must end the helper even without a final X11 event.
        source = (here / 'linux-chatgpt-window.py').read_text()
        app_pid = self.home / 'app.pid'
        app_pid.write_text(str(os.getpid()))
        source = source.replace('/run/cage-desktop/app.pid', str(app_pid))
        command = (""" "$1" - "$$" >/dev/null <<'WINDOW' &
""" + source + """
WINDOW
echo "$!" > "$2"
exec cat""")
        helper_pid = self.home / 'helper.pid'
        relay = self.process('sh', '-ec', command, 'relay', sys.executable, helper_pid,
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.addCleanup(relay.stdout.close)
        self.addCleanup(relay.stdin.close)
        self.wait(lambda: helper_pid.exists() and helper_pid.stat().st_size, 'helper did not start')
        helper = os.pidfd_open(int(helper_pid.read_text()))
        self.addCleanup(os.close, helper)
        data = bytes(range(256))
        relay.stdin.write(data)
        relay.stdin.flush()
        self.assertTrue(select.select([relay.stdout], [], [], 5)[0])
        self.assertEqual(relay.stdout.read(len(data)), data)
        self.check(login, 960, 1094)
        self.resize(720, 780)
        self.check(login, 720, 780)
        self.resize(1611, 1171)
        self.check(login, 1611, 1171)
        login.destroy()
        main = self.window(fixed=False)
        self.resize(614, 833)
        self.check(main, 614, 833)
        # Openbox may maximize a replacement window after publishing it.
        # No further RandR change or hint write should be needed to fit it.
        def maximize(action):
            subprocess.check_call(['wmctrl', '-ir', hex(main.id), '-b',
                                   action + ',maximized_vert,maximized_horz'], env=self.env)
        maximize('remove')
        state = self.atom('_NET_WM_STATE')
        horizontal = self.atom('_NET_WM_STATE_MAXIMIZED_HORZ')
        self.wait(lambda: horizontal not in main.get_full_property(state, Xatom.ATOM).value,
                  'window was not restored')
        main.set_wm_normal_hints(flags=Xutil.PMinSize, min_width=1150, min_height=930)
        self.conn.sync()
        self.wait(lambda: self.geometry(main)[2] >= 1150, 'normal window was resized prematurely')
        maximize('add')
        self.wait(lambda: main.get_wm_normal_hints().min_width <= 614, 'late maximize was missed')
        self.check(main, 614, 833)
        foreign = self.window(pid=os.getppid())
        dialog = self.window(kind='DIALOG')
        prompt = self.window(transient=main)
        main.set_wm_normal_hints(flags=Xutil.PMinSize, min_width=1800, min_height=1300)
        self.conn.sync()
        self.wait(lambda: main.get_wm_normal_hints().min_width <= 614, 'changed DPI was not handled')
        self.check(main, 614, 833)
        for win in (foreign, dialog, prompt):
            self.assertEqual(win.get_wm_normal_hints().min_width, 1388)
        self.assertFalse(select.select([helper], [], [], 0)[0])
        relay.stdin.close()
        self.assertEqual(relay.wait(timeout=5), 0)
        self.assertTrue(select.select([helper], [], [], 5)[0], 'layout helper survived the relay')


if __name__ == '__main__':
    unittest.main()
