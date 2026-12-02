"""Portable graphic EQ boundary regressions; no audio device or NVDA required."""
import ast
from pathlib import Path
import threading
import types
import unittest
CODE=Path(__file__).resolve().parents[1]/"addon/globalPlugins/freeAudio"
class BandTests(unittest.TestCase):
    def setUp(self):
        tree=ast.parse((CODE/"bass_host.py").read_text(encoding="utf-8-sig"))
        cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="BassHost")
        method=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=="set_graphic_eq")
        ns={};exec(compile(ast.Module(body=[method],type_ignores=[]),"host_boundary","exec"),ns)
        self.set_eq=ns["set_graphic_eq"]
        self.host=types.SimpleNamespace(_lock=threading.Lock(),_handle=0,_dll=None)
        self.freqs=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="_GRAPHIC_EQ_FREQS" for t in n.targets))
    def test_processor_frequency_order(self):
        self.assertEqual(self.freqs,(32,64,125,250,500,1000,2000,4000,8000,12000,16000))
    def test_ten_band_protocol_keeps_gain_positions(self):
        self.set_eq(self.host,True,list(range(10)))
        self.assertEqual(self.host._graphic_eq_gains,(0,)+tuple(range(10)))
    def test_new_protocol_preserves_all_eleven_gains(self):
        gains=tuple(range(-5,6));self.set_eq(self.host,True,gains)
        self.assertEqual(self.host._graphic_eq_gains,gains)
    def test_legacy_nine_and_invalid_lengths(self):
        self.set_eq(self.host,False,list(range(9)))
        self.assertEqual(self.host._graphic_eq_gains,(0,0,1,2,3,4,5,6,7,0,8))
        with self.assertRaises(ValueError):self.set_eq(self.host,True,[0]*12)
class FloatAudioTests(unittest.TestCase):
    def method(self,name,namespace):
        tree=ast.parse((CODE/"bass_host.py").read_text(encoding="utf-8-sig"))
        cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="BassHost")
        node=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name==name)
        exec(compile(ast.Module(body=[node],type_ignores=[]),"DSP contract","exec"),namespace)
        return namespace[name]
    def test_every_stream_and_tempo_path_requests_float(self):
        tree=ast.parse((CODE/"bass_host.py").read_text(encoding="utf-8-sig"));count=0
        for node in ast.walk(tree):
            if not isinstance(node,ast.Call) or not isinstance(node.func,ast.Attribute):continue
            index={"BASS_StreamCreateFile":4,"BASS_StreamCreateURL":2,"BASS_HLS_StreamCreateURL":1,"BASS_FX_TempoCreate":1}.get(node.func.attr)
            if index is None or len(node.args)<=index:continue
            self.assertTrue(any(isinstance(n,ast.Name) and n.id=="_BASS_SAMPLE_FLOAT" for n in ast.walk(node.args[index])),node.lineno);count+=1
        self.assertEqual(count,15)
    def test_float_weird_preserves_all_65536_pcm_values(self):
        import ctypes,array
        bridge=types.SimpleNamespace(**{**vars(ctypes),"WINFUNCTYPE":ctypes.CFUNCTYPE})
        class DLL:
            def BASS_ChannelSetDSP(self,handle,proc,user,priority):self.proc=proc;return 1
        dll=DLL();host=types.SimpleNamespace(_dll=dll,_weird_dsp_handle=0,_fx_names={"weird"},_weird_lookup=None)
        self.method("_apply_weird_dsp",{"ctypes":bridge,"array":array.array})(host,1)
        values=(ctypes.c_float*65536)(*(s/32768 for s in range(-32768,32768)))
        dll.proc(1,1,ctypes.addressof(values),ctypes.sizeof(values),None)
        self.assertEqual(list(values),[min(32767,3*abs(s)//2-16384)/32768 for s in range(-32768,32768)])
    def test_python_eq_keeps_samples_above_full_scale(self):
        import ctypes,math
        bridge=types.SimpleNamespace(**{**vars(ctypes),"WINFUNCTYPE":ctypes.CFUNCTYPE})
        class DLL:
            def BASS_ChannelGetInfo(self,*args):return 0
            def BASS_ChannelSetDSP(self,handle,proc,user,priority):self.proc=proc;return 1
        dll=DLL();host=types.SimpleNamespace(_dll=dll,_media_eq_preamp_dsp_handle=0,_graphic_eq_applied=None,_graphic_eq_runtime=None,_graphic_eq_enabled=True,_graphic_eq_gains=(0,20)+(0,)*9)
        frequencies=(32,64,125,250,500,1000,2000,4000,8000,12000,16000)
        self.method("_apply_media_eq_python",{"ctypes":bridge,"_GRAPHIC_EQ_FREQS":frequencies})(host,1)
        values=(ctypes.c_float*22050)(*(.8*math.sin(2*math.pi*64*(i//2)/44100) for i in range(22050)))
        dll.proc(1,1,ctypes.addressof(values),ctypes.sizeof(values),None)
        self.assertGreater(max(map(abs,values)),7)
    def test_gain_callback_keeps_headroom_and_existing_curve(self):
        import ctypes
        class DLL:
            def BASS_ChannelSetDSP(self,handle,proc,user,priority):self.proc=proc;return 1
        dll=DLL();host=types.SimpleNamespace(_dll=dll,_dsp_handle=0,_bass_dsp_handle=0,_gain=1.5,_bass_boost=0)
        self.method("_apply_gain_dsp",{"ctypes":ctypes})(host,1)
        values=(ctypes.c_float*2)(.75,-.75);dll.proc(1,1,ctypes.addressof(values),ctypes.sizeof(values),None)
        self.assertAlmostEqual(values[0],.75*8**.5,places=6);self.assertAlmostEqual(values[1],-.75*8**.5,places=6)

if __name__=="__main__":unittest.main()
