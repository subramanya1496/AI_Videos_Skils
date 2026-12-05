import math, json, sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
from script_text import SCENES
W,H,S,FPS=1280,720,2,30
LEAD,TAIL=0.35,0.6
BGC=(12,16,28); CARD=(24,31,52); LINE=(54,66,102); TXT=(235,240,250); DIM=(140,152,180)
CY=(56,208,240); VI=(150,120,255); AM=(255,190,70); GR=(70,220,150); RD=(255,95,110)
FP={'b':'/usr/share/fonts/opentype/inter/Inter-Bold.otf','r':'/usr/share/fonts/opentype/inter/Inter-Regular.otf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'}
_fc={}
def F(k,s):
    if (k,s) not in _fc: _fc[(k,s)]=ImageFont.truetype(FP[k],int(s*S))
    return _fc[(k,s)]
class C: pass
X=C()
def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def P(u,a,b): return clamp((u-a)/(b-a))
def ease(p): return p*p*(3-2*p)
def eo(p): return 1-(1-p)**3
def mix(c,a): return tuple(int(BGC[i]+(c[i]-BGC[i])*a) for i in range(3))
def mixc(c,bg,a): return tuple(int(bg[i]+(c[i]-bg[i])*a) for i in range(3))
def card(x0,y0,x1,y1,p,col=LINE,fillc=CARD,r=16,w=2,glow=False):
    if p<=0: return
    e=eo(p); cx,cy=(x0+x1)/2,(y0+y1)/2; k=0.9+0.1*e; dy=(1-e)*14
    a0,a1,b0,b1=cx+(x0-cx)*k,cx+(x1-cx)*k,cy+(y0-cy)*k+dy,cy+(y1-cy)*k+dy
    if glow:
        for g in (10,6,3): X.d.rounded_rectangle([(a0-g)*S,(b0-g)*S,(a1+g)*S,(b1+g)*S],radius=(r+g)*S,outline=mix(col,0.12*e),width=2*S)
    X.d.rounded_rectangle([a0*S,b0*S,a1*S,b1*S],radius=r*S,fill=mix(fillc,e) if fillc!=CARD else mixc(CARD,BGC,e),outline=mix(col,e),width=w*S)
def txt(x,y,s,k='r',size=24,col=TXT,p=1.0,al='c'):
    if p<=0: return
    c=mix(col,eo(p)); y=y+(1-eo(p))*8; ls=s.split("\n"); lh=size*1.3; y0=y-(len(ls)-1)*lh/2
    for i,l in enumerate(ls):
        f=F(k,size); wd=X.d.textlength(l,font=f)/S
        xx=x-wd/2 if al=='c' else (x if al=='l' else x-wd)
        X.d.text((xx*S,(y0+i*lh)*S),l,font=f,fill=c,anchor='lm')
def line(pts,p,col=DIM,w=3,arrow=True):
    if p<=0: return
    L=[0]
    for i in range(1,len(pts)): L.append(L[-1]+math.dist(pts[i-1],pts[i]))
    tgt=L[-1]*eo(p); out=[pts[0]]
    for i in range(1,len(pts)):
        if L[i]<=tgt: out.append(pts[i])
        else:
            f=(tgt-L[i-1])/(L[i]-L[i-1]); out.append((pts[i-1][0]+(pts[i][0]-pts[i-1][0])*f,pts[i-1][1]+(pts[i][1]-pts[i-1][1])*f)); break
    X.d.line([(x*S,y*S) for x,y in out],fill=col,width=w*S,joint='curve')
    if arrow and p>=0.98:
        (x0,y0),(x1,y1)=out[-2],out[-1]; a=math.atan2(y1-y0,x1-x0); s=11
        X.d.polygon([(x1*S,y1*S),((x1-s*math.cos(a-0.45))*S,(y1-s*math.sin(a-0.45))*S),((x1-s*math.cos(a+0.45))*S,(y1-s*math.sin(a+0.45))*S)],fill=col)
def dot(x,y,col,r=9,a=1):
    for g,al in ((r*2.6,0.12),(r*1.7,0.25)): X.d.ellipse([(x-g)*S,(y-g)*S,(x+g)*S,(y+g)*S],fill=mix(col,al*a))
    X.d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=mix(col,a))
def along(pts,p):
    L=[0]
    for i in range(1,len(pts)): L.append(L[-1]+math.dist(pts[i-1],pts[i]))
    t=L[-1]*ease(clamp(p))
    for i in range(1,len(pts)):
        if t<=L[i]:
            f=(t-L[i-1])/(L[i]-L[i-1]); return pts[i-1][0]+(pts[i][0]-pts[i-1][0])*f,pts[i-1][1]+(pts[i][1]-pts[i-1][1])*f
    return pts[-1]
def packet(pts,p,col=CY):
    if 0<p<1: x,y=along(pts,p); dot(x,y,col)
def check(x,y,p,col=GR):
    if p<=0: return
    X.d.ellipse([(x-20)*S,(y-20)*S,(x+20)*S,(y+20)*S],fill=mix(col,0.2*eo(p)),outline=mix(col,eo(p)),width=2*S)
    pts=[(x-8,y),(x-2,y+7),(x+9,y-7)]; line(pts,p,col,4,False)
def cross(x,y,p,col=RD):
    if p<=0: return
    X.d.ellipse([(x-20)*S,(y-20)*S,(x+20)*S,(y+20)*S],fill=mix(col,0.2*eo(p)),outline=mix(col,eo(p)),width=2*S)
    line([(x-8,y-8),(x+8,y+8)],clamp(p*2),col,4,False); line([(x+8,y-8),(x-8,y+8)],clamp(p*2-1),col,4,False)
def terminal(x0,y0,x1,y1,lines,p,tp):
    """lines: list of (text,color); typed progressively by tp 0..1"""
    card(x0,y0,x1,y1,p,LINE,(16,21,36),12)
    if p<0.6: return
    for i,c in enumerate((RD,AM,GR)): X.d.ellipse([(x0+16+i*20-6)*S,(y0+16-6)*S,(x0+16+i*20+6)*S,(y0+16+6)*S],fill=c)
    total=sum(len(t) for t,_ in lines); n=int(total*tp); y=y0+48
    for t,c in lines:
        k=min(len(t),max(0,n)); n-=len(t)
        if k>0 or t=="": X.d.text(((x0+20)*S,y*S),t[:k]+("▌" if 0<k<len(t) or (n<=0 and k==len(t) and tp<1) else ""),font=F('m',20),fill=c,anchor='lm')
        y+=30
def laptop(cx,cy,p,col=CY):
    card(cx-70,cy-50,cx+70,cy+25,p,col,CARD,10,3)
    if p>0.5: X.d.rounded_rectangle([(cx-92)*S,(cy+30)*S,(cx+92)*S,(cy+42)*S],radius=5*S,fill=mix(col,eo(p)))
def server(cx,cy,p,col=VI):
    for i in range(3): card(cx-62,cy-62+i*44,cx+62,cy-24+i*44,clamp(p*1.4-i*0.15),col,CARD,8,3); 
    if p>0.6:
        for i in range(3): X.d.ellipse([(cx-46)*S,(cy-43+i*44)*S,(cx-38)*S,(cy-35+i*44)*S],fill=mix(GR,eo(p)))
def cloud(cx,cy,p,col=CY):
    if p<=0: return
    c=mix(col,eo(p)); 
    for dx,dy,r in ((-40,6,30),(-8,-14,38),(34,2,32),(0,16,30)): X.d.ellipse([(cx+dx-r)*S,(cy+dy-r)*S,(cx+dx+r)*S,(cy+dy+r)*S],fill=mix(CARD,eo(p)),outline=c,width=3*S)
    for dx,dy,r in ((-40,6,28),(-8,-14,36),(34,2,30),(0,16,28)): X.d.ellipse([(cx+dx-r)*S,(cy+dy-r)*S,(cx+dx+r)*S,(cy+dy+r)*S],fill=mix(CARD,eo(p)))
BG=None
def make_bg():
    im=Image.new("RGB",(W*S,H*S),BGC); d=ImageDraw.Draw(im)
    for x in range(40,W,40):
        for y in range(40,H,40): d.ellipse([x*S-2,y*S-2,x*S+2,y*S+2],fill=(24,30,48))
    return im
SC={}; HEAD={}
CAP={s['id']:s['cap'] for s in SCENES}
IDX={s['id']:i for i,s in enumerate(SCENES)}
def chrome(sid,t,T):
    i=IDX[sid]
    if sid in HEAD:
        txt(60,44,f"0{i}",'b',22,CY,P(t,0.1,0.6),'l'); txt(108,44,HEAD[sid].upper(),'b',22,TXT,P(t,0.15,0.7),'l')
    # progress bar
    tot=sum(LEAD+0 for _ in SCENES)
    X.d.rectangle([0,(H-6)*S,W*S,H*S],fill=(20,26,44))
    X.d.rectangle([0,(H-6)*S,int(W*S*(i+clamp(t/T))/len(SCENES)),H*S],fill=CY)
    # caption
    txt(640,676,CAP[sid],'r',24,DIM,P(t,0.3,0.9))
def frame(sid,t,fi,meta):
    a=meta[sid]['dur']; T=LEAD+a+TAIL; u=clamp((t-LEAD)/a)
    X.img=BG.copy(); X.d=ImageDraw.Draw(X.img)
    SC[sid](t,u); chrome(sid,t,T)
    im=X.img.reduce(S)
    f=min(P(t,0,0.2),1-P(t,T-0.25,T))
    if f<1: im=Image.blend(Image.new("RGB",(W,H),BGC),im,f)
    return im
def init():
    global BG; BG=make_bg(); return json.load(open("audio/meta.json"))
def render_scene(sid):
    meta=init(); dur=LEAD+meta[sid]['dur']+TAIL; n=int(round(dur*FPS)); tmp=f"video/{sid}.part.mp4"; out=f"video/{sid}.mp4"
    os.makedirs("video",exist_ok=True)
    pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
    for i in range(n): pr.stdin.write(frame(sid,i/FPS,i,meta).tobytes())
    pr.stdin.close()
    if pr.wait()==0: os.rename(tmp,out); print(sid,"done",n,flush=True)
    else: print(sid,"FAILED"); sys.exit(1)
