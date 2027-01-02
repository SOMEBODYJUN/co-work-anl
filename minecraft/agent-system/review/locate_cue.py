"""Locate an original, unpitched mono event inside bounded windows of a private mix."""
import argparse
import ctypes as C
import json
from pathlib import Path
import sys
import wave

import numpy as np
from scipy.signal import correlate, resample_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from reed_foley import Info


def reference(path, rate):
    library = C.CDLL('libsndfile.so.1')
    library.sf_open.argtypes = [C.c_char_p, C.c_int, C.POINTER(Info)]
    library.sf_open.restype = C.c_void_p
    library.sf_readf_float.argtypes = [C.c_void_p, C.c_void_p, C.c_int64]
    library.sf_readf_float.restype = C.c_int64
    library.sf_close.argtypes = [C.c_void_p]
    info = Info()
    stream = library.sf_open(bytes(path), 0x10, C.byref(info))
    if not stream:
        raise ValueError('Cannot open reference sound')
    try:
        if info.channels != 1 or info.frames <= 0:
            raise ValueError('Expected a mono effect')
        samples = np.empty(info.frames, dtype=np.float32)
        if library.sf_readf_float(stream, samples.ctypes.data, samples.size) != samples.size:
            raise ValueError('Short reference read')
    finally:
        library.sf_close(stream)
    result = resample_poly(samples.astype(np.float64), rate, info.samplerate)
    norm = np.linalg.norm(result)
    if not norm:
        raise ValueError('Silent reference')
    return result / norm


def locate(stream, cue, start, end):
    rate = stream.getframerate()
    low, high = round(start * rate), round(end * rate)
    if not 0 <= low <= high - cue.size or high > stream.getnframes():
        raise ValueError('Select a window inside the mix, at least as long as the reference')
    stream.setpos(low)
    data = stream.readframes(high - low)
    mix = np.frombuffer(data, dtype='<i2').reshape(-1, 2).mean(axis=1)
    energy = np.r_[0., np.cumsum(mix * mix)]
    energy = energy[cue.size:] - energy[:-cue.size]
    scores = correlate(mix, cue, mode='valid', method='fft')
    scores = np.divide(scores, np.sqrt(energy), where=energy > 0, out=np.zeros_like(scores))
    pos = int(scores.argmax())
    return {'window': [start, end], 'bestTime': round((low + pos) / rate, 4) if energy[pos] else None,
            'normalizedCorrelation': round(float(scores[pos]), 5), 'silent': not bool(np.any(mix))}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mix', type=Path)
    parser.add_argument('cue', type=Path)
    parser.add_argument('--during', nargs=2, action='append', type=float, required=True,
                        metavar=('START', 'END'), help='seconds, repeat for each event')
    args = parser.parse_args()
    with wave.open(str(args.mix), 'rb') as stream:
        if stream.getnchannels() != 2 or stream.getsampwidth() != 2:
            parser.error('Expected a stereo PCM16 OpenAL mix')
        cue = reference(args.cue, stream.getframerate())
        print(json.dumps([locate(stream, cue, *w) for w in args.during], indent=2))
