from scenes_t import *
from scenes_h import rows,srv,brw,RED_P,BROWN_P
def bar32(u,y,segs,a=0.05,h=80,step=0.12,size=30):
    x=100
    for i,(n,fc,lab) in enumerate(segs):
        w=1080*n/32; chip(x,y,x+w-6,y+h,fc,u,a+i*step,2000+i,lab,size,'b'); x+=w
def b01(t,u):
    text(640,100,"Subnetting & CIDR",'b',100,ORANGE,P(t,0.2,1.6)); chip(240,230,1040,330,WHITE,u,0.15,2010,"192.168.1.0/24",56,'m')
    T(640,430,"what does the  /24  mean?",u,0.5,'b',48,INK); T(640,510,"today you will know",u,0.75,'h',38,GRAY)
def b02(t,u):
    items=["Networks","IP","DNS","TCP/UDP","Ports","OSI","HTTPS","REST","Subnet\n(here)"]
    for i,s in enumerate(items): box(14+i*140,230,136+i*140,360,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,BLUE_P,GREEN_P,YEL_P,ORANGE_P][i],P(u,0.04+i*0.07,0.12+i*0.07),2020+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=12)
    T(640,490,"builds on the IP address video",u,0.75,'b',40,ORANGE)
def b03(t,u):
    for i,(s,fc) in enumerate([("1. A quick refresher on binary",BLUE_P),("2. Why we split networks",GREEN_P),("3. The subnet mask and CIDR",YEL_P),("4. Counting hosts, with examples",ORANGE_P),("5. Choosing sizes, real world",PURPLE_P),("6. A demo and a quiz",BLUE_P)]): chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,2040+i,s,32,'b')
# ---------- binary
def b04(t,u):
    for i,s in enumerate(["192","168","1","10"]):
        x=60+i*300; box(x,200,x+230,310,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],P(u,0.1+i*0.15,0.2+i*0.15),2050+i,s,56,'b',P(u,0.15+i*0.15,0.25+i*0.15),r=14); T(x+115,350,"octet",u,0.3+i*0.1,'h',28,GRAY)
        if i<3: T(x+265,300,".",u,0.2+i*0.15,'b',64,INK)
    T(640,470,"32 bits = 4 numbers, each from 0 to 255",u,0.75,'b',42,ORANGE)
def b05(t,u):
    for i,v in enumerate([128,64,32,16,8,4,2,1]): chip(190+i*110,150,290+i*110,230,YEL_P,u,0.05+i*0.05,2060+i,str(v),38,'b')
    for i,bt in enumerate("11000000"): chip(190+i*110,260,290+i*110,340,[BLUE_P,GREEN_P][int(bt)],u,0.45+i*0.04,2070+i,bt,46,'m')
    T(640,440,"128 + 64 = 192",u,0.8,'b',48,ORANGE); T(640,100,"each bit has a place value",u,0.02,'b',40,INK)
def b06(t,u):
    for i,(a,b) in enumerate([("192","11000000"),("168","10101000"),("1","00000001"),("10","00001010")]):
        y=130+i*105; chip(100,y,420,y+80,YEL_P,u,0.08+i*0.2,2080+i,a,40,'b'); T(470,y+40,"=",u,0.12+i*0.2,'b',44,INK); chip(520,y,1000,y+80,BLUE_P,u,0.14+i*0.2,2090+i,b,44,'m')
def b07(t,u):
    rows(u,["too much broadcast traffic: everything slows down","hard to keep departments separate and secure","hard to manage and troubleshoot"],100,1180,150,130,90,0.05,0.25,32,(RED_P,YEL_P,ORANGE_P),[0,0,0],2100)
    T(640,560,"one huge flat network",u,0.85,'b',44,ORANGE)
def b08(t,u):
    for i,s in enumerate(["Area 1","Area 2","Area 3","Area 4"]):
        r,c=divmod(i,2); box(260+c*400,130+r*160,640+c*400,260+r*160,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],P(u,0.1+i*0.12,0.2+i*0.12),2110+i,s+"\nown postal code",30,'b',P(u,0.15+i*0.12,0.25+i*0.12),r=14)
    T(640,500,"a city is divided into neighbourhoods",u,0.7,'b',42,INK); T(640,560,"mail inside one stays local",u,0.85,'h',34,GRAY)
def b09(t,u):
    box(40,200,420,360,BLUE_P,P(u,0.05,0.2),2120,"192.168.1.0/24\n256 addresses",34,'b',P(u,0.12,0.28),r=16); arrow((430,280),(520,280),P(u,0.3,0.4),GRAY,6,2121)
    for i,s in enumerate(["/26","/26","/26","/26"]): chip(540+(i%2)*350,160+(i//2)*130,870+(i%2)*350,260+(i//2)*130,[GREEN_P,YEL_P,PURPLE_P,ORANGE_P][i],u,0.4+i*0.1,2122+i,f"subnet {i+1}  {s}",32,'b')
    T(640,500,"subnetting = splitting one network into smaller ones",u,0.82,'b',38,ORANGE)
def b10(t,u):
    chip(100,150,1180,240,WHITE,u,0.05,2130,"192.168.1.10",56,'m')
    chip(100,330,730,420,BLUE_P,u,0.3,2131,"network part:  192.168.1",34,'b'); chip(770,330,1180,420,GREEN_P,u,0.5,2132,"host part:  10",34,'b')
    T(640,500,"which network   +   which device",u,0.75,'b',42,ORANGE)
def b11(t,u):
    chip(100,120,1180,200,WHITE,u,0.05,2140,"IP:    192.168.1.10",44,'m'); chip(100,220,1180,300,YEL_P,u,0.2,2141,"mask:  255.255.255.0",44,'m')
    chip(100,380,620,470,BLUE_P,u,0.45,2142,"1s  =  network part",36,'b'); chip(660,380,1180,470,GREEN_P,u,0.6,2143,"0s  =  host part",36,'b')
    T(640,550,"the mask shows where the split is",u,0.82,'b',40,ORANGE)
def b12(t,u):
    for i,s in enumerate(["11111111","11111111","11111111","00000000"]): chip(40+i*310,200,310+i*310,290,BLUE_P if i<3 else GREEN_P,u,0.08+i*0.12,2150+i,s,48,'m')
    chip(40,330,940,400,BLUE_P,u,0.6,2154,"24 ones:  network",34,'b'); chip(970,330,1250,400,GREEN_P,u,0.7,2155,"8 zeros: host",30,'b')
    T(640,500,"ones first, zeros last",u,0.85,'b',44,ORANGE)
def b13(t,u):
    T(640,110,"IP  AND  mask  =  network address",u,0.03,'b',44,ORANGE)
    for i,(k,s,fc) in enumerate([("IP","11000000.10101000.00000001.00001010",WHITE),("mask","11111111.11111111.11111111.00000000",YEL_P),("net","11000000.10101000.00000001.00000000",GREEN_P)]):
        y=190+i*110; T(150,y+40,k,u,0.1+i*0.22,'b',40,INK); chip(250,y,1240,y+80,fc,u,0.12+i*0.22,2160+i,s,36,'m')
    T(640,540,"1 AND 1 = 1.     anything with a 0 = 0",u,0.85,'h',36,GRAY)
def b14(t,u):
    chip(30,150,400,230,WHITE,u,0.05,2170,"192.168.1.10",36,'m'); T(445,190,"AND",u,0.12,'b',32,INK); chip(490,150,860,230,YEL_P,u,0.15,2171,"255.255.255.0",36,'m'); T(900,190,"=",u,0.25,'b',44,INK); chip(940,150,1260,230,GREEN_P,u,0.3,2172,"192.168.1.0",36,'m')
    T(1100,290,"the network address",u,0.5,'b',34,GREEN); tick(1100,350,P(u,0.6,0.7),0); T(640,500,"the name of the network",u,0.8,'b',44,ORANGE)
def b15(t,u):
    rows(u,["A 192.168.1.10   and   B 192.168.1.20:   same network  ->  talk directly","A 192.168.1.10   and   C 192.168.2.5:   different network  ->  via the router"],90,1240,150,150,100,0.06,0.35,26,(GREEN_P,YEL_P),[1,0],2180)
    T(640,500,"the router is also called the default gateway",u,0.85,'b',38,ORANGE)
# ---------- CIDR
def b16(t,u):
    text(640,190,"/24",'b',110,ORANGE,P(t,0.2,1.2)); T(640,300,"Classless Inter-Domain Routing",u,0.1,'b',44,INK)
    bar32(u,380,[(24,BLUE_P,"24 bits: network"),(8,GREEN_P,"8: host")],0.3,90,0.15)
    T(640,550,"the first 24 bits are the network",u,0.75,'b',42,ORANGE)
def b17(t,u):
    for i,(a,b) in enumerate([("/8","255.0.0.0"),("/16","255.255.0.0"),("/24","255.255.255.0"),("/32","one single address")]):
        y=130+i*105; chip(200,y,500,y+80,YEL_P,u,0.06+i*0.2,2190+i,a,44,'b'); arrow((510,y+40),(570,y+40),P(u,0.12+i*0.2,0.18+i*0.2),GRAY,5,2195+i); chip(580,y,1080,y+80,GREEN_P,u,0.14+i*0.2,2200+i,b,36,'m')
def b18(t,u):
    bar32(u,170,[(24,BLUE_P,"network: 24"),(8,GREEN_P,"host: 8")],0.05,90,0.12)
    chip(240,330,1040,410,YEL_P,u,0.4,2210,"host bits  =  32  -  24  =  8",44,'b'); T(640,520,"host bits = 32 minus the prefix",u,0.75,'b',40,ORANGE)
def b19(t,u):
    rows(u,["/24   2^8  =  256 addresses","/26   2^6  =  64 addresses","/30   2^2  =  4 addresses"],200,1080,140,130,90,0.05,0.25,40,(BLUE_P,GREEN_P,YEL_P),sd=2220)
    T(640,560,"addresses = 2 to the power of the host bits",u,0.85,'b',38,ORANGE)
def b20(t,u):
    for i,(s,fc) in enumerate([("256\naddresses",BLUE_P),("- 1\nnetwork",RED_P),("- 1\nbroadcast",RED_P),("= 254\nusable",GREEN_P)]): box(30+i*312,200,290+i*312,330,fc,P(u,0.06+i*0.2,0.16+i*0.2),2230+i,s,36,'b',P(u,0.1+i*0.2,0.2+i*0.2),r=16)
    T(640,470,"usable hosts = total - 2",u,0.8,'b',50,ORANGE)
def b21(t,u):
    box(20,200,330,340,RED_P,P(u,0.05,0.2),2240,"192.168.1.0\nnetwork address",30,'b',P(u,0.12,0.28),r=14); box(350,200,930,340,GREEN_P,P(u,0.3,0.45),2241,"192.168.1.1  to  192.168.1.254\nusable for devices",32,'b',P(u,0.38,0.52),r=14); box(950,200,1260,340,RED_P,P(u,0.55,0.7),2242,"192.168.1.255\nbroadcast",30,'b',P(u,0.62,0.76),r=14)
    T(640,470,"first = network,   last = broadcast",u,0.82,'b',42,ORANGE)
def b22(t,u):
    chip(100,130,1180,220,RED_P,u,0.05,2250,"network address:  the name of the subnet itself",32,'b'); chip(100,250,1180,340,RED_P,u,0.3,2251,"broadcast address:  \"send to everyone in the subnet\"",32,'b')
    chip(100,400,1180,490,YEL_P,u,0.6,2252,"both are reserved: not for laptops or servers",34,'b'); cross(70,445,P(u,0.68,0.76),0)
def b23(t,u):
    for x,s in [(200,"prefix"),(520,"mask"),(830,"addresses"),(1040,"usable")]: T(x,130,s,u,0.03,'b',32,ORANGE)
    for i,(a,b,c,d_) in enumerate([("/24","255.255.255.0","256","254"),("/25","255.255.255.128","128","126"),("/26","255.255.255.192","64","62"),("/27","255.255.255.224","32","30"),("/28","255.255.255.240","16","14"),("/29","255.255.255.248","8","6"),("/30","255.255.255.252","4","2")]):
        y=190+i*55; f=0.08+i*0.1; T(200,y,a,u,f,'b',34,INK); T(520,y,b,u,f,'m',26,INK); T(830,y,c,u,f,'b',32,INK); T(1040,y,d_,u,f,'b',34,GREEN)
def b24(t,u):
    chip(100,130,1180,210,YEL_P,u,0.05,2260,"/26  =  255.255.255.192",40,'m'); arrow((640,220),(640,270),P(u,0.2,0.3),GRAY,5,2261)
    chip(100,280,1180,360,BLUE_P,u,0.28,2262,"256  -  192  =  64",44,'m'); arrow((640,370),(640,420),P(u,0.45,0.55),GRAY,5,2263); chip(100,430,1180,510,GREEN_P,u,0.5,2264,"block size = 64",44,'b')
def b25(t,u):
    for i,(s,fc) in enumerate([("0",BLUE_P),("64",GREEN_P),("128",YEL_P),("192",PURPLE_P)]): chip(100+i*270,200,360+i*270,300,fc,u,0.08+i*0.15,2270+i,f".{s}",44,'m'); T(230+i*270,350,f"64 addresses",u,0.12+i*0.15,'h',28,GRAY)
    T(640,470,"subnets start at multiples of the block size",u,0.75,'b',40,ORANGE)
def b26(t,u):
    T(640,110,"split 192.168.1.0/24 into 4 subnets",u,0.03,'b',42,INK)
    bar32(u,200,[(24,BLUE_P,"24: network"),(2,ORANGE_P,"2"),(6,GREEN_P,"6: host")],0.12,90,0.15,28)
    chip(160,350,1120,430,YEL_P,u,0.55,2280,"4 subnets = 2^2   ->   borrow 2 bits",40,'b'); T(640,520,"/24  becomes  /26",u,0.8,'b',50,ORANGE)
def b27(t,u):
    for i,(s,fc) in enumerate([("192.168.1.0/26",BLUE_P),("192.168.1.64/26",GREEN_P),("192.168.1.128/26",YEL_P),("192.168.1.192/26",PURPLE_P)]): chip(200,130+i*100,1000,205+i*100,fc,u,0.06+i*0.18,2290+i,s,42,'m')
    T(640,560,"64 addresses each,  62 usable hosts",u,0.85,'b',40,ORANGE)
def b28(t,u):
    for x,s in [(210,"subnet"),(680,"usable hosts"),(1060,"broadcast")]: T(x,130,s,u,0.03,'b',34,ORANGE)
    for i,(a,b,c) in enumerate([(".0/26",".1 - .62",".63"),(".64/26",".65 - .126",".127"),(".128/26",".129 - .190",".191"),(".192/26",".193 - .254",".255")]):
        y=210+i*90; f=0.08+i*0.2; chip(80,y,350,y+66,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],u,f,2300+i,a,34,'m'); T(680,y+33,b,u,f+0.05,'m',34,INK); T(1060,y+33,c,u,f+0.08,'m',34,INK)
def b29(t,u):
    chip(240,120,1040,200,WHITE,u,0.05,2310,"192.168.1.70 / 26",48,'m'); rows(u,["block size 64:  subnets at 0, 64, 128, 192","70 is between 64 and 127","subnet = 192.168.1.64/26"],140,1140,250,110,80,0.25,0.22,32,(YEL_P,BLUE_P,GREEN_P),sd=2320)
def b30(t,u):
    chip(100,140,1180,230,YEL_P,u,0.05,2330,"smallest h with  2^h - 2  >=  hosts needed",40,'b'); arrow((640,240),(640,300),P(u,0.3,0.4),GRAY,5,2331)
    chip(100,310,1180,400,GREEN_P,u,0.38,2332,"prefix  =  32  -  h",44,'b'); T(640,520,"work backwards from the number of devices",u,0.75,'b',38,ORANGE)
def b31(t,u):
    rows(u,["50 hosts:   2^5-2=30 too small,  2^6-2=62 fits   ->  /26","100 hosts:   2^7-2=126 fits   ->  /25","20 hosts:   2^5-2=30 fits   ->  /27"],100,1220,140,125,90,0.05,0.25,28,(GREEN_P,BLUE_P,YEL_P),[1,1,1],2340)
def b32(t,u):
    T(640,110,"VLSM: each subnet gets the size it needs",u,0.03,'b',42,INK)
    rows(u,["Sales  needs 50 hosts   ->  /26","IT  needs 20 hosts   ->  /27","Router link  needs 2   ->  /30"],140,1140,180,110,85,0.15,0.22,34,(BLUE_P,GREEN_P,YEL_P),[1,1,1],2350); T(640,540,"less waste",u,0.85,'b',44,ORANGE)
def b33(t,u):
    for i,(a,b) in enumerate([("10.0.0.0/8","about 16.7 million addresses"),("172.16.0.0/12","about 1 million addresses"),("192.168.0.0/16","65,536 addresses")]):
        y=150+i*130; chip(60,y,560,y+90,YEL_P,u,0.06+i*0.24,2360+i,a,38,'m'); arrow((570,y+45),(640,y+45),P(u,0.12+i*0.24,0.18+i*0.24),GRAY,5,2365+i); chip(650,y,1230,y+90,GREEN_P,u,0.14+i*0.24,2370+i,b,32,'b')
    T(640,560,"the private ranges",u,0.88,'b',40,ORANGE)
def b34(t,u):
    chip(100,150,1180,250,BLUE_P,u,0.06,2380,"/32   exactly one address: a single host",38,'b'); chip(100,300,1180,400,GREEN_P,u,0.4,2381,"/0   every address:  0.0.0.0/0 = the default route",38,'b')
    T(640,520,"the two ends of the scale",u,0.8,'b',42,ORANGE)
# ---------- history + routing
def b35(t,u):
    for i,(a,b,fc) in enumerate([("Class A  /8","16 million",BLUE_P),("Class B  /16","65 thousand",GREEN_P),("Class C  /24","254",YEL_P)]):
        y=130+i*95; chip(160,y,620,y+75,fc,u,0.06+i*0.15,2390+i,a,36,'b'); chip(640,y,1120,y+75,fc,u,0.1+i*0.15,2395+i,b,36,'b')
    chip(160,440,1120,520,RED_P,u,0.7,2400,"needed 300 hosts?  you got 65 thousand!",38,'b'); cross(125,480,P(u,0.78,0.86),0)
def b36(t,u): checklist(u,["any prefix from /0 to /32","no more fixed classes","networks get the size they need","less waste of addresses","smaller routing tables"],200,120,95,0.05,0.16,[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P],32)
def b37(t,u):
    chip(40,160,440,240,BLUE_P,u,0.05,2410,"192.168.0.0/24",38,'m'); T(490,200,"+",u,0.15,'b',56,INK); chip(540,160,940,240,GREEN_P,u,0.2,2411,"192.168.1.0/24",38,'m')
    arrow((640,260),(640,330),P(u,0.45,0.55),GRAY,6,2412); chip(340,340,940,430,YEL_P,u,0.55,2413,"192.168.0.0/23",48,'m'); T(640,520,"one route instead of two",u,0.8,'b',44,ORANGE)
def b38(t,u):
    tn(t,u,[("10.0.0.0/8      ->  router A",WHITE),("10.1.0.0/16     ->  router B",WHITE),("",WHITE),("destination 10.1.2.3 matches both",GREEN_T),("longest prefix wins  ->  router B",GREEN_T)],(140,110,1140,340),0.08,0.15,note=False)
    T(640,440,"the router picks the most specific route",u,0.8,'b',40,ORANGE)
def b39(t,u):
    box(120,110,1160,500,BLUE_P,P(u,0.04,0.2),2420,r=18); T(640,150,"VPC  10.0.0.0/16",u,0.1,'b',44,BLUE)
    chip(180,230,620,330,GREEN_P,u,0.3,2421,"public subnet\n10.0.1.0/24",30,'b'); chip(660,230,1100,330,PURPLE_P,u,0.5,2422,"private subnet\n10.0.2.0/24",30,'b'); T(640,420,"cloud networks are planned with CIDR",u,0.75,'b',38,INK)
# ---------- demo
def b40(t,u):
    tn(t,u,[("$ ip a",GREEN_T),("2: eth0: <BROADCAST,MULTICAST,UP>",WHITE),("   inet 192.168.1.10/24 brd 192.168.1.255",WHITE),("                 ^ /24 = mask 255.255.255.0",WHITE),("                                ^ brd = broadcast",WHITE)],(40,110,1240,350),0.08,0.15)
    T(640,450,"your address, with its prefix",u,0.8,'b',42,ORANGE)
def b41(t,u):
    tn(t,u,[("$ ipcalc 192.168.1.0/26",GREEN_T),("Netmask:   255.255.255.192 = 26",WHITE),("Network:   192.168.1.0/26",WHITE),("HostMin:   192.168.1.1",WHITE),("HostMax:   192.168.1.62",WHITE),("Broadcast: 192.168.1.63",WHITE),("Hosts/Net: 62",WHITE)],(60,100,1220,420),0.06,0.1)
    T(640,490,"the tool does the maths for you",u,0.85,'b',40,ORANGE)
def b42(t,u):
    tn(t,u,[(">>> import ipaddress",GREEN_T),(">>> n = ipaddress.ip_network('192.168.1.0/24')",GREEN_T),(">>> list(n.subnets(new_prefix=26))",GREEN_T),("[IPv4Network('192.168.1.0/26'), IPv4Network('192.168.1.64/26'),",WHITE),(" IPv4Network('192.168.1.128/26'), IPv4Network('192.168.1.192/26')]",WHITE)],(20,100,1260,330),0.06,0.14)
    T(640,430,"great for checking your homework",u,0.85,'b',42,ORANGE)
def b43(t,u): rows(u,["forgetting the  -2  (network + broadcast)","overlapping subnets","a subnet too small: no room to grow","thinking /24 means 24 hosts"],140,1140,130,115,85,0.05,0.2,34,(RED_P,YEL_P,ORANGE_P,RED_P),[0,0,0,0],2430)
def b44(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. What does /26 mean?","2. Usable hosts in a /24?","3. Network address of 192.168.1.70/26?","4. How many host bits in a /20?"]): chip(100,170+i*105,1180,250+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.12+i*0.2,2440+i,s,34,'b')
def b45(t,u):
    for i,s in enumerate(["1. the first 26 bits are the network","2. 254","3. 192.168.1.64","4. 12   (32 - 20)"]): chip(130,130+i*105,1150,210+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.06+i*0.2,2450+i,s,36,'b'); tick(95,170+i*105,P(u,0.12+i*0.2,0.2+i*0.2),i)
    T(640,580,"how many did you get right?",u,0.85,'b',42,ORANGE)
def b46(t,u):
    for i,(a,b) in enumerate([("the subnet mask is a secret","just a pattern of 1s and 0s"),("/24 means 24 hosts","24 network bits: 254 hosts"),("subnetting adds addresses","it only splits what you have")]):
        y=130+i*150; chip(60,y,600,y+100,(255,215,210),u,0.06+i*0.26,2460+i,a,28,'b'); cross(40,y+50,P(u,0.1+i*0.26,0.18+i*0.26),i); arrow((605,y+50),(690,y+50),P(u,0.16+i*0.26,0.22+i*0.26),GRAY,4,2465+i); chip(695,y,1240,y+100,GREEN_P,u,0.2+i*0.26,2470+i,b,28,'b')
def b47(t,u): checklist(u,["address = network part + host part","mask or /prefix shows the split","hosts = 2^(host bits) - 2","block size = 256 - mask number","CIDR: flexible sizes, smaller routing tables","VLSM: size each subnet to its needs"],200,110,82,0.04,0.13,[BLUE_P,GREEN_P,YEL_P,ORANGE_P],28)
def b48(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: DHCP and ARP",u,0.55,'b',40,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,49)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,6,"Binary refresher"); _h(7,9,"Why split networks?"); _h(10,15,"The subnet mask"); _h(16,22,"CIDR and counting hosts"); _h(23,25,"Block sizes"); _h(26,29,"Example: split a /24"); _h(30,32,"Choosing a prefix"); _h(33,34,"Special ranges"); _h(35,39,"CIDR in the real world"); _h(40,42,"Demo"); _h(43,48,"Wrap up")
