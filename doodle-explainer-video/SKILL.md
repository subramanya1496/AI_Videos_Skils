---
name: doodle-explainer-video
description: Build a narrated doodle-style animated tech explainer video (MP4, 1280x720) from a topic using only free tools (Kokoro voice, Pillow drawing, FFmpeg). Use when asked to make, continue or batch videos for the faceless tech-explainer YouTube series.
---

# Doodle explainer video pipeline

Produces a ~4 minute (or longer) MP4: notebook-paper background, hand-drawn wobbly shapes that draw themselves on, burnt-in captions, English narration. Everything is free and code-drawn, so visuals are original and there are no licensing problems.

## Setup (the sandbox resets; do this at the start of each session)
1. `sh scripts/setup.sh` (downloads Kokoro model files from GitHub releases and two open-licensed fonts into `assets/`; only pip and GitHub are reachable from the sandbox).
2. Make a work dir. Copy `scripts/render.py` and `scripts/main.py` into it, `ln -s <assets>/fonts fonts`, and put `script_text.py` and your scenes module there.

## Per video
1. **Script**: copy `templates/script_text_template.py` to `script_text.py`. Each scene has `id`, `say` (for the voice) and `cap` (caption). Rules: spell acronyms and numbers for the voice ("I P", "D N S", "one ninety two"); captions use normal text. 10-14 scenes for ~4 minutes; about 40 for 12-15 minutes. Open with a hook that delivers on the title, give each scene a payoff and a reason to keep watching, no generic "hey guys" intro.
2. **Voice**: `ASSETS=assets VOICE=af_heart SPEED=0.95 python3 scripts/gen_audio.py` -> `audio/<id>.wav` + `audio/meta.json`. Voice choice is the user's; compare with `scripts/voice_samples.py`. If the user later supplies their own recordings, name them `audio/<id>.wav`, write `meta.json` with each file's duration, and everything else works unchanged.
3. **Scenes**: copy `examples/ip_scenes.py` as the base. Each scene is `def aN(t, u)` where `t` = seconds into the scene and `u` = fraction (0-1) through the narration. Reveal each element when it is spoken: `P(u,a,b)` gives 0-1 progress between fractions a and b. Register scenes in `SC = {...}` and headings in `HEAD = {...}` (scenes with no heading, such as the title, are left out of HEAD).
   Helpers (see `render.py`): `text`, `box`, `arrow`, `stroke`, `draw_ic` with icon builders (`ic_browser`, `ic_building`, `ic_rack`, `ic_chip`, `ic_clock`, `ic_diamond`, `ic_box`; in the example: laptop, house, envelope, router, cloud, `term`), `packet` (moving message bubbles), `badge`.
4. **Preview before the full render**: `python3 scripts/main.py <scenes_module> preview a3@1.0 a7@0.6 ...` then view the PNGs in `prev/`. Check the busiest frame of every scene. Fix, then render.
5. **Render**: `printf "%s\n" a1 a2 ... | xargs -P2 -I{} python3 scripts/main.py <scenes_module> render {}` (about 1.5 minutes for a 4 minute video on 2 cores). One file per scene, written under a temp name and renamed on success.
6. **Assemble**: `sh scripts/assemble.sh Title_Of_Video.mp4` (joins without re-encoding, adds audio, prints duration). Check that audio and video lengths match, look at one frame, then deliver the file with one line of context.
   Small fix to one scene: re-render only that scene, then run assemble again. A voice change alters scene lengths, so re-render everything.

## Lessons learned (avoid repeating these)
- The fonts lack some symbols: no check mark, arrows, approx or superscripts. Use words ("about", "to the power of") or draw strokes. Plain `x` and `-` are fine.
- Caption sits at the bottom (about y 616-708): keep content above y 600. Keep arrows and icons on the same coordinates (a mismatch between an icon position and its arrow happened once).
- Keep packet bubbles clear of icons (offset them from the line). Avoid text taller than its box.
- Example IPs must come from reserved ranges (192.0.2.x, 198.51.100.x, 203.0.113.x) or private ranges, and terminal output should be labelled "illustrative".
- Do not draw company logos or screenshots.

## Channel rules
Read `reference/checklists.md` before finishing a video: monetization-safe and copyright-safe checklists, upload steps, and the weekend batching plan.
