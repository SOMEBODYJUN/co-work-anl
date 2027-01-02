"""Keep X11 input in the play process. Other invocations exchange local JSON only."""
import contextlib
import fcntl
import json
import math
import os
from pathlib import Path
import re
import secrets
import signal
import subprocess
import tempfile
import time

from client_probe import NativeInput


def _open_private(path, flags):
    return os.open(path, flags | os.O_NOFOLLOW, 0o600)


def _control(ws):
    path = ws.root / 'control'
    if path.is_symlink() or ws.evidence.resolve() != ws.root / 'evidence':
        raise RuntimeError('Session paths must stay inside the workstation')
    return path


def _execute(ui, evidence, req):
    action = req['action']
    if action == 'capture':
        name = req['name']
        if not isinstance(name, str) or Path(name).name != name or '\\' in name or not name.endswith('.png'):
            raise ValueError('Use a plain PNG filename')
        path = evidence / name
        with tempfile.TemporaryDirectory(dir=evidence) as tmp:
            image = Path(tmp) / 'frame.png'
            ui.capture(image)
            image.replace(path)
        return {'path': str(path)}
    if action == 'focus':
        return {'windows': ui.focus()}
    if action in ('click', 'button'):
        button = req.get('button', 1)
        if type(button) is not int or button not in (1, 2, 3):
            raise ValueError('Mouse button must be 1 (left), 2 (middle), or 3 (right)')
        if action == 'button':
            modifiers = req.get('modifiers', [])
            if not isinstance(modifiers, list) or any(k not in ('Shift_L', 'Control_L', 'Alt_L') for k in modifiers):
                raise ValueError('Use Shift_L, Control_L or Alt_L modifiers')
            for key in modifiers:
                ui.key(key, held=True)
            try:
                if modifiers:
                    # Give the client a movement tick to replicate sneaking
                    # before the use-item packet, including slow software GL.
                    time.sleep(0.35)
                ui.button(button)
            finally:
                for key in reversed(modifiers):
                    ui.release(key)
        else:
            x, y = req['x'], req['y']
            if type(x) is not int or type(y) is not int or not (0 <= x < 1280 and 0 <= y < 720):
                raise ValueError('Click must be inside the 1280x720 screen')
            ui.click(x, y, button)
    elif action == 'chord':
        keys = req.get('keys')
        if (not isinstance(keys, list) or not 1 <= len(keys) <= 4
                or any(not isinstance(k, str) or not re.fullmatch('[A-Za-z0-9_]{1,32}', k) for k in keys)
                or len(set(keys)) != len(keys)):
            raise ValueError('Use one to four distinct native key names')
        held = []
        try:
            for key in keys:
                ui.key(key, held=True)
                held.append(key)
                time.sleep(.04)
            time.sleep(.2)
        finally:
            for key in reversed(held):
                ui.release(key)
        return {'releasedKeys': held}
    elif action == 'gesture':
        keys = req.get('keys', [])
        if (not isinstance(keys, list) or len(keys) > 6 or len(set(keys)) != len(keys)
                or any(k not in ('w', 'a', 's', 'd', 'space', 'Shift_L', 'Control_L') for k in keys)):
            raise ValueError('Use up to six distinct movement keys')
        seconds = float(req.get('seconds', .2))
        if not math.isfinite(seconds) or not 0.02 <= seconds <= 5:
            raise ValueError('Gesture duration must be between .02 and 5 seconds')
        dx, dy = req.get('dx', 0), req.get('dy', 0)
        if any(type(n) is not int or abs(n) > 1200 for n in (dx, dy)):
            raise ValueError('Relative mouse deltas must be integers in -1200..1200')
        held = []
        try:
            for key in keys:
                ui.key(key, held=True)
                held.append(key)
            steps = max(1, min(50, round(seconds / .05)))
            moved_x = moved_y = 0
            for i in range(1, steps + 1):
                x, y = round(dx * i / steps), round(dy * i / steps)
                ui.motion(x - moved_x, y - moved_y)
                moved_x, moved_y = x, y
                time.sleep(seconds / steps)
        finally:
            for key in reversed(held):
                ui.release(key)
        return {'releasedKeys': held, 'relativeMotion': [dx, dy], 'seconds': seconds}
    elif action in ('wait', 'key'):
        seconds = float(req.get('seconds', 0.08))
        if not math.isfinite(seconds) or not 0 <= seconds <= 20:
            raise ValueError('Duration must be between 0 and 20 seconds')
        if action == 'key':
            ui.key(req['key'], held=True)
        try:
            time.sleep(seconds)
        finally:
            if action == 'key':
                ui.release(req['key'])
    elif action == 'chat':
        ui.chat(req['text'])
    elif action == 'stop':
        return {'forcedStop': True, 'saveVerified': False}
    else:
        raise ValueError('Unknown interactive action')
    return {}


def _terminate(game):
    if game and game.poll() is None:
        with contextlib.suppress(ProcessLookupError):
            os.killpg(game.pid, signal.SIGTERM)
        try:
            game.wait(timeout=12)
        except subprocess.TimeoutExpired:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(game.pid, signal.SIGKILL)
            game.wait()


def run_interactive(ws, env, mix=None):
    control = _control(ws)
    control.mkdir(mode=0o700, exist_ok=True)
    session = secrets.token_hex(16)
    queue = control / (session + '.jsonl')
    status = {'state': 'starting', 'sessionId': session, 'queueFile': queue.name, 'results': {}}

    def publish():
        pending = control / (session + '.tmp')
        with open(pending, 'w', opener=_open_private) as stream:
            json.dump(status, stream, ensure_ascii=False)
            stream.write('\n')
        pending.replace(control / 'status.json')

    with open(control / 'play.lock', 'a', opener=_open_private) as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise RuntimeError('Another play session owns this workstation') from exc
        game = ui = None
        try:
            from audio_capture import mix_session
            with (open(queue, 'x+b', opener=_open_private) as reader,
                  open(ws.evidence / 'play.log', 'w', opener=_open_private) as log,
                  mix_session(ws, env, mix) as game_env):
                publish()
                game = subprocess.Popen(ws.gradle_args(['runClient']), env=game_env, stdout=log,
                                        stderr=subprocess.STDOUT, start_new_session=True)
                ui = NativeInput(env)
                status['state'] = 'running'
                publish()
                print('Interactive control ready:', control / 'status.json', flush=True)
                while game.poll() is None:
                    fcntl.flock(reader, fcntl.LOCK_SH)
                    try:
                        line = reader.readline()
                    finally:
                        fcntl.flock(reader, fcntl.LOCK_UN)
                    if not line:
                        time.sleep(.1)
                        continue
                    request = json.loads(line)
                    if request.get('sessionId') != session:
                        continue
                    cid = request['commandId']
                    result = {'commandId': cid, 'sessionId': session, 'action': request['action']}
                    try:
                        if time.time() >= request['deadline']:
                            raise RuntimeError('Command expired before execution')
                        result.update(_execute(ui, ws.evidence, request), ok=True)
                    except Exception as exc:
                        result.update(ok=False, error=str(exc))
                    status['results'][cid] = status['last'] = result
                    if result.get('forcedStop'):
                        return 0  # Publish the acknowledgement only after shutdown.
                    publish()
                return game.returncode
        finally:
            try:
                if ui:
                    ui.close()
            finally:
                try:
                    _terminate(game)
                finally:
                    status.update(state='finished', exitCode=game.returncode if game else None)
                    publish()


def send_command(ws, request: dict, timeout=30):
    if not isinstance(request, dict) or not isinstance(request.get('action'), str):
        raise RuntimeError('Expected a JSON object with an action')
    control = _control(ws)
    path = control / 'status.json'
    if not path.is_file() or path.is_symlink():
        raise RuntimeError('No interactive session. Start play first.')
    status = json.loads(path.read_text())
    session = status['sessionId']
    if (status['state'] != 'running' or request.get('sessionId', session) != session
            or not re.fullmatch('[0-9a-f]{32}', session) or status['queueFile'] != session + '.jsonl'):
        raise RuntimeError('The requested interactive session is not running')
    cid = secrets.token_hex(16)
    item = dict(request, sessionId=session, commandId=cid, deadline=time.time() + timeout)
    payload = (json.dumps(item) + '\n').encode()
    if len(payload) > 8192:
        raise RuntimeError('Interactive command is too long')
    fd = os.open(control / status['queueFile'], os.O_WRONLY | os.O_APPEND | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        if os.write(fd, payload) != len(payload):
            raise RuntimeError('Incomplete command write')
    finally:
        os.close(fd)
    while time.time() < item['deadline']:
        status = json.loads(path.read_text())
        if status['sessionId'] != session:
            raise RuntimeError('The interactive session changed')
        if cid in status['results']:
            return status['results'][cid]
        if status['state'] == 'finished':
            raise RuntimeError('Client exited before acknowledging this command')
        time.sleep(.1)
    raise RuntimeError(f'Command {cid} timed out. Inspect status.json before retrying.')
