# Generic narration maker. Reads script_text.py (SCENES = [dict(id=..., say=...), ...]) in this folder
# and writes voice\<id>.wav in your cloned voice. Finished scenes are skipped, so you can stop and resume.
import os, re, sys, time, importlib.util, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
spec = importlib.util.spec_from_file_location("script_text", "script_text.py"); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
scenes = [(s["id"], s["say"]) for s in mod.SCENES]
dev = "cuda" if torch.cuda.is_available() else "cpu"; print("device:", dev)
m = ChatterboxTTS.from_pretrained(device=dev)
ref = "my_voice_energetic.wav" if os.path.exists("my_voice_energetic.wav") else "my_voice_ref.wav"; print("reference:", ref)
os.makedirs("voice", exist_ok=True)
def chunks(t, limit=240):
    out, cur = [], ""
    for s in re.split(r"(?<=[.!?])\s+", t.strip()):
        if cur and len(cur) + len(s) + 1 > limit: out.append(cur); cur = s
        else: cur = (cur + " " + s).strip()
    if cur: out.append(cur)
    return out
todo = [(i, t) for i, t in scenes if not os.path.exists(f"voice/{i}.wav")]
print(f"{len(todo)} of {len(scenes)} scenes to make"); t0 = time.time()
for n, (sid, text) in enumerate(todo, 1):
    parts = []
    for c in chunks(text):
        w = m.generate(c, audio_prompt_path=ref, exaggeration=0.8, cfg_weight=0.3, temperature=0.8)
        parts += [w, torch.zeros(1, int(m.sr * 0.12))]
    ta.save(f"voice/{sid}.wav", torch.cat(parts[:-1], dim=1), m.sr)
    el = time.time() - t0; print(f"saved voice/{sid}.wav  ({n}/{len(todo)}, about {int(el / n * (len(todo) - n) / 60)} min left)", flush=True)
print("ALL DONE - tell Claude the voice files are ready.")
