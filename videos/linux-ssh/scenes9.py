from neon9 import *
import neon9
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F9(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def b01(c,t,u):
    hero(c,t,u,"ssh",None,CY,230,200); c.text(640,350,typed("secure shell · keys · scp · rsync · tmux",P(u,0.25,0.5)),F("inter",38),TX)
    pillrow(c,u,["login","keys","copy files","secure"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==8 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)) if i<9 else BORD,2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX if i<9 else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  What SSH is, first login","2  Keys instead of passwords","3  config, scp, rsync","4  tmux + securing the server","5  Troubleshooting errors"],title="What we will cover",step=0.15)
def b04(c,t,u): cards(c,u,[("secure","encrypted\nend to end",GR),("shell","a terminal on\nanother computer",CY),("remote","over the\nnetwork",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=26,gap=30)
def b05(c,t,u):
    for i,(s,sub,col,x) in enumerate([("your laptop","ssh  (client)",CY,230),("the server","sshd  (port 22)",GR,1050)]):
        p=back(P(u,0.05+i*0.2,0.25+i*0.2))
        if p>0.05: c.glowrect((x-190,200,x+190,360),20,col,12,0.3); c.rect((x-190,200,x+190,360),20,PANEL,col,3); (c.text(x,255,s,F("inter",34),col) if p>0.85 else None); (c.text(x,315,sub,F("mono",26),TX) if p>0.85 else None)
    if u>0.5: c.line([(430,280),(430+180*eo(P(u,0.5,0.8)),280)],YE,5); c.line([(850-180*eo(P(u,0.5,0.8)),280),(850,280)],YE,5)
    if u>0.8: c.text(640,470,"encrypted connection",F("inter",34),YE)
b06=T([("cmd","ssh stacks@203.0.113.10"),("out","stacks@203.0.113.10's password:",YE),("out","Welcome to Ubuntu ...",CY),("cmd","hostname","stacks@web1:~$ "),("out","web1",GR)],fs=23)
b07=T([("cmd","ssh stacks@203.0.113.10"),("out","The authenticity of host ... can't be established.\nED25519 key fingerprint is SHA256:abc...",YE),("out","Are you sure (yes/no)?  yes",CY),("out","saved in ~/.ssh/known_hosts",GR)],fs=21)
b08=T([("cmd","ssh -p 2222 stacks@203.0.113.10"),("out","(server using port 2222)",YE),("cmd","exit","stacks@web1:~$ "),("out","logout   (back on your own machine)",GR)],fs=23)
def b09(c,t,u): pairs(c,u,[("passwords: guessable","keys: long random secret"),("bots try millions","bots cannot guess a key")])
def b10(c,t,u): cards(c,u,[("public key","the padlock\nshare freely",GR),("private key","the only key\nnever share",RD),("server","holds the padlock",CY)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=26,gap=30)
b11=T([("cmd","ssh-keygen -t ed25519"),("out","Enter file in which to save the key (/home/stacks/.ssh/id_ed25519):",CY),("out","Enter passphrase (empty for no passphrase):",YE),("out","Your identification has been saved.",GR)],fs=20)
def b12(c,t,u): cards(c,u,[("id_ed25519","PRIVATE key\nnever share",RD),("id_ed25519.pub","PUBLIC key\nshare freely",GR)],2,y0=150,y1=420,step=0.2,tsize=34,ssize=28,gap=40)
b13=T([("cmd","ssh-copy-id stacks@203.0.113.10"),("out","stacks@203.0.113.10's password:",YE),("out","Number of key(s) added: 1",GR),("out","key saved in ~/.ssh/authorized_keys on the server",CY)],fs=21)
b14=T([("cmd","chmod 700 ~/.ssh"),("cmd","chmod 600 ~/.ssh/authorized_keys"),("cmd","chmod 600 ~/.ssh/id_ed25519"),("out","too open = ssh refuses to use them",YE)],fs=24)
b15=T([("cmd","ssh stacks@203.0.113.10"),("out","Enter passphrase for key '/home/stacks/.ssh/id_ed25519':",YE),("out","Welcome to Ubuntu ...",CY),("out","no server password needed",GR)],fs=22)
b16=T([("cmd","eval $(ssh-agent)"),("cmd","ssh-add"),("out","Enter passphrase: (once)",YE),("out","Identity added",GR),("out","next logins: instant",CY)],fs=24)
b17=T([("cmd","ssh stacks@203.0.113.10 'uptime'"),("out"," 10:15:02 up 12 days, load average: 0.10",CY),("out","(back on your own prompt)",GR),("out","(illustrative output)",DIM)],fs=22)
def b18(c,t,u): cards(c,u,[("Host","short name",CY),("HostName","address",GR),("User","login name",YE),("IdentityFile","which key",MG)],4,y0=160,y1=420,step=0.14,tsize=30,ssize=24,gap=18)
b19=F9("~/.ssh/config",["Host web1","    HostName 203.0.113.10","    User stacks","    IdentityFile ~/.ssh/id_ed25519","","# now:  ssh web1"],fs=24,col=CY)
b20=T([("cmd","scp report.txt stacks@web1:/home/stacks"),("out","report.txt   100%  4KB",CY),("out","the colon marks the remote side",YE)],fs=22)
b21=T([("cmd","scp stacks@web1:/var/log/app.log ."),("cmd","scp -r stacks@web1:/home/stacks/site ."),("cmd","scp -P 2222 file.txt stacks@web1:~"),("out","-r folders     -P (capital) port",YE)],fs=21)
b22=T([("cmd","rsync -avz site/ stacks@web1:/var/www/site/"),("out","sending incremental file list\nindex.html\nstyle.css",CY),("out","only changed files travel",GR)],fs=21)
def b23(c,t,u): cards(c,u,[("site/","copies the\nCONTENTS",GR),("site","copies the\nFOLDER itself",CY),("--dry-run","preview,\nchange nothing",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=26,gap=30)
b24=T([("cmd","sftp stacks@web1"),("cmd","put report.txt","sftp> "),("cmd","get app.log","sftp> "),("cmd","ls","sftp> "),("cmd","exit","sftp> ")],fs=24)
b25=T([("cmd","ssh -L 8080:localhost:80 stacks@web1"),("out","your port 8080  →  server port 80",CY),("out","open http://localhost:8080",YE)],fs=22)
def b26(c,t,u): pairs(c,u,[("connection drops, session dies","tmux keeps it alive"),("program stops with you","reconnect, carry on")])
b27=T([("cmd","tmux new -s work"),("out","(run your commands)  Ctrl+b  then  d",YE),("out","[detached]",CY),("cmd","tmux attach -t work"),("out","everything is still there",GR)],fs=23)
def b28(c,t,u): cards(c,u,[("file","/etc/ssh/\nsshd_config",CY),("edit with","sudo nano",GR),("first change","no passwords",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=26,gap=30)
b29=F9("/etc/ssh/sshd_config",["PasswordAuthentication no","PermitRootLogin no","","# test your key login FIRST"],fs=28,col=YE)
b30=T([("cmd","sudo systemctl restart ssh"),("out","keep this session OPEN",YE),("out","test a NEW login in a second terminal",CY),("out","fails? fix it in the first one",GR)],fs=24)
b31=T([("cmd","sudo ufw allow OpenSSH"),("cmd","sudo ufw enable"),("out","allow SSH FIRST, then enable",YE),("cmd","sudo ufw status"),("out","OpenSSH   ALLOW   Anywhere",CY)],fs=24)
def b32(c,t,u): pairs(c,u,[("changing the port alone","keys are the real security"),("endless failed logins","fail2ban blocks them")])
b33=T([("cmd","chmod 400 mykey.pem"),("cmd","ssh -i mykey.pem ubuntu@203.0.113.10"),("out","(default user depends on the image)",YE),("out","(illustrative output)",DIM)],fs=24)
b34=T([("cmd","ssh stacks@203.0.113.10"),("out","ssh: connect to host ... port 22: Connection refused",RD),("cmd","systemctl status ssh","admin@server:~$ "),("out","server answers, but sshd is not listening",YE)],fs=21)
def b35(c,t,u): bul(c,u,["wrong address?","server turned off?","firewall dropping packets?","cloud security rule for port 22"],title="Connection timed out",size=30,step=0.2,mark="tick")
b36=T([("cmd","ssh stacks@web1"),("out","stacks@web1: Permission denied (publickey).",RD),("cmd","ssh -v -i ~/.ssh/id_ed25519 stacks@web1"),("out","user? key? permissions on ~/.ssh?",YE)],fs=21)
b37=T([("out","WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!",RD),("out","reinstalled server?  or an attack?  verify first",YE),("cmd","ssh-keygen -R web1"),("out","(removes the old entry)",GR)],fs=22)
def b38(c,t,u): bul(c,u,["one key per device","passphrase on every key","never share or commit a private key","remove keys of people who leave"],title="Good habits",size=30,step=0.2,mark="tick")
def b39(c,t,u): bul(c,u,["ssh in with the given password","ssh-copy-id user@server","test the key login","disable password login"],title="New server: four steps",mono=True,size=26,step=0.2,mark="tick")
def b40(c,t,u): bul(c,u,["rsync -avz --dry-run site/ web1:/var/www/site/","check the file list","run again without --dry-run","only changed files travel"],title="Deploy a website",mono=True,size=22,step=0.2,mark="tick")
def b41(c,t,u): bul(c,u,["keep session 1 open","edit sshd_config, restart","test login in session 2","fails? fix it in session 1"],title="Never lock yourself out",size=30,step=0.2,mark="tick")
b42=T([("cmd","ssh-keygen -t ed25519"),("out","(press Enter at each question)",DIM),("cmd","ssh-copy-id stacks@web1"),("cmd","ssh stacks@web1"),("out","(no password prompt)",GR),("cmd","exit","stacks@web1:~$ "),("out","(illustrative output)",DIM)],fs=22)
b43=T([("out","# ~/.ssh/config:  Host web1 ...",DIM),("cmd","ssh web1"),("cmd","exit","stacks@web1:~$ "),("cmd","scp notes.txt web1:"),("cmd","ssh web1 uptime"),("out","10:15  up 12 days  (illustrative)",CY)],fs=22)
def b44(c,t,u): pairs(c,u,[("share the private key","share only the .pub key"),("passwords off before testing","test key login first"),("ufw enable before allow","allow OpenSSH first")])
def b45(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which key goes to the server?","2. Which command copies a file to a server?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b46(c,t,u):
    L=["1.  the PUBLIC key","2.  scp","3.  authorized_keys","4.  tmux"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b47(c,t,u): bul(c,u,["ssh = secure terminal on a remote server","keys, not passwords: ssh-keygen + ssh-copy-id","~/.ssh/config for short names","scp + rsync copy files, tmux keeps sessions","secure sshd carefully, test before closing"],title="Recap",mark="tick",size=24)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: Linux networking commands",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon9.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon9.BASE); neon9.SC[sid](c,t,u); chrome(c,sid); return c.out()
