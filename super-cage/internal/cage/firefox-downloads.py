"""Ask in the Firefox guest window before sending one file to the host."""
import ctypes as C
import fcntl
import json
import os
from pathlib import Path
import re
import signal
import stat
import sys
import time


def choose(names):
    # Debian's Firefox requires GTK3 but not Python's optional GI bindings.
    gtk = C.CDLL('libgtk-3.so.0')
    ptr, string, number = C.c_void_p, C.c_char_p, C.c_int

    def call(name, result, *args):
        fn = getattr(gtk, 'gtk_' + name)
        fn.restype, fn.argtypes = result, args
        return fn

    if not call('init_check', number, ptr, ptr)(None, None):
        raise OSError('display unavailable')
    dialog = call('dialog_new', ptr)()
    try:
        call('window_set_title', None, ptr, string)(dialog, '取回 Firefox 下载'.encode())
        call('window_set_keep_above', None, ptr, number)(dialog, 1)
        call('window_set_position', None, ptr, number)(dialog, 1)
        box = call('dialog_get_content_area', ptr, ptr)(dialog)
        call('container_set_border_width', None, ptr, number)(box, 12)
        call('box_set_spacing', None, ptr, number)(box, 8)
        add = call('container_add', None, ptr, ptr)
        add(box, call('label_new', ptr, string)('选择要复制到本机的文件'.encode()))
        combo = call('combo_box_text_new', ptr)()
        append = call('combo_box_text_append_text', None, ptr, string)
        for name in names:
            # Distinct exports often differ only in the middle of their names.
            label = '\n'.join(name[i:i + 30] for i in range(0, len(name), 30))
            append(combo, label.encode())
        call('combo_box_set_active', None, ptr, number)(combo, 0)
        add(box, combo)
        button = call('dialog_add_button', ptr, ptr, string, number)
        button(dialog, '取消'.encode(), -6)
        button(dialog, '复制到本机'.encode(), -3)
        call('widget_show_all', None, ptr)(dialog)
        call('window_present', None, ptr)(dialog)
        if call('dialog_run', number, ptr)(dialog) == -3:
            index = call('combo_box_get_active', number, ptr)(combo)
            if 0 <= index < len(names):
                return names[index]
    finally:
        call('widget_destroy', None, ptr)(dialog)


def identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def candidates(directory):
    result = {}
    entries = set(os.listdir(directory))
    for name in entries:
        if (name.startswith('.') or name.lower().endswith(('.part', '.crdownload', '.tmp'))
                or name + '.part' in entries
                or re.search(r'[/\\:\x00-\x1f\u202a-\u202e\u2066-\u2069\ud800-\udfff]', name)):
            continue
        try:
            info = os.stat(name, dir_fd=directory, follow_symlinks=False)
        except OSError:
            continue
        # Firefox reserves an empty final name until it renames the .part.
        if (stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
                and info.st_nlink == 1 and info.st_size > 0):
            result[name] = identity(info)
    return result


def serve(folder, output, picker=choose):
    try:
        directory = os.open(folder, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY)
    except FileNotFoundError:
        output.write(b'{"empty":true}\n')
        return
    try:
        files = candidates(directory)
        if not files:
            output.write(b'{"empty":true}\n')
            return
        # No filenames, URLs or browsing history are sent for listing.
        name = picker(sorted(files, key=lambda n: files[n][3], reverse=True))
        if not name:
            output.write(b'{"canceled":true}\n')
            return
        expected = files[name]
        fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=directory)
        with os.fdopen(fd, 'rb') as source:
            time.sleep(.25)
            if identity(os.fstat(fd)) != expected:
                raise ValueError('download changed')
            remaining = expected[2]
            output.write(json.dumps({'name': name, 'size': remaining}).encode() + b'\n')
            while remaining:
                chunk = source.read(min(remaining, 1024 * 1024))
                if not chunk:
                    raise ValueError('download truncated')
                output.write(chunk)
                remaining -= len(chunk)
            if (identity(os.fstat(fd)) != expected or
                    identity(os.stat(name, dir_fd=directory, follow_symlinks=False)) != expected):
                raise ValueError('download changed')
    finally:
        os.close(directory)


if __name__ == '__main__':
    try:
        runtime = Path('/run/cage-firefox')
        os.environ.update(DISPLAY=':79', XAUTHORITY=str(runtime / 'Xauthority'),
                          GSETTINGS_BACKEND='memory', XDG_RUNTIME_DIR=str(runtime))
        with (runtime / 'download-picker.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)

            def select(names):
                signal.alarm(180)
                try:
                    return choose(names)
                finally:
                    signal.alarm(0)
            serve(Path.home() / 'Downloads', sys.stdout.buffer, select)
    except (OSError, ValueError):
        sys.exit(1)
