# Enthusiasm test: same 2 lines, 3 energy levels. Run inside the (cb) environment:
#   python chatterbox_test2.py
# Optional: put an ENERGETIC recording of yourself (15-30 s) named my_voice_energetic.wav here; it is used if present.
import os, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
dev = "cuda" if torch.cuda.is_available() else "cpu"
m = ChatterboxTTS.from_pretrained(device=dev)
ref = "my_voice_energetic.wav" if os.path.exists("my_voice_energetic.wav") else "my_voice_ref.wav"
print("reference:", ref)
lines = [
 "Ever heard the phrase, it works on my machine? Docker was built to fix exactly that. Here is how it works, in one minute!",
 "Unlike a virtual machine, containers share the host's operating system, so they are small, and start in seconds!",
]
levels = {"A_lively": (0.6, 0.4), "B_energetic": (0.8, 0.3), "C_max": (1.0, 0.25)}
for name, (ex, cfg) in levels.items():
    for i, t in enumerate(lines, 1):
        wav = m.generate(t, audio_prompt_path=ref, exaggeration=ex, cfg_weight=cfg, temperature=0.8)
        ta.save(f"energy_{name}_{i}.wav", wav, m.sr); print("saved", f"energy_{name}_{i}.wav")
