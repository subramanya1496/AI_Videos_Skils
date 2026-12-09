import os
os.environ['NW']='1080'; os.environ['NH']='1920'; os.environ['NS']='1.0'
import sys; sys.path.insert(0,'../../linux1/neon')
from ncommon import *
BASE=make_base()
CTAT="Watch my video,\nEssential Linux Commands\nfor Beginners,\non my YouTube channel,\nSimple Stacks."
def top(c,tag):
    c.rect((0,0,W,60),0,(15,21,36))
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(40+i*30,30,9,col)
    c.text(W/2,30,"simple-stacks — linux",F("monor",24),DIM)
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
'a':(lambda c,t,u: hero(c,t,u,"LINUX","commands you need daily",CY,230),"Essential commands"),
'b':(lambda c,t,u: termr(c,t,u,[("cmd","ls -la"),("out","list files + hidden",YE),("cmd","pwd"),("out","/home/subbu",CY)]),"ls"),
'c':(lambda c,t,u: termr(c,t,u,[("cmd","mkdir -p a/b"),("out","folders, nested",YE),("cmd","touch notes.txt"),("out","empty file",CY)]),"mkdir and touch"),
'd':(lambda c,t,u: termr(c,t,u,[("cmd","cp -r dir dir2"),("out","copy a folder",YE),("cmd","mv old new"),("out","move or rename",CY)]),"cp and mv"),
'e':(cta,"")},
'2':{
'a':(lambda c,t,u: hero(c,t,u,"WARNING","no recycle bin in Linux",RD,170),"rm warning"),
'b':(lambda c,t,u: termr(c,t,u,[("cmd","rm notes.txt"),("out","gone forever",RD),("cmd","rm -i notes.txt"),("out","asks first (safer)",GR)]),"rm"),
'c':(lambda c,t,u: termr(c,t,u,[("cmd","ls old"),("out","check first",YE),("cmd","rm -r old"),("out","folder + contents deleted",RD)]),"rm -r"),
'd':(lambda c,t,u: hero(c,t,u,"rm -rf /","wipes the whole system",RD,150),"Never run"),
'e':(cta,"")},
'3':{
'a':(lambda c,t,u: hero(c,t,u,"* ? []","wildcards",MG,200),"Wildcards"),
'b':(lambda c,t,u: termr(c,t,u,[("cmd","ls *.txt"),("out","every text file",YE),("cmd","ls *.log"),("out","every log file",CY)]),"The star"),
'c':(lambda c,t,u: termr(c,t,u,[("cmd","ls file?.txt"),("out","file1.txt  file2.txt",YE),("out","? = exactly one char",CY)]),"Question mark"),
'd':(lambda c,t,u: stack(c,u,["1  ls *.log|check the list","2  rm *.log|then delete"],y0=420,h=260,size=70,title="Safety trick"),"Safety trick"),
'e':(cta,"")},
}
def frame(k,sid,t,u):
    fn,cp=R[k][sid]; c=C(BASE); fn(c,t,u)
    if sid!='e': top(c,"Linux Commands"); cap(c,cp)
    else: top(c,"Linux Commands")
    return c.out()
