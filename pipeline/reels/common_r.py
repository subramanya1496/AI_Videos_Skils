from ip_base import *
import math
def bigic(fn,p,cx,cy,k,sd,*extra):
    if p<=0: return
    fills,st=fn(0,0,sd,*extra)
    T=lambda pts:[(cx+x*k,cy+y*k) for x,y in pts]
    if p>0.55:
        for pts,c in fills: fill(T(pts),c)
    strokes_draw([(T(pts),c,w*min(k,1.8)) for pts,c,w in st],p)
def tag(x,y,s,p,color=INK,size=48,kind='b'): text(x,y,s,kind,size,color,p)
def vbox(x0,y0,x1,y1,fc,p,sd,txt,size,tp,kind='b'):
    box(x0,y0,x1,y1,fc,p,sd,txt,size,kind,tp,r=22)
def play(cx,cy,p):
    if p<=0: return
    b=rrect_pts(cx-110,cy-75,cx+110,cy+75,34); fill(b,RED,(0,0)); stroke(wob(b,901,1.2,closed=True),p,INK,5)
    if p>=1: fill([(cx-28,cy-42),(cx-28,cy+42),(cx+44,cy)],WHITE,(0,0))
def cta(t,u):
    play(540,260,P(u,0.02,0.14))
    vbox(60,420,1020,610,YEL_P,P(u,0.15,0.25),910,"FULL GUIDE - 14 min",84,P(u,0.25,0.5))
    vbox(60,670,1020,860,BLUE_P,P(u,0.52,0.6),911,"on my YouTube channel",68,P(u,0.6,0.74))
    vbox(60,920,1020,1110,GREEN_P,P(u,0.74,0.82),912,"Follow for more tech!",72,P(u,0.82,0.96))
