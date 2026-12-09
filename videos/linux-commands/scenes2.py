from neon2 import *
import neon2
O="subbu@linux:~$ "
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def b01(c,t,u):
    hero(c,t,u,"COMMANDS",None,CY,120,200); c.text(640,330,typed("create · copy · move · delete",P(u,0.25,0.5)),F("inter",42),TX)
    pillrow(c,u,["ls","mkdir","cp","mv","rm"],440,0.5,0.08,70,16,30)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==1 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<2 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<2 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  List and move around","2  Create files and folders","3  View, copy, move, rename","4  Delete safely","5  Wildcards, help, mini project"],title="What we will cover",step=0.15)
def b04(c,t,u): cards(c,u,[("pwd","where am I?",CY),("cd","change folder",GR),("~","home",YE),("..","one level up",MG)],4,y0=170,y1=450,step=0.14,tsize=64,ssize=22,gap=18)
b05=T([("cmd","ls"),("out","Documents  Downloads  notes.txt"),("cmd","ls /etc"),("out","hosts   passwd   hostname   ssh   fstab",CY)])
b06=T([("cmd","ls -l"),("out","drwxr-xr-x 2 subbu subbu 4096 Dec  9 Documents\n-rw-r--r-- 1 subbu subbu  220 Dec  9 notes.txt",CY)],fs=24)
b07=T([("cmd","ls -a"),("out",".  ..  .bashrc  Documents  notes.txt",YE),("cmd","ls -lah"),("out","-rw-r--r-- 1 subbu subbu 220 Dec  9 .bashrc\n-rw-r--r-- 1 subbu subbu 1.5K Dec  9 notes.txt",CY)],fs=24)
def b08(c,t,u):
    c.text(640,92,"Reading one line of ls -l",F("inter",36),CY)
    parts=[("-",CY,"type"),("rw-r--r--",GR,"permissions"),("subbu",YE,"owner"),("220",MG,"size"),("Dec 9",PU,"date"),("notes.txt",OR,"name")]
    xs=[110,250,520,690,820,1030]
    for i,(s,col,lab) in enumerate(parts):
        p=back(P(u,0.05+i*0.1,0.2+i*0.1))
        if p>0.1: c.glow(xs[i],220,s,F("mono",36),col,blur=7)
        pl=eo(P(u,0.35+i*0.09,0.5+i*0.09))
        if pl>0: c.line([(xs[i],260),(xs[i],260+80*pl)],col+(200,),3)
        if pl>0.9: c.text(xs[i],370,lab,F("inter",24),col)
    if u>0.8: c.text(640,500,"first letter:  -  file     d  directory",F("mono",26),TX)
b09=T([("cmd","cd Documents"),("cmd","pwd","subbu@linux:~/Documents$ "),("out","/home/subbu/Documents",YE),("cmd","cd ..","subbu@linux:~/Documents$ "),("cmd","cd \"my notes\"")],fs=26)
b10=T([("cmd","mkdir projects"),("cmd","ls"),("out","projects",CY),("cmd","mkdir a b c"),("cmd","ls"),("out","a  b  c  projects",CY)])
b11=T([("cmd","mkdir projects/web/css"),("out","mkdir: cannot create directory: No such file or directory",RD),("cmd","mkdir -p projects/web/css"),("out","(created: projects/web/css)",GR)],fs=24)
b12=T([("cmd","touch notes.txt"),("cmd","ls -l"),("out","-rw-r--r-- 1 subbu subbu 0 Dec  9 notes.txt",CY),("cmd","touch notes.txt"),("out","(only the timestamp changes)",YE)],fs=24)
b13=T([("cmd","mkdir -p projects/web"),("cmd","cd projects/web"),("cmd","touch index.html style.css","subbu@linux:~/projects/web$ "),("cmd","ls","subbu@linux:~/projects/web$ "),("out","index.html  style.css",CY)],fs=24)
def b14(c,t,u): pairs(c,u,[("My Notes FINAL.TXT","my-notes.txt"),("project (copy 2)","project-copy-2"),("Notes.txt vs notes.txt","two different files")])
b15=T([("cmd","tree projects"),("out","projects\n└── web\n    ├── css\n    ├── index.html\n    └── style.css",CY),("out","2 directories, 2 files",DIM)],fs=26)
b16=T([("cmd","cat notes.txt"),("out","hello from Simple Stacks",GR),("cmd","cat a.txt b.txt"),("out","(prints both files, one after the other)",YE)],fs=26)
b17=T([("cmd","echo hello"),("out","hello",CY),("cmd","echo hello > notes.txt"),("cmd","cat notes.txt"),("out","hello",GR),("out","warning: one > REPLACES the file",RD)],fs=26)
b18=T([("cmd","echo second line >> notes.txt"),("cmd","cat notes.txt"),("out","hello\nsecond line",GR),("out",">> adds, > replaces",YE)],fs=26)
def b19(c,t,u):
    cards(c,u,[("space","next page",CY),("/word","search",GR),("q","quit",YE)],3,y0=170,y1=420,step=0.16,tsize=54,ssize=24)
    if u>0.6: c.text(640,520,typed("less /etc/services",P(u,0.6,0.85)),F("mono",34),MG)
b20=T([("cmd","head -n 3 notes.txt"),("out","line 1\nline 2\nline 3",CY),("cmd","tail -n 2 /var/log/syslog"),("out","Dec  9 08:01 service started\nDec  9 08:02 login ok",YE)],fs=24)
b21=T([("cmd","cp notes.txt backup.txt"),("cmd","ls"),("out","backup.txt  notes.txt",CY),("cmd","cp notes.txt backups/"),("out","(copy placed inside backups/)",YE)],fs=26)
b22=T([("cmd","cp projects projects-backup"),("out","cp: -r not specified; omitting directory 'projects'",RD),("cmd","cp -r projects projects-backup"),("out","(folder and everything inside copied)",GR)],fs=23)
b23=T([("cmd","cp notes.txt backup.txt"),("out","(backup.txt silently overwritten!)",RD),("cmd","cp -i notes.txt backup.txt"),("out","cp: overwrite 'backup.txt'? n",YE)],fs=25)
def b24(c,t,u): bul(c,u,["cp a.txt b.txt        new name","cp a.txt b.txt docs/   many files","cp -r dir dir.bak     a folder","cp conf conf.bak       before edits"],title="Copy patterns",mono=True,size=26,step=0.18)
b25=T([("cmd","mv notes.txt documents/"),("cmd","ls"),("out","documents",CY),("cmd","ls documents"),("out","notes.txt",GR)],fs=26)
b25b=T([("cmd","mv old.txt new.txt"),("cmd","ls"),("out","new.txt",CY),("out","same folder + new name = rename",YE)],fs=26)
b26=T([("cmd","mv projects work"),("out","(folder renamed, no -r needed)",YE),("cmd","mv work /tmp/"),("cmd","mv -i a.txt b.txt"),("out","mv: overwrite 'b.txt'? n",YE)],fs=26)
def b27(c,t,u): cards(c,u,[("cp  COPY","two versions\noriginal stays",CY),("mv  MOVE","new place or new name\noriginal is gone",GR)],2,y0=150,y1=450,step=0.2,tsize=44,ssize=24,gap=40)
def b28(c,t,u):
    p=back(P(u,0.03,0.2))
    if p>0.05: c.glowrect((140,100,1140,210),18,RD,12,0.5); c.rect((140,100,1140,210),18,(60,24,30),RD,3); c.text(640,155,"NO RECYCLE BIN in the terminal!",F("inter",40*p),RD)
    term(c,t,u,[("cmd","rm notes.txt"),("cmd","ls"),("out","(notes.txt is gone forever)",RD)],box=(100,250,1180,590),fs=26,a0=0.3)
b29=T([("cmd","rm -i notes.txt"),("out","rm: remove regular file 'notes.txt'? y",YE),("cmd","ls"),("out","(empty)",DIM)],fs=26)
b30=T([("cmd","ls old-projects"),("out","a.txt  b.txt  css",CY),("cmd","rm -r old-projects"),("out","(folder and everything inside deleted)",RD)],fs=25)
b31=T([("cmd","rmdir emptydir"),("out","(works: folder was empty)",GR),("cmd","rmdir projects"),("out","rmdir: failed: Directory not empty",RD)],fs=25)
def b32(c,t,u):
    p=back(P(u,0.04,0.25))
    if p>0.05: c.glowrect((90,120,1190,360),22,RD,16,0.6); c.rect((90,120,1190,360),22,(40,14,20),RD,4); c.glow(640,215,"rm -rf /",F("mono",100*p),RD,blur=14,k=0.9)
    if u>0.3: c.text(640,310,"deletes the whole system, with no questions",F("inter",30),TX)
    if u>0.5: crossm(c,640,470,RD,2.4,9); c.text(640,550,"never run it, never paste it from strangers",F("inter",30),YE)
def b33(c,t,u): bul(c,u,["run ls on the path first","use rm -i while learning","never rm -rf a path typed in a hurry","on servers: move first, delete later"],title="Safe deleting habits",mark="tick",size=27)
b34=T([("cmd","ls *.txt"),("out","a.txt  b.txt  notes.txt",CY),("cmd","rm *.log"),("out","(every .log file removed)",RD),("out","* matches anything",YE)],fs=26)
def b35(c,t,u): cards(c,u,[("*","anything\n*.txt",CY),("?","exactly one char\nfile?.txt = file1, file2",GR),("[1-3]","a set\nfile[1-3].txt",YE)],3,y0=150,y1=450,step=0.16,tsize=64,ssize=22)
b36=T([("cmd","ls *.log"),("out","a.log  b.log  c.log",CY),("out","list looks right? now swap ls for rm",YE),("cmd","rm *.log"),("out","(only those 3 files deleted)",GR)],fs=26)
b37=T([("cmd","mkdir \"my folder\""),("out","(ONE folder: my folder)",GR),("cmd","mkdir my folder"),("out","(TWO folders: my and folder)",RD),("out","best: use my-folder",YE)],fs=25)
b38=T([("cmd","man ls"),("out","LS(1)       User Commands       LS(1)\nNAME\n   ls - list directory contents\nSYNOPSIS\n   ls [OPTION]... [FILE]...",CY),("out","scroll: arrows   search: /   quit: q",YE)],fs=23)
b39=T([("cmd","ls --help"),("out","Usage: ls [OPTION]... [FILE]...\nList information about the FILEs.",CY),("cmd","type ls"),("out","ls is aliased to 'ls --color=auto'",YE)],fs=24)
def b40(c,t,u): cards(c,u,[("TAB","complete\nnames",CY),("↑","last\ncommand",GR),("history","old\ncommands",YE),("Ctrl+C","stop a\ncommand",MG),("clear","clean the\nscreen",PU)],5,y0=160,y1=440,step=0.12,tsize=34,ssize=20,gap=14)
def b41(c,t,u): bul(c,u,["1  build a folder structure","2  add files","3  write text into a file","4  copy a backup","5  rename a file, then clean up"],title="Mini project: a website folder",step=0.15)
b42=T([("cmd","mkdir -p site/css site/images"),("cmd","touch site/index.html"),("cmd","echo hello > site/index.html"),("cmd","tree site"),("out","site\n├── css\n├── images\n└── index.html",CY)],fs=23)
b43=T([("cmd","cp -r site site-backup"),("cmd","mv site/index.html site/home.html"),("cmd","rm -r site-backup"),("cmd","ls site"),("out","css  home.html  images",CY)],fs=24)
def b44(c,t,u): pairs(c,u,[("single > overwrites a file","use >> to append"),("copy or delete a folder with no -r","add -r (recursive)"),("rm with * and no ls first","ls the pattern first")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which command creates an empty file?","2. Which command makes nested folders at once?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  touch","2.  mkdir -p","3.  mv: rename = move to a new name","4.  cp -r: copy a folder"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("inter",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["ls lists, cd moves","mkdir folders, touch files","cp copies, mv moves + renames","rm removes: no undo!","wildcards * ? []   +   man for help"],title="Recap",mark="tick",size=27)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: text tools, pipes and grep",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]+["b25b"]
neon2.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon2.BASE); neon2.SC[sid](c,t,u); chrome(c,sid); return c.out()
