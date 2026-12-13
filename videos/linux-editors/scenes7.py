from neon7 import *
import neon7
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def b01(c,t,u):
    hero(c,t,u,"$PATH",None,CY,170,200); c.text(640,350,typed("nano · vim · variables · .bashrc",P(u,0.25,0.5)),F("inter",40),TX)
    pillrow(c,u,["nano","vim","export","~/.bashrc"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==6 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<7 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<7 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  nano: the easy editor","2  vim: the basics","3  Environment variables","4  PATH and export","5  .bashrc, aliases, safe habits"],title="What we will cover",step=0.15)
def b04(c,t,u):
    cards(c,u,[("no desktop","servers have\nno mouse",CY),("text files","config is\nplain text",GR),("terminal editor","open · change\nsave · exit",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
def b05(c,t,u): cards(c,u,[("nano","simple\nshortcuts on screen",GR),("vim / vi","powerful\non almost every server",CY)],2,y0=150,y1=420,step=0.2,tsize=52,ssize=28,gap=40)
b06=T([("cmd","nano notes.txt"),("out","  GNU nano     notes.txt\n  (type your text here)\n^O Write Out   ^X Exit   ^W Where Is",CY),("out","^ means the Ctrl key",YE)],fs=24)
def b07(c,t,u): cards(c,u,[("Ctrl+O","save (Enter)",GR),("Ctrl+X","exit",RD),("Ctrl+W","search",CY),("Ctrl+K","cut line",YE),("Ctrl+U","paste",MG)],5,y0=160,y1=440,step=0.12,tsize=34,ssize=24,gap=14)
b08=T([("cmd","nano /etc/hosts"),("out","[ cannot save: permission denied ]",RD),("cmd","sudo nano /etc/hosts"),("out","(root can save)",GR),("out","make a backup first",YE)],fs=24)
def b09(c,t,u): cards(c,u,[("installed","almost everywhere",CY),("tiny","works on small\nservers + containers",GR),("basics only","enough to never\nbe stuck",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
def b10(c,t,u): cards(c,u,[("normal","keys are\ncommands",CY),("insert","keys type\ntext",GR),("command",": then a\ncommand",YE)],3,y0=150,y1=400,step=0.2,tsize=40,ssize=26,gap=30) if True else None
def b11(c,t,u):
    term(c,t,u,[("cmd","vim notes.txt"),("out","(normal mode)",DIM),("out","press  i",YE),("out","-- INSERT --",GR),("out","type your text, then press  Esc",CY)],fs=26,title="vim — notes.txt")
def b12(c,t,u): cards(c,u,[(":w","write (save)",GR),(":q","quit",CY),(":wq","save + quit",YE),(":q!","quit, discard",RD)],4,y0=160,y1=440,step=0.14,tsize=60,ssize=26,gap=18)
def b13(c,t,u): bul(c,u,["press  Esc  (a couple of times)","type  :q!","press  Enter","you are out. nothing saved"],title="Stuck in vim?",mono=True,size=28,step=0.2,mark="tick")
def b14(c,t,u): cards(c,u,[("h j k l","left down up right",CY),("0   $","start / end of line",GR),("gg","top of file",YE),("G","bottom of file",MG)],4,y0=160,y1=440,step=0.14,tsize=44,ssize=22,gap=18)
def b15(c,t,u): cards(c,u,[("x","delete a char",RD),("dd","delete a line",RD),("yy","copy a line",CY),("p","paste",GR),("u","undo",YE),("Ctrl+r","redo",MG)],3,y0=130,y1=540,step=0.12,tsize=52,ssize=26,gap=20)
b16=T([("cmd","/error",""),("out","(jumps to the first match)",CY),("out","n = next match    N = previous",GR),("cmd",":set number",""),("out","line numbers on",YE)],fs=26,title="vim — search",)
b17=T([("cmd","echo \"new line\" >> notes.txt"),("out","(adds a line at the end)",GR),("cmd","cp app.conf app.conf.bak"),("out","backup before you edit",YE)],fs=25)
def b18(c,t,u):
    cards(c,u,[("quick edit","nano",GR),("any server","vim basics",CY)],2,y0=130,y1=400,step=0.25,tsize=40,ssize=52,gap=40)
    if u>0.6: c.text(640,500,"the best editor is the one you use calmly",F("inter",32),YE)
def b19(c,t,u): cards(c,u,[("name","HOME",CY),("value","/home/stacks",GR),("read by","programs you run",YE)],3,y0=150,y1=400,step=0.2,tsize=40,ssize=30,gap=30)
b20=T([("cmd","echo $HOME"),("out","/home/stacks",CY),("cmd","echo $USER"),("out","stacks",CY),("cmd","echo $SHELL"),("out","/bin/bash",CY)],fs=26)
b21=T([("cmd","printenv HOME"),("out","/home/stacks",CY),("cmd","env | grep USER"),("out","USER=stacks",CY),("out","names are usually CAPITALS",YE)],fs=25)
b22=T([("cmd","name=stacks"),("cmd","echo $name"),("out","stacks",CY),("out","no spaces around =",RD),("out","only in this shell",YE)],fs=26)
b23=T([("cmd","name=stacks"),("cmd","bash -c 'echo $name'"),("out","(empty line)",RD),("cmd","export name=stacks"),("cmd","bash -c 'echo $name'"),("out","stacks",GR)],fs=24)
b24=T([("cmd","echo \"$name\""),("out","stacks",GR),("cmd","echo '$name'"),("out","$name",YE),("out","double = expands, single = literal",DIM)],fs=26)
def b25(c,t,u): cards(c,u,[("HOME","home folder",CY),("USER","your name",GR),("SHELL","your shell",YE),("PWD","current folder",MG),("EDITOR","preferred editor",OR),("PATH","where commands live",RD)],3,y0=130,y1=540,step=0.12,tsize=36,ssize=24,gap=20)
def b26(c,t,u):
    c.text(640,100,"PATH = a list of folders, separated by :",F("inter",32),CY)
    for i,(s,col) in enumerate([("/usr/local/bin",CY),("/usr/bin",GR),("/bin",YE),("~/bin",MG)]):
        p=back(P(u,0.1+i*0.15,0.28+i*0.15))
        if p>0.05: c.rect((140,180+i*85,1140,250+i*85),14,PANEL,col,2); (c.text(190,215+i*85,f"{i+1}.  {s}",F("mono",30),col,'lm') if p>0.85 else None)
    if u>0.8: c.text(640,560,"searched top to bottom: first match runs",F("inter",28),TX)
b27=T([("cmd","echo $PATH"),("out","/usr/local/bin:/usr/bin:/bin:/home/stacks/bin",CY),("cmd","which ls"),("out","/usr/bin/ls",GR),("cmd","type ls"),("out","ls is /usr/bin/ls",GR)],fs=23)
b28=T([("cmd","backup.sh"),("out","backup.sh: command not found",RD),("cmd","./backup.sh"),("out","(runs: current folder with ./)",GR),("cmd","/home/stacks/bin/backup.sh"),("out","(runs: full path)",GR)],fs=23)
b29=T([("cmd","export PATH=\"$PATH:$HOME/bin\""),("out","old PATH kept, new folder added at the end",GR),("cmd","backup.sh"),("out","(now works from anywhere)",CY)],fs=24)
def b30(c,t,u): pairs(c,u,[("PATH=/home/stacks/bin","PATH=\"$PATH:/home/stacks/bin\""),("ls: command not found","close terminal, open a new one")])
def b31(c,t,u): pairs(c,u,[("set in a terminal","gone when you close it"),("each new terminal","starts fresh")])
def b32(c,t,u): cards(c,u,[("~/.bashrc","read by bash\nat every new terminal",GR),("hidden file","starts with a dot\nls -a shows it",CY)],2,y0=150,y1=420,step=0.2,tsize=46,ssize=28,gap=40)
b33=T([("cmd","cp ~/.bashrc ~/.bashrc.bak"),("cmd","nano ~/.bashrc"),("out","...(end of file)\nexport EDITOR=nano",GR),("out","Ctrl+O, Enter, Ctrl+X",YE)],fs=24)
b34=T([("cmd","source ~/.bashrc"),("out","(settings applied now)",GR),("cmd","echo $EDITOR"),("out","nano",CY),("out","new terminals load it by themselves",YE)],fs=25)
b35=T([("cmd","alias upd='sudo apt update && sudo apt upgrade'"),("cmd","upd"),("out","(runs both commands)",GR),("out","add the alias line to ~/.bashrc",YE)],fs=22)
b36=T([("cmd","export EDITOR=nano"),("out","used by: crontab -e, git commit",CY),("out","put it in ~/.bashrc",YE)],fs=26)
b37=T([("cmd","TZ=UTC date"),("out","Sun Dec 13 07:00:00 UTC 2026",CY),("cmd","date"),("out","(your normal timezone again)",GR),("out","(illustrative output)",DIM)],fs=24)
def b38(c,t,u): pairs(c,u,[("password written inside code","read it from a variable"),("secrets committed to Git","keep them out of Git"),("env on a shared screen","env prints everything")])
def b39(c,t,u): bul(c,u,["chmod +x ~/bin/backup.sh","export PATH=\"$PATH:$HOME/bin\"","backup.sh  →  runs from anywhere","add the export to ~/.bashrc"],title="Script not found?",mono=True,size=24,step=0.2,mark="tick")
def b40(c,t,u): bul(c,u,["cp app.conf app.conf.bak","sudo nano app.conf","one small change, save","test it  ·  broke? copy the backup back"],title="Edit a config safely",mono=True,size=24,step=0.2,mark="tick")
def b41(c,t,u): bul(c,u,["set in the terminal  →  gone tomorrow","add export line to ~/.bashrc","source ~/.bashrc","survives new terminals"],title="Variable disappeared?",mono=True,size=24,step=0.2,mark="tick")
b42=T([("cmd","nano notes.txt"),("out","(type, Ctrl+O, Enter, Ctrl+X)",GR),("cmd","vim notes.txt"),("out","i  type  Esc  :wq",YE),("out","(illustrative output)",DIM)],fs=25)
b43=T([("cmd","name=stacks; echo $name"),("out","stacks",CY),("cmd","export name; bash -c 'echo $name'"),("out","stacks",CY),("cmd","export PATH=\"$PATH:$HOME/bin\""),("cmd","echo \"export name=stacks\" >> ~/.bashrc"),("out","(illustrative output)",DIM)],fs=20)
def b44(c,t,u): pairs(c,u,[("name = value  (spaces)","name=value  (no spaces)"),("PATH=/new  (overwrites)","PATH=\"$PATH:/new\""),("edited .bashrc, no change","run source ~/.bashrc")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. In nano, which shortcut saves the file?","2. In vim, how do you quit without saving?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  Ctrl+O","2.  Esc  then  :q!","3.  export","4.  ~/.bashrc"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["nano: Ctrl+O saves, Ctrl+X exits","vim: Esc, then :wq","variables hold values, export shares them","PATH lists where commands live","~/.bashrc makes settings permanent"],title="Recap",mark="tick",size=26)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: bash scripting",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon7.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon7.BASE); neon7.SC[sid](c,t,u); chrome(c,sid); return c.out()
