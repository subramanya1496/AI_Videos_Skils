#!/bin/sh
# Usage: sh assemble.sh OUTPUT.mp4
# Run in the work dir with script_text.py, audio/<id>.wav and video/<id>.mp4 for every scene.
# Builds the full narration track (0.35s lead + 0.6s tail per scene, matching the renderer), joins scenes without re-encoding, muxes audio.
set -e
OUT="${1:-output.mp4}"
python3 - <<'PY'
import numpy as np, soundfile as sf
from script_text import SCENES
sr=24000; parts=[]; lines=[]
for s in SCENES:
    x,r=sf.read(f"audio/{s['id']}.wav"); assert r==sr
    parts+=[np.zeros(int(0.35*sr)),x,np.zeros(int(0.6*sr))]; lines.append(f"file 'video/{s['id']}.mp4'")
sf.write("audio/full.wav",np.concatenate(parts).astype("float32"),sr)
open("list.txt","w").write("\n".join(lines)+"\n")
PY
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video/all.part.mp4 && mv video/all.part.mp4 video/all.mp4
ffmpeg -y -loglevel error -i video/all.mp4 -i audio/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest "$OUT.part.mp4" && mv "$OUT.part.mp4" "$OUT"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT"
