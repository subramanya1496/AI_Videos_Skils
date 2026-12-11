from neon5 import *
import neon5
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def b01(c,t,u):
    hero(c,t,u,"PID",None,CY,200,200); c.text(640,350,typed("processes · signals · services · logs",P(u,0.25,0.5)),F("inter",40),TX)
    pillrow(c,u,["ps","top","kill","systemctl"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==4 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<5 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<5 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  What a process is","2  ps and top: watch them","3  Background jobs","4  Signals and kill","5  Services: systemctl + journalctl"],title="What we will cover",step=0.15)
def b04(c,t,u):
    cards(c,u,[("program","a file on disk\nwaiting",CY),("process","the program\nrunning in memory",GR)],2,y0=150,y1=400,step=0.2,tsize=42,ssize=26,gap=40)
    if u>0.6: c.text(640,500,"open it twice  =  two processes",F("inter",32),YE)
def b05(c,t,u): cards(c,u,[("PID 1","systemd",CY),("PID 842","sshd",GR),("PID 4217","nginx",YE),("PID 9001","your bash",MG)],4,y0=170,y1=440,step=0.14,tsize=38,ssize=30,gap=18)
def b06(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glowrect((490,100,790,180),16,CY,10,0.4); c.rect((490,100,790,180),16,PANEL,CY,3); c.text(640,140,"PID 1  systemd",F("mono",28*p),CY)
    for i,(n,col) in enumerate([("sshd",GR),("nginx",YE),("cron",MG)]):
        x=240+i*400; pl=eo(P(u,0.2+i*0.12,0.35+i*0.12))
        if pl>0: c.line([(640,180),(640+(x-640)*pl,180+(260-180)*pl)],col+(190,),3)
        pn=back(P(u,0.3+i*0.12,0.45+i*0.12))
        if pn>0.05: c.rect((x-100*pn,260,x+100*pn,320),12,PANEL,col,2); (c.text(x,290,n,F("mono",28),col) if pn>0.85 else None)
    if u>0.7:
        c.line([(240,320),(240,400)],GR+(190,),3); c.rect((130,400,350,460),12,PANEL,GR,2); c.text(240,430,"child: bash",F("mono",24),GR)
        c.text(640,540,"parent starts child",F("inter",30),TX)
b07=T([("cmd","ps"),("out","  PID TTY      TIME CMD\n 9001 pts/0 00:00:00 bash\n 9120 pts/0 00:00:00 ps",CY)],fs=26)
b08=T([("cmd","ps aux | head -n 4"),("out","USER   PID %CPU %MEM COMMAND\nroot     1  0.0  0.1 systemd\nroot   842  0.0  0.2 sshd\nwww   4217  1.2  0.8 nginx",CY)],fs=24)
b09=T([("cmd","ps aux | grep nginx"),("out","www   4217  1.2  0.8 nginx: worker\nstacks 9300 0.0 grep nginx",CY),("cmd","pgrep nginx"),("out","4217",YE)],fs=24)
def b10(c,t,u): cards(c,u,[("R","running",GR),("S","sleeping\n(normal)",CY),("D","waiting for disk",YE),("Z","zombie\n(finished)",RD)],4,y0=160,y1=440,step=0.14,tsize=84,ssize=24,gap=18)
b11=T([("cmd","top"),("out","top - 10:01  up 3 days,  load average: 0.52\nTasks: 120 total,   1 running\n%Cpu(s):  3.0 us   MiB Mem: 3900 total\n  PID USER   %CPU %MEM COMMAND\n 4217 www    12.0  0.8 nginx",GR)],fs=22)
def b12(c,t,u): cards(c,u,[("load average","how busy\nthe system is",CY),("%Cpu","how processors\nare used",GR),("Mem","used, free,\ncache",YE),("table","who is\nresponsible",MG)],4,y0=160,y1=440,step=0.14,tsize=30,ssize=22,gap=18)
def b13(c,t,u): cards(c,u,[("P","sort by CPU",CY),("M","sort by memory",GR),("k","kill a PID",RD),("1","each CPU core",YE),("q","quit",MG)],5,y0=160,y1=440,step=0.12,tsize=70,ssize=22,gap=14)
b14=T([("cmd","sudo apt install htop"),("out","(installs htop)",DIM),("cmd","htop"),("out","colours · bars · mouse · tree view\nF10 or q to quit",GR)],fs=26)
def b15(c,t,u):
    c.text(640,100,"load average:  1 min   5 min   15 min",F("mono",30),CY)
    for i,(v,col) in enumerate([("0.52",GR),("0.80",YE),("1.10",MG)]):
        p=back(P(u,0.1+i*0.15,0.28+i*0.15)); x=240+i*400
        if p>0.05: c.rect((x-130,200,x+130,330),18,PANEL,col,3); c.glow(x,265,v,F("mono",56*p),col,blur=8)
    if u>0.6: c.text(640,440,typed("4 cores  →  load 4.0  =  fully busy",P(u,0.6,0.8)),F("inter",34),TX)
    if u>0.8: c.text(640,510,"much higher = processes waiting in line",F("inter",28),YE)
b16=T([("cmd","free -h"),("out","       total   used   free  available\nMem:    3.8G   1.2G   0.4G       2.3G",CY),("out","look at AVAILABLE, not free",YE)],fs=25)
b17=T([("cmd","uptime"),("out"," 10:01:12 up 3 days,  2 users,\n load average: 0.52, 0.80, 1.10",CY),("out","first command on a slow server",YE)],fs=26)
b18=T([("cmd","sleep 100"),("out","(terminal is busy...)",YE),("cmd","sleep 100 &"),("out","[1] 9455",CY),("out","prompt is back immediately",GR)],fs=26)
b19=T([("cmd","jobs"),("out","[1]+ Running  sleep 100 &",CY),("cmd","fg %1"),("out","(job back in front)  Ctrl+Z pauses, Ctrl+C stops",YE),("cmd","bg %1")],fs=24)
b20=T([("cmd","nohup ./long_job.sh &"),("out","nohup: appending output to 'nohup.out'",CY),("out","keeps running after you close the terminal",GR),("out","for real work: use a service",DIM)],fs=24)
def b21(c,t,u):
    for i,(s,col,x) in enumerate([("you / system",CY,200),("signal",YE,640),("process",GR,1080)]):
        p=back(P(u,0.05+i*0.18,0.22+i*0.18))
        if p>0.05: c.glowrect((x-150,230,x+150,340),18,col,12,0.3); c.rect((x-150,230,x+150,340),18,PANEL,col,3); (c.text(x,285,s,F("inter",32),col) if p>0.85 else None)
        if i<2 and p>0.85: c.text(x+220,285,"→",F("inter",50),DIM)
    if u>0.7: c.text(640,450,"Ctrl+C sends one.  kill sends others.",F("inter",32),TX)
b22=T([("cmd","kill 4217"),("out","(SIGTERM, signal 15: polite)",GR),("out","program can save work and exit",DIM)],fs=28)
def b23(c,t,u):
    p=back(P(u,0.04,0.2))
    if p>0.05: c.glowrect((140,110,1140,260),20,RD,14,0.5); c.rect((140,110,1140,260),20,(40,14,20),RD,4); c.glow(640,185,"kill -9",F("mono",80*p),RD,blur=12,k=0.9)
    for i,s in enumerate(["SIGKILL: ends it at once","no cleanup, may leave messy files","only when the polite signal fails"]):
        pp=back(P(u,0.3+i*0.18,0.45+i*0.18))
        if pp>0.05: c.rect((200,320+i*85,1080,390+i*85),14,PANEL,[YE,RD,GR][i],2); (c.text(640,355+i*85,s,F("inter",28),TX) if pp>0.85 else None)
b24=T([("cmd","pkill nginx"),("out","(signals every process named nginx)",YE),("cmd","killall nginx"),("out","same idea: check the name twice",RD)],fs=26)
def b25(c,t,u): cards(c,u,[("SIGTERM 15","polite stop",GR),("SIGKILL 9","force stop",RD),("SIGHUP 1","reload config",CY),("SIGSTOP / CONT","pause / resume",YE)],4,y0=160,y1=440,step=0.14,tsize=26,ssize=24,gap=14)
def b26(c,t,u): cards(c,u,[("zombie","already finished\nfix or restart the PARENT",RD),("D state","stuck on disk\nfix the disk problem",YE)],2,y0=150,y1=420,step=0.2,tsize=44,ssize=26,gap=40)
b27=T([("cmd","nice -n 10 ./backup.sh"),("out","(runs politely, low priority)",GR),("cmd","renice 5 -p 4217"),("out","-20 = highest   19 = lowest",YE)],fs=26)
b28=T([("cmd","sudo ss -tlnp | grep :80"),("out","LISTEN 0 511 *:80  users:((\"nginx\",pid=4217))",CY),("out","who uses port 80? nginx, PID 4217",YE)],fs=22)
def b29(c,t,u): cards(c,u,[("web server","nginx",CY),("database","postgres",GR),("remote login","sshd",YE)],3,y0=150,y1=400,step=0.16,tsize=40,ssize=30)
def b30(c,t,u):
    c.text(640,100,"systemd  →  systemctl",F("inter",38),CY)
    for i,(s,col) in enumerate([("start",GR),("stop",RD),("restart",YE),("status",CY)]):
        p=back(P(u,0.1+i*0.14,0.26+i*0.14)); x=60+i*300
        if p>0.05: c.rect((x,220,x+270*p,340),16,PANEL,col,3)
        if p>0.85: c.text(x+135,280,s,F("mono",34),col)
    if u>0.7: c.text(640,450,"usually needs  sudo",F("inter",32),TX)
b31=T([("cmd","systemctl status nginx"),("out","● nginx.service - nginx web server\n   Active: active (running) since Mon\n Main PID: 4217 (nginx)",GR),("out","red + failed  →  something is wrong",RD)],fs=22)
b32=T([("cmd","sudo systemctl start nginx"),("cmd","sudo systemctl stop nginx"),("cmd","sudo systemctl restart nginx"),("cmd","sudo systemctl reload nginx"),("out","reload: re-read settings, no stop",YE)],fs=22)
b33=T([("cmd","sudo systemctl enable nginx"),("out","(will start at boot)",GR),("cmd","sudo systemctl disable nginx"),("cmd","sudo systemctl enable --now nginx"),("out","enable + start together",YE)],fs=22)
b34=T([("cmd","systemctl list-units --type=service"),("out","nginx.service   loaded active running\nssh.service     loaded active running",CY),("cmd","systemctl is-active nginx"),("out","active",GR)],fs=21)
b35=T([("cmd","journalctl -u nginx -n 3"),("out","Dec 11 10:00 nginx: started\nDec 11 10:05 nginx: reload ok\nDec 11 10:09 nginx: worker 4217",CY),("cmd","journalctl -u nginx -f"),("out","(follows live)",YE)],fs=22)
def b36(c,t,u): bul(c,u,["--since \"1 hour ago\"   recent logs","-p err                  errors only","-b                        since last boot","-u name -n 50      one service"],title="journalctl filters",mono=True,size=24,step=0.18)
def b37(c,t,u):
    term(c,t,u,[("out","[Unit]\nDescription=My app",YE),("out","[Service]\nExecStart=/usr/bin/myapp\nRestart=on-failure",GR),("out","[Install]\nWantedBy=multi-user.target",CY)],box=(100,90,1180,590),fs=26,title="/etc/systemd/system/myapp.service",a0=0.05)
def b38(c,t,u):
    pairs(c,u,[("app crashes, stays down","Restart=on-failure brings it back"),("unit file edited, no effect","sudo systemctl daemon-reload")])
def b39(c,t,u): bul(c,u,["systemctl status nginx  →  failed","journalctl -u nginx -n 20","log: port 80 already in use","now we know why"],title="Website down? Step 1-2",mono=True,size=24,step=0.2,mark="tick")
def b40(c,t,u): bul(c,u,["ss -tlnp shows who holds port 80","kill the old process","systemctl restart nginx","systemctl status  →  active"],title="Website down? Step 3-5",mono=True,size=24,step=0.2,mark="tick")
def b41(c,t,u): bul(c,u,["uptime  →  see the load","top, press P  →  who uses CPU?","ps  →  what is that process?","restart it or fix the app"],title="Server slow? Measure first",mono=True,size=24,step=0.2,mark="tick")
b42=T([("cmd","ps aux | head -n 3"),("out","USER PID %CPU COMMAND\nroot   1  0.0 systemd",CY),("cmd","sleep 200 &"),("cmd","jobs"),("out","[1]+ Running  sleep 200 &",GR),("out","(illustrative output)",DIM)],fs=22)
b43=T([("cmd","pgrep sleep"),("out","9455",CY),("cmd","kill 9455"),("cmd","jobs"),("out","[1]+ Terminated  sleep 200",YE),("cmd","systemctl status ssh"),("out","Active: active (running)   (q to leave)",GR)],fs=21)
def b44(c,t,u): pairs(c,u,[("kill -9 first","try plain kill first"),("pkill with a vague name","check with pgrep first"),("no enable, gone after reboot","enable the service")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which command lists ALL processes?","2. Which signal number is polite SIGTERM?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  ps aux","2.  15","3.  systemctl enable","4.  journalctl -u name"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["process = running program, with a PID","ps and top watch them","kill: polite 15 first, -9 last","services run in the background: systemctl","journalctl shows the logs"],title="Recap",mark="tick",size=26)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: package management with apt",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon5.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon5.BASE); neon5.SC[sid](c,t,u); chrome(c,sid); return c.out()
