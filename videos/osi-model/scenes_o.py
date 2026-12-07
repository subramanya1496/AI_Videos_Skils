from scenes_t import *
NAMES={7:"Application",6:"Presentation",5:"Session",4:"Transport",3:"Network",2:"Data Link",1:"Physical"}
LC={7:(255,214,214),6:(255,229,200),5:(255,243,196),4:(205,238,215),3:(205,225,250),2:(225,215,240),1:(232,232,232)}
DIM=(244,241,232)
def stack(u,x,y,w,h,gap,hl=(),a0=0.04,step=0.05,size=28,sd=800):
    for i,L in enumerate(range(7,0,-1)):
        yy=y+i*(h+gap); fc=LC[L] if (not hl or L in hl) else DIM
        chip(x,yy,x+w,yy+h,fc,u,a0+i*step,sd+i,f"{L}  {NAMES[L]}",size,'b')
def mini(u,hl,a0=0.03): stack(u,40,100,330,56,9,hl,a0,0.03,28,820)
def rt(u,hl,top,bot,a=0.2,topfc=None,sz=34):
    """left stack + right: analogy chip (top) and layer chip (bottom)"""
    mini(u,hl)
    box(430,130,1240,300,topfc or YEL_P,P(u,a,a+0.12),850,top,sz,'b',P(u,a+0.05,a+0.2),r=16)
    arrow((835,306),(835,380),P(u,a+0.25,a+0.35),GRAY,5,851)
    box(430,386,1240,556,LC[hl[0]],P(u,a+0.3,a+0.42),852,bot,sz,'b',P(u,a+0.36,a+0.5),r=16)
def right_title(u,s,L,a=0.1): T(835,150,s,u,a,'b',46,[None,GRAY,PURPLE,BLUE,GREEN,ORANGE,ORANGE,RED][L] or INK)
def bits(u,y,a=0.1,seq="10110100",x0=150,w=70):
    for i,ch in enumerate(seq): chip(x0+i*(w+10),y,x0+i*(w+10)+w,y+70,[BLUE_P,GREEN_P][int(ch)],u,a+i*0.03,860+i,ch,44,'m')
# ---------- intro
def o01(t,u):
    text(420,110,"The OSI Model",'b',104,INK,P(t,0.2,1.6))
    chip(60,290,520,370,(255,214,214),u,0.15,870,"\"a layer 7 problem\"",32,'h'); chip(60,400,520,480,BLUE_P,u,0.3,871,"\"a layer 3 issue\"",32,'h'); T(290,560,"confusing? not for long!",u,0.5,'b',42,ORANGE)
    stack(u,800,150,400,60,10,(),0.2,0.07,30)
def o02(t,u):
    items=[("Computer\nNetworks",BLUE_P),("IP\nAddresses",GREEN_P),("TCP vs UDP",YEL_P),("Ports &\nSockets",PURPLE_P),("OSI Model\n(you are here)",ORANGE_P)]
    for i,(s,fc) in enumerate(items):
        x=40+i*245; box(x,230,x+210,380,fc,P(u,0.05+i*0.13,0.14+i*0.13),230+i,s,28,'b',P(u,0.1+i*0.13,0.2+i*0.13),r=18)
        if i<4: arrow((x+214,305),(x+241,305),P(u,0.15+i*0.13,0.22+i*0.13),GRAY,4,240+i)
    T(640,500,"today we put the pieces in order",u,0.75,'b',40,ORANGE)
def o03(t,u):
    for i,(s,fc) in enumerate([("1. Why we need layers",BLUE_P),("2. A gift story",GREEN_P),("3. The seven layers, one by one",YEL_P),("4. How data travels down and up",ORANGE_P),("5. Real world and troubleshooting",PURPLE_P),("6. A demo and a quiz",BLUE_P)]):
        chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,250+i,s,32,'b')
# ---------- why layers
def o04(t,u):
    for i,s in enumerate(["cables","wireless","addresses","routes","reliability","security"]):
        r,c=divmod(i,3); x=90+c*390; y=130+r*350; chip(x,y,x+300,y+70,[BLUE_P,GREEN_P,YEL_P][c],u,0.05+i*0.08,880+i,s,34,'b'); arrow((x+150,y+(75 if r==0 else 0)),(640,300 if r==0 else 340),P(u,0.12+i*0.08,0.22+i*0.08),GRAY,3,890+i)
    box(380,300,900,360,(255,214,214),P(u,0.6,0.7),898,"ONE GIANT PROGRAM?",34,'b',P(u,0.65,0.78),r=12)
    T(640,600,"too hard to build, fix, or improve",u,0.8,'b',42,RED)
def o05(t,u):
    box(60,230,380,400,(255,214,214),P(u,0.05,0.15),900,"one\nbig job",44,'b',P(u,0.1,0.2),r=18); arrow((390,315),(560,315),P(u,0.25,0.35),GRAY,6,901)
    for i,s in enumerate(["small job A","small job B","small job C","small job D"]): chip(580,130+i*105,980,200+i*105,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],u,0.35+i*0.1,902+i,s,32,'b')
    T(640,600,"each small job = a layer",u,0.85,'b',44,ORANGE)
def o06(t,u):
    for i,s in enumerate(["each layer has one clear job","a change in one layer does not break others","different companies can build different parts"]):
        chip(100,130+i*150,1180,230+i*150,[BLUE_P,GREEN_P,YEL_P][i],u,0.06+i*0.25,910+i,s,34,'b'); tick(70,180+i*150,P(u,0.14+i*0.25,0.22+i*0.25),i)
def o07(t,u):
    text(640,150,"O S I",'b',120,ORANGE,P(t,0.2,1.2)); T(640,300,"Open Systems Interconnection",u,0.1,'b',50,INK)
    chip(120,390,560,470,GREEN_P,u,0.3,920,"a model  (a map)",34,'b'); tick(90,430,P(u,0.36,0.44),0)
    chip(720,390,1160,470,(255,214,214),u,0.5,921,"not a program",34,'b'); cross(690,430,P(u,0.56,0.64),1)
    chip(720,500,1160,580,(255,214,214),u,0.65,922,"not a device",34,'b'); cross(690,540,P(u,0.7,0.78),2)
    T(340,530,"a way of thinking",u,0.8,'h',38,GRAY)
# ---------- story
def o08(t,u):
    lap(160,300,u,0.05,930,"Anita"); N(ic_laptop,P(u,0.1,0.2),1120,300,931,"Ravi (another city)")
    chip(480,230,800,310,YEL_P,u,0.3,932,"gift + card",36,'b'); arrow((290,290),(470,270),P(u,0.4,0.5),ORANGE,5,933); arrow((810,270),(990,290),P(u,0.55,0.65),ORANGE,5,934)
    T(640,500,"several small jobs, in a fixed order",u,0.75,'b',42,ORANGE); T(640,560,"each job is like one layer",u,0.88,'h',36,GRAY)
def o09(t,u): rt(u,(7,),"Anita decides what to send\nand what to say: a gift and a card","Layer 7  Application\nthe idea itself")
def o10(t,u): rt(u,(6,),"card written in Ravi's language,\ngift locked in a sealed box","Layer 6  Presentation\nformat and protect")
def o11(t,u): rt(u,(5,),"opens an order with the courier,\nopen until delivery","Layer 5  Session\nopen, keep, close")
def o12(t,u): rt(u,(4,),"big gift split into numbered boxes,\nlost boxes sent again","Layer 4  Transport\nsplit, number, check")
def o13(t,u): rt(u,(3,),"full address + route:\nwhich cities to pass through","Layer 3  Network\nI P addresses and routing")
def o14(t,u): rt(u,(2,1),"local drivers (next depot only)\nand the roads, trucks, planes","Layer 2 Data Link + Layer 1 Physical")
# ---------- seven layers
def o15(t,u):
    for i,L in enumerate(range(1,8)):
        yy=100+(7-L)*68; chip(300,yy,980,yy+58,LC[L],u,0.04+i*0.11,940+i,f"Layer {L}:  {NAMES[L]}",34,'b')
    T(1100,300,"count from\nthe bottom",u,0.85,'h',34,GRAY)
def o16(t,u):
    T(640,115,"from the top (7 to 1)",u,0.05,'b',34,BLUE)
    for i,(w,L) in enumerate(zip("All People Seem To Need Data Processing".split(),range(7,0,-1))): chip(25+i*176,150,25+i*176+166,250,LC[L],u,0.1+i*0.07,950+i,f"{w}\n{L}" if False else w,28,'b'); T(25+i*176+83,275,str(L),u,0.12+i*0.07,'b',34,INK)
    T(640,365,"from the bottom (1 to 7)",u,0.55,'b',34,GREEN)
    for i,(w,L) in enumerate(zip("Please Do Not Throw Sausage Pizza Away".split(),range(1,8))): chip(25+i*176,400,25+i*176+166,500,LC[L],u,0.55+i*0.04,960+i,w,28,'b'); T(25+i*176+83,525,str(L),u,0.57+i*0.04,'b',34,INK)
    T(640,610,"pick the one you like",u,0.95,'h',34,GRAY)
# ---------- layer 1
def o17(t,u):
    mini(u,(1,)); T(835,140,"the real, touchable world",u,0.08,'b',44,GRAY)
    for i,(s,fc) in enumerate([("network cables",BLUE_P),("fiber optic lines",GREEN_P),("Wi-Fi radio waves",YEL_P),("plugs and ports",PURPLE_P)]): chip(500,210+i*85,1180,280+i*85,fc,u,0.15+i*0.13,970+i,s,34,'b')
    T(835,590,"only moves raw signals",u,0.8,'b',40,ORANGE)
def o18(t,u):
    mini(u,(1,)); bits(u,170,0.08,"10110100",440,48)
    for i,(s,fc) in enumerate([("electricity in copper",BLUE_P),("light in fiber",GREEN_P),("radio in Wi-Fi",YEL_P)]): chip(440,290+i*80,1200,355+i*80,fc,u,0.4+i*0.1,980+i,s,32,'b')
    chip(440,540,1200,600,(255,214,214),u,0.8,985,"cable unplugged = layer 1 problem",30,'b')
# ---------- layer 2
def o19(t,u):
    mini(u,(2,)); lap(520,300,u,0.1,990,"your laptop"); N(ic_switch,P(u,0.18,0.28),1130,300,991,"router")
    chip(700,250,940,320,LC[2],u,0.4,992,"frame",36,'b'); arrow((620,290),(695,285),P(u,0.5,0.6),GRAY,4,993); arrow((945,285),(1030,290),P(u,0.55,0.65),GRAY,4,994)
    T(820,470,"same local network only",u,0.7,'b',40,PURPLE)
def o20(t,u):
    mini(u,(2,)); chip(430,130,1240,210,LC[2],u,0.08,1000,"MAC:  AA:BB:CC:11:22:33",36,'m'); T(835,260,"unique hardware address of a network card",u,0.25,'h',32,GRAY)
    N(ic_switch,P(u,0.4,0.5),700,400,1001,"switch (layer 2)"); lap(480,420,u,0.5,1002,""); lap(920,420,u,0.55,1003,"")
    T(835,590,"deliver this frame to that exact device",u,0.75,'b',36,PURPLE)
# ---------- layer 3
def o21(t,u):
    mini(u,(3,)); lap(480,300,u,0.08,1010,"network A"); lap(1180,300,u,0.12,1011,"network B"); draw_ic(ic_cloud,P(u,0.15,0.25),830,300,1012,120,50)
    chip(560,430,1100,570,LC[3],u,0.4,1013,"packet\nsource I P + destination I P",30,'b') if False else box(560,430,1100,570,LC[3],P(u,0.4,0.5),1013,"packet:  source I P  +  destination I P",30,'b',P(u,0.45,0.6),r=14)
    T(830,200,"find a path between networks",u,0.2,'b',38,BLUE)
def o22(t,u):
    mini(u,(3,)); box(640,260,920,360,LC[3],P(u,0.08,0.18),1020,"Router",44,'b',P(u,0.12,0.24),r=18)
    for i,(s,y) in enumerate([("road A",150),("road B",300),("road C",450)]): chip(1020,y,1220,y+70,GREEN_P if i==1 else DIM,u,0.3+i*0.1,1021+i,s,32,'b'); arrow((925,310),(1015,y+35),P(u,0.3+i*0.1,0.4+i*0.1),GREEN if i==1 else GRAY,5 if i==1 else 3,1025+i)
    chip(400,270,625,350,YEL_P,u,0.2,1030,"to 203.0.113.7",22,'m'); arrow((625,310),(635,310),P(u,0.25,0.3),GRAY,3,1031)
    T(835,590,"routing = choosing the next hop.   ping tests layer 3",u,0.8,'b',32,BLUE)
# ---------- layer 4
def o23(t,u):
    mini(u,(4,)); lap(560,330,u,0.08,1040,"your laptop")
    for i,(n,s,fc) in enumerate([("443","browser",BLUE_P),("53","D N S",GREEN_P),("22","S S H",YEL_P)]): chip(850,170+i*130,1210,250+i*130,fc,u,0.2+i*0.14,1041+i,f"port {n}  {s}",30,'m'); arrow((680,320),(845,210+i*130),P(u,0.25+i*0.14,0.35+i*0.14),GRAY,3,1045+i)
    T(835,600,"ports find the right program",u,0.8,'b',38,GREEN)
def o24(t,u):
    mini(u,(4,)); box(430,140,810,400,GREEN_P,P(u,0.06,0.16),1050,"T C P\ncareful: numbers pieces,\nchecks, resends",32,'b',P(u,0.12,0.24),r=18); box(850,140,1230,400,(255,225,200),P(u,0.3,0.4),1051,"U D P\nfast and carefree:\nno checks",32,'b',P(u,0.36,0.48),r=18)
    chip(430,450,810,520,LC[4],u,0.6,1052,"unit: segment",34,'b'); chip(850,450,1230,520,LC[4],u,0.7,1053,"unit: datagram",34,'b')
# ---------- layer 5
def o25(t,u):
    mini(u,(5,)); 
    for i,(s,fc) in enumerate([("open",GREEN_P),("keep talking",YEL_P),("close",(255,214,214))]): chip(440+i*270,200,440+i*270+240,290,fc,u,0.1+i*0.18,1060+i,s,34,'b'); 
    arrow((685,245),(705,245),P(u,0.3,0.36),GRAY,4,1065); arrow((955,245),(975,245),P(u,0.5,0.56),GRAY,4,1066)
    chip(440,380,1240,460,LC[5],u,0.7,1067,"keeps your login active while you browse",32,'b'); T(835,540,"can continue after a short break",u,0.85,'h',34,GRAY)
def o26(t,u):
    mini(u,(5,6,7)); 
    for i,s in enumerate(["cookies","tokens","login sessions"]): chip(440,140+i*85,860,210+i*85,[YEL_P,GREEN_P,BLUE_P][i],u,0.1+i*0.12,1070+i,s,32,'b')
    box(900,140,1240,380,LC[7],P(u,0.55,0.65),1075,"layers 5, 6, 7\noften blend\nin real apps",32,'b',P(u,0.6,0.72),r=16)
    T(835,500,"do not worry: just learn the idea",u,0.85,'b',38,ORANGE)
# ---------- layer 6
def o27(t,u):
    mini(u,(6,))
    for i,(a,b,fc) in enumerate([("translate","text encoding",BLUE_P),("compress","shrink a file",GREEN_P),("encrypt","lock the data",YEL_P)]):
        y=140+i*140; chip(440,y,800,y+100,fc,u,0.08+i*0.2,1080+i,a,44,'b'); arrow((805,y+50),(900,y+50),P(u,0.15+i*0.2,0.22+i*0.2),GRAY,4,1085+i); T(1070,y+30,b,u,0.18+i*0.2,'h',36,INK)
def o28(t,u):
    mini(u,(6,)); box(440,140,860,260,GREEN_P,P(u,0.06,0.16),1090,"https://  (padlock)",30,'m',P(u,0.1,0.2),r=14); T(1050,200,"T L S encrypts",u,0.2,'b',40,GREEN)
    for i,s in enumerate(["J P E G  images","U T F 8  text","T L S  encryption"]): chip(440,320+i*90,880,390+i*90,[BLUE_P,YEL_P,GREEN_P][i],u,0.4+i*0.15,1091+i,s,30,'b')
# ---------- layer 7
def o29(t,u):
    mini(u,(7,)); chip(440,170,760,260,BLUE_P,u,0.08,1100,"Chrome (the app)",32,'b'); cross(410,215,P(u,0.18,0.26),0)
    arrow((765,215),(870,215),P(u,0.2,0.3),GRAY,4,1101); box(880,150,1240,280,LC[7],P(u,0.3,0.4),1102,"network services\n= protocols",32,'b',P(u,0.35,0.48),r=14); tick(860,215,P(u,0.4,0.5),1)
    T(835,430,"layer 7 = the services apps use",u,0.65,'b',40,RED); T(835,510,"not the app itself",u,0.8,'h',36,GRAY)
def o30(t,u):
    mini(u,(7,))
    for i,(n,s) in enumerate([("H T T P / S","web pages"),("D N S","names"),("S M T P","send email"),("F T P","file transfer"),("S S H","secure login")]): 
        y=130+i*88; chip(440,y,760,y+70,LC[7],u,0.06+i*0.13,1110+i,n,32,'b'); T(1000,y+35,s,u,0.1+i*0.13,'b',36,INK)
# ---------- all layers
def o31(t,u):
    for i,L in enumerate(range(7,0,-1)): chip(300,100+i*68,980,158+i*68,LC[L],u,0.04+i*0.1,1120+i,f"{L}   {NAMES[L]}",38,'b')
    T(1110,300,"say them\nslowly",u,0.85,'h',34,GRAY)
def o32(t,u):
    names={7:"Data",6:"Data",5:"Data",4:"Segment",3:"Packet",2:"Frame",1:"Bits"}
    for i,L in enumerate(range(7,0,-1)):
        chip(140,100+i*68,640,158+i*68,LC[L],u,0.04+i*0.07,1130+i,f"{L}  {NAMES[L]}",34,'b'); arrow((650,129+i*68),(720,129+i*68),P(u,0.1+i*0.07,0.16+i*0.07),GRAY,3,1140+i); chip(730,100+i*68,1130,158+i*68,WHITE,u,0.12+i*0.07,1150+i,names[L],36,'m')
# ---------- encapsulation
def o33(t,u):
    rows=[("DATA",[("DATA",YEL_P)]),("layer 4 adds a header",[("H4",LC[4]),("DATA",YEL_P)]),("layer 3 adds a header",[("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)]),("layer 2 adds a header",[("H2",LC[2]),("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)])]
    for i,(lab,parts) in enumerate(rows):
        y=120+i*120; T(180,y+35,lab,u,0.05+i*0.2,'h',30,GRAY,'l') if False else None
        x=620-sum(130 if s!="DATA" else 220 for s,_ in parts)/2
        for j,(s,fc) in enumerate(parts):
            w=130 if s!="DATA" else 220; chip(x,y,x+w-8,y+70,fc,u,0.06+i*0.2+j*0.03,1160+i*5+j,s,34,'b'); x+=w
        T(950,y+35,lab,u,0.1+i*0.2,'h',26,GRAY,'l')
    T(640,610,"wrapping = encapsulation",u,0.85,'b',44,ORANGE)
def o34(t,u):
    box(120,110,1160,570,LC[2],P(u,0.05,0.15),1170,r=22); T(640,145,"layer 2 envelope: M A C addresses",u,0.12,'b',32,PURPLE)
    box(220,190,1060,520,LC[3],P(u,0.2,0.3),1171,r=20); T(640,225,"layer 3 envelope: I P addresses",u,0.27,'b',32,BLUE)
    box(320,270,960,480,LC[4],P(u,0.35,0.45),1172,r=18); T(640,305,"layer 4 envelope: ports",u,0.42,'b',32,GREEN)
    chip(440,350,840,440,YEL_P,u,0.55,1173,"your data",40,'b')
def o35(t,u):
    rows=[("DATA",[("DATA",YEL_P)]),("layer 4 reads and removes H4",[("H4",LC[4]),("DATA",YEL_P)]),("layer 3 reads and removes H3",[("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)]),("layer 2 reads and removes H2",[("H2",LC[2]),("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)])][::-1]
    for i,(lab,parts) in enumerate(rows):
        y=120+i*120; x=620-sum(130 if s!="DATA" else 220 for s,_ in parts)/2
        for j,(s,fc) in enumerate(parts):
            w=130 if s!="DATA" else 220; chip(x,y,x+w-8,y+70,fc,u,0.06+i*0.2+j*0.03,1180+i*5+j,s,34,'b'); x+=w
        T(950,y+35,lab,u,0.1+i*0.2,'h',26,GRAY,'l')
    T(640,610,"unwrapping = decapsulation",u,0.85,'b',44,ORANGE)
# ---------- example
def o36(t,u):
    T(300,140,"you open a website",u,0.04,'b',36,GRAY)
    for i,(L,s) in enumerate([(7,"H T T P request: get the home page"),(6,"T L S encrypts it"),(5,"the session is tracked")]):
        y=190+i*130; chip(260,y,1100,y+90,LC[L],u,0.1+i*0.22,1190+i,f"Layer {L}:  {s}",34,'b')
        if i<2: arrow((680,y+95),(680,y+125),P(u,0.2+i*0.22,0.28+i*0.22),GRAY,4,1195+i)
def o37(t,u):
    for i,(L,s) in enumerate([(4,"T C P segments, destination port 443"),(3,"I P: your address + the server's"),(2,"M A C of your router (next hop)"),(1,"bits sent as Wi-Fi signals")]):
        y=110+i*120; chip(220,y,1120,y+90,LC[L],u,0.06+i*0.2,1200+i,f"Layer {L}:  {s}",32,'b')
        if i<3: arrow((680,y+95),(680,y+117),P(u,0.14+i*0.2,0.2+i*0.2),GRAY,4,1205+i)
def o38(t,u):
    lap(140,300,u,0.04,1210,"you"); 
    for i,x in enumerate([420,700,980]): box(x-80,250,x+80,330,LC[3],P(u,0.1+i*0.1,0.2+i*0.1),1211+i,"router",30,'b',P(u,0.14+i*0.1,0.24+i*0.1),r=14)
    N(ic_rack,P(u,0.4,0.5),1190,300,1214,"web server",1.0,GREEN_P)
    for i,(a,b) in enumerate([(230,335),(505,615),(785,895),(1065,1130)]): arrow((a,290),(b,290),P(u,0.3+i*0.1,0.4+i*0.1),GRAY,4,1215+i)
    chip(200,430,1060,500,LC[3],u,0.65,1220,"layer 3 label (I P): stays the same",32,'b'); chip(200,520,1060,590,LC[2],u,0.78,1221,"layer 2 label (M A C): new for each hop",32,'b')
# ---------- real world
def o39(t,u):
    for i,(l,s,fc) in enumerate([("1","cables, hubs",LC[1]),("2","switches",LC[2]),("3","routers",LC[3]),("3-4 (-7)","firewalls",LC[4]),("4 / 7","load balancers, proxies",LC[7])]):
        y=110+i*98; chip(160,y,420,y+80,fc,u,0.05+i*0.14,1230+i,f"Layer {l}",32,'b'); arrow((425,y+40),(500,y+40),P(u,0.1+i*0.14,0.16+i*0.14),GRAY,3,1240+i); chip(510,y,1100,y+80,WHITE,u,0.1+i*0.14,1245+i,s,36,'b')
def o40(t,u):
    T(330,110,"OSI (7)",u,0.04,'b',44,INK); T(950,110,"T C P / I P (4)",u,0.04,'b',44,INK)
    for i,L in enumerate(range(7,0,-1)): chip(120,160+i*64,540,214+i*64,LC[L],u,0.06+i*0.05,1250+i,f"{L} {NAMES[L]}",28,'b')
    for i,(s,a,b,fc) in enumerate([("Application",0,2,LC[7]),("Transport",3,3,LC[4]),("Internet",4,4,LC[3]),("Link",5,6,LC[2])]):
        y0=160+a*64; y1=214+b*64; chip(740,y0,1160,y1,fc,u,0.45+i*0.1,1260+i,s,32,'b')
def o41(t,u):
    items=[(1,"is the cable plugged in? is Wi-Fi on?"),(2,"is the device on the right network?"),(3,"can you ping the address?"),(4,"is the port open?"),(7,"is the website or app itself working?")]
    for i,(L,s) in enumerate(items):
        y=470-i*85; chip(100,y,1180,y+70,LC[L],u,0.06+i*0.17,1270+i,f"Layer {L}:  {s}",32,'b')
    T(640,570,"",u,0.9,'h',10,GRAY); T(1100,90,"start here",u,0.05,'b',30,ORANGE) if False else None
def o42(t,u):
    tn(t,u,[("$ ip a",GREEN_T),("inet 192.168.1.10/24      <- layer 3",WHITE),("link/ether aa:bb:cc:11:22:33  <- layer 2",WHITE),("",WHITE),("$ arp -a",GREEN_T),("192.168.1.1  at  aa:bb:cc:44:55:66",WHITE)],(80,110,1200,440),0.08,0.12)
    T(640,540,"layers 3 and 2: I P and M A C addresses",u,0.8,'b',38,ORANGE)
def o43(t,u):
    tn(t,u,[("$ ping example.com",GREEN_T),("64 bytes from 93.184.x.x: time=21 ms   <- layer 3",WHITE),("",WHITE),("$ curl -v https://example.com",GREEN_T),("* TLS handshake ...                     <- layer 6",WHITE),("> GET / HTTP/1.1                        <- layer 7",WHITE)],(60,110,1220,440),0.08,0.12)
    T(640,540,"ping = layer 3.   curl = layer 7",u,0.8,'b',40,ORANGE)
def o44(t,u):
    tn(t,u,[("$ traceroute example.com   (Windows: tracert)",GREEN_T),(" 1  192.168.1.1     2 ms   <- your router",WHITE),(" 2  10.20.0.1       9 ms",WHITE),(" 3  203.0.113.1     15 ms",WHITE),(" 4  93.184.x.x     21 ms   <- the server",WHITE)],(80,110,1200,400),0.08,0.14)
    T(640,500,"each line = one router = one layer 3 hop",u,0.8,'b',40,ORANGE)
# ---------- wrap
def o45(t,u):
    text(640,128,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. Which layer uses I P addresses?","2. Which layer uses M A C addresses?","3. Which layer has T C P and U D P?","4. What is wrapping data with headers called?"]): chip(100,170+i*105,1180,250+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.12+i*0.2,1280+i,s,34,'b')
def o46(t,u):
    for i,s in enumerate(["1. Layer 3: Network","2. Layer 2: Data Link","3. Layer 4: Transport","4. Encapsulation"]): chip(130,130+i*105,1150,210+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.06+i*0.2,1290+i,s,36,'b'); tick(95,170+i*105,P(u,0.12+i*0.2,0.2+i*0.2),i)
    T(640,580,"how many did you get right?",u,0.85,'b',42,ORANGE)
def o47(t,u):
    for i,(a,b) in enumerate([("OSI is a program you install","a model, not software"),("OSI = the real internet","the internet runs on T C P / I P"),("layer 7 = the app (Chrome)","network services the app uses")]):
        y=130+i*150; chip(80,y,600,y+100,(255,215,210),u,0.06+i*0.26,1300+i,a,30,'b'); cross(55,y+50,P(u,0.1+i*0.26,0.18+i*0.26),i); arrow((605,y+50),(690,y+50),P(u,0.16+i*0.26,0.22+i*0.26),GRAY,4,1305+i); chip(695,y,1220,y+100,GREEN_P,u,0.2+i*0.26,1310+i,b,28,'b')
def o48(t,u):
    checklist(u,["7 layers, each with one job","1 Physical: moves bits","2 Data Link: frames, M A C","3 Network: packets, I P, routing","4 Transport: ports, T C P, U D P","5-6-7: sessions, formats, services","down: add headers.  up: remove them"],200,95,78,0.04,0.12,[BLUE_P,GREEN_P,YEL_P,ORANGE_P],28)
def o49(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: how H T T P S keeps data safe",u,0.55,'b',40,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"o{i:02d}":globals()[f"o{i:02d}"] for i in range(1,50)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"o{i:02d}"]=s
_h(4,7,"Why layers?"); _h(8,14,"A gift story"); _h(15,16,"The seven layers"); _h(17,18,"Layer 1: Physical"); _h(19,20,"Layer 2: Data Link"); _h(21,22,"Layer 3: Network"); _h(23,24,"Layer 4: Transport"); _h(25,26,"Layer 5: Session"); _h(27,28,"Layer 6: Presentation"); _h(29,30,"Layer 7: Application"); _h(31,32,"All seven together"); _h(33,35,"How data travels"); _h(36,38,"Example: a website"); _h(39,41,"In the real world"); _h(42,44,"Demo"); _h(45,49,"Wrap up")
