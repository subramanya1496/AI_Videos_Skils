from lib import *
import numpy as np
BG=(11,15,25); PANEL=(17,24,39); BORD=(48,58,84); TERM=(8,12,22)
CY=(34,211,238); GR=(74,222,128); MG=(244,114,182); YE=(250,204,21); PU=(167,139,250); TX=(226,232,240); DIM=(110,124,148); OR=(251,146,60); RD=(248,90,90)
def make_base():
    y,x=np.mgrid[0:int(H*S),0:int(W*S)]
    cx,cy=W*S/2,H*S/2; d=np.sqrt(((x-cx)/(W*S))**2+((y-cy)/(H*S))**2)
    v=np.clip(1-d*0.9,0.35,1)
    a=np.zeros((int(H*S),int(W*S),3),dtype=np.float32); a[:]=BG; a*=v[...,None]*1.15
    g=((x%int(40*S)<int(S))|(y%int(40*S)<int(S))); a[g]+=6
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def check(c,x,y,col=GR,k=1.0,w=5):
    c.line([(x-12*k,y),(x-3*k,y+10*k),(x+14*k,y-12*k)],col,w)
def crossm(c,x,y,col=RD,k=1.0,w=5):
    c.line([(x-10*k,y-10*k),(x+10*k,y+10*k)],col,w); c.line([(x-10*k,y+10*k),(x+10*k,y-10*k)],col,w)
def panel(c,b,col=None,r=16,glow=0.18,fill=PANEL):
    if col: c.glowrect(b,r,col,14,glow)
    c.rect(b,r,fill,(col+(170,)) if col else BORD,2 if col else 1)
