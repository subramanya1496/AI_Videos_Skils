from neon8 import *
import neon8
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F8(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=f"nano — {name}",a0=0.1)
def b01(c,t,u):
    hero(c,t,u,"#!/bin/bash",None,CY,100,200); c.text(640,330,typed("write once · run anywhere",P(u,0.25,0.5)),F("inter",40),TX)
    pillrow(c,u,["variables","if","loops","functions"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==7 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<8 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<8 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  Your first script","2  Variables, arguments, input","3  if and loops","4  Functions and safer scripts","5  Real examples + common errors"],title="What we will cover",step=0.15)
def b04(c,t,u):
    cards(c,u,[("commands","typed once\nin a file",CY),("shell","runs them\ntop to bottom",GR),("result","run it as often\nas you like",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=24,gap=30)
b05=F8("hello.sh",["#!/bin/bash","echo \"Hello from my script\"","echo \"Today is\" $(date +%F)"],fs=28)
def b06(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glow(640,170,"#!/bin/bash",F("mono",84*p),CY,blur=12,k=0.9)
    for i,(s,col) in enumerate([("#!  =  shebang",YE),("tells the system which program runs the file",GR),("must be the very first line",MG)]):
        pp=back(P(u,0.3+i*0.2,0.45+i*0.2))
        if pp>0.05: c.rect((140,290+i*90,1140,365+i*90),14,PANEL,col,2); (c.text(640,327+i*90,s,F("inter",30),TX) if pp>0.85 else None)
b07=T([("cmd","chmod +x hello.sh"),("cmd","./hello.sh"),("out","Hello from my script\nToday is 2026-12-13",CY),("cmd","bash hello.sh"),("out","(works without chmod too)",YE),("out","(illustrative output)",DIM)],fs=24)
b08=F8("hello.sh",["#!/bin/bash","# print a greeting for the user","echo \"Hello\"   # a comment can follow","# lines starting with # are ignored"],fs=26,col=CY)
b09=F8("vars.sh",["#!/bin/bash","name=stacks","echo \"Hello, $name\"","# no spaces around ="],fs=28)
b10=F8("date.sh",["#!/bin/bash","today=$(date +%Y-%m-%d)","echo \"Backup $today\"","# output: Backup 2026-12-13"],fs=26)
def b11(c,t,u): cards(c,u,[("$1","first argument",CY),("$2","second argument",GR),("$0","script name",YE),("$#","how many",MG),("$@","all of them",OR)],5,y0=160,y1=440,step=0.12,tsize=48,ssize=22,gap=14)
b12=T([("cmd","cat greet.sh"),("out","#!/bin/bash\necho \"Hello $1\"",GR),("cmd","./greet.sh Maya"),("out","Hello Maya",CY),("cmd","./greet.sh Ben"),("out","Hello Ben",CY)],fs=24)
b13=F8("ask.sh",["#!/bin/bash","read -p \"Your name: \" name","echo \"Hi $name\""],fs=28)
b14=T([("cmd","ls /home"),("cmd","echo $?"),("out","0   (success)",GR),("cmd","ls /nonexistent"),("cmd","echo $?"),("out","2   (a problem)",RD)],fs=24)
b15=F8("check.sh",["if [ -f notes.txt ]; then","    echo \"found\"","fi","# fi = if backwards"],fs=28)
def b16(c,t,u): cards(c,u,[("-f","file exists",CY),("-d","folder exists",GR),("-z","string empty",YE),("=","strings equal",MG),("-eq -gt -lt","number compare",OR)],5,y0=160,y1=440,step=0.12,tsize=34,ssize=22,gap=14)
b17=F8("grade.sh",["if [ $score -gt 90 ]; then","    echo A","elif [ $score -gt 80 ]; then","    echo B","else","    echo C","fi"],fs=24)
def b18(c,t,u): pairs(c,u,[("[-f file]  no spaces","[ -f file ]  spaces inside"),("name = stacks  (spaces)","name=stacks  (no spaces)")])
b19=T([("cmd","mkdir backup && cd backup"),("out","(cd runs only if mkdir worked)",GR),("cmd","ls /nonexistent || echo \"failed\""),("out","failed",YE),("out","&& = and then     || = or else",DIM)],fs=22)
b20=F8("loop.sh",["for name in anna ben carl; do","    echo \"$name\"","done","# done closes a loop"],fs=28)
b21=F8("files.sh",["for f in *.txt; do","    echo \"$f\"","done","# * = every .txt file here"],fs=28)
b22=F8("count.sh",["count=1","while [ $count -le 3 ]; do","    echo $count","    count=$((count + 1))","done"],fs=26)
b23=T([("cmd","echo $((5 + 3))"),("out","8",CY),("cmd","a=4; b=6"),("cmd","echo $((a * b))"),("out","24",CY),("out","whole numbers only",YE)],fs=26)
b24=F8("func.sh",["say_hi() {","    echo \"Hi from a function\"","}","say_hi"],fs=28)
b25=F8("func2.sh",["say_hello() {","    echo \"Hello $1\"","}","say_hello Maya","say_hello Ben"],fs=26)
def b26(c,t,u): cards(c,u,[("exit 0","success",GR),("exit 1","failure",RD),("other tools","read the code",CY)],3,y0=150,y1=420,step=0.2,tsize=44,ssize=28,gap=30)
b27=F8("safe.sh",["#!/bin/bash","set -e","# stop if any command fails","set -u","# stop on unset variables"],fs=26,col=YE)
def b28(c,t,u): pairs(c,u,[("rm $file   (my notes breaks)","rm \"$file\"   (quoted)"),("for f in $list","for f in \"$list\"")])
b29=T([("cmd","bash -x script.sh"),("out","+ name=stacks\n+ echo 'Hello stacks'\nHello stacks",CY),("out","every command shown with +",YE)],fs=26)
b30=F8("backup.sh",["if [ $# -lt 1 ]; then","    echo \"Usage: backup.sh folder\"","    exit 1","fi"],fs=26,col=YE)
b31=T([("cmd","echo \"started\" >> backup.log"),("out","(append a line to the log)",GR),("cmd","./backup.sh >> backup.log 2>&1"),("out","errors go to the same log",YE)],fs=22)
b32=F8("backup.sh",["#!/bin/bash","source=/home/stacks/docs","dest=/home/stacks/backup-$(date +%F)","cp -r \"$source\" \"$dest\"","echo \"backup done\""],fs=24)
b33=F8("watchdog.sh",["#!/bin/bash","systemctl is-active --quiet nginx || \\","  sudo systemctl restart nginx"],fs=26)
b34=F8("rename.sh",["for f in *.txt; do","    mv \"$f\" \"old-$f\"","done","# test with: echo mv ... first"],fs=26)
def b35(c,t,u): bul(c,u,["mkdir -p ~/bin","cp backup.sh ~/bin/  +  chmod +x","~/bin is in PATH (~/.bashrc)","type  backup.sh  from anywhere"],title="Run it from anywhere",mono=True,size=24,step=0.2,mark="tick")
def b36(c,t,u): cards(c,u,[("script","backup.sh",CY),("cron","runs it on a\nschedule",GR),("result","backup every\nnight",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=26,gap=30)
def b37(c,t,u): pairs(c,u,[("run a script you never read","read it first, then run"),("curl ... | bash blindly","download, read, then run")])
def b38(c,t,u): bul(c,u,["1  #!/bin/bash","2  comment: what it does","3  set -e","4  variables","5  functions, then main commands"],title="A tidy script",mono=True,size=26,step=0.15,mark="tick")
b39=T([("cmd","./backup.sh"),("out","bash: ./backup.sh: Permission denied",RD),("cmd","ls -l backup.sh"),("out","-rw-r--r-- ... backup.sh  (no x)",YE),("cmd","chmod +x backup.sh"),("out","fixed",GR)],fs=22)
b40=T([("cmd","backup.sh"),("out","backup.sh: command not found",RD),("cmd","./backup.sh"),("out","(use ./ for the current folder)",GR)],fs=26)
def b41(c,t,u): bul(c,u,["every if  needs  fi","every for/while  needs  done","spaces inside [ ... ]","bash -x  shows where it stops"],title="Syntax error? Check",mono=True,size=26,step=0.2,mark="tick")
b42=T([("cmd","nano hello.sh"),("out","#!/bin/bash\necho \"Hello\"",GR),("cmd","chmod +x hello.sh"),("cmd","./hello.sh"),("out","Hello",CY),("out","(illustrative output)",DIM)],fs=24)
b43=T([("cmd","cat check.sh"),("out","if [ -d \"$1\" ]; then echo found\nelse echo missing; fi",GR),("cmd","./check.sh /etc"),("out","found",CY),("cmd","./check.sh /nope"),("out","missing",YE)],fs=22)
def b44(c,t,u): pairs(c,u,[("name = value   (spaces)","name=value"),("[-f file]   no spaces","[ -f file ]"),("forgot chmod +x","chmod +x script.sh")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. What does  #!/bin/bash  do?","2. How do you read the first argument?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  chooses bash to run it","2.  $1","3.  chmod +x","4.  the for loop"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["script = commands in a file, shebang first","chmod +x, then ./script.sh","variables, arguments ($1), if, loops","always quote \"$variables\"","set -e  and  bash -x  for safety"],title="Recap",mark="tick",size=25)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: SSH and remote servers",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon8.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon8.BASE); neon8.SC[sid](c,t,u); chrome(c,sid); return c.out()
