"""Render eight original mono, non-musical environmental cues. No input recordings.
Run python minecraft/tools/reed_foley.py with Python 3.12, NumPy, SciPy and libsndfile.
Pass --listen PATH.wav to hear a separated reference reel outside the game.
"""
import argparse
import ctypes as c
import json
from pathlib import Path
import wave

import numpy as np
from scipy.signal import butter, sosfilt

R = 32000
ROOT = Path(__file__).resolve().parents[1]/'mod/src/main/resources/assets/pineapple_workstation'
rng = np.random.default_rng(9638)
tau = np.pi*2


class Info(c.Structure):
    _fields_ = [('frames',c.c_int64)] + [(n,c.c_int) for n in ('samplerate','channels','format','sections','seekable')]


def canonicalize_ogg(path, serial):
    # libsndfile supplies a fresh stream serial. Keep page IDs stable on a local rebuild.
    data = bytearray(path.read_bytes())
    offset = 0
    while offset < len(data):
        assert data[offset:offset+4] == b'OggS'
        end = offset + 27 + data[offset+26]
        end += sum(data[offset+27:end])
        data[offset+14:offset+18] = int(serial).to_bytes(4,'little')
        data[offset+22:offset+26] = bytes(4)
        total = 0
        for v in data[offset:end]:
            total ^= v<<24
            for _ in range(8):
                total = ((total << 1) ^ (0x04C11DB7 if total & 0x80000000 else 0)) & 0xffffffff
        data[offset+22:offset+26] = total.to_bytes(4,'little')
        offset=end
    path.write_bytes(data)


def encode(path, signal, serial):
    lib = c.CDLL('libsndfile.so.1')
    lib.sf_open.argtypes=[c.c_char_p,c.c_int,c.POINTER(Info)]
    lib.sf_open.restype=c.c_void_p
    lib.sf_writef_float.argtypes=[c.c_void_p,c.c_void_p,c.c_int64]
    lib.sf_writef_float.restype=c.c_int64
    lib.sf_close.argtypes=[c.c_void_p]
    lib.sf_readf_float.argtypes=[c.c_void_p,c.c_void_p,c.c_int64]
    lib.sf_readf_float.restype=c.c_int64
    info=Info(0,R,1,0x200060,0,0)  # SF_FORMAT_OGG | SF_FORMAT_VORBIS
    data=np.ascontiguousarray(signal,dtype=np.float32)
    f=lib.sf_open(bytes(path),0x20,c.byref(info))
    if not f: raise RuntimeError('No Vorbis encoder')
    n=lib.sf_writef_float(f,data.ctypes.data,data.size)
    if lib.sf_close(f) or n!=data.size: raise RuntimeError('Short write')
    canonicalize_ogg(path,serial)
    info=Info()
    f=lib.sf_open(bytes(path),0x10,c.byref(info))
    check=np.empty_like(data)
    if not f: raise RuntimeError('Bad Vorbis file')
    n=lib.sf_readf_float(f,check.ctypes.data,check.size)
    lib.sf_close(f)
    assert n==data.size and info.samplerate==R and info.channels==1
    assert .05 < np.max(np.abs(check)) < .98 and np.all(np.isfinite(check))
    return check


def noise(t, low, high):
    raw = sosfilt(butter(3,[low,high],btype='bandpass',fs=R,output='sos'),rng.standard_normal(t.shape))
    return raw/np.std(raw)


def burst(t,a,amp,f,b,decay,grain=.16):
    q=np.maximum(0,t-a)
    envelope=np.exp(-q/decay)*(1-np.exp(-q/.0017))
    phase=tau*(q*f+b*(1-np.exp(-q/.025)))
    return amp*envelope*(np.sin(phase)+.39*np.sin(1.64*phase)+.21*np.sin(2.89*phase)+grain*noise(t,380,4800))


def room(y,level):
    result=y.copy()
    for i,g in [(731,.36),(1289,-.26),(2302,.21),(3661,.16),(4811,-.10),(6942,.07)]:
        result[i:]+=y[:-i]*g*level
    return result


def synth(name,duration,target):
    t=np.arange(round(R*duration))/R
    y=t*0
    if name=='wake':
        # Splintering timber under increasing torsion. It stops just before the strike.
        for i in range(12):
            offset=.17*i/(1+.105*i)
            y+=burst(t,offset,.38+.055*i,125+12*i,1,.055,.41)
        y+=(noise(t,70,235)*.34+noise(t,500,1900)*.10)*np.clip(t*12,0,1)*np.clip((.96-t)*6,0,1)
        y+=burst(t,.85,.92,480,3,.066)
    elif name=='strike':
        y=burst(t,0,1.8,95,3,.20,.13)+burst(t,.009,.73,273,3,.088,.44)
        y+=burst(t,.061,.7,141,1,.21,.43)+burst(t,.19,.32,174,1,.1,.42)
        y+=noise(t,160,1400)*np.exp(-np.abs(t-.025)*27)*.54
    elif name=='rest':
        y=burst(t,0,.55,178,2,.12,.21)+burst(t,.14,.67,121,1,.14,.36)
        y+=np.exp(-np.abs(t-.22)*11)*noise(t,80,550)*.28
    elif name=='dog':
        # A short double huff with a fast upward laryngeal onset and a falling, breathy release.
        for offset,span,amp in [(0,.22,1),(.285,.15,.66)]:
            u=np.clip((t-offset)/span,0,1)
            f=145+127*np.exp(-((u-.22)/.20)**2)+13*noise(t,15,120)
            phase=np.cumsum(f)*tau/R
            e=(1-np.exp(-u*48))*(1-u)**1.7
            vocal=sum((np.sin(n*phase+np.pi*.45*n))*(.8 if n in (2,3,5) else .27) for n in range(1,10))
            y+=amp*e*(vocal+.48*noise(t,270,1570))
            y+=amp*noise(t,800,3300)*.14*np.exp(-abs(t-offset-.14)*18)
    elif name=='hollow':
        y=(noise(t,80,230)*.22+noise(t,440,640)*.053)*np.sin(np.pi*t/duration)**2
        for offset in [.22,.48,1.48]:
            y+=burst(t,offset,.43,503+rng.uniform(-21,30),-4,.10,.22)
            y+=burst(t,offset+.025,.31,158,1,.18,.12)
    elif name=='line':
        y=burst(t,0,1,330,1,.052,.5)
        y+=noise(t,430,3500)*np.clip((.70-t)*8,0,1)*(.03+.1*(np.sin(76*t)>.85))
        y+=np.sign(np.sin(tau*422*t))*.10*np.clip((.59-t)*30,0,1)*np.clip((t-.1)*60,0,1)
        y+=burst(t,.62,.66,714,1,.046,.75)
    elif name=='clink':
        y=burst(t,0,1,622,1,.087,.23)+burst(t,.09,.72,429,1,.094,.20)
        y+=burst(t,.012,.38,136,.22,.092,.13)
    elif name=='answer':
        y=burst(t,0,1.0,489,.18,.16,.13)+burst(t,.145,1,503,.14,.21,.12)
        y+=burst(t,.34,.64,157,1,.39,.15)
        y+=noise(t,160,540)*np.exp(-abs(t-.56)*4)*.10
    else:
        raise KeyError(name)
    y=room(y, .25 if name in ('line','dog') else 1.1)
    y*=np.minimum(1,t*1000)*np.minimum(1,(duration-t)*16)
    y=np.tanh(y*.8)
    return y*target/max(abs(y))


def main():
    args=argparse.ArgumentParser()
    args.add_argument('--listen',type=Path)
    listen=args.parse_args().listen
    directory=ROOT/'sounds/reed'
    directory.mkdir(exist_ok=True,parents=True)
    data={}
    reel=[]
    levels=[('wake',1.14,.66),('strike',.98,.76),('rest',.81,.42),('dog',.68,.72),
            ('hollow',2.42,.36),('line',.91,.58),('clink',.71,.56),('answer',1.63,.60)]
    for i,(name,duration,target) in enumerate(levels):
        y=synth(name,duration,target)
        check=encode(directory/(name+'.ogg'),y,31030+i)
        print(name,round(len(check)/R,3),round(float(max(abs(check))),3),round(float(np.sqrt(np.mean(check**2))),4))
        reel.extend([check,np.zeros(round(.26*R))])
        data['reed.'+name]={'subtitle':'subtitles.pineapple_workstation.reed.'+name,
            'sounds':[{'name':'pineapple_workstation:reed/'+name,'attenuation_distance': 15 if name!='line' else 10}]}
    (ROOT/'sounds.json').write_text(json.dumps(data,indent=2)+'\n')
    if listen:
        with wave.open(str(listen),'wb') as output:
            output.setparams((1,2,R,0,'NONE','NONE'))
            output.writeframes((np.concatenate(reel)*32767).astype('<i2').tobytes())


if __name__ == '__main__':
    main()
