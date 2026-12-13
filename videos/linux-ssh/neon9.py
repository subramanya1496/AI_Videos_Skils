from ncommon import *
import script_text
CAPS={s['id']:s['cap'] for s in script_text.SCENES}
BASE=make_base()
SECT={}
def sect(a,b,name):
    for i in range(a,b+1): SECT[f"b{i:02d}"]=name
sect(1,3,"intro"); sect(4,8,"ssh-basics"); sect(9,16,"ssh-keys"); sect(17,19,"remote-commands-and-config"); sect(20,25,"copying-files-and-tunnels"); sect(26,27,"tmux"); sect(28,33,"securing-ssh"); sect(34,37,"troubleshooting"); sect(38,41,"habits-and-scenarios"); sect(42,43,"demo"); sect(44,48,"wrap-up")
def chrome(c,sid):
    c.rect((0,0,W,44),0,(15,21,36))
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(26+i*22,22,6,col)
    c.text(640,22,"simple-stacks — linux-ssh › "+SECT.get(sid,"intro"),F("monor",16),DIM)
    c.rect((0,684,W,H),0,(15,21,36)); c.rect((14,692,190,712),10,CY); c.text(102,702,"● SIMPLE STACKS",F("mono",13),(8,12,20))
    c.text(W-130,702,"Linux · Video 9",F("monor",14),DIM)
    cap=CAPS[sid]; w=len(cap)*13+60
    c.rect((640-w/2,628,640+w/2,670),21,(20,28,48,235),BORD,1); c.text(640,649,cap,F("interm",22),TX)
def hero(c,t,u,big,sub=None,col=CY,size=150,y=250):
    p=back(P(u,0.03,0.2)); 
    if p>0.02: c.glow(640,y,big,F("mono",size*p*(1+0.03*math.sin(t*3))),col,blur=18,k=0.9)
    if sub: c.text(640,y+size*0.75,typed(sub,P(u,0.3,0.6)),F("inter",36),TX)
def pillrow(c,u,items,y,a0=0.4,step=0.1,h=64,gap=18,size=24,cols=None,x0=60,x1=1220):
    n=len(items); w=(x1-x0-gap*(n-1))/n
    for i,s in enumerate(items):
        col=(cols or [CY,GR,YE,MG,PU,OR])[i%6]; p=back(P(u,a0+i*step,a0+i*step+0.15))
        if p<=0.05: continue
        cx=x0+i*(w+gap)+w/2; ww=w*p
        c.glowrect((cx-ww/2,y,cx+ww/2,y+h),14,col,10,0.35); c.rect((cx-ww/2,y,cx+ww/2,y+h),14,PANEL,col,2)
        if p>0.8: c.text(cx,y+h/2,s,F("inter",size),col)
def bul(c,u,items,cols=None,title=None,y0=110,x0=130,x1=1150,size=30,a0=0.04,step=0.14,mono=False,mark=None):
    if title:
        c.text(640,92,typed(title,P(u,0.02,0.15)),F("inter",38),CY); y0=max(y0,150)
    n=len(items); dy=min(100,(590-y0)/n); h=dy-18
    for i,s in enumerate(items):
        col=(cols or [CY,GR,YE,MG,PU,OR])[i%6]; p=back(P(u,a0+i*step,a0+i*step+0.14))
        if p<=0.02: continue
        xo=(1-p)*-60; y=y0+i*dy
        c.rect((x0+xo,y,x1+xo,y+h),12,PANEL,col+(150,),2); c.rect((x0+xo,y,x0+xo+10,y+h),5,col)
        c.text(x0+xo+34,y+h/2,s,F("mono" if mono else "inter",size),TX,'lm')
        if mark=="tick" and p>0.9: check(c,x1-40,y+h/2,col,0.9,4)
def cards(c,u,items,ncol,y0=120,y1=580,x0=60,x1=1220,gap=24,a0=0.05,step=0.1,tsize=32,ssize=21):
    n=len(items); nrow=(n+ncol-1)//ncol; w=(x1-x0-gap*(ncol-1))/ncol; h=(y1-y0-gap*(nrow-1))/nrow
    for i,(ti,su,col) in enumerate(items):
        r,k=divmod(i,ncol); p=back(P(u,a0+i*step,a0+i*step+0.15))
        if p<=0.05: continue
        cx=x0+k*(w+gap)+w/2; cy=y0+r*(h+gap)+h/2; ww,hh=w*p,h*p
        c.glowrect((cx-ww/2,cy-hh/2,cx+ww/2,cy+hh/2),16,col,12,0.3); c.rect((cx-ww/2,cy-hh/2,cx+ww/2,cy+hh/2),16,PANEL,col+(200,),2)
        if p>0.85:
            nl=len(su.split("\n")) if su else 0; ty=cy-(tsize*0.25+nl*ssize*0.6 if su else 0)+ (tsize*0.1 if su else 0)
            c.text(cx,ty,ti,F("inter",tsize),col)
            if su:
                for j,l in enumerate(su.split("\n")): c.text(cx,ty+tsize*0.8+ssize*0.5+j*(ssize+6),l,F("interm",ssize),DIM)
def term(c,t,u,steps,box=(100,90,1180,590),title="bash — stacks@linux",fs=26,a0=0.05,a1=0.92):
    c.glowrect(box,16,GR,16,0.15); c.rect(box,16,TERM,BORD,2)
    c.rect((box[0],box[1],box[2],box[1]+40),16,(20,28,46)); c.rect((box[0],box[1]+20,box[2],box[1]+40),0,(20,28,46))
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(box[0]+28+i*22,box[1]+20,6,col)
    c.text((box[0]+box[2])/2,box[1]+20,title,F("monor",16),DIM)
    lens=[(len(s[1])*0.035+0.12) if s[0]=="cmd" else 0.12 for s in steps]; tot=sum(lens); cw=fs*0.602
    pos=a0; y=box[1]+80; cur=None
    for (kind,txt,*rest),L in zip(steps,lens):
        d=(a1-a0)*L/tot; s0,s1=pos,pos+d; pos=s1
        if u<s0: break
        if kind=="cmd":
            pre=rest[0] if rest else "stacks@linux:~$ "
            c.text(box[0]+30,y,pre,F("mono",fs),GR,'lm'); tt=typed(txt,P(u,s0,s1)); c.text(box[0]+30+len(pre)*cw,y,tt,F("mono",fs),TX,'lm'); cur=(box[0]+30+(len(pre)+len(tt))*cw+4,y)
        else:
            col=rest[0] if rest else CY
            for j,l in enumerate(txt.split("\n")): c.text(box[0]+30,y+j*(fs*1.45),l,F("mono",fs),col,'lm')
            y+=fs*1.45*(len(txt.split("\n"))-1); cur=None
        y+=fs*1.6
    if cur and int(t*2)%2==0: c.rect((cur[0],cur[1]-fs*0.6,cur[0]+fs*0.6,cur[1]+fs*0.6),2,GR)
def pairs(c,u,items,sd=0):
    for i,(a,b) in enumerate(items):
        y=130+i*150; p=back(P(u,0.05+i*0.25,0.2+i*0.25))
        if p<=0.05: continue
        c.rect((60,y,590,y+100),14,(60,24,30),RD+(200,),2); crossm(c,92,y+50,RD,0.9,4); c.text(130,y+50,a,F("inter",27),TX,'lm')
        pa=eo(P(u,0.14+i*0.25,0.24+i*0.25)); c.line([(600,y+50),(600+60*pa,y+50)],DIM,4)
        pb=back(P(u,0.2+i*0.25,0.34+i*0.25))
        if pb>0.05: c.glowrect((670,y,1220,y+100),14,GR,10,0.3); c.rect((670,y,1220,y+100),14,(14,50,34),GR+(220,),2); check(c,705,y+50,GR,0.9,4); c.text(745,y+50,b,F("inter",27),TX,'lm')
