from ip_base import *
import math
def tick(x,y,p,sd=0): stroke(wob([(x-18,y),(x-6,y+15),(x+20,y-18)],700+sd,0.6),p,GREEN,7)
def cross(x,y,p,sd=0):
    stroke(wob([(x-16,y-16),(x+16,y+16)],710+sd,0.6),clamp(p*2),RED,7); stroke(wob([(x+16,y-16),(x-16,y+16)],711+sd,0.6),clamp(p*2-1),RED,7)
def chip(x0,y0,x1,y1,fc,u,a,sd,s,size=28,kind='h',col=INK):
    p=P(u,a,a+0.07); box(x0,y0,x1,y1,fc,p,sd,r=10)
    if p>=1: text((x0+x1)/2,(y0+y1)/2,s,kind,size,col,P(u,a+0.06,a+0.14))
def T(x,y,s,u,a,kind='h',size=30,col=INK,al='c',d=0.08): text(x,y,s,kind,size,col,P(u,a,a+d),al)
def tn(t,u,lines,box_=(220,130,1060,520),a=0.1,step=0.1,note=True,sd=900):
    x0,y0,x1,y1=box_; pt=P(u,a-0.06,a); term(x0,y0,x1,y1,pt,sd)
    if pt>=1:
        for i,(s,c) in enumerate(lines): text(x0+24,y0+62+i*34,s,'m',22,c,P(u,a+i*step,a+i*step+step*0.9),'l')
        if note: text(x1-14,y1-18,"(illustrative output)",'h',20,GREY_T,P(u,0.9,0.97),'r')
PURPLE=(130,100,200)
def lock(cx,cy,p,col=GREEN):
    if p<=0: return
    stroke([(cx-14,cy-4),(cx-14,cy-20),(cx-6,cy-30),(cx+6,cy-30),(cx+14,cy-20),(cx+14,cy-4)],p,INK,5); box(cx-22,cy-4,cx+22,cy+30,col,p,int(cx)%50,r=6)
BRz=(150,330); RSz=(520,330); ROz=(1020,150); TLz=(1020,335); AUz=(1020,520)
def amap(hl=(),show=('b','r','o','t','a'),lines=True):
    if 'b' in show: browser(1,1.0)
    if 'r' in show: resolver(1,False)
    if 'o' in show: server(ROz,ORANGE_P,1,"Root server",0,60,24)
    if 't' in show: server(TLz,PURPLE_P,1,".com TLD server",0,61,24)
    if 'a' in show: server(AUz,GREEN_P,1,"Authoritative server",0,62,24)
    if lines:
        arrow((245,330),(425,330),1,GRAY,3,77)
        for i,s in enumerate((ROz,TLz,AUz)): arrow((610,330),(935,s[1]),1,GRAY,3,78+i)
    for i,(c,n) in enumerate(zip("bota",("Browser","Root","TLD","Auth"))): pass
# ---------- intro
