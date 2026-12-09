from ncommon import *
import script_text
CAPS={s['id']:s['cap'] for s in script_text.SCENES}
BASE=make_base()
SECT={}
def sect(a,b,name):
    for i in range(a,b+1): SECT[f"b{i:02d}"]=name
sect(1,3,"intro"); sect(4,9,"what-is-linux"); sect(10,12,"distros"); sect(13,19,"terminal"); sect(20,22,"everything-is-a-file"); sect(23,34,"file-system"); sect(35,39,"paths"); sect(40,42,"demo"); sect(43,48,"wrap-up")
def chrome(c,sid):
    c.rect((0,0,W,44),0,(15,21,36))
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(26+i*22,22,6,col)
    c.text(640,22,"simple-stacks — linux-basics › "+SECT.get(sid,"intro"),F("monor",16),DIM)
    c.rect((0,684,W,H),0,(15,21,36)); c.rect((14,692,190,712),10,CY); c.text(102,702,"● SIMPLE STACKS",F("mono",13),(8,12,20))
    c.text(W-130,702,"Linux · Video 1",F("monor",14),DIM)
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
def term(c,t,u,steps,box=(100,90,1180,590),title="bash — subbu@linux",fs=26,a0=0.05,a1=0.92):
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
            pre=rest[0] if rest else "subbu@linux:~$ "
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
# ---- explorer + folder cards
EXP=["home","root","etc","var","bin","usr","tmp","dev","proc","boot","opt","lib"]
ECOL=[CY,YE,GR,YE,MG,PU,PU,OR,CY,RD,GR,MG]
def explorer(c,u,hl=(),a0=-1.0,x0=30,step=0.04):
    c.rect((x0,66,x0+330,604),14,PANEL,BORD,1); c.text(x0+20,88,"EXPLORER",F("mono",13),DIM,'lm'); c.text(x0+20,118,"▾  /",F("mono",22),CY,'lm')
    for i,n in enumerate(EXP):
        p=P(u,a0+i*step,a0+i*step+0.1)
        if p<=0: continue
        y=152+i*37; col=ECOL[i]; xo=x0+36+(1-eo(p))*-24
        if n in hl: c.rect((x0+8,y-16,x0+322,y+16),7,col+(45,),col+(170,),1)
        c.rect((xo,y-9,xo+22,y+9),4,col); c.rect((xo,y-12,xo+11,y-6),2,col)
        c.text(xo+34,y,"/"+n,F("mono",21),col if n in hl else TX,'lm')
def fcard(c,u,title,col,sub,lines,x0=400,x1=1245,a=0.04):
    panel(c,(x0,76,x1,596),col,18,0.18)
    pf=back(P(u,a,a+0.12)); c.rect((x0+26,104,x0+26+52*pf,104+36*pf),7,col); c.rect((x0+26,97,x0+26+24*pf,108),3,col)
    if pf>0.5: c.glow(x0+100,124,title,F("mono",50),col,blur=10,anchor='lm')
    c.text(x0+28,184,typed(sub,P(u,a+0.1,a+0.3)),F("inter",25),DIM,'lm')
    c.rect((x0+22,224,x1-22,580),12,TERM,BORD,1)
    for i,l in enumerate(lines):
        pa=P(u,a+0.3+i*0.11,a+0.42+i*0.11); c.text(x0+46,268+i*78,typed(l,pa),F("mono",29),col if i==0 else TX,'lm')
def folder(hl,title,idx,sub,lines):
    def f(c,t,u): explorer(c,u,hl=hl); fcard(c,u,title,ECOL[idx],sub,lines)
    return f
# ---- scenes
def b01(c,t,u):
    hero(c,t,u,"LINUX",None,CY,170,230); c.text(640,370,typed("runs most of the internet",P(u,0.25,0.5)),F("inter",42),TX)
    pillrow(c,u,["servers","the cloud","Android","routers"],470,0.5,0.1,70,18,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==0 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,col+(200,) if i==0 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i==0 else DIM,'lm')
    if u>0.8: c.text(640,610,"◀  you are here: video 1",F("inter",22),GR) if False else None
def b03(c,t,u): bul(c,u,["1  What Linux is, and why use it","2  Distributions and the terminal","3  The file system, folder by folder","4  Paths and hidden files","5  A demo and a quiz"],title="What we will cover",step=0.15)
def b04(c,t,u):
    c.text(640,92,"Linux = the kernel",F("inter",38),CY)
    for i,s in enumerate(["your programs","the shell","your files"]):
        p=back(P(u,0.05+i*0.08,0.2+i*0.08)); 
        if p>0.05: x=240+i*400; c.rect((x-130*p,140,x+130*p,200),12,PANEL,PU,2); 
        if p>0.85: c.text(x,170,s,F("inter",22),PU)
    pk=back(P(u,0.3,0.5))
    if pk>0.05: c.glowrect((380,300,900,400),18,CY,14,0.5); c.rect((380,300,900,400),18,PANEL,CY,3); c.text(640,350,"KERNEL",F("mono",52*pk),CY)
    for i,s in enumerate(["CPU","memory","disk","devices"]):
        p=back(P(u,0.5+i*0.07,0.65+i*0.07))
        if p>0.05:
            x=190+i*300; c.line([(640,400),(x,470)],MG+(160,),3); c.rect((x-100*p,470,x+100*p,534),12,PANEL,MG,2)
            if p>0.85: c.text(x,502,s,F("inter",24),MG)
    for x in (240,640,1040): c.line([(x,200),(640 if x!=640 else x,300)],PU+(150,),3) if u>0.3 else None
    if u>0.85: c.text(640,580,"decides who gets the CPU, the memory and the disk",F("interm",22),DIM)
def b05(c,t,u):
    L=[("your programs",PU),("shell  (bash)",GR),("kernel  (Linux)",CY),("hardware",MG)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.14,0.22+i*0.14)); 
        if p<=0.05: continue
        y=100+i*118; w=380*p; c.glowrect((640-w,y,640+w,y+92),16,col,12,0.3); c.rect((640-w,y,640+w,y+92),16,PANEL,col,3)
        if p>0.85: c.text(640,y+46,s,F("inter",36),col)
    pa=P(u,0.7,0.95)
    if pa>0: c.line([(1120,120),(1120,120+360*pa)],YE,5); c.text(1120,520,"command",F("mono",20),YE) if pa>0.9 else None
def b06(c,t,u):
    c.line([(80,350),(80+1120*eo(P(u,0.05,0.3)),350)],CY,4)
    ev=[("1991","Linus Torvalds shares\na free kernel",CY),("1992","released under\nthe GPL licence",GR),("2008","first Android phone\n(Linux kernel)",YE),("today","thousands of\ncontributors",MG)]
    for i,(y_,s,col) in enumerate(ev):
        p=back(P(u,0.25+i*0.15,0.42+i*0.15)); 
        if p<=0.05: continue
        x=170+i*313; c.circle(x,350,14*p,col)
        up=i%2==0; by=170 if up else 400; c.line([(x,350),(x,by+(130 if up else 0))],col+(160,),2)
        c.glowrect((x-140,by,x+140,by+130),14,col,10,0.25); c.rect((x-140,by,x+140,by+130),14,PANEL,col,2)
        if p>0.85:
            c.text(x,by+30,y_,F("mono",30),col)
            for j,l in enumerate(s.split("\n")): c.text(x,by+72+j*26,l,F("interm",21),TX)
def b07(c,t,u):
    cards(c,u,[("read the code","anyone can look inside",CY),("change it","adapt it for anything",GR),("share it","pass it on, for free",YE)],3,y0=150,y1=400,step=0.15)
    if u>0.6: c.text(640,500,typed("free to use   •   from tiny devices to supercomputers",P(u,0.6,0.9)),F("inter",28),TX)
def b08(c,t,u): cards(c,u,[("web servers","",CY),("every major cloud","",GR),("Android phones","",YE),("routers + smart TVs","",MG),("cars","",PU),("supercomputers","",OR)],3,y0=130,y1=560,step=0.12,tsize=30)
def b09(c,t,u): bul(c,u,["stable, secure and fast","free to use and change","tools for servers and automation","Docker and Kubernetes = Linux"],title="Why developers love it",mark="tick")
def b10(c,t,u):
    c.text(640,92,"A distribution (distro)",F("inter",38),CY)
    items=[("kernel",CY),("tools",GR),("package\nmanager",YE),("desktop",MG)]
    for i,(s,col) in enumerate(items):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12)); x=100+i*230
        if p>0.05:
            c.rect((x,200,x+170*p,300),14,PANEL,col,2)
            if p>0.85:
                for j,l in enumerate(s.split("\n")): c.text(x+85,250+(j-0.5*(s.count("\n")))*28,l,F("inter",24),col)
        if i<3 and p>0.9: c.text(x+200,250,"+",F("mono",40),DIM)
    pe=back(P(u,0.6,0.8))
    if pe>0.05:
        c.text(1070,250,"=",F("mono",44),DIM); c.glowrect((1010,330,1250,420),14,OR,10,0.4); c.rect((1010,330,1250,420),14,PANEL,OR,3); c.text(1130,375,"DISTRO",F("mono",30*pe),OR) 
    if u>0.8: c.text(640,520,"kernel = engine      distro = the whole car",F("inter",30),TX)
def b11(c,t,u): cards(c,u,[("Ubuntu","friendly\nvery popular",OR),("Debian","rock solid\nstable",RD),("Fedora / RHEL","common in\ncompanies",CY),("Arch","build it\nyourself",PU),("Alpine","tiny, great\nfor containers",GR)],5,y0=150,y1=480,step=0.12,tsize=26,ssize=19,gap=14)
def b12(c,t,u):
    p=back(P(u,0.04,0.2)); 
    if p>0.05: c.glowrect((140,110,1140,320),20,OR,16,0.3); c.rect((140,110,1140,320),20,PANEL,OR,3); c.glow(640,190,"Ubuntu",F("mono",70*p),OR,blur=10); c.text(640,270,"the best first distro",F("inter",30),TX)
    bul(c,u,[],) if False else None
    for i,s in enumerate(["biggest community","most tutorials","laptops, servers and cloud"]):
        pp=back(P(u,0.35+i*0.15,0.5+i*0.15))
        if pp>0.05: x=60+i*400; c.rect((x,380,x+370*pp,470),14,PANEL,GR,2); (c.text(x+185,425,s,F("inter",20),TX) if pp>0.85 else None); (check(c,x+30,425,GR,0.8,4) if pp>0.85 else None)
    if u>0.8: c.text(640,540,"the commands work on almost every distro",F("interm",24),DIM)
def b13(c,t,u):
    L=[("TERMINAL  the window you type in",(40,100,1240,590),CY),("SHELL  reads your commands",(140,200,1140,540),GR),("bash  the most common shell",(260,300,1020,490),YE)]
    for i,(s,b,col) in enumerate(L):
        p=P(u,0.05+i*0.2,0.25+i*0.2)
        if p<=0: continue
        cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2; hw,hh=(b[2]-b[0])/2*eo(p),(b[3]-b[1])/2*eo(p)
        c.glowrect((cx-hw,cy-hh,cx+hw,cy+hh),16,col,12,0.2); c.rect((cx-hw,cy-hh,cx+hw,cy+hh),16,None,col,3)
        if p>0.8: c.text(cx,b[1]+34,s,F("inter",26),col)
def b14(c,t,u): bul(c,u,["fast and repeatable","can be automated with scripts","servers often have no desktop at all"],title="Why use the terminal?")
def b15(c,t,u):
    s="subbu@linux:~$"; segs=[("subbu",CY),("@",DIM),("linux",GR),(":",DIM),("~",YE),("$",MG)]; cw=56*0.602; x=640-len(s)*cw/2
    labs={0:"username",2:"computer name",4:"current folder",5:"ready!"}
    ox=x
    for i,(sg,col) in enumerate(segs):
        p=back(P(u,0.05+i*0.07,0.2+i*0.07)); 
        if p>0.1: c.glow(x+len(sg)*cw/2,200,sg,F("mono",56),col,blur=8)
        if i in labs and P(u,0.45+list(labs).index(i)*0.1,0.6+list(labs).index(i)*0.1)>0:
            pl=eo(P(u,0.45+list(labs).index(i)*0.1,0.6+list(labs).index(i)*0.1)); cx=x+len(sg)*cw/2
            c.line([(cx,240),(cx,240+90*pl)],col+(200,),3)
            if pl>0.9: c.text(cx,350+(40 if i in (2,5) else 0),labs[i],F("inter",26),col)
        x+=len(sg)*cw
    if u>0.8: c.text(640,520,"~  is short for your home folder",F("inter",30),TX)
def b16(c,t,u):
    parts=[("ls",CY,"command"),("-l",YE,"option"),("/home",MG,"argument")]; cw=70*0.602; s="ls -l /home"; x=640-len(s)*cw/2
    for i,(sg,col,lab) in enumerate(parts):
        p=back(P(u,0.05+i*0.1,0.2+i*0.1)); 
        if p>0.1: c.glow(x+len(sg)*cw/2,200,sg,F("mono",70),col,blur=9)
        pl=eo(P(u,0.4+i*0.15,0.55+i*0.15)); cx=x+len(sg)*cw/2
        if pl>0: c.line([(cx,250),(cx,250+70*pl)],col+(200,),3)
        if pl>0.9:
            c.text(cx,350,lab,F("inter",28),col); c.text(cx,392,["what to run","how it acts","the target"][i],F("interm",21),DIM)
        x+=(len(sg)+1)*cw
    if u>0.85: c.text(640,520,"list files, in long format, in /home",F("inter",28),TX)
def b17(c,t,u):
    cards(c,u,[("TAB","auto-complete\nnames",CY),("↑","bring back\nold commands",GR),("man ls","read the\nmanual",YE)],3,y0=150,y1=450,step=0.16,tsize=50,ssize=24)
    if u>0.75: c.text(640,540,"use them from day one",F("inter",32),TX)
def b18(c,t,u): cards(c,u,[("pwd","print the current folder",CY),("ls","list what is inside",GR),("cd","change folder",YE)],3,y0=170,y1=470,step=0.18,tsize=56,ssize=22)
def b19(c,t,u): cards(c,u,[(".","this folder",CY),("..","parent folder\n(one level up)",GR),("~","your home folder",YE),("/","the root of everything",MG)],4,y0=170,y1=450,step=0.14,tsize=70,ssize=21,gap=18)
def b20(c,t,u):
    sat=[("documents",160,130),("folders",640,110),("keyboard",1120,130),("disks",160,520),("programs",640,540),("hardware",1120,520)]
    for i,(s_,x,y) in enumerate(sat):
        pl=eo(P(u,0.25+i*0.09,0.4+i*0.09)); col=[GR,YE,MG,PU,OR,CY][i]
        if pl>0: c.line([(640,330),(640+(x-640)*pl,330+(y-330)*pl)],col+(190,),3)
        pn=back(P(u,0.32+i*0.09,0.46+i*0.09))
        if pn>0.05: c.rect((x-110*pn,y-30,x+110*pn,y+30),14,PANEL,col,2); (c.text(x,y,s_,F("inter",24),col) if pn>0.85 else None)
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glowrect((400,270,880,390),22,CY,16,0.5); c.rect((400,270,880,390),22,PANEL,CY,3); c.text(640,330,"everything is a file",F("inter",34*p),CY)
def b21(c,t,u):
    panel(c,(60,100,610,580),RD,18,0.12); panel(c,(670,100,1220,580),GR,18,0.15)
    c.text(335,150,"Windows",F("inter",32),RD); c.text(945,150,"Linux",F("inter",32),GR)
    for i,(s,x) in enumerate([("C:\\",190),("D:\\",480)]):
        p=back(P(u,0.1+i*0.1,0.25+i*0.1)); 
        if p>0.05: c.rect((x-80*p,260,x+80*p,330),12,PANEL,RD,2); (c.text(x,295,s,F("mono",32),RD) if p>0.85 else None)
    if u>0.3: c.text(335,420,"separate drives",F("inter",28),DIM)
    p=back(P(u,0.4,0.55))
    if p>0.05: c.glowrect((880,230,1010,300),12,GR,8,0.4); c.rect((880,230,1010,300),12,PANEL,GR,2); c.text(945,265,"/",F("mono",44*p),GR)
    for i,x in enumerate([760,880,1000,1120]):
        pl=eo(P(u,0.55+i*0.06,0.7+i*0.06))
        if pl>0: c.line([(945,300),(945+(x-945)*pl,300+80*pl)],GR+(180,),2); c.rect((x-45,380,x+45,420),8,PANEL,GR,2) if pl>0.95 else None
    if u>0.8: c.text(945,500,"one single tree",F("inter",28),TX)
def b22(c,t,u):
    p=back(P(u,0.03,0.15))
    if p>0.05: c.circle(640,150,44*p,PANEL,CY,3); c.glow(640,150,"/",F("mono",54*p),CY,blur=8)
    names=["home","etc","var","bin","usr","tmp","dev","proc"]; cols=[CY,GR,YE,MG,PU,PU,OR,CY]
    for i,n in enumerate(names):
        x=95+i*155; pl=eo(P(u,0.15+i*0.07,0.27+i*0.07)); pn=back(P(u,0.2+i*0.07,0.34+i*0.07))
        if pl>0: c.line([(640,194),(640+(x-640)*pl,194+(300-194)*pl)],cols[i]+(190,),3)
        if pn>0.05: c.glowrect((x-62*pn,300,x+62*pn,360),12,cols[i],8,0.35); c.rect((x-62*pn,300,x+62*pn,360),12,PANEL,cols[i],2); (c.text(x,330,"/"+n,F("mono",22),cols[i]) if pn>0.85 else None)
    if u>0.8: c.text(640,470,"short names, and a little strange",F("inter",30),TX)
b23=folder(("home",),"/home",0,"personal files for every user",["/home/subbu/","├─ Documents/","├─ Downloads/","└─ .bashrc"])
b24=folder(("root",),"/root",1,"private folder of the administrator",["/root/","├─ .bashrc","├─ .ssh/","└─ only for the root user"])
b25=folder(("etc",),"/etc",2,"configuration files, mostly plain text",["/etc/","├─ hosts","├─ passwd","└─ ssh/sshd_config"])
b26=folder(("var",),"/var",3,"data that changes: logs first",["/var/","├─ log/syslog","├─ log/auth.log","└─ lib/   (app data)"])
b27=folder(("bin",),"/bin  /sbin",4,"essential programs and system tools",["/bin/ls","/bin/cp","/bin/cat","/sbin/reboot"])
b28=folder(("usr",),"/usr",5,"installed software and libraries",["/usr/","├─ bin/   (programs)","├─ lib/   (libraries)","└─ share/ (docs)"])
b29=folder(("tmp",),"/tmp",6,"temporary files, cleared often",["/tmp/","├─ upload.part","├─ cache123","└─ wiped on reboot"])
b30=folder(("dev",),"/dev",7,"devices appear as files",["/dev/","├─ sda   (disk)","├─ tty   (terminal)","└─ null  (black hole)"])
b31=folder(("proc",),"/proc  /sys",8,"a live window into the kernel",["/proc/cpuinfo","/proc/meminfo","/sys/  (kernel info)","not real files on disk"])
b32=folder(("boot",),"/boot",9,"files needed to start the system",["/boot/","├─ vmlinuz  (kernel)","├─ grub/  (boot loader)","└─ do not delete!"])
b33=folder(("opt",),"/opt /mnt /media",10,"optional software and attached disks",["/opt/    third-party apps","/mnt/    attach disks","/media/  USB sticks","         (auto-mounted)"])
b34=folder(("lib",),"/lib",11,"shared libraries programs need",["/lib/","├─ libc.so.6","├─ modules/","└─ leave it to the system"])
def b35(c,t,u):
    c.text(640,92,"Absolute path",F("inter",38),CY)
    parts=[("/",CY),("home",GR),("/",CY),("subbu",YE),("/",CY),("notes.txt",MG)]; cw=48*0.602; s="".join(p for p,_ in parts); x=640-len(s)*cw/2
    for i,(sg,col) in enumerate(parts):
        p=back(P(u,0.05+i*0.07,0.2+i*0.07)); 
        if p>0.1: c.glow(x+len(sg)*cw/2,190,sg,F("mono",48),col,blur=7)
        x+=len(sg)*cw
    for i,(s,col) in enumerate([("/",CY),("home",GR),("subbu",YE),("notes.txt",MG)]):
        p=back(P(u,0.4+i*0.12,0.55+i*0.12)); x=170+i*300
        if p>0.05: c.rect((x-110*p,300,x+110*p,370),14,PANEL,col,2); (c.text(x,335,s,F("mono",26),col) if p>0.85 else None)
        if i<3 and p>0.9: c.line([(x+115,335),(x+175,335)],DIM,3)
    if u>0.8: c.text(640,480,"starts at the root: works from anywhere",F("inter",30),TX)
def b36(c,t,u):
    c.text(640,92,"Relative path",F("inter",38),CY)
    panel(c,(100,140,1180,230),YE,14,0.15); c.text(640,185,"you are here:  /home/subbu",F("mono",30),YE)
    rows=[("notes.txt","= /home/subbu/notes.txt",GR),("../","= /home   (up one level)",CY),("docs/a.txt","= /home/subbu/docs/a.txt",MG)]
    for i,(a,b,col) in enumerate(rows):
        p=back(P(u,0.2+i*0.2,0.38+i*0.2)); y=290+i*96
        if p>0.05: c.rect((100,y,1180,y+72),12,PANEL,col+(180,),2); (c.text(140,y+36,a,F("mono",28),col,'lm') if p>0.85 else None); (c.text(520,y+36,b,F("mono",26),TX,'lm') if p>0.85 else None)
def b37(c,t,u): term(c,t,u,[("cmd","pwd"),("out","/home/subbu",YE),("cmd","cd .."),("cmd","pwd","subbu@linux:/home$ "),("out","/home",YE),("cmd","cd ~"),("cmd","cd -","subbu@linux:~$ "),("out","/home",YE)],fs=24)
def b38(c,t,u): term(c,t,u,[("cmd","ls"),("out","Documents  Downloads  notes.txt"),("cmd","ls -a"),("out",".   ..   .bashrc   .profile   Documents   Downloads   notes.txt",YE)],fs=26)
def b39(c,t,u): bul(c,u,["Linux is case sensitive:  Notes.txt ≠ notes.txt","no drive letters: one tree","avoid spaces: use - or _"],title="Three rules",mono=False,step=0.2,size=27)
def b40(c,t,u): term(c,t,u,[("cmd","cd /"),("cmd","ls","subbu@linux:/$ "),("out","bin   boot   dev   etc   home   lib   opt\nproc  root   sbin  tmp   usr   var",CY),("cmd","pwd","subbu@linux:/$ "),("out","/",YE)],fs=26)
def b41(c,t,u): term(c,t,u,[("cmd","cd /etc"),("cmd","pwd","subbu@linux:/etc$ "),("out","/etc",YE),("cmd","ls","subbu@linux:/etc$ "),("out","hosts   passwd   hostname   ssh   fstab",CY),("cmd","cat /etc/hosts","subbu@linux:/etc$ "),("out","127.0.0.1   localhost",GR)],fs=24)
def b42(c,t,u): term(c,t,u,[("cmd","cd ~"),("cmd","ls -la","subbu@linux:~$ "),("out","drwxr-xr-x  2 subbu subbu 4096 Dec  9 08:00 Documents\n-rw-r--r--  1 subbu subbu  220 Dec  9 08:00 .bashrc\n-rw-r--r--  1 subbu subbu   42 Dec  9 08:05 notes.txt",CY)],fs=21)
def b43(c,t,u): pairs(c,u,[("Notes.txt = notes.txt","Linux is case sensitive"),("spaces in file names","use - or _ instead"),("edit /etc with no backup","copy the file first")])
def b44(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which folder holds configuration files?","2. Which command shows the current folder?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3)); 
        if p>0.05: c.glowrect((100,200+i*140,1180,300+i*140),16,[YE,GR][i],10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,[YE,GR][i],2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b45(c,t,u):
    L=["1.  /etc","2.  pwd","3.  /tmp: the folder for temporary files","4.  absolute path: starts at the root"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("inter",28),TX,'lm') if p>0.85 else None)
def b46(c,t,u): pairs(c,u,[("Linux is only for experts","beginners use it daily"),("Linux is only a terminal","many distros have a desktop"),("Linux is only for servers","laptops and phones too")])
def b47(c,t,u): bul(c,u,["Linux = kernel, packaged as distros","the shell reads your commands","everything is a file, in one tree","/home  /etc  /var  /bin  /tmp","absolute and relative paths"],title="Recap",mark="tick",size=28)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: essential Linux commands",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,49)}
def frame(sid,t,u):
    c=C(BASE); SC[sid](c,t,u); chrome(c,sid); return c.out()
