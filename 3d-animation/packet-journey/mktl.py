import json,sys
sys.path.insert(0,'.')
from script_text import SCENES
try: meta=json.load(open('audio/meta.json')); est=False
except Exception: meta={s['id']:dict(dur=len(s['say'].split())/2.5) for s in SCENES}
t=0;tl=[]
for s in SCENES:
    d=0.35+meta[s['id']]['dur']+0.6; tl.append(dict(id=s['id'],start=t,end=t+d,cap=s['cap'])); t+=d
json.dump(tl,open('timeline.json','w')); print(round(t,1))
