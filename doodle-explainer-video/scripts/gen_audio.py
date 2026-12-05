"""Narration for every scene in ./script_text.py -> audio/<id>.wav + audio/meta.json.
Env: ASSETS (default assets), VOICE (default af_heart), SPEED (default 0.95)."""
import json, os, sys, soundfile as sf
sys.path.insert(0, os.getcwd())
from kokoro_onnx import Kokoro
from script_text import SCENES
A=os.environ.get("ASSETS","assets"); VOICE=os.environ.get("VOICE","af_heart"); SPEED=float(os.environ.get("SPEED","0.95"))
lang="en-gb" if VOICE.startswith("b") else "en-us"
k=Kokoro(f"{A}/models/kokoro.onnx",f"{A}/models/voices.bin"); os.makedirs("audio",exist_ok=True); meta={}
for s in SCENES:
    x,sr=k.create(s["say"],voice=VOICE,speed=SPEED,lang=lang); sf.write(f"audio/{s['id']}.wav",x,sr)
    meta[s["id"]]=dict(dur=len(x)/sr,sr=sr); print(s["id"],round(len(x)/sr,1),flush=True)
json.dump(meta,open("audio/meta.json","w")); print("total seconds",round(sum(m['dur'] for m in meta.values()),1))
