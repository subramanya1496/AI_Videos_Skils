from neon4 import *
import neon4
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def b01(c,t,u):
    hero(c,t,u,"rwx",None,CY,200,200); c.text(640,350,typed("users · groups · permissions · sudo",P(u,0.25,0.5)),F("inter",40),TX)
    pillrow(c,u,["root","sudo","chmod","chown"],450,0.5,0.1,70,16,30)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==3 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<4 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<4 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  Users, groups and root","2  sudo and su","3  Reading permissions (rwx)","4  chmod and chown","5  Good habits, demo and quiz"],title="What we will cover",step=0.15)
def b04(c,t,u):
    pairs(c,u,[("one careless user deletes all","each user limited"),("a hacked program owns the server","program has little access"),("everyone reads everything","private files stay private")])
def b05(c,t,u): cards(c,u,[("name","stacks",CY),("user ID","1000",GR),("home","/home/stacks",YE)],3,y0=150,y1=420,step=0.16,tsize=40,ssize=34)
b06=T([("cmd","whoami"),("out","stacks",CY),("cmd","id"),("out","uid=1000(stacks) gid=1000(stacks)\ngroups=1000(stacks),27(sudo)",YE)],fs=24)
def b07(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glowrect((340,110,940,270),22,RD,16,0.5); c.rect((340,110,940,270),22,(40,14,20),RD,4); c.glow(640,190,"root",F("mono",90*p),RD,blur=12,k=0.9)
    for i,(s,col) in enumerate([("user ID 0",YE),("can do anything",CY),("use rarely, carefully",GR)]):
        pp=back(P(u,0.3+i*0.15,0.45+i*0.15))
        if pp>0.05: c.rect((200,320+i*85,1080,390+i*85),14,PANEL,col,2); (c.text(640,355+i*85,s,F("inter",30),col) if pp>0.85 else None)
def b08(c,t,u): cards(c,u,[("regular users","UID 1000+\nhome folder, can log in",CY),("system users","run services\nno login, limited access",GR)],2,y0=150,y1=430,step=0.2,tsize=38,ssize=24,gap=40)
b09=T([("cmd","head -n 2 /etc/passwd"),("out","root:x:0:0:root:/root:/bin/bash\nstacks:x:1000:1000::/home/stacks:/bin/bash",CY),("out","name:x:UID:GID:info:home:shell",YE)],fs=21)
b10=T([("cmd","cat /etc/shadow"),("out","cat: Permission denied",RD),("cmd","sudo cat /etc/shadow"),("out","stacks:$6$x7k...hash...:19700:...",YE),("out","hashes, never plain passwords",DIM)],fs=24)
def b11(c,t,u):
    c.glowrect((440,110,840,210),18,PU,12,0.4); c.rect((440,110,840,210),18,PANEL,PU,3); c.text(640,160,"group: developers",F("inter",30),PU)
    for i,(n,col) in enumerate([("alice",CY),("bob",GR),("stacks",YE)]):
        p=back(P(u,0.2+i*0.15,0.35+i*0.15)); x=240+i*400
        if p>0.05: c.line([(640,210),(640+(x-640)*eo(P(u,0.2+i*0.15,0.33+i*0.15)),210+130*eo(P(u,0.2+i*0.15,0.33+i*0.15)))],col+(180,),3); c.rect((x-110*p,340,x+110*p,410),14,PANEL,col,2); (c.text(x,375,n,F("inter",30),col) if p>0.85 else None)
    if u>0.7: c.text(640,520,"give access to the group, not to each person",F("inter",30),TX)
b12=T([("cmd","groups"),("out","stacks sudo",CY),("cmd","sudo usermod -aG developers alice"),("out","(alice joins developers)",GR)],fs=24)
b13=T([("cmd","sudo adduser alex"),("out","Adding user 'alex' ...\nCreating home directory /home/alex\nNew password:",CY),("out","adduser = friendly,  useradd = low level",DIM)],fs=23)
b14=T([("cmd","passwd"),("out","Changing password for stacks.\nNew password: (nothing shows)",YE),("cmd","sudo passwd alex"),("out","(set alex's password)",GR)],fs=24)
b15=T([("cmd","sudo deluser alex"),("out","(user removed, files stay)",YE),("cmd","sudo deluser --remove-home alex"),("out","(user AND home folder deleted)",RD)],fs=24)
def b16(c,t,u):
    c.text(640,100,"sudo = super user do",F("inter",38),CY)
    for i,(s,col,y) in enumerate([("normal user",CY,190),("sudo  command",YE,320),("one command runs as root",RD,450)]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: c.glowrect((240,y,1040,y+90),16,col,10,0.3); c.rect((240,y,1040,y+90),16,PANEL,col,3); (c.text(640,y+45,s,F("mono",32),col) if p>0.85 else None)
        if i<2 and p>0.9: c.text(640,y+120,"↓",F("inter",34),DIM)
b17=T([("cmd","apt update"),("out","Permission denied",RD),("cmd","sudo apt update"),("out","[sudo] password for stacks:\nHit:1 http://archive.ubuntu.com ...",GR)],fs=24)
def b18(c,t,u):
    bul(c,u,["group  sudo  =  allowed to use sudo","add a user:  sudo usermod -aG sudo alex","rules live in  /etc/sudoers","edit it ONLY with  visudo"],title="Who can use sudo?",mono=True,size=24,step=0.18)
b19=T([("cmd","su - alex"),("out","(you are now alex)",YE),("cmd","exit","alex@linux:~$ "),("out","(back to stacks)",CY),("out","su = switch user",DIM)],fs=25)
def b20(c,t,u): bul(c,u,["use sudo only when needed","read the command twice","never paste sudo from strangers","do not run whole programs as root"],title="Good sudo habits",mark="tick",size=28)
def b21(c,t,u): cards(c,u,[("r","read",CY),("w","write",GR),("x","execute",YE),("-","missing",MG)],4,y0=160,y1=440,step=0.14,tsize=90,ssize=28,gap=18)
def b22(c,t,u): cards(c,u,[("owner","the user who owns it",CY),("group","members of the file's group",GR),("others","everyone else",YE)],3,y0=160,y1=440,step=0.16,tsize=44,ssize=22)
def b23(c,t,u):
    c.text(640,92,"ls -l  →  -rw-r--r--",F("mono",34),CY)
    parts=[("-",DIM,"type"),("rw-",CY,"owner"),("r--",GR,"group"),("r--",YE,"others")]; xs=[310,450,640,830]
    for i,(s,col,lab) in enumerate(parts):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12))
        if p>0.1: c.glow(xs[i],240,s,F("mono",70),col,blur=9)
        pl=eo(P(u,0.45+i*0.1,0.6+i*0.1))
        if pl>0: c.line([(xs[i],290),(xs[i],290+70*pl)],col+(200,),3)
        if pl>0.9: c.text(xs[i],385,lab,F("inter",28),col)
    if u>0.85: c.text(640,520,"first character: type   -  file     d  folder",F("mono",24),TX)
def b24(c,t,u):
    c.glow(640,140,"rwx r-x r--",F("mono",80),CY,blur=10)
    for i,(s,col) in enumerate([("owner: read, write, execute",CY),("group: read, execute",GR),("others: read only",YE)]):
        p=back(P(u,0.2+i*0.2,0.38+i*0.2))
        if p>0.05: y=250+i*100; c.rect((200,y,1080,y+78),14,PANEL,col,2); (c.text(640,y+39,s,F("inter",30),col) if p>0.85 else None)
def b25(c,t,u): cards(c,u,[("r","list the names\ninside",CY),("w","create and delete\nfiles inside",GR),("x","enter it\n(cd)",YE)],3,y0=150,y1=430,step=0.16,tsize=90,ssize=24)
def b26(c,t,u): bul(c,u,["you are not the owner, others lack access","you are missing a group","a parent folder blocks you","check:  ls -l   and   id"],title="Permission denied? Check",mono=False,size=27,step=0.18)
def b27(c,t,u): cards(c,u,[("symbols","chmod u+x file\neasy to read",CY),("numbers","chmod 755 file\nshort to type",GR)],2,y0=150,y1=430,step=0.2,tsize=40,ssize=26,gap=40)
b28=T([("cmd","chmod u+x script.sh"),("out","(owner can now run it)",GR),("cmd","chmod o-r secret.txt"),("out","(others cannot read it)",YE),("out","u=user g=group o=others",DIM)],fs=24)
b29=T([("cmd","chmod g+w notes.txt"),("cmd","chmod a+r notes.txt"),("cmd","chmod u=rwx script.sh"),("out","a = all three at once",YE)],fs=26)
def b30(c,t,u):
    cards(c,u,[("r = 4","read",CY),("w = 2","write",GR),("x = 1","execute",YE)],3,y0=140,y1=330,step=0.14,tsize=44,ssize=24)
    if u>0.55: c.text(640,420,typed("rw = 4+2 = 6      rwx = 4+2+1 = 7      r-x = 4+1 = 5",P(u,0.55,0.85)),F("mono",26),TX)
def b31(c,t,u):
    for i,(n,s,col) in enumerate([("755","rwx r-x r-x\nowner all, others read+run",CY),("644","rw- r-- r--\nowner edits, others read",GR)]):
        p=back(P(u,0.08+i*0.25,0.28+i*0.25)); y=130+i*230
        if p>0.05: c.rect((140,y,1140,y+190),18,PANEL,col,3)
        if p>0.85: c.text(280,y+95,n,F("mono",74),col); c.text(520,y+70,s.split("\n")[0],F("mono",34),TX,'lm'); c.text(520,y+120,s.split("\n")[1],F("interm",26),DIM,'lm')
def b32(c,t,u):
    rows=[("644","normal files",GR),("755","scripts, programs",CY),("700","private folders",YE),("600","secret keys (SSH)",MG),("777","everyone can do anything",RD)]
    for i,(n,s,col) in enumerate(rows):
        p=back(P(u,0.05+i*0.14,0.2+i*0.14)); y=110+i*92
        if p>0.05: c.rect((160,y,1120,y+74),14,PANEL,col,2); (c.text(230,y+37,n,F("mono",38),col,'lm') if p>0.85 else None); (c.text(420,y+37,s,F("inter",28),TX,'lm') if p>0.85 else None)
        if i==4 and p>0.9: crossm(c,1060,y+37,RD,0.9,4)
b33=T([("cmd","./backup.sh"),("out","bash: ./backup.sh: Permission denied",RD),("cmd","chmod +x backup.sh"),("cmd","./backup.sh"),("out","backup finished",GR)],fs=24)
b34=T([("cmd","sudo chown alex report.txt"),("out","(alex now owns it)",GR),("cmd","sudo chown alex:developers report.txt"),("out","owner:group in one go",YE)],fs=23)
b35=T([("cmd","sudo chown -R alex:developers project"),("out","(folder + everything inside)",YE),("cmd","sudo chgrp developers project"),("out","(group only)",CY)],fs=23)
def b36(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glowrect((140,110,1140,260),20,RD,14,0.5); c.rect((140,110,1140,260),20,(40,14,20),RD,4); c.text(640,185,"-R on the wrong folder breaks systems",F("inter",38*p),RD)
    for i,s in enumerate(["/","/etc","/usr"]):
        pp=back(P(u,0.3+i*0.14,0.45+i*0.14)); x=240+i*400
        if pp>0.05: c.rect((x-110,330,x+110,400),14,PANEL,RD,2); c.text(x,365,s,F("mono",34),RD); crossm(c,x,470,RD,1.2,6)
    if u>0.8: c.text(640,560,"always check the path before pressing enter",F("inter",28),YE)
b37=T([("cmd","umask"),("out","0022",CY),("cmd","touch f; mkdir d; ls -ld f d"),("out","-rw-r--r-- ... f   (644)\ndrwxr-xr-x ... d   (755)",YE)],fs=23)
def b38(c,t,u): cards(c,u,[("setuid","run as the\nfile's owner",CY),("setgid","keep a shared\ngroup",GR),("sticky","only delete\nyour own files\n(/tmp)",YE)],3,y0=150,y1=450,step=0.16,tsize=40,ssize=24)
b39=T([("cmd","sudo groupadd developers"),("cmd","sudo chgrp developers /srv/project"),("cmd","sudo chmod g+w /srv/project"),("out","group can now work in it,\nothers cannot",GR)],fs=23)
def b40(c,t,u):
    for i,(s,col) in enumerate([("web server  →  user  www-data",CY),("database  →  user  postgres",GR),("hacked? only that user's access",RD)]):
        p=back(P(u,0.08+i*0.22,0.26+i*0.22)); y=150+i*140
        if p>0.05: c.rect((140,y,1140,y+100),16,PANEL,col,3); (c.text(640,y+50,s,F("mono",30),col) if p>0.85 else None)
def b41(c,t,u):
    p=back(P(u,0.04,0.25))
    if p>0.05: c.glowrect((120,130,1160,330),24,GR,16,0.4); c.rect((120,130,1160,330),24,PANEL,GR,4); c.glow(640,230,"LEAST PRIVILEGE",F("mono",64*p),GR,blur=10)
    if u>0.4: c.text(640,420,"only the access it needs, nothing more",F("inter",36),TX)
    if u>0.65: c.text(640,500,"smaller mistakes   ·   smaller attacks",F("inter",30),YE)
b42=T([("cmd","whoami"),("out","stacks",CY),("cmd","id"),("out","uid=1000(stacks) gid=1000(stacks) groups=...",YE),("cmd","grep stacks /etc/passwd"),("out","stacks:x:1000:1000::/home/stacks:/bin/bash",CY)],fs=22)
b43=T([("cmd","touch run.sh; ls -l run.sh"),("out","-rw-r--r-- 1 stacks stacks 0 run.sh",CY),("cmd","chmod 755 run.sh; ls -l run.sh"),("out","-rwxr-xr-x 1 stacks stacks 0 run.sh",GR),("out","(illustrative output)",DIM)],fs=22)
def b44(c,t,u): pairs(c,u,[("chmod 777 to fix everything","find the real cause"),("sudo on commands you don't understand","understand first"),("edit /etc/sudoers directly","use visudo")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which user ID belongs to root?","2. Number for read + write + execute?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  0","2.  7  (4 + 2 + 1)","3.  chown","4.  sudo = one command with root power"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("inter",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["users and groups identify who you are","root = everything: use sudo carefully","rwx for owner, group, others","chmod changes access, chown changes owner","least privilege, always"],title="Recap",mark="tick",size=26)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: processes and services",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon4.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon4.BASE); neon4.SC[sid](c,t,u); chrome(c,sid); return c.out()
