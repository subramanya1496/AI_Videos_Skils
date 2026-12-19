import os
os.environ['NW']='1080'; os.environ['NH']='1920'; os.environ['NS']='1.0'
import sys; sys.path.insert(0,'../../linux1/neon')
from ncommon import *
BASE=make_base()
CTAT="Watch my video,\nDocker Networks and\nVolumes in Depth,\non my YouTube channel,\nSimple Stacks."
def top(c,tag):
    c.rect((0,0,W,60),0,(15,21,36))
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(40+i*30,30,9,col)
    c.text(W/2,30,"simple-stacks — docker",F("monor",24),DIM)
    c.rect((60,150,420,210),30,CY); c.text(240,180,"● SIMPLE STACKS",F("mono",26),(8,12,20))
    c.text(W-60,180,tag,F("mono",26),DIM,'rm')
def cap(c,txt):
    c.rect((90,1560,W-90,1700),30,(20,28,48,235),BORD,2)
    ls=txt.split("\n")
    for i,l in enumerate(ls): c.text(W/2,1630+(i-(len(ls)-1)/2)*52,l,F("interm",40),TX)
def hero(c,t,u,word,sub,col=CY,size=230):
    p=back(P(u,0.03,0.22))
    if p>0.02: c.glow(W/2,640,word,F("mono",size*p*(1+0.02*math.sin(t*3))),col,blur=20,k=0.9)
    c.text(W/2,860,typed(sub,P(u,0.3,0.65)),F("inter",58),TX)
def stack(c,u,items,y0=340,h=170,gap=30,size=50,title=None,sub=None,cols=None):
    if title: c.text(W/2,300,typed(title,P(u,0.02,0.2)),F("inter",70),CY); y0=420
    for i,it in enumerate(items):
        col=(cols or [CY,GR,YE,MG,PU,OR])[i%6]; p=back(P(u,0.08+i*0.16,0.22+i*0.16))
        if p<=0.03: continue
        y=y0+i*(h+gap); ww=(W-160)/2*p
        c.glowrect((W/2-ww,y,W/2+ww,y+h),24,col,14,0.3); c.rect((W/2-ww,y,W/2+ww,y+h),24,PANEL,col+(210,),3)
        if p>0.85:
            a,*b=it.split("|")
            c.text(W/2,y+h/2-((50 if size>=90 else 22) if b else 0),a,F("mono" if a.startswith(("/","~",".")) else "inter",size),col)
            if b: c.text(W/2,y+h/2+(70 if size>=90 else 38),b[0],F("interm",34),DIM)
def termr(c,t,u,steps,y0=330,fs=42,h=900):
    box=(60,y0,W-60,y0+h); c.glowrect(box,24,GR,16,0.15); c.rect(box,24,TERM,BORD,2)
    y=y0+70; n=len(steps)
    for i,(k,txt,*r) in enumerate(steps):
        s0=0.05+i*0.85/n; s1=s0+0.8/n
        if u<s0: break
        if k=="cmd":
            c.text(100,y,"$ ",F("mono",fs),GR,'lm'); c.text(100+fs*1.2,y,typed(txt,P(u,s0,s1)),F("mono",fs),TX,'lm')
        else: c.text(100,y,txt,F("mono",fs),(r[0] if r else CY),'lm')
        y+=fs*1.9
def cta(c,t,u):
    c.glow(W/2,600,"FULL VIDEO",F("mono",130*back(P(u,0.03,0.2))),CY,blur=16)
    ls=CTAT.split("\n")
    for i,l in enumerate(ls):
        if P(u,0.1+i*0.1,0.25+i*0.1)>0: c.text(W/2,820+i*80,l,F("inter",56),[TX,TX,TX,YE,CY][i])
    pp=back(P(u,0.7,0.85))
    if pp>0.05: c.glowrect((W/2-250*pp,1250,W/2+250*pp,1380),30,MG,12,0.5); c.rect((W/2-250*pp,1250,W/2+250*pp,1380),30,MG); c.text(W/2,1315,"Follow",F("inter",60*pp),(255,255,255))
    c.text(W/2,1480,"for more tech basics!",F("inter",42),DIM)
R={
'1':{
'a':(lambda c,t,u: hero(c,t,u,"by name?","can't find db",RD,130),"Cannot connect?"),
'b':(lambda c,t,u: stack(c,u,["default bridge|IP addresses only"],y0=520,h=300,size=60,title="The cause",cols=[YE]),"The default bridge"),
'c':(lambda c,t,u: termr(c,t,u,[("out","docker network create appnet",CY),("out","--network appnet",GR)],fs=38),"Custom network"),
'd':(lambda c,t,u: termr(c,t,u,[("out","ping db",GR),("out","Docker DNS resolves it",CY),("out","never use localhost",YE)],fs=40),"Use the name"),
'e':(cta,"")},
'2':{
'a':(lambda c,t,u: hero(c,t,u,"data gone?","after a restart",RD,115),"Data gone?"),
'b':(lambda c,t,u: stack(c,u,["container storage|deleted with it"],y0=520,h=300,size=60,title="Ephemeral",cols=[RD]),"Ephemeral"),
'c':(lambda c,t,u: termr(c,t,u,[("out","docker volume create db_data",CY),("out","-v db_data:/var/lib/...",GR)],fs=36),"Named volume"),
'd':(lambda c,t,u: termr(c,t,u,[("out","docker rm -f db",YE),("out","docker run -v db_data:...",GR),("out","same data, still there",CY)],fs=38),"It survives"),
'e':(cta,"")},
'3':{
'a':(lambda c,t,u: hero(c,t,u,"-p 5432","open to everyone",RD,130),"Port warning"),
'b':(lambda c,t,u: termr(c,t,u,[("out","-p 5432:5432",RD),("out","listens on EVERY",YE),("out","network interface",YE)],fs=42),"Default behavior"),
'c':(lambda c,t,u: termr(c,t,u,[("out","-p 127.0.0.1:",GR),("out","   5432:5432",GR)],fs=46),"Bind to localhost"),
'd':(lambda c,t,u: termr(c,t,u,[("out","only YOUR machine",GR),("out","can connect",GR),("out","publish only what you need",CY)],fs=40),"Safer"),
'e':(cta,"")},
}
def frame(k,sid,t,u):
    fn,cp=R[k][sid]; c=C(BASE); fn(c,t,u)
    if sid!='e': top(c,"Docker networks"); cap(c,cp)
    else: top(c,"Docker networks")
    return c.out()
