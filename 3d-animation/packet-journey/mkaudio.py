import numpy as np, soundfile as sf, sys
sys.path.insert(0,'.')
from script_text import SCENES
sr=24000; parts=[]
for s in SCENES:
    x,r=sf.read(f"audio/{s['id']}.wav"); assert r==sr
    parts+=[np.zeros(int(0.35*sr)),x,np.zeros(int(0.6*sr))]
sf.write("audio/full.wav",np.concatenate(parts).astype("float32"),sr)
