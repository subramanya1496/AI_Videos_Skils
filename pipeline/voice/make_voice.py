# Narration maker for Chatterbox (your cloned voice). Run via make_voice.bat (one click).
# Looks for the newest job: jobs\<slug>\script_text.py  (SCENES = [dict(id=..., say=..., cap=...), ...])
# Style comes from jobs\<slug>\style.txt: "energetic" (default) or "basic".
# Writes jobs\<slug>\voice\<id>.wav. Finished scenes are skipped, so you can stop and resume.
# Old layout still works: script_text.py next to this file -> voice\<id>.wav.
import os, re, sys, time, glob, importlib.util, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
root = os.path.dirname(os.path.abspath(__file__)); os.chdir(root)
jobs = [d for d in glob.glob("jobs/*") if os.path.exists(os.path.join(d, "script_text.py"))]
if len(sys.argv) > 1: job = sys.argv[1]
elif jobs: job = max(jobs, key=lambda d: os.path.getmtime(os.path.join(d, "script_text.py")))
else: job = "."
print("job folder:", os.path.abspath(job))
style = "energetic"
sf_ = os.path.join(job, "style.txt")
if os.path.exists(sf_): style = open(sf_).read().strip().lower() or "energetic"
if len(sys.argv) > 2: style = sys.argv[2].lower()
SET = {"energetic": dict(exaggeration=0.8, cfg_weight=0.3, temperature=0.8),
       "basic": dict(exaggeration=0.5, cfg_weight=0.5, temperature=0.8)}
if style not in SET: print("unknown style", style, "-> energetic"); style = "energetic"
print("style:", style, SET[style])
spec = importlib.util.spec_from_file_location("script_text", os.path.join(job, "script_text.py")); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
scenes = [(s["id"], s["say"]) for s in mod.SCENES]
dev = "cuda" if torch.cuda.is_available() else "cpu"; print("device:", dev)
m = ChatterboxTTS.from_pretrained(device=dev)
ref = "my_voice_energetic.wav" if style == "energetic" and os.path.exists("my_voice_energetic.wav") else "my_voice_ref.wav"; print("reference:", ref)
out = os.path.join(job, "voice"); os.makedirs(out, exist_ok=True)
def chunks(t, limit=240):
    res, cur = [], ""
    for s in re.split(r"(?<=[.!?])\s+", t.strip()):
        if cur and len(cur) + len(s) + 1 > limit: res.append(cur); cur = s
        else: cur = (cur + " " + s).strip()
    if cur: res.append(cur)
    return res
todo = [(i, t) for i, t in scenes if not os.path.exists(os.path.join(out, f"{i}.wav"))]
print(f"{len(todo)} of {len(scenes)} scenes to make"); t0 = time.time()
for n, (sid, text) in enumerate(todo, 1):
    parts = []
    for c in chunks(text):
        w = m.generate(c, audio_prompt_path=ref, **SET[style])
        parts += [w, torch.zeros(1, int(m.sr * 0.12))]
    ta.save(os.path.join(out, f"{sid}.wav"), torch.cat(parts[:-1], dim=1), m.sr)
    el = time.time() - t0; print(f"saved {sid}.wav  ({n}/{len(todo)}, about {int(el / n * (len(todo) - n) / 60)} min left)", flush=True)
open(os.path.join(job, "DONE.txt"), "w").write("voice files ready\n")
print("ALL DONE - tell Claude the voice files are ready.")
