# 3D packet journey

three.js scene rendered frame by frame with headless Chromium (playwright), voice from Kokoro af_heart.

1. npm install three@0.160.0 (in this folder) and serve it: python3 -m http.server 8765
2. Generate audio with the skill gen_audio.py, then python3 mktl.py (timeline.json)
3. python3 frames.py 0 2000 (use two processes for halves), python3 mkaudio.py
4. ffmpeg -framerate 30 -i frames/f%05d.jpg -i audio/full.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest out.mp4
