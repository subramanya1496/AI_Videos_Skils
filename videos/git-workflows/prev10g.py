import sys, json
from PIL import Image
sys.path.insert(0,'.')
import scenes10g as m
meta=json.load(open('../long/audio/meta.json')) if False else None
ids=sys.argv[2:]; 
ims=[]
for sid in ids:
    d=len([x for x in m.script_text.SCENES if x['id']==sid][0]['say'].split())/2.62
    ims.append(m.frame(sid,0.9*d,0.9).resize((640,360)))
Wd=Image.new('RGB',(1280,360*((len(ims)+1)//2)))
for i,im in enumerate(ims): Wd.paste(im,((i%2)*640,(i//2)*360))
Wd.save(sys.argv[1])
