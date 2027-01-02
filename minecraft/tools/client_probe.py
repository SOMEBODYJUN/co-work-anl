"""Real Minecraft client smoke test on the workstation's own private X screen."""
import ctypes as C
import ctypes.util
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import time


class Attributes(C.Structure):
    _fields_ = [('x', C.c_int), ('y', C.c_int), ('width', C.c_int), ('height', C.c_int),
                ('border_width', C.c_int), ('depth', C.c_int), ('visual', C.c_void_p),
                ('root', C.c_ulong), ('window_class', C.c_int), ('bit_gravity', C.c_int),
                ('win_gravity', C.c_int), ('backing_store', C.c_int), ('backing_planes', C.c_ulong),
                ('backing_pixel', C.c_ulong), ('save_under', C.c_int), ('colormap', C.c_ulong),
                ('map_installed', C.c_int), ('map_state', C.c_int), ('all_event_masks', C.c_long),
                ('your_event_mask', C.c_long), ('do_not_propagate_mask', C.c_long),
                ('override_redirect', C.c_int), ('screen', C.c_void_p)]


class XImage(C.Structure):
    _fields_ = [('width', C.c_int), ('height', C.c_int), ('xoffset', C.c_int),
                ('format', C.c_int), ('data', C.c_void_p), ('byte_order', C.c_int),
                ('bitmap_unit', C.c_int), ('bitmap_bit_order', C.c_int), ('bitmap_pad', C.c_int),
                ('depth', C.c_int), ('bytes_per_line', C.c_int), ('bits_per_pixel', C.c_int)]


class NativeInput:
    def __init__(self, env):
        self.env = env
        self.x = C.CDLL(ctypes.util.find_library('X11'))
        self.t = C.CDLL(ctypes.util.find_library('Xtst'))
        x, t, D, W = self.x, self.t, C.c_void_p, C.c_ulong
        x.XOpenDisplay.argtypes = [C.c_char_p]; x.XOpenDisplay.restype = D
        x.XDefaultRootWindow.argtypes = [D]; x.XDefaultRootWindow.restype = W
        x.XDisplayWidth.argtypes = [D, C.c_int]; x.XDisplayHeight.argtypes = [D, C.c_int]
        x.XQueryTree.argtypes = [D, W, C.POINTER(W), C.POINTER(W), C.POINTER(C.POINTER(W)), C.POINTER(C.c_uint)]
        x.XFetchName.argtypes = [D, W, C.POINTER(C.c_char_p)]
        x.XGetWindowAttributes.argtypes = [D, W, C.POINTER(Attributes)]
        x.XSetInputFocus.argtypes = [D, W, C.c_int, W]
        x.XFree.argtypes = [C.c_void_p]
        x.XStringToKeysym.argtypes = [C.c_char_p]; x.XStringToKeysym.restype = W
        x.XKeysymToKeycode.argtypes = [D, W]; x.XKeysymToKeycode.restype = C.c_uint
        x.XFlush.argtypes = [D]; x.XCloseDisplay.argtypes = [D]
        x.XGetImage.argtypes = [D, W, C.c_int, C.c_int, C.c_uint, C.c_uint, W, C.c_int]
        x.XGetImage.restype = C.POINTER(XImage)
        x.XDestroyImage.argtypes = [C.POINTER(XImage)]
        t.XTestFakeKeyEvent.argtypes = [D, C.c_uint, C.c_int, W]
        t.XTestFakeButtonEvent.argtypes = [D, C.c_uint, C.c_int, W]
        t.XTestFakeMotionEvent.argtypes = [D, C.c_int, C.c_int, C.c_int, W]
        t.XTestFakeRelativeMotionEvent.argtypes = [D, C.c_int, C.c_int, W]
        # Xlib reads authentication using process environment, not the child env.
        old = os.environ.get('XAUTHORITY')
        os.environ['XAUTHORITY'] = env['XAUTHORITY']
        try:
            self.d = x.XOpenDisplay(env['DISPLAY'].encode())
        finally:
            if old is None: os.environ.pop('XAUTHORITY', None)
            else: os.environ['XAUTHORITY'] = old
        if not self.d:
            raise RuntimeError('Cannot connect to the private test display')
        self.root = x.XDefaultRootWindow(self.d)

    def focus(self):
        W = C.c_ulong
        root, parent, children, count = W(), W(), C.POINTER(W)(), C.c_uint()
        self.x.XQueryTree(self.d, self.root, C.byref(root), C.byref(parent), C.byref(children), C.byref(count))
        names = []
        try:
            for i in range(count.value):
                name = C.c_char_p()
                attrs = Attributes()
                if self.x.XFetchName(self.d, children[i], C.byref(name)) and name.value:
                    value = name.value.decode(errors='replace')
                    names.append(value)
                    if 'Minecraft' in value and self.x.XGetWindowAttributes(self.d, children[i], C.byref(attrs)) and attrs.map_state == 2:
                        self.x.XSetInputFocus(self.d, children[i], 2, 0)
                    self.x.XFree(name)
        finally:
            if children: self.x.XFree(children)
        self.x.XFlush(self.d)
        return names

    def key(self, name, held=False):
        code = self.x.XKeysymToKeycode(self.d, self.x.XStringToKeysym(name.encode()))
        if not code: raise RuntimeError('Unknown native key: ' + name)
        self.t.XTestFakeKeyEvent(self.d, code, 1, 0); self.x.XFlush(self.d)
        if not held:
            time.sleep(.08)
            self.release(name)

    def release(self, name):
        code = self.x.XKeysymToKeycode(self.d, self.x.XStringToKeysym(name.encode()))
        self.t.XTestFakeKeyEvent(self.d, code, 0, 0); self.x.XFlush(self.d)

    def click(self, x, y, button=1):
        self.t.XTestFakeMotionEvent(self.d, 0, x, y, 0); self.x.XFlush(self.d)
        time.sleep(.12)
        self.button(button)

    def button(self, button=1):
        self.t.XTestFakeButtonEvent(self.d, button, 1, 0); self.x.XFlush(self.d)
        time.sleep(.1)
        self.t.XTestFakeButtonEvent(self.d, button, 0, 0); self.x.XFlush(self.d)

    def motion(self, dx, dy):
        """Send real relative mouse motion, including grabbed in-game view."""
        self.t.XTestFakeRelativeMotionEvent(self.d, dx, dy, 0)
        self.x.XFlush(self.d)

    def chat(self, text):
        self.key('t'); time.sleep(.4)
        clip = subprocess.Popen(['xclip', '-selection', 'clipboard', '-in', '-quiet'],
                                env=self.env, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            clip.stdin.write(text.encode()); clip.stdin.close(); time.sleep(.3)
            self.key('Control_L', held=True); self.key('v'); self.release('Control_L')
            time.sleep(.4); self.key('Return'); time.sleep(.5)
        finally:
            clip.terminate(); clip.wait(timeout=5)

    def capture(self, path):
        from PIL import Image
        width = self.x.XDisplayWidth(self.d, 0); height = self.x.XDisplayHeight(self.d, 0)
        pointer = self.x.XGetImage(self.d, self.root, 0, 0, width, height, 0xffffffff, 2)
        if not pointer: raise RuntimeError('XGetImage failed')
        try:
            im = pointer.contents
            if im.bits_per_pixel != 32 or im.byte_order != 0:
                raise RuntimeError('Unsupported screenshot pixel format')
            data = C.string_at(im.data, im.bytes_per_line * height)
            Image.frombytes('RGB', (width, height), data, 'raw', 'BGRX', im.bytes_per_line, 1).save(path)
        finally:
            self.x.XDestroyImage(pointer)

    def close(self):
        self.x.XCloseDisplay(self.d)


def run_probe(ws, env, world=False, lock_dependencies=False):
    if world:
        others = [p.name for p in (ws.run / 'saves').glob('*') if p.is_dir() and p.name != 'Pineapple Cloud Probe']
        if others:
            raise RuntimeError('World smoke requires an isolated state containing only the technical demo; other saves are retained: ' + ', '.join(others))
        ws.demo()
    log_path = ws.evidence / 'client.log'
    report = {'success': False, 'worldRequested': world, 'accountLoginTested': False,
              'mode': 'official-neoforge-development-client', 'stateDirectory': str(ws.root)}
    (ws.evidence / 'client-probe.json').write_text(json.dumps({**report, 'status': 'starting'}, ensure_ascii=False, indent=2) + '\n')
    needs_onboarding = 'onboardAccessibility:false' not in (ws.run / 'options.txt').read_text()
    start = time.monotonic()
    with log_path.open('w') as log:
        tasks = ['runClient', *(['--write-verification-metadata', 'sha256'] if lock_dependencies else [])]
        game = subprocess.Popen(ws.gradle_args(tasks), env=env, stdout=log,
                                stderr=subprocess.STDOUT, start_new_session=True)
        ui = None
        try:
            def wait_for(marker, timeout=300):
                deadline = time.monotonic() + timeout
                while time.monotonic() < deadline:
                    if marker in log_path.read_text(errors='replace'):
                        return
                    if game.poll() is not None:
                        raise RuntimeError('Client exited before: ' + marker + '; inspect ' + str(log_path))
                    time.sleep(.5)
                raise RuntimeError('Client timeout waiting for: ' + marker)
            print('Starting real Minecraft client', flush=True)
            wait_for('seconds to start')
            time.sleep(2)
            ui = NativeInput(env)
            report['windows'] = ui.focus()
            if not any('Minecraft' in name for name in report['windows']):
                raise RuntimeError('No real Minecraft window was found')
            if needs_onboarding:
                ui.capture(ws.evidence / 'client-first-run.png')
                ui.click(640, 688)
                time.sleep(2)
                report['firstRunDialogCompleted'] = True
            ui.capture(ws.evidence / 'client-title.png')
            report['titleObservedSeconds'] = round(time.monotonic() - start, 2)
            if world:
                ui.click(640, 264); time.sleep(2)
                ui.capture(ws.evidence / 'client-world-list.png')
                ui.click(610, 135); time.sleep(.7); ui.click(477, 636)
                wait_for('Time from main menu to in-game', timeout=120)
                time.sleep(2)
                ui.chat('/data get storage pineapple_probe:state marker')
                ui.chat('/data get block 10 -59 2 Items')
                time.sleep(1)
                transcript = log_path.read_text(errors='replace')
                if 'cloud-home-20270101' not in transcript or not re.search(r'count: 6, Slot: 0b?, id: "minecraft:apple"', transcript):
                    raise RuntimeError('Technical world marker or drawer inventory did not match')
                ui.capture(ws.evidence / 'client-world.png')
                report['worldOpened'] = True
                report['worldMarkerAndInventoryVerified'] = True
                ui.key('Escape'); time.sleep(1); ui.click(640, 444)
                time.sleep(6)
            ui.click(744, 476)
            game.wait(timeout=40)
            if game.returncode:
                raise RuntimeError('Client did not exit successfully')
            report.update(success=True, exitCode=game.returncode, normalSaveAndExit=world,
                          elapsedSeconds=round(time.monotonic() - start, 2))
            print('Real client smoke passed', flush=True)
        finally:
            if ui: ui.close()
            if game.poll() is None:
                os.killpg(game.pid, signal.SIGTERM)
                try: game.wait(timeout=15)
                except subprocess.TimeoutExpired:
                    os.killpg(game.pid, signal.SIGKILL); game.wait()
            (ws.evidence / 'client-probe.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
