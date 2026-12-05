# Voice-clone test with Chatterbox (free, MIT). Run on your PC:
#   py -3.11 -m venv cb && cb\Scripts\activate
#   pip install chatterbox-tts
#   python chatterbox_test.py
# First run downloads the model (~2 GB). Needs my_voice_ref.wav next to this file.
import torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
dev = "cuda" if torch.cuda.is_available() else "cpu"
print("device:", dev)
m = ChatterboxTTS.from_pretrained(device=dev)
lines = [
 "Ever heard the phrase, it works on my machine? Docker was built to fix exactly that. Here is how it works, in one minute.",
 "A container fixes this. It packs your app, with everything it needs, the code, the libraries, and the settings, into one sealed box.",
 "Unlike a virtual machine, containers share the host's operating system, so they are small, and start in seconds.",
]
for i, t in enumerate(lines, 1):
    wav = m.generate(t, audio_prompt_path="my_voice_ref.wav", exaggeration=0.4, cfg_weight=0.5, temperature=0.7)
    ta.save(f"test_{i}.wav", wav, m.sr); print("saved", f"test_{i}.wav")
