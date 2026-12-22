#!/usr/bin/python3
"""Keep ChatGPT's main window inside its own Openbox desktop."""
import os
from pathlib import Path
import select
import sys

from Xlib import X, Xutil, display, error, protocol


def owned(pid, app):
    # app.pid is written by the session immediately before exec. The package
    # may launch Electron as a child, as in desktop-session.sh's readiness test.
    for _ in range(16):
        if pid <= 1:
            return False
        process = Path(f'/proc/{pid}')
        try:
            if process.stat().st_uid != os.getuid():
                return False
            if pid == app:
                return True
            pid = int(process.joinpath('stat').read_bytes().rsplit(b') ', 1)[1].split()[1])
        except (OSError, IndexError, ValueError):
            return False
    return False


def fit_hints(window, hints, width, height):
    # A fixed-size sign-in window can be both wider AND shorter than the
    # display. Openbox honours both limits even after a RandR screen change.
    if not hints:
        return False
    values = dict(hints._data)
    for flag, prefix, adjust in ((Xutil.PMinSize, 'min', min), (Xutil.PMaxSize, 'max', max),
                                 (Xutil.PBaseSize, 'base', min)):
        if hints.flags & flag:
            for axis, size in (('width', width), ('height', height)):
                key = f'{prefix}_{axis}'
                values[key] = adjust(values[key], size)
    if values == hints._data:
        return False
    window.set_wm_normal_hints(**values)
    return True


class Desktop:
    def __init__(self, connection, owner):
        self.connection = connection
        self.owner = owner
        self.root = connection.screen().root
        self.atoms = {name: connection.intern_atom(name) for name in (
            '_NET_CLIENT_LIST', '_NET_WM_PID', '_NET_WM_WINDOW_TYPE', '_NET_WM_WINDOW_TYPE_NORMAL',
            '_NET_WM_STATE', '_NET_WM_STATE_MAXIMIZED_VERT', '_NET_WM_STATE_MAXIMIZED_HORZ',
            '_NET_WM_STATE_FULLSCREEN', '_NET_WM_STATE_MODAL', '_NET_WM_STATE_SKIP_TASKBAR',
            'WM_NORMAL_HINTS',
        )}
        self.root.change_attributes(event_mask=X.StructureNotifyMask | X.PropertyChangeMask)

    def values(self, window, name):
        prop = window.get_full_property(self.atoms[name], X.AnyPropertyType)
        return list(prop.value) if prop else []

    def fit(self, window, screen):
        # File choosers, transient prompts, other clients and popups must
        # keep their own positioning, even if they temporarily have focus.
        pids = self.values(window, '_NET_WM_PID')
        if len(pids) != 1 or not owned(pids[0], self.owner) or window.get_wm_transient_for():
            return
        kinds = self.values(window, '_NET_WM_WINDOW_TYPE')
        if kinds and kinds[0] != self.atoms['_NET_WM_WINDOW_TYPE_NORMAL']:
            return
        # Openbox can list a client before mapping or maximizing it. Listen
        # before reading either state so no transition falls between the two.
        window.change_attributes(event_mask=X.StructureNotifyMask | X.PropertyChangeMask)
        state = self.values(window, '_NET_WM_STATE')
        if any(self.atoms[key] in state for key in (
                '_NET_WM_STATE_MODAL', '_NET_WM_STATE_SKIP_TASKBAR', '_NET_WM_STATE_FULLSCREEN')):
            return
        if window.get_attributes().map_state != X.IsViewable:
            return
        vertical = self.atoms['_NET_WM_STATE_MAXIMIZED_VERT']
        horizontal = self.atoms['_NET_WM_STATE_MAXIMIZED_HORZ']
        maximized = vertical in state and horizontal in state
        hints = window.get_wm_normal_hints()
        # A fixed-size login window cannot be maximized until both limits
        # have been relaxed. Leave ordinary non-maximized windows alone.
        if not maximized and not (hints and hints.flags & Xutil.PMaxSize and hints.flags & Xutil.PMinSize
                                  and hints.min_width == hints.max_width and hints.min_height == hints.max_height):
            return
        if not fit_hints(window, hints, screen.width, screen.height):
            return
        if not maximized:
            self.root.send_event(protocol.event.ClientMessage(
                window=window, client_type=self.atoms['_NET_WM_STATE'],
                data=(32, [1, vertical, horizontal, 2, 0])),
                event_mask=X.SubstructureRedirectMask | X.SubstructureNotifyMask)
        window.configure(x=0, y=0, width=screen.width, height=screen.height)

    def refresh(self):
        screen = self.root.get_geometry()
        for wid in self.values(self.root, '_NET_CLIENT_LIST'):
            try:
                self.fit(self.connection.create_resource_object('window', wid), screen)
            except error.BadWindow:
                # A login/window transition can destroy a listed window.
                continue
        self.connection.flush()

    def run(self, relay):
        self.refresh()
        while True:
            if not self.connection.pending_events():
                ready, _, _ = select.select([self.connection.fileno(), relay], [], [])
                if relay in ready:
                    return
                if not self.connection.pending_events():
                    continue
            event = self.connection.next_event()
            # Ignore client ConfigureNotify so our own resize cannot loop.
            # Hint writes are idempotent. Electron may replace them on DPI changes.
            if ((event.type == X.ConfigureNotify and event.window == self.root)
                    or event.type == X.MapNotify
                    or (event.type == X.PropertyNotify and event.atom in (
                        self.atoms['_NET_CLIENT_LIST'], self.atoms['WM_NORMAL_HINTS'],
                        self.atoms['_NET_WM_STATE']))):
                self.refresh()


if __name__ == '__main__':
    # The parent shell execs socat in place. Its pidfd becomes readable
    # on EOF, an SSH disconnect or a failed exec, even with a quiet X server.
    parent = int(sys.argv[1])
    if os.getppid() == parent:
        with os.fdopen(os.pidfd_open(parent), 'rb', buffering=0) as relay:
            if os.getppid() == parent:
                try:
                    Desktop(display.Display(), int(Path('/run/cage-desktop/app.pid').read_text())).run(relay)
                except error.ConnectionClosedError:
                    pass
