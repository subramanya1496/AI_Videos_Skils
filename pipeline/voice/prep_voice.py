"""Turn Chatterbox voice\\<id>.wav files into pipeline audio: audio/<id>.wav (mono, 24 kHz, silence trimmed) + audio/meta.json.
Usage: python3 prep_voice.py <voice_dir> [audio_dir=audio]   (needs numpy, soundfile, scipy)"""
import sys, os, glob, json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else "audio"; os.makedirs(dst, exist_ok=True); SR = 24000; meta = {}
for f in sorted(glob.glob(os.path.join(src, "*.wav"))):
    x, r = sf.read(f)
    if x.ndim > 1: x = x.mean(axis=1)
    if r != SR: g = np.gcd(r, SR); x = resample_poly(x, SR // g, r // g)
    a = np.abs(x); idx = np.where(a > 0.012)[0]
    if len(idx): x = x[max(0, idx[0] - int(0.05 * SR)): idx[-1] + int(0.12 * SR)]
    pk = np.max(np.abs(x)) or 1; x = (x / pk * 0.89).astype("float32")
    sid = os.path.basename(f)[:-4]; sf.write(os.path.join(dst, sid + ".wav"), x, SR); meta[sid] = dict(dur=len(x) / SR, sr=SR)
json.dump(meta, open(os.path.join(dst, "meta.json"), "w")); print(len(meta), "scenes,", round(sum(m["dur"] for m in meta.values()), 1), "s")
