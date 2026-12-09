from neon3 import *
import neon3
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def b01(c,t,u):
    hero(c,t,u,"grep | sort",None,CY,110,200); c.text(640,330,typed("search, sort, count, connect",P(u,0.25,0.5)),F("inter",42),TX)
    pillrow(c,u,["wc","sort","grep","find","pipes"],440,0.5,0.08,70,16,30)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==2 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<3 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<3 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  Count and sort text","2  Search with grep and find","3  Streams and redirection","4  Pipes: connect commands","5  sed, awk and a log demo"],title="What we will cover",step=0.15)
def b04(c,t,u): cards(c,u,[("cat","print a file",CY),(">","write to file",GR),(">>","append",YE),("head/tail","start / end",MG)],4,y0=170,y1=450,step=0.14,tsize=50,ssize=22,gap=18)
b05=T([("cmd","cat fruits.txt"),("out","apple\nbanana\ncherry\nbanana\napple\napple",YE)],fs=28)
b06=T([("cmd","wc fruits.txt"),("out","  6   6  39 fruits.txt",CY),("out","lines  words  bytes",DIM)],fs=28)
b07=T([("cmd","wc -l fruits.txt"),("out","6 fruits.txt",CY),("cmd","wc -l /var/log/syslog"),("out","1284 /var/log/syslog",CY)],fs=27)
b08=T([("cmd","sort fruits.txt"),("out","apple\napple\napple\nbanana\nbanana\ncherry",CY)],fs=26)
b09=T([("cmd","sort -r fruits.txt"),("out","cherry\nbanana\nbanana\napple ...",CY),("cmd","sort numbers.txt"),("out","10  2  30   (text order)",RD),("cmd","sort -n numbers.txt"),("out","2  10  30   (number order)",GR)],fs=24)
b10=T([("cmd","sort fruits.txt | uniq"),("out","apple\nbanana\ncherry",CY),("cmd","sort fruits.txt | uniq -c"),("out","3 apple\n2 banana\n1 cherry",GR)],fs=24)
b11=T([("cmd","cat users.csv"),("out","alice,admin\nbob,dev",YE),("cmd","cut -d, -f1 users.csv"),("out","alice\nbob",CY)],fs=25)
b12=T([("cmd","echo hello | tr a-z A-Z"),("out","HELLO",CY),("cmd","echo a-b-c | tr -d -"),("out","abc",CY)],fs=27)
def b13(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glow(640,170,"grep",F("mono",120*p),GR,blur=14,k=0.9)
    term(c,t,u,[("cmd","grep error app.log"),("out","12:01 error: disk full\n12:07 error: timeout",RD)],box=(100,270,1180,590),fs=26,a0=0.3)
b14=T([("cmd","grep error app.log"),("out","12:01 error: disk full",RD),("cmd","grep -i error app.log"),("out","12:01 error: disk full\n12:03 Error: login failed\n12:07 ERROR: timeout",RD)],fs=24)
b15=T([("cmd","grep -n error app.log"),("out","42:12:01 error: disk full\n90:12:07 error: timeout",RD),("out","line number : the line",DIM)],fs=26)
b16=T([("cmd","grep -v debug app.log"),("out","12:01 error: disk full\n12:02 info: started",CY),("out","debug lines are hidden",YE)],fs=26)
b17=T([("cmd","grep -c error app.log"),("out","120",YE),("out","120 lines contain error",DIM)],fs=28)
b18=T([("cmd","grep -r timeout /etc"),("out","/etc/app.conf:timeout=30\n/etc/nginx/nginx.conf:timeout 60",CY)],fs=25)
def b19(c,t,u): cards(c,u,[("^error","line STARTS with\nerror",CY),("txt$","line ENDS with\ntxt",GR),("^$","empty line",YE)],3,y0=150,y1=450,step=0.16,tsize=50,ssize=22)
b20=T([("cmd","grep -B 2 -A 1 timeout app.log"),("out","12:05 db slow\n12:06 retry 3\n12:07 error: timeout",CY),("out","12:08 recovered",GR)],fs=24)
b21=T([("cmd","find . -name \"*.log\""),("out","./app.log\n./logs/old.log",CY),("out","always quote the pattern",YE)],fs=26)
def b22(c,t,u): cards(c,u,[("-type f","files only",CY),("-type d","folders only",GR),("-size +1M","bigger than 1 MB",YE),("-mtime -1","changed today",MG)],4,y0=170,y1=450,step=0.14,tsize=34,ssize=22,gap=18)
def b23(c,t,u):
    for i,(n,s,col) in enumerate([("stdin  (0)","input",CY),("stdout (1)","output",GR),("stderr (2)","errors",RD)]):
        p=back(P(u,0.05+i*0.15,0.2+i*0.15))
        if p>0.05: x=60+i*400; c.glowrect((x,200,x+360*p,400),18,col,12,0.3); c.rect((x,200,x+360*p,400),18,PANEL,col,3)
        if p>0.85: c.text(x+180,270,n,F("mono",30),col); c.text(x+180,340,s,F("inter",34),TX)
    if u>0.7: c.text(640,520,"by default, output and errors go to the screen",F("inter",28),DIM)
b24=T([("cmd","ls > files.txt"),("cmd","cat files.txt"),("out","Documents\nnotes.txt",CY),("cmd","ls >> files.txt"),("out","> replaces      >> appends",YE)],fs=25)
b25=T([("cmd","ls /nope 2> errors.txt"),("cmd","cat errors.txt"),("out","ls: cannot access '/nope'",RD),("cmd","cmd > all.txt 2>&1"),("out","output + errors in one file",YE)],fs=24)
b26=T([("cmd","ls /nope 2> /dev/null"),("out","(no error shown)",YE),("out","/dev/null = black hole",DIM)],fs=27)
def b27(c,t,u):
    for i,(s,col) in enumerate([("cmd 1",CY),("cmd 2",GR),("cmd 3",MG)]):
        p=back(P(u,0.05+i*0.18,0.2+i*0.18)); x=130+i*400
        if p>0.05: c.glowrect((x,230,x+260*p,370),18,col,12,0.3); c.rect((x,230,x+260*p,370),18,PANEL,col,3)
        if p>0.85: c.text(x+130,300,s,F("mono",36),col)
        if i<2 and p>0.85: c.glow(x+330,300,"|",F("mono",90),YE,blur=8)
    if u>0.7: c.text(640,470,"output of one  →  input of the next",F("inter",34),TX)
b28=T([("cmd","ls"),("out","a.txt  b.txt  c.txt",CY),("cmd","ls | wc -l"),("out","3",YE),("out","ls lists, wc counts lines",DIM)],fs=27)
b29=T([("cmd","cat app.log | grep error | wc -l"),("out","120",YE),("out","show  →  keep errors  →  count",DIM)],fs=26)
def b30(c,t,u):
    steps=[("sort","group equal lines",CY),("uniq -c","count each",GR),("sort -nr","biggest first",YE)]
    for i,(a,b,col) in enumerate(steps):
        p=back(P(u,0.05+i*0.2,0.22+i*0.2)); y=130+i*115
        if p>0.05: c.rect((140,y,1140,y+90),14,PANEL,col,2); (c.text(190,y+45,a,F("mono",34),col,'lm') if p>0.85 else None); (c.text(520,y+45,b,F("inter",30),TX,'lm') if p>0.85 else None)
    if u>0.7: c.text(640,520,"sort | uniq -c | sort -nr",F("mono",40),MG)
b31=T([("cmd","sort f | uniq -c | sort -nr | head -n 5"),("out","  9 apple\n  4 banana\n  1 cherry",CY),("cmd","history | tail -n 20"),("out","(your last 20 commands)",YE)],fs=22)
b32=T([("cmd","tail -f /var/log/syslog"),("out","12:01 service started\n12:02 login ok\n12:03 backup done\n... new lines appear live",GR),("out","Ctrl+C to stop",YE)],fs=24)
b33=T([("cmd","ls | tee out.txt"),("out","a.txt  b.txt",CY),("out","shown on screen AND saved in out.txt",YE),("cmd","ls | tee -a out.txt"),("out","-a appends",DIM)],fs=24)
b34=T([("cmd","find . -name \"*.tmp\" | xargs rm"),("out","(deletes every .tmp file found)",YE),("out","xargs: lines  →  arguments",DIM)],fs=26)
def b35(c,t,u):
    term(c,t,u,[("cmd","head -n 3 access.log"),("out","10.0.0.5 GET /home 200\n10.0.0.9 GET /api 500\n10.0.0.5 GET /home 200",CY)],fs=24)
b36=T([("cmd","grep \" 500 \" access.log | wc -l"),("out","37",YE),("out","37 requests ended in a server error",DIM)],fs=26)
b37=T([("cmd","cut -d' ' -f1 access.log | sort | uniq -c | sort -nr | head -n 3"),("out","  95 10.0.0.5\n  60 10.0.0.9\n  41 10.0.0.2",CY)],fs=21)
b38=T([("cmd","cut -d' ' -f3 access.log | sort | uniq -c | sort -nr | head"),("out","  120 /home\n   80 /api\n   30 /login",CY),("out","same pattern, different column",YE)],fs=21)
b39=T([("cmd","echo cat cat | sed 's/cat/dog/'"),("out","dog cat",CY),("cmd","echo cat cat | sed 's/cat/dog/g'"),("out","dog dog",GR)],fs=24)
b40=T([("cmd","echo \"a b c\" | awk '{print $2}'"),("out","b",CY),("cmd","ls -l | awk '{print $5, $9}'"),("out","220 notes.txt",CY)],fs=24)
def b41(c,t,u): cards(c,u,[("grep","filter lines",CY),("cut / awk","pick columns",GR),("sort + uniq","order + count",YE),("sed","replace text",MG),("find","locate files",PU),("wc","measure",OR)],3,y0=130,y1=560,step=0.12,tsize=34,ssize=22)
b42=T([("cmd","cat fruits.txt | sort"),("out","apple apple apple banana banana cherry",YE),("cmd","cat fruits.txt | sort | uniq -c"),("out","3 apple\n2 banana\n1 cherry",CY)],fs=23)
b43=T([("cmd","... | sort -nr | head -n 1"),("out","3 apple",GR),("out","answer: apple appears 3 times",YE),("out","(illustrative output)",DIM)],fs=26)
def b44(c,t,u): pairs(c,u,[("uniq without sort first","sort | uniq")  ,("sort numbers without -n","sort -n"),("pattern with * or spaces, no quotes","quote the pattern")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which command counts lines in a file?","2. Which grep option ignores case?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  wc -l","2.  grep -i","3.  the pipe  |","4.  stderr, stream number 2"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("inter",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["wc counts, sort + uniq order and count","grep searches, find locates files","cut and awk pick columns, sed replaces","> >> 2> redirect streams","| connects small tools"],title="Recap",mark="tick",size=26)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: users, permissions and sudo",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon3.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon3.BASE); neon3.SC[sid](c,t,u); chrome(c,sid); return c.out()
