from scenes_t import *
from scenes_h import rows,srv,brw,RED_P,BROWN_P
def rt(u,a,x,y,sd,lab=None): N(ic_router,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16))
def ph(u,a,x,y,sd,lab=None): N(ic_phone,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16))
def prn(u,a,x,y,sd,lab=None): N(ic_printer,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16))
def wr(u,pairs,sd,a=0.06,st=0.26):
    for i,(a_,b_) in enumerate(pairs):
        y=130+i*150; chip(60,y,600,y+100,(255,215,210),u,a+i*st,sd+i,a_,28,'b'); cross(40,y+50,P(u,a+0.04+i*st,a+0.12+i*st),i); arrow((605,y+50),(690,y+50),P(u,a+0.1+i*st,a+0.16+i*st),GRAY,4,sd+10+i); chip(700,y,1240,y+100,GREEN_P,u,a+0.14+i*st,sd+20+i,b_,28,'b')

def b01(t,u):
    text(640,100,"NAT & Firewalls",'b',100,ORANGE,P(t,0.2,1.6)); chip(240,230,1040,330,WHITE,u,0.15,4010,"many devices, one public IP",44,'b')
    T(640,430,"how do they all share it?",u,0.5,'b',46,INK); T(640,510,"and what keeps bad traffic out?",u,0.75,'h',38,GRAY)
def b02(t,u):
    items=["Networks","IP","DNS","TCP/UDP","Ports","OSI","HTTPS","REST","Subnet","DHCP\nARP","NAT\nFirewall\n(here)"]
    for i,s in enumerate(items): box(8+i*115,230,116+i*115,360,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,BLUE_P][i],P(u,0.04+i*0.07,0.12+i*0.07),4020+i,s,17,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=12)
    T(640,490,"sharing one address, and staying safe",u,0.78,'b',40,ORANGE)
def b03(t,u):
    for i,(s,fc) in enumerate([("1. Why we need NAT",BLUE_P),("2. How NAT works: the table",GREEN_P),("3. Port forwarding",YEL_P),("4. Firewalls and rules",ORANGE_P),("5. Cloud and best practice",PURPLE_P),("6. A demo and a quiz",BLUE_P)]): chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,4040+i,s,32,'b')
# ---------- problem
def b04(t,u):
    chip(160,130,1120,230,YEL_P,u,0.05,4050,"IPv4: 32 bits = about 4 billion addresses",40,'b')
    for i,s in enumerate(["phones","laptops","TVs","cameras","watches"]): chip(60+i*236,300,260+i*236,380,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P,BLUE_P][i],u,0.3+i*0.1,4051+i,s,30,'b')
    T(640,480,"billions of devices: not enough public addresses",u,0.8,'b',40,RED)
def b05(t,u):
    chip(100,140,1180,230,BLUE_P,u,0.05,4060,"private:  192.168.1.10",44,'m'); arrow((640,240),(640,320),P(u,0.3,0.4),GRAY,5,4061)
    chip(100,330,1180,420,RED_P,u,0.4,4062,"the internet will not route it",40,'b'); cross(70,375,P(u,0.5,0.6),0)
    T(640,520,"a private address cannot travel across the internet",u,0.8,'b',38,ORANGE)
def b06(t,u):
    lap(150,260,u,0.03,4070,"private laptop"); N(ic_cloud,P(u,0.1,0.2),1000,240,4071); text(1000,320,"web server",'b',26,INK,P(u,0.2,0.3))
    chip(430,200,730,280,YEL_P,u,0.4,4072,"a translator?",36,'b'); pk(u,0.5,0.7,0.85,(260,260),(420,260),"hello",'q'); cross(780,240,P(u,0.6,0.7),0)
    T(640,480,"we need a translator at the edge",u,0.8,'b',42,ORANGE)
# ---------- what is NAT
def b07(t,u):
    text(640,150,"NAT",'b',120,ORANGE,P(t,0.2,1.4)); chip(160,250,1120,330,YEL_P,u,0.15,4080,"Network Address Translation",44,'b')
    chip(60,400,380,480,BLUE_P,u,0.45,4081,"packet in",34,'b'); arrow((385,440),(470,440),P(u,0.5,0.56),GRAY,5,4082); chip(480,400,800,480,GREEN_P,u,0.56,4083,"rewrite address",34,'b'); arrow((805,440),(890,440),P(u,0.62,0.68),GRAY,5,4084); chip(900,400,1220,480,ORANGE_P,u,0.7,4085,"packet out",34,'b')
    T(640,570,"your router does this for you",u,0.85,'b',38,INK)
def b08(t,u):
    for i,(a,b,fc) in enumerate([("employee calls out","laptop sends a request",BLUE_P),("receptionist remembers who","router remembers who",GREEN_P),("outside sees main number","internet sees public IP",YEL_P)]):
        x=40+i*410; chip(x,140,x+370,230,fc,u,0.05+i*0.2,4090+i,a,26,'b'); arrow((x+185,236),(x+185,300),P(u,0.12+i*0.2,0.2+i*0.2),GRAY,4,4095+i); chip(x,306,x+370,396,fc,u,0.15+i*0.2,4100+i,b,26,'b')
    T(640,480,"an office with one phone number",u,0.8,'b',42,ORANGE)
def b09(t,u):
    box(30,170,520,420,BLUE_P,P(u,0.05,0.2),4110,"private network\n192.168.1.x",34,'b',P(u,0.12,0.28),r=18); rt(u,0.3,640,300,4111,"router (NAT)"); box(760,170,1250,420,GREEN_P,P(u,0.4,0.55),4112,"internet\npublic IP: 203.0.113.5",32,'b',P(u,0.48,0.62),r=18)
    T(640,520,"NAT happens at the edge",u,0.82,'b',42,ORANGE)
# ---------- how NAT works
def b10(t,u):
    lap(150,260,u,0.03,4120,"192.168.1.10"); rt(u,0.08,640,260,4121,"router"); N(ic_cloud,P(u,0.12,0.22),1100,240,4122)
    pk(u,0.25,0.5,0.8,(260,260),(540,260),"src 192.168.1.10:50000",'q')
    T(640,450,"step 1: the packet reaches the router",u,0.75,'b',42,ORANGE)
def b11(t,u):
    lap(150,260,u,0.03,4130,"laptop"); rt(u,0.08,640,260,4131,"router"); N(ic_cloud,P(u,0.12,0.22),1100,240,4132)
    chip(300,110,980,190,YEL_P,u,0.25,4133,"src 192.168.1.10  ->  203.0.113.5",28,'m'); pk(u,0.4,0.7,0.9,(740,260),(1000,260),"src 203.0.113.5:40000",'r')
    T(640,450,"step 2: the router rewrites the source",u,0.8,'b',42,ORANGE)
def b12(t,u):
    T(640,115,"NAT table",u,0.03,'b',44,INK)
    rows(u,["192.168.1.10:50000  <->  203.0.113.5:40000","192.168.1.20:51000  <->  203.0.113.5:40001","192.168.1.30:52000  <->  203.0.113.5:40002"],60,1220,160,110,84,0.08,0.2,28,(BLUE_P,GREEN_P,YEL_P),sd=4140,kind='m')
    T(640,540,"private address and port  <->  public address and port",u,0.85,'b',34,ORANGE)
def b13(t,u):
    lap(150,260,u,0.03,4150,"laptop"); rt(u,0.08,640,260,4151,"router"); N(ic_cloud,P(u,0.12,0.22),1100,240,4152)
    pk(u,0.25,0.45,0.55,(1000,260),(740,260),"to 203.0.113.5:40000",'a'); pk(u,0.55,0.75,0.9,(540,260),(260,260),"to 192.168.1.10:50000",'a')
    T(640,450,"step 3: the table finds the laptop",u,0.8,'b',42,ORANGE)
def b14(t,u):
    for i,(n,fc) in enumerate([("laptop  :50000",BLUE_P),("phone  :51000",GREEN_P),("TV  :52000",PURPLE_P)]): chip(40,140+i*110,380,220+i*110,fc,u,0.05+i*0.1,4160+i,n,30,'b')
    rt(u,0.35,620,270,4163,"router")
    for i,n in enumerate([":40000",":40001",":40002"]): chip(860,140+i*110,1240,220+i*110,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.5+i*0.1,4164+i,"203.0.113.5 "+n,28,'m')
    T(640,520,"same public address, different ports",u,0.85,'b',42,ORANGE)
# ---------- types
def b15(t,u):
    rows(u,["static NAT:  one private  <->  one public, always","dynamic NAT:  private addresses share a pool","PAT:  many devices share ONE public address"],60,1220,140,130,90,0.05,0.25,28,(BLUE_P,GREEN_P,YEL_P),[1,1,1],4170)
    T(640,560,"three types of NAT",u,0.88,'b',44,ORANGE)
def b16(t,u):
    chip(100,140,1180,230,YEL_P,u,0.05,4180,"PAT = Port Address Translation",44,'b'); chip(100,280,1180,370,GREEN_P,u,0.3,4181,"also called  NAT overload",40,'b')
    chip(100,420,1180,510,BLUE_P,u,0.55,4182,"what almost every home router does",40,'b'); T(640,570,"ports keep the conversations apart",u,0.85,'b',38,ORANGE)
# ---------- port forwarding & limits
def b17(t,u):
    N(ic_cloud,P(u,0.03,0.12),200,230,4190); rt(u,0.1,640,250,4191,"router"); lap(1080,250,u,0.15,4192,"inside")
    pk(u,0.3,0.5,0.6,(330,250),(540,250),"unasked packet",'q'); cross(450,250,P(u,0.55,0.65),0)
    T(640,430,"no table entry: nobody asked for it, dropped",u,0.7,'b',38,RED); T(640,510,"some natural protection",u,0.88,'h',36,GRAY)
def b18(t,u):
    chip(100,140,1180,230,YEL_P,u,0.05,4200,"port forwarding rule",44,'b'); chip(100,280,1180,370,BLUE_P,u,0.3,4201,"port 25000   ->   192.168.1.50",44,'m')
    T(640,470,"traffic on port 25000 goes to the game server",u,0.7,'b',38,ORANGE)
def b19(t,u):
    lap(120,250,u,0.03,4210,"friend"); rt(u,0.08,640,250,4211,"router"); srv(u,0.12,1100,250,4212,"game server")
    pk(u,0.25,0.45,0.55,(230,250),(540,250),":25000",'q'); pk(u,0.55,0.75,0.85,(740,250),(1000,250),"forwarded",'q')
    T(640,450,"the rule sends it inside",u,0.8,'b',42,ORANGE)
def b20(t,u):
    rows(u,["every forwarded port is a door into your network","forward only what you truly need","avoid UPnP: it opens doors automatically"],100,1180,140,130,90,0.05,0.25,32,(RED_P,YEL_P,ORANGE_P),[0,1,0],4220)
    T(640,570,"keep forwarded services updated",u,0.88,'b',40,ORANGE)
def b21(t,u):
    for i in range(3): lap(130+i*140,240,u,0.05+i*0.06,4230+i,f"home {i+1}")
    rt(u,0.3,750,240,4233,"provider NAT"); N(ic_cloud,P(u,0.4,0.5),1110,230,4234)
    T(640,420,"CGNAT: many homes share one public address",u,0.65,'b',40,ORANGE); T(640,500,"port forwarding may not work",u,0.85,'b',38,RED)
def b22(t,u):
    rows(u,["breaks direct device to device contact","makes some apps and games harder","IPv6: so many addresses, NAT is not needed"],100,1180,140,130,90,0.05,0.25,32,(YEL_P,ORANGE_P,GREEN_P),[0,0,1],4240)
    T(640,570,"NAT costs and the IPv6 answer",u,0.88,'b',40,ORANGE)
# ---------- firewall
def b23(t,u):
    text(640,150,"Firewall",'b',110,ORANGE,P(t,0.2,1.4)); chip(160,260,1120,340,YEL_P,u,0.15,4250,"decides what is allowed in and out",42,'b')
    N(ic_cloud,P(u,0.4,0.5),180,470,4251); box(520,400,760,540,RED_P,P(u,0.5,0.65),4252,"firewall",34,'b',P(u,0.58,0.72),r=14); lap(1080,470,u,0.65,4253,"your network")
def b24(t,u):
    for i,(s,fc) in enumerate([("guest on the list  ->  enter",GREEN_P),("not on the list  ->  stopped",RED_P)]): chip(100,140+i*130,1180,230+i*130,fc,u,0.1+i*0.3,4260+i,s,40,'b')
    T(640,470,"a guard with a guest list",u,0.75,'b',46,ORANGE); T(640,540,"checking traffic against rules",u,0.9,'h',36,GRAY)
def b25(t,u):
    T(640,115,"a firewall rule",u,0.03,'b',44,INK)
    for i,(k,v,fc) in enumerate([("source","anywhere",BLUE_P),("destination","web server",GREEN_P),("port","443",YEL_P),("protocol","TCP",PURPLE_P),("action","ALLOW",ORANGE_P)]): chip(160,160+i*76,560,224+i*76,fc,u,0.08+i*0.14,4270+i,k,30,'b'); chip(600,160+i*76,1120,224+i*76,fc,u,0.12+i*0.14,4280+i,v,30,'m')
def b26(t,u):
    for i,(s,fc) in enumerate([("1.  allow TCP 443 from anywhere",GREEN_P),("2.  deny all from 10.9.9.9",RED_P),("3.  deny everything else",ORANGE_P)]): chip(100,140+i*115,1000,225+i*115,fc,u,0.06+i*0.2,4290+i,s,34,'b')
    arrow((1080,170),(1080,420),P(u,0.5,0.7),INK,6,4293); T(1080,480,"read\ntop to\nbottom",u,0.65,'b',28,GRAY)
    T(640,540,"the first match wins: order matters",u,0.85,'b',42,ORANGE)
def b27(t,u):
    chip(60,140,600,240,GREEN_P,u,0.05,4300,"default deny",44,'b'); chip(660,140,1220,240,RED_P,u,0.3,4301,"default allow",44,'b'); tick(630,190,P(u,0.15,0.25),0); cross(1200,190,P(u,0.4,0.5),1)
    T(330,320,"block everything,\nallow what you need",u,0.5,'b',30,INK); T(940,320,"allow everything,\nblock the bad: you will miss some",u,0.6,'b',28,INK)
    T(640,500,"the safest approach: default deny",u,0.85,'b',44,ORANGE)
# ---------- stateful etc
def b28(t,u):
    lap(120,250,u,0.03,4310,"laptop"); N(ic_cloud,P(u,0.08,0.18),1100,230,4311); box(520,190,760,330,RED_P,P(u,0.1,0.25),4312,"stateless",32,'b',P(u,0.18,0.3),r=14)
    chip(100,400,600,470,YEL_P,u,0.5,4313,"rule 1: outgoing",32,'b'); chip(680,400,1180,470,YEL_P,u,0.62,4314,"rule 2: the reply",32,'b')
    T(640,540,"no memory: every packet is judged alone",u,0.85,'b',38,ORANGE)
def b29(t,u):
    lap(120,250,u,0.03,4320,"laptop"); N(ic_cloud,P(u,0.08,0.18),1100,230,4321); box(520,190,760,330,GREEN_P,P(u,0.1,0.25),4322,"stateful",32,'b',P(u,0.18,0.3),r=14)
    pk(u,0.3,0.5,0.6,(230,250),(480,250),"request",'q'); pk(u,0.6,0.78,0.9,(800,250),(260,250),"reply: allowed",'a')
    T(640,450,"it remembers the connection, so the reply is allowed",u,0.82,'b',36,ORANGE)
def b30(t,u):
    box(60,150,600,330,YEL_P,P(u,0.05,0.25),4330,"inbound\ncoming in: strict",36,'b',P(u,0.15,0.35),r=16); box(680,150,1220,330,GREEN_P,P(u,0.4,0.6),4331,"outbound\ngoing out: relaxed",36,'b',P(u,0.5,0.7),r=16)
    T(640,440,"strong networks control outbound too",u,0.8,'b',40,ORANGE); T(640,510,"to stop malware phoning home",u,0.9,'h',36,GRAY)
def b31(t,u):
    box(60,150,600,330,BLUE_P,P(u,0.05,0.25),4340,"network firewall\nprotects the whole network",30,'b',P(u,0.15,0.35),r=16); box(680,150,1220,330,GREEN_P,P(u,0.4,0.6),4341,"host firewall\nprotects one machine",30,'b',P(u,0.5,0.7),r=16)
    T(640,420,"Windows Defender Firewall,  UFW on Linux",u,0.7,'b',34,INK); T(640,510,"using both = defence in depth",u,0.88,'b',42,ORANGE)
def b32(t,u):
    box(60,150,600,330,YEL_P,P(u,0.05,0.25),4350,"DMZ\npublic servers kept apart",32,'b',P(u,0.15,0.35),r=16); box(680,150,1220,330,PURPLE_P,P(u,0.4,0.6),4351,"WAF\nunderstands web attacks",32,'b',P(u,0.5,0.7),r=16)
    T(640,450,"e.g. blocks SQL injection",u,0.85,'b',40,ORANGE)
# ---------- cloud
def b33(t,u):
    srv(u,0.05,640,200,4360,"cloud server"); T(640,330,"security group = the firewall",u,0.2,'b',42,ORANGE)
    chip(60,400,600,480,GREEN_P,u,0.4,4361,"HTTPS 443:  anywhere",32,'b'); chip(680,400,1220,480,YEL_P,u,0.55,4362,"SSH 22:  my IP only",32,'b')
def b34(t,u):
    rows(u,["rule 1:  allow HTTPS 443  from anywhere","rule 2:  allow SSH 22  from my office IP only","everything else:  denied by default"],80,1200,140,130,90,0.05,0.25,30,(GREEN_P,YEL_P,RED_P),[1,1,0],4370)
    T(640,570,"a typical cloud web server",u,0.88,'b',40,ORANGE)
# ---------- best practice
def b35(t,u):
    rows(u,["start with default deny","open only the ports you need","close the ports you do not use","never open SSH or databases to the world"],100,1180,130,105,80,0.05,0.2,32,(GREEN_P,BLUE_P,YEL_P,RED_P),[1,1,1,0],4380)
    T(640,580,"least privilege",u,0.88,'b',44,ORANGE)
def b36(t,u):
    rows(u,["document rules, remove old ones","turn on logging: see blocked attempts","update router and firewall software","change default router passwords"],100,1180,130,105,80,0.05,0.2,32,(BLUE_P,GREEN_P,YEL_P,PURPLE_P),[1,1,1,1],4390)
def b37(t,u):
    rows(u,["cannot stop you clicking a bad link","cannot stop a malicious file you run","does not replace updates and passwords"],100,1180,140,130,90,0.05,0.25,32,(RED_P,ORANGE_P,YEL_P),[0,0,0],4400)
    T(640,570,"a firewall is not magic",u,0.88,'b',44,ORANGE)
def b38(t,u):
    box(60,150,600,340,BLUE_P,P(u,0.05,0.25),4410,"NAT\nchanges addresses",36,'b',P(u,0.15,0.35),r=16); box(680,150,1220,340,RED_P,P(u,0.4,0.6),4411,"firewall\ndecides what is allowed",34,'b',P(u,0.5,0.7),r=16)
    T(640,440,"often on the same router: but two different jobs",u,0.8,'b',38,ORANGE)
def b39(t,u):
    rows(u,["1  laptop sends a request","2  firewall checks the rules: allow","3  NAT: private address becomes public","4  reply: NAT swaps back, stateful firewall allows"],60,1220,130,105,80,0.05,0.2,30,(BLUE_P,GREEN_P,YEL_P,PURPLE_P),[1,1,1,1],4420)
# ---------- demo
def b40(t,u):
    tn(t,u,[("$ ip a",GREEN_T),("   inet 192.168.1.10/24   (private)",WHITE),("$ curl ifconfig.me",GREEN_T),("203.0.113.5                    (public)",WHITE)],(60,110,1220,340),0.08,0.16)
    T(640,440,"two addresses, connected by NAT",u,0.82,'b',42,ORANGE)
def b41(t,u):
    tn(t,u,[("$ sudo ufw default deny incoming",GREEN_T),("$ sudo ufw allow 443/tcp",GREEN_T),("$ sudo ufw enable",GREEN_T),("Firewall is active and enabled on system startup",WHITE)],(40,110,1240,340),0.08,0.16)
    T(640,440,"only secure web traffic is allowed in",u,0.82,'b',42,ORANGE)
def b42(t,u):
    tn(t,u,[("$ sudo ufw status",GREEN_T),("443/tcp      ALLOW   Anywhere",WHITE),("$ sudo conntrack -L",GREEN_T),("tcp 6 src=192.168.1.10 dst=93.184.216.34 sport=50000",WHITE),("        src=93.184.216.34 dst=203.0.113.5 dport=40000",WHITE)],(20,110,1260,370),0.07,0.13)
    T(640,470,"rules, and the NAT table",u,0.82,'b',42,ORANGE)
# ---------- wrap
def b43(t,u): wr(u,[("NAT is a firewall","NAT only translates addresses"),("open ports to everyone","open only what you need"),("keep default router password","change it on day one")],4430)
def b44(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. What does NAT do?","2. Which NAT lets many devices share one IP?"]): chip(100,200+i*140,1180,300+i*140,[YEL_P,BLUE_P][i],u,0.15+i*0.3,4440+i,s,36,'b')
    T(640,520,"answers in the next scene",u,0.85,'h',38,GRAY)
def b45(t,u):
    for i,s in enumerate(["1. translates private addresses to public","2. PAT  (port address translation)","3. safest default: default deny"]): chip(130,140+i*130,1150,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,4450+i,s,34,'b'); tick(95,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25),i)
    T(640,580,"how many did you get right?",u,0.88,'b',42,ORANGE)
def b46(t,u): wr(u,[("NAT makes me unhackable","NAT is only partial protection"),("a firewall makes me invincible","it controls traffic only"),("port forwarding is always unsafe","needs care and updates")],4460)
def b47(t,u): checklist(u,["NAT: many devices share one public IP","a table and ports track each conversation","PAT is what home routers use","port forwarding opens a door in","firewall: rules, default deny, stateful"],100,115,95,0.05,0.16,GREEN_P,32)
def b48(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: Linux networking commands",u,0.55,'b',40,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,49)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,6,"The problem"); _h(7,9,"What is NAT?"); _h(10,14,"How NAT works"); _h(15,16,"Types of NAT"); _h(17,22,"Port forwarding and limits"); _h(23,27,"Firewall basics"); _h(28,32,"Stateful and where"); _h(33,34,"Firewalls in the cloud"); _h(35,37,"Best practice"); _h(38,39,"NAT vs firewall"); _h(40,42,"Demo"); _h(43,48,"Wrap up")
