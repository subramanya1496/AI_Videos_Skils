from neon10 import *
import neon10
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F10(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def pairs2(c,u):
    rows=[("addresses + routes","ip"),("reachability","ping"),("DNS","dig"),("ports","ss"),("the application","curl")]
    for i,(a,b) in enumerate(rows):
        p=back(P(u,0.05+i*0.15,0.2+i*0.15)); y=110+i*92
        if p<=0.05: continue
        col=[CY,GR,YE,MG,PU][i]; c.rect((120,y,1160,y+74),14,PANEL,col+(200,),2)
        if p>0.85: c.text(160,y+37,a,F("inter",28),TX,'lm'); c.text(1120,y+37,b,F("mono",32),col,'rm')
def b01(c,t,u):
    hero(c,t,u,"ip · ping · dig",None,CY,120,190); c.text(640,330,typed("find out why it will not connect",P(u,0.25,0.5)),F("inter",38),TX)
    pillrow(c,u,["ip","ping","dig","ss","curl"],440,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["01  Basics + file system","02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands"]
    for i,s in enumerate(L):
        col=GR if i==9 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)),2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX,'lm')
def b03(c,t,u): bul(c,u,["1  A method: the ladder","2  ip: addresses and routes","3  ping and traceroute","4  dig for DNS","5  ss for ports, curl for apps"],title="What we will cover",step=0.15)
def b04(c,t,u): bul(c,u,["1  do I have an address?","2  can I reach the router?","3  can I reach the internet?","4  does the name resolve?","5  is the port open?","6  does the app answer?"],title="The troubleshooting ladder",size=27,step=0.12,mark="tick")
def b05(c,t,u): pairs2(c,u)
b06=T([("cmd","ip addr"),("out","2: eth0: <UP>  inet 192.168.1.20/24",CY),("cmd","ip -br a"),("out","lo    UNKNOWN  127.0.0.1/8\neth0  UP       192.168.1.20/24",GR)],fs=22)
def b07(c,t,u): cards(c,u,[("state UP","the link\nworks",GR),("inet","your IPv4\naddress",CY),("/24","the network\nprefix",YE),("lo","loopback\n127.0.0.1",MG)],4,y0=150,y1=420,step=0.14,tsize=34,ssize=24,gap=18)
b08=T([("cmd","ip link"),("out","eth0: <BROADCAST,UP,LOWER_UP>",CY),("cmd","hostname -I"),("out","192.168.1.20",GR),("cmd","sudo ip link set eth0 up"),("out","ifconfig is old: use ip",YE)],fs=22)
b09=T([("cmd","ip route"),("out","default via 192.168.1.1 dev eth0\n192.168.1.0/24 dev eth0 src 192.168.1.20",CY),("out","default via = your gateway (router)",YE),("out","no default line = no internet",RD)],fs=21)
def b10(c,t,u):
    for i,(s,x,col) in enumerate([("you",220,CY),("server",1060,GR)]):
        p=back(P(u,0.05,0.2))
        if p>0.05: c.glowrect((x-110,210,x+110,330),18,col,10,0.3); c.rect((x-110,210,x+110,330),18,PANEL,col,3); (c.text(x,270,s,F("inter",34),col) if p>0.85 else None)
    a=eo(P(u,0.25,0.55)); c.line([(340,250),(340+(720-340)*a,250)],YE,5); c.text(640,215,typed("echo request",P(u,0.25,0.5)),F("mono",26),YE)
    b=eo(P(u,0.6,0.9)); c.line([(940,300),(940-(940-340)*b,300)],GR,5); c.text(640,345,typed("echo reply",P(u,0.6,0.85)),F("mono",26),GR)
    if u>0.85: c.text(640,470,"reachable, and how fast",F("inter",36),TX)
b11=T([("cmd","ping -c 4 example.com"),("out","64 bytes from 93.184.216.34: ttl=56 time=11.2 ms\n64 bytes from 93.184.216.34: ttl=56 time=10.9 ms",CY),("out","4 packets transmitted, 4 received, 0% packet loss\nrtt min/avg/max = 10.9/11.0/11.2 ms",GR),("out","(illustrative output)",DIM)],fs=19)
b12=T([("cmd","ping -c 4 192.168.1.1"),("cmd","ping -i 2 example.com"),("out","Ctrl+c   stops ping",YE),("out","-c  count     -i  interval",CY)],fs=24)
def b13(c,t,u): bul(c,u,["ping 192.168.1.1   (gateway)","ping 8.8.8.8   (internet)","ping example.com   (DNS)","where it stops = the fault"],title="Ping in order",mono=True,size=26,step=0.2,mark="tick")
def b14(c,t,u): pairs(c,u,[("no reply = server down?","maybe ICMP is blocked"),("firewalls drop ping","confirm with curl or nc")])
b15=T([("cmd","traceroute example.com"),("out"," 1  192.168.1.1     1.2 ms\n 2  10.20.0.1       8.4 ms\n 3  * * *\n 4  93.184.216.34  11.0 ms",CY),("out","each line = one router (hop)",YE),("out","(illustrative output)",DIM)],fs=21)
def b16(c,t,u): cards(c,u,[("times grow","along the\npath",GR),("* * *","router did\nnot answer",YE),("stars to the end","fault near\nthat hop",RD)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=26,gap=30)
b17=T([("cmd","mtr -r -c 10 example.com"),("out","HOST            Loss%  Avg\n1. 192.168.1.1   0.0%   1.3\n2. 10.20.0.1     0.0%   8.5\n3. 93.184.216.34 0.0%  11.1",CY),("out","ping + traceroute, live",GR),("out","(illustrative output)",DIM)],fs=21)
b18=T([("cmd","dig example.com"),("out","status: NOERROR\nexample.com.  3600  IN  A  93.184.216.34",CY),("out","3600 = TTL in seconds (cache time)",YE),("out","(illustrative output)",DIM)],fs=22)
b19=T([("cmd","dig +short example.com"),("out","93.184.216.34",CY),("cmd","dig example.com MX"),("cmd","dig example.com NS"),("out","A address   MX mail   TXT text   NS name servers   CNAME alias",YE)],fs=19)
b20=T([("cmd","dig @8.8.8.8 example.com +short"),("out","93.184.216.34   (Google's resolver)",CY),("out","works here, fails on yours?",YE),("out","then fix your DNS setting",GR)],fs=23)
b21=T([("cmd","host example.com"),("cmd","cat /etc/resolv.conf"),("out","nameserver 127.0.0.53",CY),("cmd","resolvectl status"),("cmd","dig -x 93.184.216.34 +short"),("out","reverse lookup: address to name",YE)],fs=22)
b22=T([("cmd","sudo ss -tulnp"),("out","Netid State  Local Address:Port  Process\ntcp   LISTEN 0.0.0.0:22         sshd\ntcp   LISTEN 127.0.0.1:5432     postgres",CY),("out","ss replaced netstat   (illustrative output)",DIM)],fs=20)
def b23(c,t,u): cards(c,u,[("t","TCP",CY),("u","UDP",GR),("l","listening",YE),("n","numbers",MG),("p","program",PU)],5,y0=150,y1=420,step=0.12,tsize=64,ssize=26,gap=16)
def b24(c,t,u): pairs(c,u,[("127.0.0.1:5432","local only"),("0.0.0.0:22","reachable by everyone")])
b25=T([("cmd","ss -tn"),("cmd","ss -tn state established"),("cmd","ss -ltn sport = :80"),("out","-l listening   -t tcp   -n numbers",YE)],fs=24)
b26=T([("cmd","sudo lsof -i :8080"),("out","COMMAND  PID  USER  NAME\npython3  4121 stacks TCP *:8080 (LISTEN)",CY),("cmd","sudo kill 4121"),("out","(illustrative output)",DIM)],fs=22)
b27=T([("cmd","curl -s https://example.com"),("out","<!doctype html>\n<h1>Example Domain</h1> ...",CY),("out","-s hides the progress bar",YE),("out","tests the application itself",GR)],fs=23)
b28=T([("cmd","curl -I https://example.com"),("out","HTTP/2 200\ncontent-type: text/html",CY),("cmd","curl -v https://example.com"),("out","200 OK    301 redirect    404 not found    500 server error",YE)],fs=21)
b29=T([("cmd","curl -L http://example.com"),("cmd","curl -o page.html https://example.com"),("cmd","curl --max-time 10 https://example.com"),("out","-L follow redirects   -o save to file",YE)],fs=20)
b30=T([("cmd","curl -X POST https://api.example.com/items \\"),("cmd","  -H 'Content-Type: application/json' \\","> "),("cmd","  -d '{\"name\":\"test\"}'","> "),("out","-X method  -H header  -d data",YE)],fs=20)
b31=T([("cmd","curl -s -o /dev/null -w '%{time_total}\\n' example.com"),("out","0.020 0.145",CY),("out","connect slow = network\ntotal slow = server",YE)],fs=19)
b32=T([("cmd","wget https://example.com/file.zip"),("cmd","wget -c https://example.com/file.zip"),("out","-c continues a broken download",YE),("out","curl for APIs, wget for downloads",GR)],fs=22)
b33=T([("cmd","nc -zv web1 22"),("out","Connection to web1 22 port [tcp/ssh] succeeded!",GR),("cmd","nc -zv web1 8080"),("out","nc: connect to web1 port 8080: Connection refused",RD)],fs=21)
def b34(c,t,u): pairs(c,u,[("Connection refused","machine answered, nothing listens"),("Timed out","no answer: firewall or address")])
b35=T([("cmd","ip neigh"),("out","192.168.1.1 dev eth0 lladdr aa:bb:cc:dd:ee:ff REACHABLE",CY),("cmd","sudo ufw status"),("out","22/tcp  ALLOW   Anywhere",GR)],fs=21)
b36=T([("cmd","ip route"),("out","192.168.1.0/24 dev eth0   (no default line)",RD),("cmd","sudo ip route add default via 192.168.1.1"),("cmd","ping -c 2 8.8.8.8"),("out","internet works again   (illustrative)",GR)],fs=21)
b37=T([("cmd","ping -c 1 example.com"),("out","ping: example.com: Name or service not known",RD),("cmd","ping -c 1 93.184.216.34"),("out","works!  so DNS is the problem",GR),("cmd","dig @8.8.8.8 +short example.com")],fs=21)
b38=T([("cmd","sudo ss -tlnp | grep 8080"),("out","LISTEN 0.0.0.0:8080  users:((\"python3\",pid=4121))",CY),("out","address already in use",RD),("out","stop it, or choose another port",YE)],fs=21)
def b39(c,t,u): pairs(c,u,[("127.0.0.1:3000","works only on the server"),("0.0.0.0:3000","reachable from the laptop")])
def b40(c,t,u): bul(c,u,["curl timing: connect large?","yes: network, use mtr","connect small, total large?","yes: the app is slow"],title="Slow site?",size=28,step=0.2,mark="tick")
b41=T([("cmd","sudo tcpdump -i any port 53"),("out","10:15:02 IP 192.168.1.20 > 8.8.8.8: A? example.com",CY),("cmd","sudo tcpdump -w cap.pcap"),("out","needs root, output is dense",YE)],fs=21)
def b42(c,t,u): cards(c,u,[("ip a","addresses",CY),("ip route","gateway",GR),("ping","reachable?",YE),("mtr","path",MG),("dig","DNS",PU),("ss -tulnp","ports",OR),("curl -I","the app",CY),("nc -zv","one port",GR)],4,y0=130,y1=590,step=0.1,tsize=30,ssize=24,gap=18)
b43=T([("cmd","ip -br a"),("cmd","ip route"),("cmd","ping -c 4 192.168.1.1"),("cmd","ping -c 4 8.8.8.8"),("out","0% packet loss   (illustrative output)",GR)],fs=23)
b44=T([("cmd","dig +short example.com"),("out","93.184.216.34",CY),("cmd","sudo ss -tulnp | head -3"),("cmd","curl -I https://example.com"),("out","HTTP/2 200   you climbed the ladder",GR)],fs=22)
def b45(c,t,u): pairs(c,u,[("no ping = server down","maybe ICMP is blocked"),("forget -n with ss","add -n: no lookups"),("use ifconfig","use ip instead")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which command shows your default gateway?","2. Which command shows listening ports?"]):
        p=back(P(u,0.12+i*0.3,0.3+i*0.3))
        if p>0.05: col=[YE,GR][i]; c.glowrect((100,200+i*140,1180,300+i*140),16,col,10,0.3); c.rect((100,200+i*140,1180,300+i*140),16,PANEL,col,2); (c.text(640,250+i*140,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.8: c.text(640,520,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    L=["1.  ip route","2.  ss -tulnp","3.  dig","4.  curl -I"]
    for i,s in enumerate(L):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=120+i*105
        if p>0.05: col=[YE,GR,MG,CY][i]; c.rect((130,y,1150,y+80),14,PANEL,col,2); check(c,168,y+40,col,0.9,4); (c.text(215,y+40,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    pp=back(P(u,0.04,0.2))
    if pp>0.05: c.glowrect((640-130*pp,110,640+130*pp,230),22,RD,10,0.5); c.rect((640-130*pp,110,640+130*pp,230),22,RD); c.poly([(610,140),(610,200),(670,170)],(255,255,255))
    c.glow(640,300,"Subscribe to Simple Stacks",F("inter",56*back(P(u,0.2,0.35))),CY,blur=10)
    if u>0.4: c.text(640,400,"hit the bell",F("inter",40),MG)
    if u>0.55: c.text(640,480,"next: disks, archives and cron",F("inter",36),YE)
    if u>0.75: c.text(640,550,"which topic should come after? tell me below",F("interm",26),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon10.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon10.BASE); neon10.SC[sid](c,t,u); chrome(c,sid); return c.out()
