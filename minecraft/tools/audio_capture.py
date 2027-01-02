"""Opt in to a private OpenAL mix. Neither this tool nor the client fetches music.

Use workstation.py play --mix NAME. The normal play session owns play.lock for
the full lifetime of mix_session. Assets and the default null driver stay as-is.
"""
from __future__ import annotations

import argparse
import array
import contextlib
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile
import wave

DEFAULT_STATE = Path(__file__).resolve().parents[2] / '.state/minecraft-workstation'
FORMAT = (2, 2, 48000)   # stereo PCM16, frames per second
VOLUMES = {'soundCategory_master': '0.8', 'soundCategory_music': '0.0',
           'soundCategory_records': '0.0', 'showSubtitles': 'true'}


def _output(state, name):
    if not re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}', name):
        raise RuntimeError('Use letters, digits, hyphens or underscores for a mix name')
    evidence = state / 'evidence'
    if evidence.resolve() != evidence:
        raise RuntimeError('The evidence directory must stay inside the workstation')
    return evidence / ('mix-' + name + '.wav')


def _atomic(path, data):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.mix-')
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def _profile(source):
    lines = [s for s in source.decode('utf-8').splitlines() if s.partition(':')[0] not in VOLUMES]
    return ('\n'.join(lines + [k + ':' + v for k, v in VOLUMES.items()]) + '\n').encode()


def _read_format(wav):
    actual = (wav.getnchannels(), wav.getsampwidth(), wav.getframerate())
    if actual != FORMAT:
        raise ValueError(f'Expected stereo 16-bit 48 kHz, got {actual}')
    if not wav.getnframes():
        raise ValueError('Empty or unfinalized OpenAL recording')


def inspect(path):
    """Measure the client output, never infer a particular sound or its quality."""
    rate = FORMAT[2]
    windows = []
    clips = 0
    with wave.open(str(path), 'rb') as wav:
        _read_format(wav)
        total = wav.getnframes()
        position = 0
        while position < total:
            count = min(total - position, rate // 20)  # timestamp resolution, not a quality threshold
            pcm = array.array('h', wav.readframes(count))
            if len(pcm) != count * 2:
                raise ValueError('Truncated or still open OpenAL recording')
            if sys.byteorder != 'little':
                pcm.byteswap()
            if any(pcm):
                if not windows or windows[-1]['end'] != position / rate:
                    windows.append({'start': position / rate, 'peak': 0, 'energy': [0, 0]})
                span = windows[-1]
                span['end'] = (position + count) / rate
                span['peak'] = max(span['peak'], max(pcm), -min(pcm))
                clips += pcm.count(-32768) + pcm.count(32767)
                for side in (0, 1):
                    span['energy'][side] += sum(v * v for v in pcm[side::2])
            position += count
    for span in windows:
        frames = round((span['end'] - span['start']) * rate)
        span['rmsLR'] = [round(math.sqrt(e / frames), 2) for e in span.pop('energy')]
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    return {'file': path.name, 'sha256': digest, 'sampleRate': rate, 'frames': total,
            'seconds': total / rate, 'fullScaleSamples': clips, 'nonzeroWindows': windows,
            'scope': 'PCM output only. Match timing, subtitles and gameplay before attributing a cue.'}


def channel_counts(log):
    counts = {'waveStarts': 0, 'poolExhausted': 0, 'handleFailures': 0}
    with log.open(errors='replace') as stream:
        for line in stream:
            counts['waveStarts'] += 'OpenAL initialized on device Wave File Writer' in line
            counts['poolExhausted'] += 'Maximum sound pool size ' in line
            counts['handleFailures'] += 'Failed to create new sound handle' in line
    return counts


def report(path, log=None):
    try:
        result = inspect(path)
    except (OSError, EOFError, ValueError, wave.Error) as exc:
        result = {'file': path.name, 'error': str(exc) or type(exc).__name__}
    if log is not None and log.is_file():
        # play.log is reused on the next launch. Bind counts to this mix now.
        result['channels'] = channel_counts(log)
    _atomic(path.with_suffix('.json'), (json.dumps(result, indent=2) + '\n').encode())
    return result


def _options(state):
    options = state / 'run/options.txt'
    if options.resolve() != options or not options.is_file():
        raise RuntimeError('Bootstrap a local workstation with a regular options.txt first')
    return options, state / 'control/pre-mix-options.txt'


def recover(state):
    """After a terminated launcher, restore only while no play session owns the profile."""
    options, saved = _options(state)
    with (state / 'control/play.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if saved.is_symlink() or not saved.is_file():
            raise RuntimeError('No interrupted mix profile to restore')
        os.replace(saved, options)


@contextlib.contextmanager
def mix_session(ws, env, mix=None):
    saved = ws.root / 'control/pre-mix-options.txt'
    if saved.exists():
        raise RuntimeError('Interrupted mix. Close the client and run minecraft/tools/audio_capture.py recover')
    if mix is None:
        yield env
        return
    path = _output(ws.root, mix)
    if path.exists() or path.is_symlink() or path.with_suffix('.json').exists():
        raise RuntimeError('Existing mix retained. Use a new --mix name.')
    options, saved = _options(ws.root)
    before = options.read_bytes()
    # OpenAL Soft's bundled wave driver writes WAVE_FORMAT_EXTENSIBLE PCM.
    # Set env *after* virtual_display(), which otherwise forces the null driver.
    conf = ws.root / 'control/mix.conf'
    _atomic(conf, ('[general]\nchannels=stereo\nsample-type=int16\nfrequency=48000\n'
                   f'dither=false\n[wave]\nfile={path}\n').encode())
    _atomic(saved, before)
    try:
        _atomic(options, _profile(before))
        yield dict(env, ALSOFT_DRIVERS='wave', ALSOFT_CONF=str(conf))
    finally:
        os.replace(saved, options)
        conf.unlink(missing_ok=True)
        result = report(path, path.parent / 'play.log')
        summary = result.get('error') or f"{len(result['nonzeroWindows'])} nonzero window(s)"
        print('Private OpenAL mix:', path.with_suffix('.json'), summary, flush=True)
        if counts := result.get('channels'):
            if counts['poolExhausted'] or counts['handleFailures'] or counts['waveStarts'] != 1:
                print('Check for missing audio or a restarted device:', counts, flush=True)


def clip(path, start, end):
    """Extract a short private listening excerpt, preserving stereo and sample levels."""
    with wave.open(str(path), 'rb') as source:
        _read_format(source)
        rate = source.getframerate()
        a, b = round(start * rate), round(end * rate)
        if not 0 <= a < b <= source.getnframes():
            raise ValueError('Select an interval inside the recorded file, in seconds')
        dest = path.with_name(f'{path.stem}-{a}-{b}.wav')
        source.setpos(a)
        with dest.open('xb') as file, wave.open(file, 'wb') as out:
            out.setparams(source.getparams())
            while a < b:
                size = min(b - a, rate)
                buf = source.readframes(size)
                if len(buf) != 4 * size:
                    raise ValueError('Truncated OpenAL recording')
                out.writeframesraw(buf)
                a += size
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state-dir', type=Path, default=DEFAULT_STATE)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('recover')
    for action in ('report', 'mark', 'clip'):
        item = sub.add_parser(action)
        item.add_argument('name')
        if action == 'clip':
            item.add_argument('start', type=float)
            item.add_argument('end', type=float)
    args = parser.parse_args()
    state = args.state_dir.resolve()
    if args.command == 'recover':
        recover(state)
        return
    path = _output(state, args.name)
    if args.command == 'report':
        result = inspect(path)
        saved = path.with_suffix('.json')
        if saved.is_file():
            previous = json.loads(saved.read_bytes())
            if previous.get('sha256') == result['sha256'] and 'channels' in previous:
                result['channels'] = previous['channels']
        print(json.dumps(result, indent=2))
    elif args.command == 'mark':
        # LWJGL OpenAL 3.3.3 writes a 68-byte extensible header. Buffered disk
        # output only gives an approximate position, not wall time or a game tick.
        print(json.dumps({'approxSeconds': max(0, path.stat().st_size - 68) / (4 * FORMAT[2])}))
    else:
        print(clip(path, args.start, args.end))


if __name__ == '__main__':
    try:
        main()
    except (OSError, EOFError, RuntimeError, ValueError, wave.Error) as exc:
        sys.exit('Mix: ' + (str(exc) or type(exc).__name__))
