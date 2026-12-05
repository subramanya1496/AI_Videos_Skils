# Own-voice narration with Chatterbox (free, MIT)
Windows: py -3.11 -m venv cb; cb\Scripts\activate; pip install chatterbox-tts
Put my_voice_ref.wav (clean 25 s clip of your voice) next to make_voice.py, put a script_text.py (SCENES list with id/say) there, double-click make_voice.bat -> voice\<id>.wav.
Settings used: exaggeration 0.8, cfg_weight 0.3, temperature 0.8 (energetic). ~8x slower than real time on CPU.
