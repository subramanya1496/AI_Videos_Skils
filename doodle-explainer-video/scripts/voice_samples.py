"""Same sentence in several Kokoro voices -> voice_samples.wav (each voice says its number first).
Usage: python3 voice_samples.py [ASSETS_DIR] [voice1 voice2 ...]"""
import sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
A=sys.argv[1] if len(sys.argv)>1 else "assets"; voices=sys.argv[2:] or ["af_heart","am_michael","am_adam","bm_george","af_nova"]
k=Kokoro(f"{A}/models/kokoro.onnx",f"{A}/models/voices.bin"); sr=24000; parts=[]
text="Every device on a network needs an address, so data knows where to go. That address is called an IP address. IP stands for Internet Protocol."
for i,v in enumerate(voices,1):
    lang="en-gb" if v.startswith("b") else "en-us"
    a,sr=k.create(f"Voice {i}.",voice=v,speed=0.95,lang=lang); b,sr=k.create(text,voice=v,speed=0.95,lang=lang)
    parts+=[a,np.zeros(int(0.5*sr)),b,np.zeros(int(1.2*sr))]
sf.write("voice_samples.wav",np.concatenate(parts).astype("float32"),sr)
