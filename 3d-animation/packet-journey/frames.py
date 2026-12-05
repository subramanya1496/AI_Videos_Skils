import sys,json,os
from playwright.sync_api import sync_playwright
tl=json.load(open('timeline.json')); total=tl[-1]['end']; N=int(total*30)
a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('frames',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=br.new_page(viewport={'width':1280,'height':720}); pg.on("pageerror",lambda e:print("err:",e,flush=True))
    pg.goto("http://localhost:8765/anim.html"); pg.wait_for_function("window.ready",timeout=20000); pg.evaluate("tl=>setTimeline(tl)",tl)
    for i in range(a,min(b,N)):
        pg.evaluate("t=>renderAt(t)",i/30); pg.screenshot(path=f"frames/f{i:05d}.jpg",type="jpeg",quality=92)
        if i%100==0: print(i,flush=True)
    br.close()
print("done",a,b,flush=True)
