from pathlib import Path
import ctypes as C
import ctypes.util
import os, subprocess, time, json, traceback
from PIL import Image

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / 'evidence'
QUEUE = ROOT / 'prism6-commands.jsonl'
STATUS = ROOT / 'prism6-status.json'
X = C.CDLL(ctypes.util.find_library('X11'))
T = C.CDLL(ctypes.util.find_library('Xtst'))
Display = C.c_void_p
Window = C.c_ulong
X.XOpenDisplay.argtypes = [C.c_char_p]
X.XOpenDisplay.restype = Display
X.XDefaultRootWindow.argtypes = [Display]
X.XDefaultRootWindow.restype = Window
X.XDisplayWidth.argtypes = [Display, C.c_int]
X.XDisplayHeight.argtypes = [Display, C.c_int]
X.XStringToKeysym.argtypes = [C.c_char_p]
X.XStringToKeysym.restype = C.c_ulong
X.XKeysymToKeycode.argtypes = [Display, C.c_ulong]
X.XKeysymToKeycode.restype = C.c_uint
X.XFlush.argtypes = [Display]
X.XSetInputFocus.argtypes = [Display, Window, C.c_int, C.c_ulong]
X.XQueryTree.argtypes = [Display, Window, C.POINTER(Window), C.POINTER(Window), C.POINTER(C.POINTER(Window)), C.POINTER(C.c_uint)]
X.XFetchName.argtypes = [Display, Window, C.POINTER(C.c_char_p)]
X.XFree.argtypes = [C.c_void_p]
T.XTestFakeKeyEvent.argtypes = [Display, C.c_uint, C.c_int, C.c_ulong]
T.XTestFakeButtonEvent.argtypes = [Display, C.c_uint, C.c_int, C.c_ulong]
T.XTestFakeMotionEvent.argtypes = [Display, C.c_int, C.c_int, C.c_int, C.c_ulong]

class XImage(C.Structure):
    _fields_ = [('width', C.c_int), ('height', C.c_int), ('xoffset', C.c_int),
                ('format', C.c_int), ('data', C.c_void_p), ('byte_order', C.c_int),
                ('bitmap_unit', C.c_int), ('bitmap_bit_order', C.c_int),
                ('bitmap_pad', C.c_int), ('depth', C.c_int),
                ('bytes_per_line', C.c_int), ('bits_per_pixel', C.c_int)]

X.XGetImage.argtypes = [Display, Window, C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_ulong, C.c_int]
X.XGetImage.restype = C.POINTER(XImage)
X.XDestroyImage.argtypes = [C.POINTER(XImage)]
display = X.XOpenDisplay(os.environ['DISPLAY'].encode())
if not display:
    raise SystemExit('Cannot connect to configured test display')
root = X.XDefaultRootWindow(display)
width, height = X.XDisplayWidth(display, 0), X.XDisplayHeight(display, 0)

def key(name, down=True):
    code = X.XKeysymToKeycode(display, X.XStringToKeysym(name.encode()))
    if not code:
        raise ValueError('Unknown key: ' + name)
    T.XTestFakeKeyEvent(display, code, int(down), 0)
    X.XFlush(display)

def tap(name, seconds=0.09):
    key(name)
    time.sleep(seconds)
    key(name, False)

def click(x, y, button=1):
    T.XTestFakeMotionEvent(display, 0, x, y, 0)
    X.XFlush(display)
    time.sleep(.12)
    T.XTestFakeButtonEvent(display, button, 1, 0)
    X.XFlush(display)
    time.sleep(.09)
    T.XTestFakeButtonEvent(display, button, 0, 0)
    X.XFlush(display)

def focus():
    rr, parent, children, count = Window(), Window(), C.POINTER(Window)(), C.c_uint()
    X.XQueryTree(display, root, C.byref(rr), C.byref(parent), C.byref(children), C.byref(count))
    names = []
    for i in range(count.value):
        value = C.c_char_p()
        if X.XFetchName(display, children[i], C.byref(value)) and value.value:
            name = value.value.decode(errors='replace')
            names.append(name)
            if 'Prism' in name:
                X.XSetInputFocus(display, children[i], 2, 0)
            X.XFree(value)
    if children:
        X.XFree(children)
    X.XFlush(display)
    return names

def paste(text):
    clip = subprocess.Popen([str(ROOT / 'tools/sysroot/usr/bin/xclip'), '-selection', 'clipboard', '-in', '-quiet'], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        clip.stdin.write(text.encode())
        clip.stdin.close()
        time.sleep(.25)
        key('Control_L')
        tap('v')
        key('Control_L', False)
        time.sleep(.35)
    finally:
        clip.terminate()
        clip.wait(timeout=4)

def capture(name):
    if Path(name).name != name or not name.endswith('.png'):
        raise ValueError('Screenshot name must be a local PNG filename')
    pointer = X.XGetImage(display, root, 0, 0, width, height, 0xffffffff, 2)
    if not pointer:
        raise RuntimeError('XGetImage returned no image')
    try:
        image = pointer.contents
        if image.bits_per_pixel != 32 or image.byte_order != 0:
            raise RuntimeError('Unsupported display pixel format')
        data = C.string_at(image.data, image.bytes_per_line * height)
        Image.frombytes('RGB', (width, height), data, 'raw', 'BGRX', image.bytes_per_line, 1).save(EVIDENCE / name)
    finally:
        X.XDestroyImage(pointer)

QUEUE.write_text('')
log = (EVIDENCE / 'prism6-client.log').open('w')
# Prism has its own documented proxy settings; read the current tool-call proxy.
import urllib.parse, configparser
proxy = urllib.parse.urlsplit(os.environ.get('HTTPS_PROXY', ''))
config = ROOT / 'prism-instance2/prismlauncher.cfg'
config.parent.mkdir(exist_ok=True)
cfg = configparser.ConfigParser(interpolation=None)
cfg.optionxform = str
cfg.read(config)
if not cfg.has_section('General'):
    cfg.add_section('General')
if proxy.hostname:
    cfg['General']['ProxyType'] = 'HTTP'
    cfg['General']['ProxyAddr'] = proxy.hostname
    cfg['General']['ProxyPort'] = str(proxy.port or 80)
cfg['General']['DownloadGameFilesDuringInstanceCreation'] = 'false'
with config.open('w') as f: cfg.write(f)
os.environ['SSL_CERT_FILE'] = '/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem'
os.environ['OPENSSL_CONF'] = str(ROOT / 'qt-openssl.cnf')
os.environ['LD_PRELOAD'] = str(ROOT / 'qt-trust.so')
bundle = ROOT / 'tools/prism/shared'
libdirs = sorted({str(p.parent) for p in (bundle / 'lib').rglob('*.so*') if p.is_file()})
os.environ['LD_LIBRARY_PATH'] = ':'.join(libdirs)
os.environ['QT_PLUGIN_PATH'] = str(next((bundle / 'lib').rglob('plugins/platforms/libqxcb.so')).parents[1])
game = subprocess.Popen([str(bundle / 'lib/ld-linux-x86-64.so.2'), '--library-path', ':'.join(libdirs), str(bundle / 'bin/prismlauncher'), '--dir', str(ROOT / 'prism-instance2'), '--import', str(ROOT / 'pineapple-cloud-probe.mrpack')], cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
start = time.monotonic()
index = 0
results = []
STATUS.write_text(json.dumps({'state': 'starting', 'commandIndex': 0, 'size': [width, height]}))
print('Native client launched; input queue ready.', flush=True)
try:
    while time.monotonic() - start < 1800 and game.poll() is None:
        commands = QUEUE.read_text().splitlines()
        while index < len(commands):
            command = json.loads(commands[index])
            action = command['action']
            row = {'index': index, 'command': command, 'elapsedSeconds': round(time.monotonic() - start, 2)}
            try:
                if action == 'capture':
                    capture(command['name'])
                elif action == 'stop':
                    game.terminate()
                elif action == 'chord':
                    key(command['modifier'])
                    tap(command['key'])
                    key(command['modifier'], False)
                elif action == 'focus':
                    row['windows'] = focus()
                elif action == 'click':
                    click(command['x'], command['y'], command.get('button', 1))
                elif action == 'key':
                    tap(command['key'], command.get('seconds', .09))
                elif action == 'paste':
                    paste(command['text'])
                elif action == 'chat':
                    tap('t')
                    time.sleep(.25)
                    paste(command['text'])
                    tap('Return')
                elif action == 'wait':
                    time.sleep(min(command['seconds'], 45))
                else:
                    raise ValueError('Unknown test action ' + action)
                row['ok'] = True
            except Exception:
                row['ok'] = False
                row['error'] = traceback.format_exc()
            results.append(row)
            index += 1
            STATUS.write_text(json.dumps({'state': 'running', 'commandIndex': index, 'last': row}, ensure_ascii=False))
            (EVIDENCE / 'prism6-native-input.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
        time.sleep(.2)
finally:
    if game.poll() is None:
        game.terminate()
        game.wait(timeout=15)
    STATUS.write_text(json.dumps({'state': 'finished', 'exitCode': game.returncode, 'commandIndex': index, 'elapsedSeconds': round(time.monotonic() - start, 2)}))
    log.close()
raise SystemExit(game.returncode)
