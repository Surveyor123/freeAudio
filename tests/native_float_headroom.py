"""Offline Windows regression using bundled BASS + BASSmix; no audio device.

python tests/native_float_headroom.py [--quick] [--json result.json]
"""
import argparse
import ctypes as c
import importlib.util
import itertools
import json
import math
import os
from pathlib import Path
import struct
import tempfile
import wave


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true')
    parser.add_argument('--json',type=Path)
    args=parser.parse_args()
    if os.name!='nt':parser.error('This optional integration check requires Windows.')
    package=Path(__file__).resolve().parents[1]/'addon/globalPlugins/freeAudio'
    spec=importlib.util.spec_from_file_location('float_headroom_host',package/'bass_host.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    mixer=c.WinDLL(str(package/'bass/x64/bassmix.dll'))
    mixer.BASS_Mixer_StreamCreate.argtypes=[c.c_uint32]*3
    mixer.BASS_Mixer_StreamCreate.restype=c.c_uint32
    mixer.BASS_Mixer_StreamAddChannel.argtypes=[c.c_uint32]*3
    amps=(.8,) if args.quick else (.05,.35,.8)
    gains=(0,7) if args.quick else (0,3,7,10,15,20)
    volumes=(.05,) if args.quick else (.05,.25,.5,1)
    rows=[]
    with tempfile.TemporaryDirectory(prefix='freeaudio-float-') as folder:
        for fallback in (False,True):
            host=module.BassHost(str(package),0)
            ok,error=host.load();assert ok,error
            if fallback:host._bass_fx_dll=None
            try:
                for rate,amp,gain,volume in itertools.product((44100,48000),amps,gains,volumes):
                    path=Path(folder)/f'{rate}-{amp}.wav'
                    if not path.exists():
                        with wave.open(str(path),'wb') as out:
                            out.setparams((2,2,rate,0,'NONE','none'))
                            out.writeframes(b''.join(struct.pack('<hh',v,v) for v in
                                (round(amp*32767*math.sin(2*math.pi*64*i/rate)) for i in range(rate*3//4))))
                    host.set_graphic_eq(True,[0,gain]+[0]*9)
                    host._handle=host._dll.BASS_StreamCreateFile(0,c.c_wchar_p(str(path)),c.c_uint64(0),c.c_uint64(0),c.c_uint32(0x80200100))
                    assert host._handle,host._dll.BASS_ErrorGetCode()
                    host._apply_fx(host._handle);host.set_volume(volume)
                    mix=mixer.BASS_Mixer_StreamCreate(rate,2,0x210100)
                    assert mix and mixer.BASS_Mixer_StreamAddChannel(mix,host._handle,0)
                    data=[];buffer=(c.c_float*8192)()
                    try:
                        while True:
                            count=host._dll.BASS_ChannelGetData(mix,buffer,c.sizeof(buffer))
                            if count<=0:break
                            data.extend(buffer[:count//4])
                    finally:host._dll.BASS_StreamFree(mix);host.stop()
                    x=data[-rate//2:][::2];n=len(x)
                    sine=2*sum(v*math.sin(2*math.pi*64*i/rate) for i,v in enumerate(x))/n
                    cosine=2*sum(v*math.cos(2*math.pi*64*i/rate) for i,v in enumerate(x))/n
                    fundamental=math.hypot(sine,cosine)
                    expected=amp*32767/32768*10**(gain/20)*volume
                    error_db=20*math.log10(fundamental/expected)
                    dc=sum(x)/n
                    residual=math.sqrt(max(0,sum(v*v for v in x)/n-fundamental**2/2-dc**2))/(fundamental/math.sqrt(2))
                    assert abs(error_db)<.035,(fallback,rate,amp,gain,volume,error_db)
                    assert residual<.0015,(fallback,rate,amp,gain,volume,residual)
                    rows.append(dict(fallback=fallback,rate=rate,amplitude=amp,gain=gain,volume=volume,error_db=error_db,residual_ratio=residual))
            finally:host.stop();host._dll.BASS_Free()
    result=dict(cases=len(rows),rows=rows)
    if args.json:args.json.write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(f'{len(rows)} native/fallback float-headroom cases passed; no audio output opened.')


if __name__=='__main__':main()
