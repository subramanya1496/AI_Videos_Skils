import math, json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W=int(os.environ.get('NW',1280)); H=int(os.environ.get('NH',720)); S=float(os.environ.get('NS',1.5)); GLOW=0.7
FD="/usr/share/fonts/truetype/"
FONTS={"inter":"/usr/share/fonts/opentype/inter/Inter-Bold.otf","interm":"/usr/share/fonts/opentype/inter/Inter-Medium.otf","pop":FD+"google-fonts/Poppins-Bold.ttf","popm":FD+"google-fonts/Poppins-Medium.ttf","mono":FD+"dejavu/DejaVuSansMono-Bold.ttf","monor":FD+"dejavu/DejaVuSansMono.ttf"}
_fc={}
def F(k,size):
    key=(k,size)
    if key not in _fc: _fc[key]=ImageFont.truetype(FONTS[k],max(6,int(round(size*S))))
    return _fc[key]
def P(u,a,b): return 0.0 if u<=a else 1.0 if u>=b else (u-a)/(b-a)
def eo(x): return 1-(1-x)**3
def back(x,s=1.8):
    if x<=0: return 0.0
    if x>=1: return 1.0
    x-=1; return x*x*((s+1)*x+s)+1
def typed(s,p): return s[:int(len(s)*p+0.0001)]
import numpy as np
class C:
    def __init__(s,base):
        s.im=base.copy(); s.d=ImageDraw.Draw(s.im,'RGBA')
    def rect(s,b,r,fill,outline=None,w=1):
        b=(b[0],b[1],max(b[2],b[0]),max(b[3],b[1]))
        r=min(r,(b[2]-b[0])/2,(b[3]-b[1])/2)
        s.d.rounded_rectangle([b[0]*S,b[1]*S,b[2]*S,b[3]*S],radius=r*S,fill=fill,outline=outline,width=int(w*S))
    def circle(s,cx,cy,r,fill,outline=None,w=1):
        r=max(r,0.5)
        s.d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=fill,outline=outline,width=int(w*S))
    def line(s,pts,fill,w=3):
        s.d.line([(x*S,y*S) for x,y in pts],fill=fill,width=int(w*S),joint='curve')
    def poly(s,pts,fill): s.d.polygon([(x*S,y*S) for x,y in pts],fill=fill)
    def text(s,x,y,t,font,fill,anchor='mm'): s.d.text((x*S,y*S),t,font=font,fill=fill,anchor=anchor)
    def glow(s,x,y,t,font,col,blur=14,anchor='mm',k=1.0):
        bb=s.d.textbbox((x*S,y*S),t,font=font,anchor=anchor); pad=int(blur*S*3)
        x0,y0,x1,y1=int(bb[0])-pad,int(bb[1])-pad,int(bb[2])+pad+1,int(bb[3])+pad+1
        m=Image.new('L',(x1-x0,y1-y0),0); ImageDraw.Draw(m).text((x*S-x0,y*S-y0),t,font=font,fill=255,anchor=anchor)
        m=m.filter(ImageFilter.GaussianBlur(blur*S)).point(lambda v:min(255,int(v*1.6*k*GLOW)))
        s.im.paste(Image.new('RGB',m.size,col),(x0,y0),m)
        s.d.text((x*S,y*S),t,font=font,fill=col,anchor=anchor)
    def glowrect(s,b,r,col,blur=10,k=0.6):
        pad=int(blur*S*3); x0,y0,x1,y1=int(b[0]*S)-pad,int(b[1]*S)-pad,int(b[2]*S)+pad,int(b[3]*S)+pad
        m=Image.new('L',(x1-x0,y1-y0),0); ImageDraw.Draw(m).rounded_rectangle([pad,pad,x1-x0-pad,y1-y0-pad],radius=r*S,fill=255)
        m=m.filter(ImageFilter.GaussianBlur(blur*S)).point(lambda v:int(v*k*GLOW))
        s.im.paste(Image.new('RGB',m.size,col),(x0,y0),m)
    def shadow(s,b,r,off=(0,10),steps=5,alpha=14,grow=3):
        for i in range(steps,0,-1):
            g=i*grow; s.rect((b[0]-g+off[0],b[1]-g+off[1],b[2]+g+off[0],b[3]+g+off[1]),r+g,(30,20,50,alpha))
    def out(s): return s.im.resize((W,H),Image.LANCZOS)
def load_meta():
    return json.load(open('audio/meta.json'))
