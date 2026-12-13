from neon6 import *
import neon6
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def b01(c,t,u):
    hero(c,t,u,"apt",None,CY,230,200); c.text(640,350,typed("install · update · remove · snap",P(u,0.25,0.5)),F("inter",40),TX)
    pillrow(c,u,["update","install","remove","snap"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==5 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<6 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<6 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  Packages and repositories","2  update and upgrade","3  search, install, remove","4  Third-party repos and dpkg","5  snap, then real scenarios"],title="What we will cover",step=0.15)
def b04(c,t,u):
    cards(c,u,[("you","type:\napt install htop",CY),("package manager","finds, downloads,\ninstalls",GR),("program","ready to run",YE)],3,y0=150,y1=400,step=0.2,tsize=36,ssize=24,gap=30)
    if u>0.6: c.text(640,500,"an app store for the command line",F("inter",32),YE)
def b05(c,t,u):
    cards(c,u,[("program files","the actual software",CY),("info","name + version",GR),("dependencies","other packages\nneeded",YE)],3,y0=150,y1=400,step=0.2,tsize=34,ssize=24,gap=30)
    if u>0.6: c.text(640,500,".deb  =  a Debian / Ubuntu package",F("mono",32),MG)
def b06(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glowrect((440,100,840,180),16,CY,10,0.4); c.rect((440,100,840,180),16,PANEL,CY,3); c.text(640,140,"apt install nginx",F("mono",28*p),CY)
    for i,(n,col) in enumerate([("libssl",GR),("libpcre",YE),("nginx-common",MG)]):
        x=240+i*400; pl=eo(P(u,0.2+i*0.12,0.35+i*0.12))
        if pl>0: c.line([(640,180),(640+(x-640)*pl,180+(280-180)*pl)],col+(190,),3)
        pn=back(P(u,0.3+i*0.12,0.45+i*0.12))
        if pn>0.05: c.rect((x-130*pn,280,x+130*pn,340),12,PANEL,col,2); (c.text(x,310,n,F("mono",26),col) if pn>0.85 else None)
    if u>0.7: c.text(640,470,"dependencies: fetched automatically",F("inter",32),TX)
def b07(c,t,u): cards(c,u,[("repository","a server with\nthousands of packages",CY),("signed","checked by the\ndistro team",GR),("your system","downloads only\nfrom this list",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=23,gap=30)
def b08(c,t,u): cards(c,u,[("Ubuntu / Debian","apt",GR),("Fedora / RHEL","dnf",CY),("Arch","pacman",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=44,gap=30)
def b09(c,t,u): cards(c,u,[("apt","friendly\nfor typing by hand",GR),("apt-get","older, stable\ngood for scripts",CY)],2,y0=150,y1=420,step=0.2,tsize=52,ssize=28,gap=40)
b10=T([("cmd","apt install htop"),("out","E: Could not open lock file\n   Permission denied",RD),("cmd","sudo apt install htop"),("out","(works: admin rights)",GR)],fs=24)
b11=T([("cmd","sudo apt update"),("out","Hit:1 archive.ubuntu.com InRelease\nGet:2 security.ubuntu.com [128 kB]\nReading package lists... Done\n12 packages can be upgraded.",CY),("out","list refreshed, nothing installed",YE)],fs=22)
b12=T([("cmd","sudo apt upgrade"),("out","The following packages will be upgraded:\n  curl openssl\nDo you want to continue? [Y/n] y",CY),("out","never removes packages",GR)],fs=22)
def b13(c,t,u):
    cards(c,u,[("update","checks the menu\n(refresh the list)",CY),("upgrade","orders the food\n(installs new versions)",GR)],2,y0=130,y1=400,step=0.25,tsize=52,ssize=26,gap=40)
    if u>0.6: c.text(640,500,"update first, then upgrade",F("inter",36),YE)
b14=T([("cmd","apt list --upgradable"),("out","curl/jammy-updates 7.81 [upgradable]\nopenssl/jammy-security 3.0 [upgradable]",CY),("cmd","sudo apt full-upgrade"),("out","may also REMOVE packages if needed",YE)],fs=21)
b15=T([("cmd","apt search htop | head -n 4"),("out","htop/stable 3.2 amd64\n  interactive process viewer",CY),("out","no sudo needed to search",GR)],fs=24)
b16=T([("cmd","apt show htop"),("out","Package: htop\nVersion: 3.2.1\nDepends: libc6, libncurses6\nDescription: interactive process viewer",CY)],fs=24)
b17=T([("cmd","sudo apt install htop"),("out","The following NEW packages will be installed:\n  htop\nDo you want to continue? [Y/n] y\nSetting up htop ...",CY)],fs=22)
b18=T([("cmd","sudo apt install curl git htop"),("out","(three programs, one line)",GR),("cmd","sudo apt install -y curl git htop"),("out","-y answers yes for you: read first!",YE)],fs=22)
def b19(c,t,u): cards(c,u,[("1 download","the package",CY),("2 fetch","dependencies",GR),("3 unpack","files in place",YE),("4 configure","ready to run",MG)],4,y0=160,y1=420,step=0.16,tsize=30,ssize=24,gap=18)
b20=T([("cmd","apt list --installed | grep htop"),("out","htop/stable,now 3.2.1 amd64 [installed]",CY),("cmd","which htop"),("out","/usr/bin/htop",GR),("cmd","htop --version"),("out","htop 3.2.1",YE)],fs=22)
b21=T([("cmd","sudo apt remove htop"),("out","Removing htop ...",CY),("out","settings in /etc stay behind",YE)],fs=26)
b22=T([("cmd","sudo apt purge nginx"),("out","Removing nginx ...\nPurging configuration files ...",CY),("out","custom config is deleted too",RD)],fs=26)
b23=T([("cmd","sudo apt autoremove"),("out","The following packages will be REMOVED:\n  (unused dependencies)",CY),("out","a good cleanup habit",GR)],fs=24)
b24=T([("cmd","du -sh /var/cache/apt/archives"),("out","312M  /var/cache/apt/archives",YE),("cmd","sudo apt clean"),("cmd","du -sh /var/cache/apt/archives"),("out","4.0K  /var/cache/apt/archives",GR)],fs=22)
def b25(c,t,u): pairs(c,u,[("install stopped halfway","sudo apt install -f"),("setup left unfinished","sudo dpkg --configure -a")])
b26=T([("cmd","sudo apt install htop"),("out","E: Could not get lock /var/lib/dpkg/lock-frontend\nIt is held by another process",RD),("cmd","ps aux | grep apt"),("out","wait a minute, try again",YE)],fs=21)
b27=T([("cmd","cat /etc/apt/sources.list"),("out","deb http://archive.ubuntu.com/ubuntu jammy main\ndeb http://archive.ubuntu.com/ubuntu jammy-updates main",CY),("out","more files: /etc/apt/sources.list.d/",YE)],fs=20)
def b28(c,t,u): pairs(c,u,[("random repo from a forum post","official docs of the project"),("pipe a script into sudo bash","read the script first")])
b29=T([("cmd","sudo add-apt-repository ppa:example/app"),("out","(adds the PPA and its signing key)",GR),("cmd","sudo apt update"),("cmd","sudo apt install app")],fs=22)
b30=T([("cmd","sudo apt install ./app.deb"),("out","(installs it + dependencies)",GR),("cmd","sudo dpkg -i app.deb"),("out","(no dependency fetching)",YE)],fs=24)
def b31(c,t,u): cards(c,u,[("dpkg -l","list installed\npackages",CY),("dpkg -L nginx","files of\na package",GR),("dpkg -S /bin/ls","which package\nowns a file",YE)],3,y0=150,y1=420,step=0.2,tsize=28,ssize=24,gap=30)
b32=T([("cmd","apt policy htop"),("out","htop:\n  Installed: (none)\n  Candidate: 3.2.1\n  500 archive.ubuntu.com/ubuntu main",CY),("out","candidate = what apt installs now",YE)],fs=22)
b33=T([("cmd","sudo apt-mark hold nginx"),("out","nginx set on hold.",YE),("cmd","apt-mark showhold"),("out","nginx",CY),("cmd","sudo apt-mark unhold nginx"),("out","Canceled hold on nginx.",GR)],fs=22)
def b34(c,t,u): cards(c,u,[("self-contained","includes its own\ndependencies",CY),("sandboxed","runs isolated",GR),("auto-updates","from the\nSnap Store",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b35=T([("cmd","sudo snap install vlc"),("out","vlc installed",GR),("cmd","snap list"),("out","Name  Version\nvlc   3.0.20",CY),("cmd","sudo snap remove vlc"),("out","some tools need --classic",YE)],fs=22)
def b36(c,t,u):
    cards(c,u,[("apt","small · fast\nshared libraries",GR),("snap","bigger · bundled\nauto-updates",CY)],2,y0=130,y1=400,step=0.25,tsize=52,ssize=28,gap=40)
    if u>0.6: c.text(640,500,"apt first, snap when apt has no good version",F("inter",32),YE)
def b37(c,t,u):
    hd=[("apt · Ubuntu",GR),("dnf · Fedora",CY),("pacman · Arch",YE)]
    rows=[("install",("apt install","dnf install","pacman -S")),("remove",("apt remove","dnf remove","pacman -R")),("search",("apt search","dnf search","pacman -Ss")),("upgrade all",("apt upgrade","dnf upgrade","pacman -Syu"))]
    for j,(h,col) in enumerate(hd):
        p=back(P(u,0.03+j*0.06,0.15+j*0.06))
        if p>0.8: c.text(500+j*270,110,h,F("inter",26),col)
    for i,(lab,cells) in enumerate(rows):
        p=back(P(u,0.2+i*0.18,0.36+i*0.18)); y=150+i*115
        if p<=0.05: continue
        c.text(80,y+45,lab,F("inter",28),TX,'lm')
        for j,(s,(h,col)) in enumerate(zip(cells,hd)):
            x=500+j*270; ww=125*p
            c.rect((x-ww,y,x+ww,y+90),14,PANEL,col+(200,),2)
            if p>0.85: c.text(x,y+45,s,F("mono",24),col)
b38=T([("cmd","sudo apt install unattended-upgrades"),("out","(security updates in the background)",GR),("cmd","cat /var/run/reboot-required"),("out","*** System restart required ***",YE)],fs=22)
def b39(c,t,u): bul(c,u,["sudo apt update","sudo apt upgrade","sudo apt install curl git htop","reboot if the system asks"],title="Fresh server: the first minutes",mono=True,size=26,step=0.2,mark="tick")
def b40(c,t,u): bul(c,u,["sudo apt install nginx","systemctl status nginx  →  active","open the server address","welcome page appears"],title="A web server in three steps",mono=True,size=26,step=0.2,mark="tick")
def b41(c,t,u): bul(c,u,["did you run apt update?","check the spelling","apt search keyword","maybe another repository"],title="Unable to locate package",size=30,step=0.2,mark="tick")
b42=T([("cmd","sudo apt update"),("cmd","apt search htop | head -n 2"),("out","htop/stable 3.2 interactive viewer",CY),("cmd","apt show htop | head -n 2"),("cmd","sudo apt install htop"),("out","(illustrative output)",DIM)],fs=22)
b43=T([("cmd","which htop"),("out","/usr/bin/htop",CY),("cmd","sudo apt remove htop"),("cmd","sudo apt autoremove"),("cmd","dpkg -l | grep htop"),("out","(no output: it is gone)",GR),("out","(illustrative output)",DIM)],fs=21)
def b44(c,t,u): pairs(c,u,[("install without update","run update first"),("remove, but wanted purge","purge deletes settings"),("random repositories","trusted sources only")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which command refreshes the package list?","2. Remove a package AND its config files?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  apt update","2.  apt purge","3.  apt autoremove","4.  snap"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["a package manager installs + resolves dependencies","update = refresh list,  upgrade = new versions","install / remove / purge / autoremove","repositories = trusted sources","snap = self-contained alternative"],title="Recap",mark="tick",size=25)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: editors and environment variables",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon6.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon6.BASE); neon6.SC[sid](c,t,u); chrome(c,sid); return c.out()
