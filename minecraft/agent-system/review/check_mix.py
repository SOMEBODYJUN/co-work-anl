"""Probe the exact Linux OpenAL backend from the locked LWJGL cache, no game required."""
from __future__ import annotations

from array import array
import argparse
import ctypes as C
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import xml.etree.ElementTree as ET
import zipfile

MC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(MC / 'tools'))
import audio_capture as mix


def locked_library(cache, temp):
    metadata = ET.parse(MC / 'mod/gradle/verification-metadata.xml')
    entry = metadata.find(".//{*}component[@name='lwjgl-openal']/{*}artifact[@name='lwjgl-openal-3.3.3-natives-linux.jar']")
    name = entry.attrib['name']
    digest = entry.find('{*}sha256').attrib['value']
    for source in cache.rglob(name):
        if hashlib.sha256(source.read_bytes()).hexdigest() == digest:
            with zipfile.ZipFile(source) as jar:
                lib = temp / 'libopenal.so'
                lib.write_bytes(jar.read('linux/x64/org/lwjgl/openal/libopenal.so'))
                return lib, digest
    raise RuntimeError('Run a locked client first to prepare the OpenAL natives cache')


def pulse(path):
    """Send a single short nonmusical impulse into the real software mixer."""
    import time
    lib = C.CDLL(str(path))
    lib.alcOpenDevice.restype = lib.alcCreateContext.restype = C.c_void_p
    device = C.c_void_p(lib.alcOpenDevice(None))
    if not device.value:
        raise RuntimeError('Wave backend unavailable')
    try:
        context = C.c_void_p(lib.alcCreateContext(device, None))
        if not context.value:
            raise RuntimeError('OpenAL context unavailable')
        try:
            if not lib.alcMakeContextCurrent(context):
                raise RuntimeError('OpenAL rejected context')
            buffer = C.c_uint()
            source = C.c_uint()
            lib.alGenBuffers(1, C.byref(buffer))
            lib.alGenSources(1, C.byref(source))
            data = array('h', [20000, -20000] * 60)
            lib.alBufferData(buffer, 0x1101, data.tobytes(), 2 * len(data), 22050)
            lib.alSourcei(source, 0x1009, buffer)
            time.sleep(.35)
            lib.alSourcePlay(source)
            time.sleep(.45)
            if lib.alGetError():
                raise RuntimeError('Could not play impulse')
            lib.alDeleteSources(1, C.byref(source))
            lib.alDeleteBuffers(1, C.byref(buffer))
        finally:
            lib.alcMakeContextCurrent(None)
            lib.alcDestroyContext(context)
    finally:
        lib.alcCloseDevice(device)


def check(sound, state):
    ws = SimpleNamespace(root=state)
    for name in ('control', 'run', 'evidence'):
        (state / name).mkdir()
    options = state / 'run/options.txt'
    original = b'version:3955\nsoundCategory_master:0.0\nshowSubtitles:false\n'
    options.write_bytes(original)
    defaults = {'ALSOFT_DRIVERS': 'null'}
    with mix.mix_session(ws, defaults) as plain:
        assert plain == defaults and options.read_bytes() == original
    with mix.mix_session(ws, defaults, 'impulse') as active:
        assert b'soundCategory_master:0.8' in options.read_bytes()
        assert b'showSubtitles:true' in options.read_bytes()
        os.environ.update(active)
        pulse(sound)
    assert options.read_bytes() == original
    result = json.loads((state / 'evidence/mix-impulse.json').read_text())
    assert result['nonzeroWindows'] and result['nonzeroWindows'][0]['start'] > 0
    assert result['nonzeroWindows'][-1]['end'] < result['seconds']
    path = state / 'evidence/mix-impulse.wav'
    mock_log = state / 'evidence/play.log'
    mock_log.write_text('OpenAL initialized on device Wave File Writer\n'
                        'Maximum sound pool size 247 reached\nFailed to create new sound handle\n')
    assert mix.channel_counts(mock_log) == {'waveStarts': 1, 'poolExhausted': 1, 'handleFailures': 1}
    mock_log.unlink()
    for bad in ('impulse', '../bad'):
        try:
            with mix.mix_session(ws, defaults, bad):
                raise AssertionError('Mix was allowed to reuse or escape the output path')
        except RuntimeError:
            pass
    assert mix.inspect(mix.clip(path, 0, .1))['nonzeroWindows'] == []
    assert mix.inspect(mix.clip(path, 0, result['seconds']))['nonzeroWindows']
    try:
        with mix.mix_session(ws, defaults, 'failed'):
            raise OSError('simulated launch failure')
    except OSError:
        pass
    assert options.read_bytes() == original
    assert 'error' in json.loads((state / 'evidence/mix-failed.json').read_text())
    (state / 'control/pre-mix-options.txt').write_bytes(original)
    options.write_bytes(mix._profile(original))
    mix.recover(state)
    assert options.read_bytes() == original
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state-dir', type=Path, default=mix.DEFAULT_STATE)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=args.state_dir) as tmp:
        state = Path(tmp).resolve()
        lib, digest = locked_library(args.state_dir / 'gradle-home/caches/modules-2', state)
        result = check(lib, state)
        print(json.dumps({'backend': 'LWJGL 3.3.3 Linux, synthetic impulse',
                          'nativeJarSha256': digest, 'output': result,
                          'limits': 'Backend and profile calibration only. No Minecraft event exercised.'}, indent=2))


if __name__ == '__main__':
    main()
