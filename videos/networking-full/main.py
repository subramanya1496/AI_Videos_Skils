"""Run from the work dir (has script_text.py, audio/, fonts/ link, and your scenes module).
  python3 main.py <scenes_module> preview a3@1.0 a7@0.6      -> prev/<id>_<frac>.png  (frac = point within narration)
  python3 main.py <scenes_module> render a3                  -> video/a3.mp4
Render all in parallel:  printf "%s\n" a1 a2 ... | xargs -P2 -I{} python3 main.py <scenes_module> render {}"""
import sys, os, importlib
sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import render as R
mod=importlib.import_module(sys.argv[1]); R.SC.update(mod.SC); R.HEAD.update(mod.HEAD)
if sys.argv[2]=="preview":
    meta=R.init(); os.makedirs("prev",exist_ok=True)
    for spec in sys.argv[3:]:
        sid,tt=spec.split("@"); t=R.LEAD+float(tt)*meta[sid]['dur']
        R.frame(sid,t,int(t*R.FPS),meta).save(f"prev/{sid}_{tt}.png")
else: R.render_scene(sys.argv[3])
