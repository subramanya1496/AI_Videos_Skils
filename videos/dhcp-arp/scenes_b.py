from scenes_t import *
from scenes_h import rows,srv,brw,RED_P,BROWN_P
def rt(u,a,x,y,sd,lab=None): N(ic_router,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16))
def ph(u,a,x,y,sd,lab=None): N(ic_phone,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16))
def prn(u,a,x,y,sd,lab=None): N(ic_printer,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16))
def wr(u,pairs,sd,a=0.06,st=0.26):
    for i,(a_,b_) in enumerate(pairs):
        y=130+i*150; chip(60,y,600,y+100,(255,215,210),u,a+i*st,sd+i,a_,28,'b'); cross(40,y+50,P(u,a+0.04+i*st,a+0.12+i*st),i); arrow((605,y+50),(690,y+50),P(u,a+0.1+i*st,a+0.16+i*st),GRAY,4,sd+10+i); chip(700,y,1240,y+100,GREEN_P,u,a+0.14+i*st,sd+20+i,b_,28,'b')
def b01(t,u):
    text(640,100,"DHCP & ARP",'b',100,ORANGE,P(t,0.2,1.6)); chip(240,230,1040,330,WHITE,u,0.15,3010,"IP address: 192.168.1.102",50,'m')
    T(640,430,"who gave your phone this address?",u,0.5,'b',46,INK); T(640,510,"and how does it find other devices?",u,0.75,'h',38,GRAY)
def b02(t,u):
    items=["Networks","IP","DNS","TCP/UDP","Ports","OSI","HTTPS","REST","Subnet","DHCP\nARP\n(here)"]
    for i,s in enumerate(items): box(10+i*126,230,126+i*126,360,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P][i],P(u,0.04+i*0.07,0.12+i*0.07),3020+i,s,19,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=12)
    T(640,490,"how devices get addresses and find each other",u,0.78,'b',40,ORANGE)
def b03(t,u):
    for i,(s,fc) in enumerate([("1. The problem: a new device",BLUE_P),("2. DHCP and its four steps",GREEN_P),("3. Leases and fixing problems",YEL_P),("4. ARP: how it works",ORANGE_P),("5. ARP attacks and defence",PURPLE_P),("6. A demo and a quiz",BLUE_P)]): chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,3040+i,s,32,'b')
# ---------- the problem
def b04(t,u):
    lap(200,250,u,0.05,3050,"new laptop"); rt(u,0.2,1050,250,3051,"router")
    chip(60,380,420,460,RED_P,u,0.4,3052,"my IP: ???",36,'b'); chip(460,380,820,460,RED_P,u,0.5,3053,"gateway: ???",36,'b'); chip(860,380,1220,460,RED_P,u,0.6,3054,"DNS: ???",36,'b')
    T(640,540,"yet a second later, the internet works",u,0.8,'b',42,ORANGE)
def b05(t,u):
    rows(u,["1.  an IP address","2.  a subnet mask","3.  a default gateway  (the router)","4.  a DNS server"],200,1080,120,110,84,0.05,0.2,36,(BLUE_P,GREEN_P,YEL_P,PURPLE_P),sd=3060)
    T(640,580,"someone has to provide all four",u,0.88,'b',40,ORANGE)
def b06(t,u):
    rows(u,["type 4 values by hand on every device","100 phones and laptops = slow and boring","one typo = no internet"],100,1180,140,130,90,0.05,0.25,34,(YEL_P,ORANGE_P,RED_P),[0,0,0],3070)
    T(640,580,"this is called static configuration",u,0.85,'b',42,ORANGE)
# ---------- what is DHCP
def b07(t,u):
    text(640,150,"DHCP",'b',120,ORANGE,P(t,0.2,1.4)); chip(160,250,1120,330,YEL_P,u,0.15,3080,"Dynamic Host Configuration Protocol",42,'b')
    chip(60,400,380,480,BLUE_P,u,0.45,3081,"device asks",34,'b'); arrow((385,440),(470,440),P(u,0.5,0.56),GRAY,5,3082); chip(480,400,800,480,GREEN_P,u,0.56,3083,"DHCP answers",34,'b'); arrow((805,440),(890,440),P(u,0.62,0.68),GRAY,5,3084); chip(900,400,1220,480,ORANGE_P,u,0.7,3085,"all set",34,'b')
    T(640,570,"nobody types anything",u,0.85,'b',38,INK)
def b08(t,u):
    for i,(a,b,fc) in enumerate([("guest arrives","new device joins",BLUE_P),("receptionist","DHCP server",GREEN_P),("room key + checkout time","IP address + lease time",YEL_P)]):
        x=40+i*410; chip(x,140,x+370,230,fc,u,0.05+i*0.2,3090+i,a,30,'b'); arrow((x+185,236),(x+185,300),P(u,0.12+i*0.2,0.2+i*0.2),GRAY,4,3095+i); chip(x,306,x+370,396,fc,u,0.15+i*0.2,3100+i,b,30,'b')
    T(640,480,"a hotel front desk, for IP addresses",u,0.8,'b',42,ORANGE)
def b09(t,u):
    rt(u,0.05,300,230,3110,"your router = DHCP server")
    chip(560,150,1230,230,YEL_P,u,0.3,3111,"pool (scope):",36,'b')
    for i in range(5): chip(560+i*136,260,680+i*136,330,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P,BLUE_P][i],u,0.4+i*0.08,3112+i,f".{100+i}",30,'m')
    T(900,380,"192.168.1.100  to  .200",u,0.72,'m',28,GRAY); T(640,500,"at home: inside the router.  In a company: a separate server",u,0.85,'b',34,ORANGE)
# ---------- DORA
def b10(t,u):
    for i,(l,w,fc) in enumerate([("D","iscover",BLUE_P),("O","ffer",GREEN_P),("R","equest",YEL_P),("A","cknowledge",PURPLE_P)]):
        box(30+i*312,180,290+i*312,350,fc,P(u,0.06+i*0.2,0.16+i*0.2),3120+i,l+w,34,'b',P(u,0.1+i*0.2,0.2+i*0.2),r=16)
    T(640,470,"D  O  R  A",u,0.82,'b',70,ORANGE)
def b11(t,u):
    lap(180,260,u,0.03,3130,"new device"); rt(u,0.05,1060,260,3131,"DHCP server")
    for i in range(2): pk(u,0.25+i*0.04,0.5+i*0.04,0.75,(300,260),(960,260),"DISCOVER: anyone?",'q',(0,-60+i*60))
    chip(60,400,620,470,WHITE,u,0.45,3132,"from  0.0.0.0",32,'m'); chip(660,400,1240,470,YEL_P,u,0.55,3133,"to  255.255.255.255",32,'m')
    T(640,540,"1  Discover: a shout to everyone",u,0.8,'b',42,ORANGE)
def b12(t,u):
    lap(180,260,u,0.03,3140,"new device"); rt(u,0.05,1060,260,3141,"DHCP server")
    pk(u,0.2,0.45,0.75,(960,260),(320,260),"OFFER: 192.168.1.102",'a')
    chip(60,400,620,470,BLUE_P,u,0.5,3142,"for 24 hours",34,'b'); chip(660,400,1240,470,GREEN_P,u,0.6,3143,"+ mask, gateway, DNS",34,'b')
    T(640,540,"2  Offer: you can use this address",u,0.8,'b',42,ORANGE)
def b13(t,u):
    lap(180,260,u,0.03,3150,"new device"); rt(u,0.05,1060,260,3151,"DHCP server")
    pk(u,0.2,0.45,0.75,(320,260),(960,260),"REQUEST: I'll take .102",'q')
    chip(160,400,1120,470,YEL_P,u,0.5,3152,"broadcast again, so other servers know",34,'b')
    T(640,540,"3  Request: yes please",u,0.8,'b',42,ORANGE)
def b14(t,u):
    lap(180,260,u,0.03,3160,"new device"); rt(u,0.05,1060,260,3161,"DHCP server")
    pk(u,0.2,0.45,0.7,(960,260),(320,260),"ACK: it's yours!",'a'); tick(640,380,P(u,0.5,0.62),0)
    chip(260,430,1020,500,GREEN_P,u,0.62,3162,"the server records the lease",34,'b')
    T(640,570,"4  Acknowledge: confirmed",u,0.82,'b',42,ORANGE)
def b15(t,u):
    rows(u,["IP address     192.168.1.102","subnet mask    255.255.255.0","gateway        192.168.1.1","DNS server     8.8.8.8","lease time     24 hours"],200,1080,110,76,62,0.05,0.14,28,(BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P),sd=3170,kind='m')
    T(640,540,"DHCP uses UDP:  server port 67,  client port 68",u,0.85,'b',36,ORANGE)
# ---------- leases
def b16(t,u):
    chip(100,150,1180,240,BLUE_P,u,0.05,3180,"lease time:  8 hours,  1 day,  1 week",40,'b'); arrow((640,250),(640,330),P(u,0.3,0.4),GRAY,5,3181)
    chip(240,340,1040,430,GREEN_P,u,0.4,3182,"time is up: back into the pool",38,'b'); T(640,520,"like renting a room",u,0.75,'b',44,ORANGE)
def b17(t,u):
    stroke(wob([(100,300),(1180,300)],3190,1.0),P(u,0.05,0.2),INK,5)
    for x,s,fc in [(100,"lease starts",BLUE_P),(640,"50%: ask to renew",YEL_P),(1180,"100%: expires",RED_P)]:
        i=[100,640,1180].index(x); chip(x-150 if i else x-80,180,x+150 if i<2 else x+80,250,fc,u,0.2+i*0.2,3191+i,s,26,'b')
    chip(260,380,1020,460,GREEN_P,u,0.7,3194,"renewed:  the clock resets",38,'b'); T(640,540,"that is why your phone keeps its address for days",u,0.88,'b',36,ORANGE)
def b18(t,u):
    rows(u,["dynamic:  can change.  phones, laptops","static:  typed by hand on the device","reservation:  DHCP always gives a printer the same address"],60,1220,140,130,90,0.05,0.25,28,(BLUE_P,YEL_P,GREEN_P),[1,1,1],3200)
    T(640,560,"printers, servers and cameras should keep one address",u,0.88,'b',36,ORANGE)
def b19(t,u):
    tn(t,u,[("C:\\> ipconfig /release",GREEN_T),("C:\\> ipconfig /renew",GREEN_T),("",WHITE),("$ sudo dhclient -r",GREEN_T),("$ sudo dhclient",GREEN_T)],(120,110,1160,340),0.08,0.14)
    T(640,440,"give the address back, then ask again",u,0.8,'b',42,ORANGE)
def b20(t,u):
    chip(240,130,1040,230,RED_P,u,0.05,3210,"169.254.12.7",64,'m'); chip(160,280,1120,360,YEL_P,u,0.35,3211,"asked for an address, nobody answered",34,'b')
    T(640,470,"a fallback address: DHCP is not working",u,0.75,'b',44,ORANGE)
def b21(t,u):
    box(60,150,620,420,RED_P,P(u,0.05,0.25),3220,"pool is full\nnew devices\nget nothing",38,'b',P(u,0.15,0.35),r=18); box(660,150,1220,420,YEL_P,P(u,0.45,0.65),3221,"rogue DHCP server\nwrong gateway\nno internet",38,'b',P(u,0.55,0.75),r=18)
    T(640,520,"two classic DHCP problems",u,0.85,'b',42,ORANGE)
def b22(t,u):
    checklist(u,["cable or Wi-Fi connected?","DHCP server running?","address pool full?","release and renew","a second router giving addresses?"],160,115,92,0.05,0.16,GREEN_P,34)
def b23(t,u):
    lap(120,250,u,0.03,3230,"subnet A"); rt(u,0.15,600,250,3231,"relay"); srv(u,0.28,1120,250,3232,"DHCP server")
    pk(u,0.4,0.55,0.62,(220,250),(520,250),"DISCOVER",'q'); pk(u,0.62,0.75,0.82,(680,250),(1020,250),"forwarded",'q')
    T(640,420,"routers do not forward broadcasts",u,0.45,'b',38,RED); T(640,500,"a relay passes it on to one central server",u,0.8,'b',40,ORANGE)
# ---------- ARP problem
def b24(t,u):
    chip(100,140,620,230,BLUE_P,u,0.05,3240,"IP:  192.168.1.20",40,'m'); chip(660,140,1180,230,RED_P,u,0.3,3241,"MAC:  ???",40,'m')
    lap(300,380,u,0.5,3242,"my laptop"); arrow((420,370),(720,370),P(u,0.6,0.72),GRAY,5,3243); T(900,370,"which device is that?",u,0.7,'b',36,ORANGE)
    T(640,540,"I know the IP, but need the hardware address",u,0.85,'b',36,INK)
def b25(t,u):
    rows(u,["IP address    192.168.1.20    (can change)","MAC address   AA:BB:CC:11:22:33   (in the card)"],60,1220,150,150,100,0.06,0.3,28,(BLUE_P,GREEN_P),sd=3250,kind='m')
    T(640,500,"IP = where you are.   MAC = which network card",u,0.8,'b',40,ORANGE)
def b26(t,u):
    T(640,120,"\"Priya, where are you?\"",u,0.04,'b',54,ORANGE)
    for i,n in enumerate(["Ravi","Priya","Anil","Meena","Sam"]): box(60+i*232,230,260+i*232,330,GREEN_P if i==1 else BLUE_P,P(u,0.15+i*0.06,0.25+i*0.06),3260+i,n,34,'b',P(u,0.2+i*0.06,0.3+i*0.06),r=14)
    T(292,400,"\"I am here!\"",u,0.7,'b',34,GREEN); tick(292,470,P(u,0.75,0.85),0)
    T(640,560,"everyone hears, only Priya answers",u,0.88,'b',38,INK)
def b27(t,u):
    lap(150,300,u,0.03,3270,"192.168.1.10")
    for i,(y,l) in enumerate([(170,".30"),(300,".20"),(430,".40")]): N(ic_laptop,P(u,0.06+i*0.04,0.14+i*0.04),1050,y,3271+i,"192.168.1"+l,P(u,0.12+i*0.04,0.2+i*0.04))
    for i,y in enumerate([170,300,430]): pk(u,0.35+i*0.02,0.6+i*0.02,0.8,(280,300),(900,y),"who has .20?",'q')
    T(640,570,"ARP request: a broadcast to everyone",u,0.85,'b',40,ORANGE)
def b28(t,u):
    lap(150,300,u,0.03,3280,"192.168.1.10")
    for i,(y,l) in enumerate([(170,".30"),(300,".20"),(430,".40")]): N(ic_laptop,P(u,0.06+i*0.04,0.14+i*0.04),1050,y,3281+i,"192.168.1"+l,P(u,0.12+i*0.04,0.2+i*0.04))
    pk(u,0.3,0.6,0.9,(900,300),(280,300),"I am AA:BB:CC:11:22:33",'a'); tick(1170,300,P(u,0.25,0.35),0)
    T(640,570,"ARP reply: only the owner answers",u,0.85,'b',40,ORANGE)
def b29(t,u):
    T(640,115,"ARP cache",u,0.03,'b',44,INK)
    rows(u,["192.168.1.1    AA:BB:CC:00:00:01","192.168.1.20   AA:BB:CC:11:22:33","192.168.1.30   AA:BB:CC:44:55:66"],200,1080,160,110,84,0.08,0.2,28,(BLUE_P,GREEN_P,YEL_P),sd=3290,kind='m')
    T(640,540,"remembered for a few minutes, then asked again",u,0.85,'b',38,ORANGE)
def b30(t,u):
    tn(t,u,[("$ arp -a",GREEN_T),("? (192.168.1.1) at aa:bb:cc:00:00:01 [ether] on eth0",WHITE),("? (192.168.1.20) at aa:bb:cc:11:22:33 [ether] on eth0",WHITE),("$ ip neigh",GREEN_T),("192.168.1.1 dev eth0 lladdr aa:bb:cc:00:00:01 REACHABLE",WHITE)],(20,110,1260,350),0.08,0.14)
    T(640,450,"see the table yourself",u,0.8,'b',42,ORANGE)
# ---------- ARP and routing
def b31(t,u):
    chip(240,130,1040,220,YEL_P,u,0.05,3310,"is the destination in my subnet?",38,'b'); arrow((420,230),(300,310),P(u,0.3,0.4),GRAY,5,3311); arrow((860,230),(980,310),P(u,0.4,0.5),GRAY,5,3312)
    chip(40,320,600,420,GREEN_P,u,0.45,3313,"yes: ARP for that device",32,'b'); chip(680,320,1240,420,BLUE_P,u,0.6,3314,"no: use the gateway",32,'b')
    T(640,520,"the subnet mask decides, from the last video",u,0.85,'b',38,ORANGE)
def b32(t,u):
    lap(130,280,u,0.03,3320,"laptop"); rt(u,0.1,640,280,3321,"gateway .1"); N(ic_cloud,P(u,0.18,0.28),1060,260,3322)
    text(1060,340,"far server",'b',26,INK,P(u,0.3,0.4)); pk(u,0.4,0.55,0.7,(240,200),(540,200),"who has .1?",'q'); pk(u,0.6,0.72,0.85,(740,320),(1000,320),"data",'q')
    T(640,470,"ARP for the gateway, not for the far away server",u,0.82,'b',38,ORANGE)
def b33(t,u):
    rows(u,["IP:  192.168.1.10  to  93.184.216.34   (never changes)","MAC hop 1:  laptop  to  router","MAC hop 2:  router  to  next router"],60,1220,140,130,90,0.05,0.25,28,(YEL_P,BLUE_P,GREEN_P),sd=3330)
    T(640,560,"IP says where it ends.  MAC says the next step",u,0.88,'b',38,ORANGE)
def b34(t,u):
    chip(160,130,1120,210,YEL_P,u,0.05,3340,"\"I am 192.168.1.20, at AA:BB:CC:11:22:33\"",30,'b')
    rows(u,["announces itself, nobody asked","updates everyone's cache","spots a duplicate IP address"],200,1080,250,95,70,0.3,0.2,34,(BLUE_P,GREEN_P,ORANGE_P),sd=3341)
    T(640,580,"gratuitous ARP",u,0.88,'b',42,ORANGE)
# ---------- ARP security
def b35(t,u):
    rows(u,["built when everyone on a network was trusted","anyone can send a reply, even unasked","devices believe replies: no checking"],100,1180,140,130,90,0.05,0.25,32,(YEL_P,ORANGE_P,RED_P),[0,0,0],3350)
    T(640,580,"ARP has no security",u,0.85,'b',46,RED)
def b36(t,u):
    lap(120,400,u,0.03,3360,"victim"); rt(u,0.08,1130,400,3361,"router"); N(ic_laptop,P(u,0.12,0.2),640,260,3362,"attacker",P(u,0.18,0.26))
    chip(340,105,940,165,RED_P,u,0.3,3363,"fake: router is at MY MAC",30,'b')
    arrow((230,370),(550,290),P(u,0.5,0.62),ORANGE,6,3364); arrow((730,290),(1040,370),P(u,0.62,0.74),ORANGE,6,3365)
    T(640,540,"traffic flows through the attacker: ARP spoofing",u,0.82,'b',38,RED)
def b37(t,u):
    rows(u,["use HTTPS: stolen data stays encrypted","dynamic ARP inspection on switches","static ARP entries for key devices","be careful on public Wi-Fi"],100,1180,130,105,80,0.05,0.2,32,(GREEN_P,BLUE_P,YEL_P,PURPLE_P),[1,1,1,1],3370)
# ---------- journey
def b38(t,u):
    rows(u,["1  join Wi-Fi","2  DHCP: IP, mask, gateway, DNS","3  ARP: the router's MAC address","4  ready to talk to the world"],140,1140,130,105,80,0.05,0.2,34,(BLUE_P,GREEN_P,YEL_P,ORANGE_P),[1,1,1,1],3380)
def b39(t,u):
    rows(u,["1  DNS: name to IP address","2  other network: send to router's MAC","3  router passes it onward","4  HTTPS protects the conversation"],100,1180,130,105,80,0.05,0.2,34,(BLUE_P,GREEN_P,YEL_P,PURPLE_P),[1,1,1,1],3390)
# ---------- demo
def b40(t,u):
    tn(t,u,[("C:\\> ipconfig /all",GREEN_T),("  IPv4 Address. . . : 192.168.1.102",WHITE),("  Subnet Mask . . . : 255.255.255.0",WHITE),("  Default Gateway . : 192.168.1.1",WHITE),("  DHCP Server . . . : 192.168.1.1",WHITE),("  DNS Servers . . . : 8.8.8.8",WHITE),("  Lease Obtained. . : Mon 7 Dec 8:00 AM",WHITE),("  Lease Expires . . : Tue 8 Dec 8:00 AM",WHITE)],(60,100,1220,430),0.05,0.08)
    T(640,520,"everything DHCP gave you",u,0.85,'b',40,ORANGE)
def b41(t,u):
    tn(t,u,[("C:\\> arp -a",GREEN_T),("Interface: 192.168.1.102",WHITE),("  Internet Address   Physical Address     Type",WHITE),("  192.168.1.1        aa-bb-cc-00-00-01    dynamic",WHITE),("  192.168.1.255      ff-ff-ff-ff-ff-ff    static",WHITE)],(60,110,1220,370),0.07,0.13)
    T(640,470,"dynamic = learned through ARP",u,0.82,'b',42,ORANGE)
def b42(t,u):
    tn(t,u,[("C:\\> ping 192.168.1.20",GREEN_T),("Reply from 192.168.1.20: bytes=32 time=2ms",WHITE),("C:\\> arp -a",GREEN_T),("  192.168.1.1     aa-bb-cc-00-00-01   dynamic",WHITE),("  192.168.1.20    aa-bb-cc-11-22-33   dynamic",WHITE)],(60,110,1220,370),0.07,0.13)
    T(640,470,"the ping triggered an ARP request",u,0.82,'b',42,ORANGE)
# ---------- wrap
def b43(t,u): wr(u,[("ARP works on the internet","ARP: local network only"),("DHCP addresses are forever","DHCP addresses are leased"),("169.254 = internet is down","169.254 = DHCP failed")],3430)
def b44(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. What do D, O, R, A stand for?","2. Which protocol finds a MAC from an IP?"]): chip(100,200+i*140,1180,300+i*140,[YEL_P,BLUE_P][i],u,0.15+i*0.3,3440+i,s,36,'b')
    T(640,520,"answers in the next scene",u,0.85,'h',38,GRAY)
def b45(t,u):
    for i,s in enumerate(["1. Discover, Offer, Request, Acknowledge","2. ARP","3. 169.254.x.x  =  DHCP did not answer"]): chip(130,140+i*130,1150,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,3450+i,s,34,'b'); tick(95,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25),i)
    T(640,580,"how many did you get right?",u,0.88,'b',42,ORANGE)
def b46(t,u): wr(u,[("DHCP is only for home routers","companies use DHCP too"),("ARP crosses routers","each network has its own ARP"),("new IP = I was hacked","maybe just a new lease")],3460)
def b47(t,u): checklist(u,["DHCP: address, mask, gateway, DNS","four steps: Discover, Offer, Request, Acknowledge","the address is leased, and renewed","ARP: finds a MAC from an IP address","ARP replies are cached, but not secure"],100,115,95,0.05,0.16,GREEN_P,32)
def b48(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: NAT and firewalls",u,0.55,'b',40,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,49)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,6,"The problem"); _h(7,9,"What is DHCP?"); _h(10,15,"DHCP: the four steps"); _h(16,18,"Leases"); _h(19,23,"Fixing DHCP problems"); _h(24,26,"Now ARP: the problem"); _h(27,30,"How ARP works"); _h(31,34,"ARP and routing"); _h(35,37,"ARP security"); _h(38,39,"The full journey"); _h(40,42,"Demo"); _h(43,48,"Wrap up")
