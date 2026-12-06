# Simple Stacks video pipeline (runbook)

Channel: **Simple Stacks** (@simplestacks). Faceless tech explainers. First series: networking. Output folder on the user's PC: `C:\Users\subbu\Desktop\YouTube_Channel\Tech Videos` (Reels in `Reels\`, voice jobs in `chatterbox\jobs\`).

## 0. Ask first (when the user gives a topic)
1. **Voice:** Kokoro (af_heart, 0.95) / his cloned voice **energetic** / his cloned voice **basic** (calmer).
2. **Length:** default ~15 min long video (~2,100-2,500 words, 40-60 scenes) + 3 Reels (~35 s) + thumbnail + SEO kit.
3. Do not start building before the user has given a topic.

## 1. Script
- `script_text.py`: `SCENES = [dict(id="n01", say="...", cap="short caption"), ...]`, ~40 words per scene, one idea each. Story-driven (analogy, mechanism, example, quiz, recap). Spell acronyms with spaces in `say` ("I P", "D N S", "L A N"). Words per minute: Kokoro 0.95 about 178 wpm; his clone about 190+ wpm (read faster than estimated).
- Last scene: call to action pointing to the other Simple Stacks videos. Use reserved example IPs (192.0.2.x, 198.51.100.x, 203.0.113.x, or private 192.168.1.x) and label terminal output "(illustrative output)".

## 2. Audio
- **Kokoro (runs in the sandbox):** copy `long/` + `fonts/` to a work dir, put Kokoro model files in `assets/models/kokoro.onnx` and `assets/models/voices.bin` (from the kokoro-onnx GitHub release `model-files-v1.0`; HuggingFace is blocked), then `ASSETS=assets VOICE=af_heart SPEED=0.95 python3 gen_audio.py` (about 1.5x real time on 2 cores; run with nohup in background). It writes `audio/<id>.wav` and `audio/meta.json`.
- **His cloned voice (runs on HIS PC):** Chatterbox cannot run in the sandbox. Create `chatterbox\jobs\<slug>\script_text.py` and `chatterbox\jobs\<slug>\style.txt` (`energetic` or `basic`) through the device bridge (device_commit_files), tell him to double-click `chatterbox\make_voice.bat` (about 2 hours for 15 min of audio on CPU; resumable). When he says done (or `DONE.txt` exists), stage `jobs\<slug>\voice\*.wav` (max 50 paths per call), then `python3 voice/prep_voice.py <voice_dir> audio` to trim silence and write `audio/meta.json`.
- Settings: energetic = exaggeration 0.8, cfg 0.3, temp 0.8 with `my_voice_energetic.wav`; basic = exaggeration 0.5, cfg 0.5, temp 0.8 with `my_voice_ref.wav`.

## 3. Scenes (long, 1280x720, 30 fps)
- Write `scenes_<x>.py`: functions `nXX(t,u)` (u = fraction through narration), a `SC` dict and `HEAD` dict (section heading per scene). Start from `examples/networking/scenes_n.py` and `long/dhelp.py` (helpers and icons).
- Preview: `python3 main.py scenes_<x> preview n05@0.95 ...`, build contact sheets with `sheet.py`, look at them, fix overlaps (title vs content, label vs box, text clipping).
- Render: `printf "n%02d\n" $(seq 1 N) | xargs -P2 -I{} python3 main.py scenes_<x> render {}` (about 6 min for 15 min on 2 cores), then `sh assemble.sh <Name>.mp4`. Check duration, sample frames.

## 4. Reels (1080x1920, ~35 s each, 3 per video)
- `reels/`: `script_text.py` + `scenes_r.py` per reel (see `examples` and repo `reels/networking/`), `nr_common.py` has icons and the call-to-action scene (`cta_r`). Last scene always says: "Watch the full video, <title>, on my YouTube channel. Follow for more tech basics!"
- Same audio step as above (ids a, b, c...), render the 5 scenes, `sh assemble.sh <Name>.mp4`.

## 5. Thumbnail and SEO
- `thumbnails/tlib.py` (cream grid, Caveat Brush, orange "EXPLAINED" bar, "Beginner friendly" + "Simple Stacks" badges), see `ip_thumb.py`, `dns_thumb.py`. Output 1280x720 PNG.
- `seo/Upload_Kit_*.md`: 3 title options, description with real chapter timestamps (compute from `meta.json`: start = running sum of 0.35 + dur + 0.6), tags, pinned comment, upload-form answers (not made for kids, no paid promotion, AI use: read YouTube's wording and answer honestly, category Education, untick automatic chapters, playlist).

## 6. Deliver
- `SendUserFile` the mp4/png/md, then `device_commit_files` with `fileUuid` for files over 25 MB (to `Tech Videos`, Reels to `Tech Videos\Reels`). If a file of the same name exists on the PC, use a new name or stage it first.
- Commit sources to the GitHub repo `subramanya1496/AI_Videos_Skils` (`videos/<topic>/`, `reels/<topic>/`), with the Co-Authored-By and Claude-Session trailers required by the session.

## 7. Publishing plan
- 3 long videos per week at most (Mon/Wed/Fri 7 PM IST), Reels one per day after the long video is live. Link the series in descriptions ("Watch next") and a pinned comment.
- YouTube: phone-verify the account for videos over 15 min. Check the altered/synthetic content question on every upload.
