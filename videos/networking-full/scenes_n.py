from dhelp import *
import math
PURPLE=(130,100,200)
# ---------- extra icons
def ic_switch(cx,cy,sd):
    b=rrect_pts(cx-80,cy-22,cx+80,cy+22,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(6): st.append((wob(rrect_pts(cx-62+i*25,cy-8,cx-48+i*25,cy+10,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,GREEN_P)],st
def ic_hub(cx,cy,sd):
    b=rrect_pts(cx-70,cy-20,cx+70,cy+20,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(4): st.append((wob(rrect_pts(cx-48+i*32,cy-7,cx-34+i*32,cy+9,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,(235,235,235))],st
def ic_modem(cx,cy,sd):
    b=rrect_pts(cx-62,cy-26,cx+62,cy+26,8); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(3): st.append((wob(ell_pts(cx-34+i*22,cy,5,5,10),sd+1+i,0.3),INK,2.5))
    st.append((wob([(cx+22,cy),(cx+48,cy)],sd+5,0.5),INK,3))
    return [(b,YEL_P)],st
def ic_ap(cx,cy,sd):
    b=rrect_pts(cx-46,cy+4,cx+46,cy+30,8); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for r in (22,38,54):
        pts=[(cx+r*math.cos(math.radians(a)),cy-4+r*math.sin(math.radians(a))) for a in range(-135,-44,10)]; st.append((wob(pts,sd+r,0.5),BLUE,4))
    return [(b,PURPLE_P)],st
def ic_wall(cx,cy,sd):
    fills=[];st=[]
    for r in range(3):
        for c in range(3):
            x=cx-60+c*40+(20 if r%2 else 0)-(20 if r%2 and c==2 else 0); w=40 if not(r%2 and c in (0,2)) else 20
            x=cx-60+c*40 if r%2==0 else cx-60+(c*40-20)
    rows=[(0,[(-60,-20),(-20,20),(20,60)]),(1,[(-60,-40),(-40,0),(0,40),(40,60)]),(2,[(-60,-20),(-20,20),(20,60)])]
    for r,cells in rows:
        for a,b_ in cells:
            p=rrect_pts(cx+a,cy-40+r*28,cx+b_,cy-14+r*28,2); fills.append((p,ORANGE_P)); st.append((wob(p,sd+r*7+a,0.6,closed=True),INK,3))
    return fills,st
def ic_printer(cx,cy,sd):
    b=rrect_pts(cx-50,cy-12,cx+50,cy+32,6); t=rrect_pts(cx-28,cy-42,cx+28,cy-12,3); o=rrect_pts(cx-34,cy+22,cx+34,cy+48,3)
    return [(b,BLUE_P),(t,WHITE),(o,WHITE)],[(wob(b,sd,1,closed=True),INK,3.5),(wob(t,sd+1,0.8,closed=True),INK,3),(wob(o,sd+2,0.8,closed=True),INK,3)]
def ic_phone(cx,cy,sd):
    b=rrect_pts(cx-24,cy-42,cx+24,cy+42,8); return [(b,BLUE_P)],[(wob(b,sd,0.8,closed=True),INK,3.5),(wob([(cx-10,cy+31),(cx+10,cy+31)],sd+1,0.3),INK,3)]
def ic_usb(cx,cy,sd):
    b=rrect_pts(cx-40,cy-16,cx+20,cy+16,4); c=rrect_pts(cx+20,cy-10,cx+48,cy+10,2)
    return [(b,YEL_P),(c,(220,220,225))],[(wob(b,sd,0.8,closed=True),INK,3.5),(wob(c,sd+1,0.6,closed=True),INK,3)]
def ic_cable(pts,p,sd,col=INK): stroke(wob(pts,sd,1.0),p,col,4)
def N(ic,p,x,y,sd,lab=None,lp=1.0,*a):
    draw_ic(ic,p,x,y,sd,*a)
    if lab and p>=1: text(x,y+(70 if ic in (ic_laptop,ic_rack) else 58),lab,'b',26,INK,lp)
def lap(x,y,u,a,sd,lab=None,col=INK): N(ic_laptop,P(u,a,a+0.08),x,y,sd,lab,P(u,a+0.06,a+0.14))
def lnk(p0,p1,u,a,sd,col=GRAY,w=3): arrow(p0,p1,P(u,a,a+0.08),col,w,sd) if False else stroke(wob([p0,p1],sd,1.0),P(u,a,a+0.08),col,w)
def dots(pts,col=ORANGE,r=9):
    for x,y in pts: CTX.d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=col,outline=INK,width=2*S//2)
def node(x,y,p,sd,lab=None,fc=BLUE_P,r=26):
    if p<=0: return
    draw_ic(ic_box,p,x-r,y-r*0.8,x+r,y+r*0.8,sd,fc,8)
    if lab and p>=1: text(x,y+r+16,lab,'h',20,GRAY)
def pk(u,a,b,end,A,B,s,kind='q',off=(0,0)): packet(u,a,b,end,A,B,s,kind,off)
# ---------- 1 intro
def n01(t,u):
    text(640,100,"How do computers talk to each other?",'b',62,INK,P(t,0.2,1.8))
    lap(180,330,u,0.05,1,"Anita",BLUE); lap(1100,330,u,0.1,2,"Ravi",BLUE)
    T(180,230,"room 1",u,0.1,'h',26,GRAY); T(1100,230,"room 2",u,0.14,'h',26,GRAY)
    chip(500,280,780,370,(255,253,246),u,0.3,3,"report.pdf",34,'m'); arrow((300,330),(480,330),P(u,0.4,0.5),GRAY,4,4); arrow((800,330),(980,330),P(u,0.5,0.6),GRAY,4,5)
    T(640,500,"click send...  file arrives. Like magic?",u,0.7,'b',40,ORANGE)
def n02(t,u):
    lap(150,300,u,0.04,10,"Anita"); lap(1130,300,u,0.08,11,"Ravi")
    draw_ic(ic_switch,P(u,0.14,0.24),500,300,12); draw_ic(ic_router,P(u,0.2,0.3),780,300,13)
    for i,(a_,b_) in enumerate([((230,300),(420,300)),((580,300),(710,300)),((850,300),(1050,300))]): arrow(a_,b_,P(u,0.3+i*0.08,0.4+i*0.08),GRAY,3,14+i)
    T(640,140,"cables, boxes with blinking lights, agreed rules",u,0.12,'b',40,BLUE)
    draw_ic(ic_cloud,P(u,0.62,0.72),640,470,17,170,70); text(640,470,"the whole internet",'b',34,INK,P(u,0.7,0.82))
    T(640,590,"follow one file, then zoom out",u,0.84,'h',32,GRAY)
def n03(t,u):
    for i,(s,fc) in enumerate([("What a network is",BLUE_P),("The devices that build it",GREEN_P),("How data finds the right computer",YEL_P),("A real test you can run",PURPLE_P)]): chip(260,120+i*105,1020,200+i*105,fc,u,0.06+i*0.18,20+i,f"{i+1}.  {s}",36,'b')
    T(640,580,"No experience needed. Let's begin!",u,0.84,'b',44,ORANGE)
# ---------- 2 what is a network
def n04(t,u):
    draw_ic(ic_laptop,P(u,0.04,0.14),200,300,30); draw_ic(ic_phone,P(u,0.1,0.2),450,300,31); draw_ic(ic_printer,P(u,0.16,0.26),700,300,32); draw_ic(ic_rack,P(u,0.22,0.32),980,300,33,GREEN_P)
    for i,(x,l) in enumerate([(450,"phone"),(700,"printer"),(980,"server")]): T(x,390 if i else 390,l,u,0.2+i*0.06,'h',22,GRAY)
    for i,(a_,b_) in enumerate([((235,300),(415,300)),((485,300),(640,300)),((760,300),(900,300))]): arrow(a_,b_,P(u,0.4+i*0.06,0.46+i*0.06),GRAY,3,34+i) if False else stroke(wob([a_,b_],34+i,1),P(u,0.4+i*0.06,0.48+i*0.06),GRAY,3)
    T(640,470,"each connected device = a node",u,0.66,'b',44,BLUE); T(640,540,"share data and resources",u,0.82,'h',34,GRAY)
def n05(t,u):
    lap(200,300,u,0.04,40,"Device"); lap(1080,300,u,0.1,41,"Device")
    stroke(wob([(290,300),(990,300)],42,2),P(u,0.2,0.4),INK,5); T(640,250,"link",u,0.4,'b',46,BLUE)
    chip(300,400,620,480,BLUE_P,u,0.5,43,"Cable: Ethernet",32,'b'); chip(660,400,980,480,GREEN_P,u,0.62,44,"Wireless: Wi-Fi",32,'b')
    T(640,570,"devices + links = a network",u,0.82,'b',44,ORANGE)
def n06(t,u):
    lap(260,300,u,0.04,50,"Anita"); lap(1020,300,u,0.12,51,"Ravi")
    stroke(wob([(350,310),(930,310)],52,2),P(u,0.24,0.42),INK,5)
    box(430,430,850,510,YEL_P,P(u,0.5,0.6),53,r=14); T(640,470,"the tiniest possible network",u,0.58,'b',34)
    T(640,580,"everything else is this idea, scaled up",u,0.76,'h',34,GRAY)
# ---------- 3 why
def n07(t,u):
    lap(180,260,u,0.04,60,"Anita"); lap(1100,260,u,0.08,61,"Ravi")
    box(420,150,620,360,(255,230,225),P(u,0.12,0.2),62,r=12); draw_ic(ic_usb,P(u,0.16,0.24),520,250,63); T(520,330,"USB stick + walk",u,0.22,'h',26,RED)
    cross(520,120,P(u,0.3,0.4)) if False else cross(670,255,P(u,0.3,0.4))
    arrow((290,440),(990,440),P(u,0.5,0.7),GREEN,6,64); T(640,400,"report.pdf",u,0.52,'m',26); T(640,500,"with a network: seconds",u,0.72,'b',40,GREEN)
    T(640,570,"Reason 1: sharing files",u,0.84,'b',34,BLUE)
def n08(t,u):
    for i,x in enumerate((160,330,500,670)): lap(x,150,u,0.04+i*0.04,70+i)
    draw_ic(ic_printer,P(u,0.3,0.4),915,150,75); T(915,225,"one printer",u,0.38,'h',24,GRAY)
    draw_ic(ic_cloud,P(u,0.42,0.52),900,430,76,170,66); text(900,430,"one internet\nconnection",'h',26,INK,P(u,0.5,0.6))
    for i,x in enumerate((160,330,500,670)): arrow((x,230),(x+(300 if x<500 else 0)*0+(0),300),P(u,0.5,0.6),GRAY,2,80+i) if False else None
    T(380,420,"share, don't buy ten of everything",u,0.66,'b',38,ORANGE); T(380,500,"Reason 2: sharing resources",u,0.8,'b',34,BLUE)
def n09(t,u):
    chip(120,140,520,230,BLUE_P,u,0.04,90,"3. Communication",36,'b'); T(320,280,"email, chat, video calls",u,0.16,'h',30,GRAY)
    chip(760,140,1160,230,GREEN_P,u,0.34,91,"4. Central storage",36,'b'); T(960,280,"files on a server, backups, access control",u,0.46,'h',26,GRAY)
    draw_ic(ic_rack,P(u,0.5,0.62),960,430,92,GREEN_P); draw_ic(ic_envelope,P(u,0.2,0.3),320,430,93,200,120)
    T(640,590,"networks make teamwork possible",u,0.82,'b',38,ORANGE)
# ---------- 4 types
def n10(t,u):
    text(640,100,"PAN: Personal Area Network",'b',54,BLUE,P(u,0.04,0.2))
    draw_ic(ic_phone,P(u,0.14,0.26),640,350,100)
    for i,(x,y,l) in enumerate([(380,260,"earbuds"),(900,260,"smartwatch"),(380,470,"laptop"),(900,470,"speaker")]):
        a=0.28+i*0.1; node(x,y,P(u,a,a+0.08),101+i,l); stroke(wob([(640,350),(x,y)],110+i,1),P(u,a+0.04,a+0.12),BLUE,3)
    T(640,590,"just you, a few meters  (Bluetooth)",u,0.8,'h',32,GRAY)
def n11(t,u):
    text(640,100,"LAN: Local Area Network",'b',54,GREEN,P(u,0.04,0.2))
    box(150,170,1130,520,(255,253,246),P(u,0.1,0.22),120,r=24); T(640,200,"one building: office, home, school",u,0.2,'h',30,GRAY)
    draw_ic(ic_switch,P(u,0.24,0.34),640,360,121)
    for i,(x,y) in enumerate([(300,300),(300,440),(980,300),(980,440)]): lap(x,y,u,0.32+i*0.06,122+i); stroke(wob([(x+(80 if x<640 else -80),y),(640+(-70 if x<640 else 70),360)],130+i,1),P(u,0.4+i*0.06,0.46+i*0.06),GRAY,3)
    T(640,590,"fast, close together, one owner",u,0.8,'b',36,ORANGE)
def n12(t,u):
    text(640,100,"MAN: Metropolitan Area Network",'b',54,ORANGE,P(u,0.04,0.2))
    for i,(x,y,l) in enumerate([(220,330,"Office A"),(520,230,"Office B"),(820,360,"Office C"),(1080,260,"Campus")]):
        a=0.14+i*0.1; draw_ic(ic_building,P(u,a,a+0.08),x,y,140+i); T(x,y+85,l,u,a+0.06,'h',24,GRAY)
    for i,(a_,b_) in enumerate([((290,320),(450,250)),((590,250),(750,350)),((890,350),(1010,280))]): stroke(wob([a_,b_],150+i,1),P(u,0.55+i*0.08,0.63+i*0.08),ORANGE,4)
    T(640,520,"a city or a large campus",u,0.8,'b',42,INK)
def n13(t,u):
    text(640,100,"WAN: Wide Area Network",'b',54,PURPLE,P(u,0.04,0.2))
    for i,(x,y,l) in enumerate([(200,320,"Mumbai"),(640,230,"London"),(1080,320,"New York")]):
        a=0.14+i*0.12; draw_ic(ic_cloud,P(u,a,a+0.1),x,y,160+i,100,50); T(x,y,l,u,a+0.08,'b',24)
    for i,(a_,b_) in enumerate([((300,300),(540,240)),((740,240),(980,300)),((260,370),(1020,370))]): stroke(wob([a_,b_],170+i,1),P(u,0.55+i*0.08,0.65+i*0.08),PURPLE,4)
    T(640,470,"countries and continents",u,0.7,'b',42,INK); T(640,540,"over lines rented from telecom providers",u,0.82,'h',30,GRAY)
def n14(t,u):
    draw_ic(ic_cloud,P(u,0.04,0.16),640,170,180,220,80); text(640,170,"The Internet",'b',48,INK,P(u,0.14,0.26))
    for i,(x,y) in enumerate([(200,430),(400,470),(640,440),(880,470),(1080,430)]):
        a=0.3+i*0.07; draw_ic(ic_cloud,P(u,a,a+0.08),x,y,181+i,80,36); T(x,y,"LAN",u,a+0.06,'b',22)
        stroke(wob([(640,240),(x,y-40)],190+i,1),P(u,a+0.04,a+0.12),GRAY,2)
    T(640,580,"not one giant network: a network of networks",u,0.78,'b',40,ORANGE)
def n15(t,u):
    for i,(a_,b_,fc,sub) in enumerate([("PAN","you",BLUE_P,"meters"),("LAN","a building",GREEN_P,"fast, local"),("MAN","a city",ORANGE_P,"campus, city"),("WAN","the world",PURPLE_P,"countries")]):
        x=70+i*290; chip(x,170,x+260,260,fc,u,0.06+i*0.18,200+i,a_,56,'b'); T(x+130,320,"= "+b_,u,0.12+i*0.18,'b',36,INK); T(x+130,370,sub,u,0.16+i*0.18,'h',26,GRAY)
    T(640,520,"small to big",u,0.82,'b',48,ORANGE)
# ---------- 5 devices
def n16(t,u):
    lap(200,250,u,0.04,210,"Computer"); lap(200,470,u,0.1,211,"Computer")
    box(300,330,470,365,YEL_P,P(u,0.18,0.26),212,r=6); T(385,347,"network card",u,0.24,'h',20)
    draw_ic(ic_box,P(u,0.4,0.5),520,350,760,450,213,(255,253,246),20) if False else None
    for i,(x,y) in enumerate([(380,250),(380,470)]): stroke(wob([(x-90,y),(540,360)],214+i,1),P(u,0.36+i*0.06,0.46+i*0.06),GRAY,4)
    box(540,300,780,420,WHITE,P(u,0.5,0.6),216,r=16); T(660,360,"?",u,0.6,'b',90,ORANGE)
    T(960,360,"more than two\ncomputers need\na device in the middle",u,0.7,'b',34,BLUE)
def n17(t,u):
    draw_ic(ic_hub,P(u,0.04,0.16),640,300,220); T(640,360,"HUB",u,0.14,'b',44,INK)
    for i,(x,y) in enumerate([(220,160),(220,460),(1060,160),(1060,460)]): lap(x,y,u,0.16+i*0.04,221+i)
    lap(220,300,u,0.12,225,"sender")
    stroke(wob([(300,300),(560,300)],226,1),P(u,0.34,0.44),BLUE,4)
    for i,(x,y) in enumerate([(300,170),(300,450),(980,170),(980,450)]): stroke(wob([(640+(-60 if x<640 else 60),300),(x,y)],227+i,1),P(u,0.5+i*0.05,0.58+i*0.05),ORANGE,3)
    T(640,540,"repeats data to EVERY port: noisy, wasteful, less secure",u,0.78,'b',32,RED)
def n18(t,u):
    draw_ic(ic_switch,P(u,0.04,0.16),640,300,230); T(640,360,"SWITCH",u,0.14,'b',44,GREEN)
    lap(220,200,u,0.14,231,"Anita"); lap(220,420,u,0.18,232,"Printer?" if False else "Dev B"); lap(1060,200,u,0.22,233,"Dev C"); lap(1060,420,u,0.26,234,"Ravi")
    T(640,140,"learns which computer is on which port",u,0.32,'b',32,GRAY)
    stroke(wob([(300,200),(570,290)],235,1),P(u,0.44,0.54),BLUE,5); stroke(wob([(710,310),(980,410)],236,1),P(u,0.56,0.68),BLUE,5)
    T(640,540,"Anita to Ravi only: faster, quieter, private",u,0.76,'b',34,GREEN)
def n19(t,u):
    draw_ic(ic_cloud,P(u,0.04,0.14),250,300,240,150,66); text(250,300,"Network A",'b',30,INK,P(u,0.12,0.22))
    draw_ic(ic_cloud,P(u,0.1,0.2),1030,300,241,150,66); text(1030,300,"Network B",'b',30,INK,P(u,0.18,0.28))
    draw_ic(ic_router,P(u,0.26,0.38),640,300,242); T(640,370,"ROUTER",u,0.36,'b',44,ORANGE)
    stroke(wob([(400,300),(570,300)],243,1),P(u,0.46,0.56),GRAY,4); stroke(wob([(710,300),(880,300)],244,1),P(u,0.54,0.64),GRAY,4)
    T(640,470,"connects different networks",u,0.64,'b',38,INK); T(640,530,"picks the best path for data",u,0.74,'h',32,GRAY); T(640,590,"home router: your home network <-> the internet",u,0.86,'h',28,BLUE)
def n20(t,u):
    draw_ic(ic_cloud,P(u,0.04,0.14),220,260,250,150,66); text(220,260,"Provider\n(cable / fibre)",'h',26,INK,P(u,0.12,0.22))
    draw_ic(ic_modem,P(u,0.2,0.32),640,260,251); T(640,320,"MODEM",u,0.3,'b',44,YEL if False else ORANGE)
    draw_ic(ic_router,P(u,0.36,0.46),1030,260,252); T(1030,340,"router",u,0.44,'h',26,GRAY)
    stroke(wob([(380,260),(570,260)],253,1),P(u,0.42,0.52),GRAY,4); stroke(wob([(710,260),(960,260)],254,1),P(u,0.5,0.6),GRAY,4)
    T(640,450,"translates the provider's signal",u,0.62,'b',38,INK); T(640,520,"for your router",u,0.7,'h',32,GRAY); T(640,590,"often combined into one box at home",u,0.84,'h',28,BLUE)
def n21(t,u):
    draw_ic(ic_switch,P(u,0.04,0.14),300,350,260); stroke(wob([(300,330),(300,260),(640,260)],261,1),P(u,0.16,0.28),GRAY,4)
    draw_ic(ic_ap,P(u,0.24,0.36),640,230,262); T(640,300,"ACCESS POINT",u,0.34,'b',38,PURPLE)
    for i,(x,y,ic) in enumerate([(900,150,ic_laptop),(1060,260,ic_phone),(900,380,ic_laptop)]): draw_ic(ic,P(u,0.46+i*0.08,0.54+i*0.08),x,y,263+i)
    T(1000,470,"join using Wi-Fi",u,0.7,'b',34,BLUE); T(640,560,"offices often use several, to cover every room",u,0.84,'h',28,GRAY)
def n22(t,u):
    draw_ic(ic_cloud,P(u,0.04,0.14),220,300,270,150,66); text(220,300,"Outside\n(internet)",'h',28,INK,P(u,0.12,0.22))
    draw_ic(ic_wall,P(u,0.2,0.34),640,300,271); T(640,370,"FIREWALL",u,0.32,'b',44,RED)
    box(900,200,1180,400,GREEN_P,P(u,0.4,0.5),272,r=18); T(1040,300,"Your\nnetwork",u,0.48,'b',34)
    pk(u,0.54,0.7,0.76,(330,300),(560,300),"safe",'a'); tick(700,300,P(u,0.64,0.72)) if False else None
    pk(u,0.7,0.84,0.9,(330,380),(560,380),"bad",'r'); cross(640,430,P(u,0.82,0.9))
    T(640,540,"checks traffic against rules: allow what is safe, block the rest",u,0.9,'h',28,GRAY)
OFFX=dict(a=130,s=380,r=590,f=760,m=920,c=1140)
def office(u,show=7,hl=None,full=True):
    lap(130,220,1,0,300,"Anita"); lap(130,440,1,0,301,"Ravi")
    draw_ic(ic_switch,1,380,330,302); T(380,380,"switch",1,0,'h',22,GRAY)
    draw_ic(ic_router,1,590,330,303); T(590,395,"router",1,0,'h',22,GRAY)
    draw_ic(ic_wall,1,760,330,304); T(760,395,"firewall",1,0,'h',22,GRAY)
    draw_ic(ic_modem,1,920,330,305); T(920,380,"modem",1,0,'h',22,GRAY)
    draw_ic(ic_cloud,1,1160,330,306,100,46); text(1160,330,"Internet",'b',24,INK)
    for i,(a_,b_) in enumerate([((205,230),(310,310)),((205,430),(310,350)),((460,330),(530,330)),((650,330),(715,330)),((805,330),(870,330)),((980,330),(1070,330))]): stroke(wob([a_,b_],310+i,0.8),1,GRAY,3)
def n23(t,u):
    # progressive reveal
    pass
    items=[(130,220,"Anita"),(130,440,"Ravi")]
    lap(130,220,u,0.06,300,"Anita"); lap(130,440,u,0.1,301,"Ravi")
    draw_ic(ic_switch,P(u,0.18,0.3),380,330,302); T(380,380,"switch",u,0.28,'h',24,GRAY)
    draw_ic(ic_router,P(u,0.34,0.46),590,330,303); T(590,395,"router",u,0.44,'h',24,GRAY)
    draw_ic(ic_modem,P(u,0.5,0.62),920,330,305); T(920,380,"modem",u,0.6,'h',24,GRAY)
    draw_ic(ic_wall,P(u,0.66,0.78),760,330,304); T(760,395,"firewall",u,0.76,'h',24,GRAY)
    draw_ic(ic_cloud,P(u,0.8,0.9),1160,330,306,100,46); text(1160,330,"Internet",'b',24,INK,P(u,0.88,0.96))
    for i,(a_,b_,a) in enumerate([((205,230),(310,310),0.16),((205,430),(310,350),0.2),((460,330),(530,330),0.32),((650,330),(715,330),0.64),((805,330),(870,330),0.72),((980,330),(1070,330),0.82)]): stroke(wob([a_,b_],310+i,0.8),P(u,a,a+0.06),GRAY,3)
# ---------- 6 topologies
def n24(t,u):
    text(640,200,"Network topologies",'b',84,INK,P(u,0.04,0.3)); T(640,300,"the layout of devices and links",u,0.3,'h',44,GRAY)
    pos=[(240,470),(440,470),(640,470),(840,470),(1040,470)]
    for i,(x,y) in enumerate(pos): node(x,y,P(u,0.4+i*0.08,0.48+i*0.08),320+i,["bus","star","ring","mesh","hybrid"][i],[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P][i])
def n25(t,u):
    text(640,100,"Bus topology",'b',54,BLUE,P(u,0.04,0.16)); stroke(wob([(120,320),(1160,320)],330,1),P(u,0.12,0.3),INK,8); T(300,350,"backbone cable",u,0.3,'h',28,GRAY)
    for i,x in enumerate((220,440,660,880,1080)):
        a=0.3+i*0.07; lap(x,200 if i%2==0 else 500,u,a,331+i); stroke(wob([(x,245 if i%2==0 else 455),(x,320)],340+i,0.6),P(u,a+0.05,a+0.1),GRAY,3)
    cross(640,320,P(u,0.72,0.82)); T(640,590,"cheap and simple, but one break stops everything",u,0.84,'b',32,RED)
def n26(t,u):
    text(640,100,"Star topology",'b',54,GREEN,P(u,0.04,0.16)); draw_ic(ic_switch,P(u,0.1,0.2),640,330,350)
    for i,(x,y) in enumerate([(300,180),(300,480),(980,180),(980,480),(640,540)]):
        a=0.2+i*0.07; lap(x,y,u,a,351+i); stroke(wob([(x+(60 if x<640 else -60 if x>640 else 0),y+(0 if y!=540 else -45)),(640+(-60 if x<640 else 60 if x>640 else 0),330+(0 if y!=540 else 25))],360+i,0.6),P(u,a+0.05,a+0.1),GRAY,3)
    T(1120,330,"most common\ntoday",u,0.62,'b',30,GREEN); cross(300,330,P(u,0.74,0.84)) if False else None
    T(640,610,"one cable fails: one device. The centre fails: all stop",u,0.84,'b',28,ORANGE)
def n27(t,u):
    text(640,100,"Ring topology",'b',54,YEL if False else ORANGE,P(u,0.04,0.16))
    cx,cy,R=640,375,170; pts=[(cx+R*math.cos(math.radians(a)),cy+R*math.sin(math.radians(a))) for a in range(-90,270,60)]
    for i in range(6): j=(i+1)%6; stroke(wob([pts[i],pts[j]],370+i,0.8),P(u,0.14+i*0.06,0.22+i*0.06),INK,4)
    for i,(x,y) in enumerate(pts): lap(x,y,u,0.1+i*0.04,375+i)
    pk(u,0.6,0.8,0.86,pts[0],pts[1],"data",'q')
    T(1060,350,"each device\ntouches exactly\ntwo neighbours",u,0.5,'h',30,GRAY); T(640,610,"one break can disrupt the ring (unless there is a backup ring)",u,0.86,'h',28,ORANGE)
def n28(t,u):
    text(640,100,"Mesh topology",'b',54,PURPLE,P(u,0.04,0.16))
    P5=[(640,200),(380,330),(900,330),(480,500),(800,500)]
    k=0
    for i in range(5):
        for j in range(i+1,5): stroke(wob([P5[i],P5[j]],380+k,0.8),P(u,0.3+k*0.03,0.38+k*0.03),PURPLE,3); k+=1
    for i,(x,y) in enumerate(P5): lap(x,y,u,0.08+i*0.05,390+i)
    T(1100,350,"many paths:\nvery reliable",u,0.7,'b',32,GREEN); T(640,610,"but expensive: the links multiply quickly. The internet is a partial mesh",u,0.84,'h',28,GRAY)
def n29(t,u):
    text(640,100,"Hybrid topology",'b',54,BLUE,P(u,0.04,0.16))
    for i,(cx,lab) in enumerate([(250,"star"),(1030,"star")]):
        draw_ic(ic_switch,P(u,0.08+i*0.1,0.18+i*0.1),cx,330,400+i)
        for j,(dx,dy) in enumerate([(-100,-110),(100,-110),(-100,110),(100,110)]): lap(cx+dx,330+dy,u,0.16+i*0.1+j*0.03,402+i*4+j); stroke(wob([(cx+dx*0.6,330+dy*0.6),(cx+dx*0.25,330+dy*0.25)],420+i*4+j,0.5),P(u,0.2+i*0.1+j*0.03,0.26+i*0.1+j*0.03),GRAY,3)
    stroke(wob([(340,330),(940,330)],430,1),P(u,0.5,0.66),INK,7); T(640,290,"backbone",u,0.64,'b',32,BLUE)
    T(640,560,"most real networks are hybrids",u,0.8,'b',40,ORANGE)
# ---------- 7 communication
def n30(t,u):
    lap(150,300,u,0.04,440,"Anita"); lap(1130,300,u,0.08,441,"Ravi")
    for i,(x,y) in enumerate([(430,180),(640,160),(850,190),(500,450),(800,450)]): lap(x,y,u,0.14+i*0.04,442+i) if False else node(x,y,P(u,0.14+i*0.04,0.2+i*0.04),442+i,None,(235,235,240))
    arrow((240,300),(1040,300),P(u,0.4,0.6),BLUE,5,447); T(640,260,"report.pdf",u,0.5,'m',26); T(640,520,"how does it reach exactly Ravi?",u,0.7,'b',42,ORANGE)
    T(640,580,"two kinds of address + one kind of container",u,0.86,'h',30,GRAY)
def n31(t,u):
    draw_ic(ic_laptop,P(u,0.04,0.16),240,300,450); box(130,370,350,420,YEL_P,P(u,0.14,0.24),451,"network card",24); 
    text(780,200,"MAC address",'b',60,BLUE,P(u,0.2,0.36)); box(520,280,1040,370,WHITE,P(u,0.36,0.46),452,r=14); T(780,325,"3C:52:82:1A:B4:07",u,0.44,'m',34)
    T(780,430,"unique hardware address",u,0.58,'b',34,INK); T(780,490,"built into the network card",u,0.66,'h',30,GRAY); T(780,560,"like a card's serial number",u,0.8,'h',30,ORANGE)
def n32(t,u):
    box(120,130,1160,500,(255,253,246),P(u,0.04,0.16),460,r=24); T(640,160,"local network (LAN)",u,0.14,'h',28,GRAY)
    draw_ic(ic_switch,P(u,0.18,0.28),640,320,461)
    for i,(x,y,m) in enumerate([(280,240,"MAC ...07"),(280,380,"MAC ...22"),(1000,240,"MAC ...5A"),(1000,380,"MAC ...9C")]): lap(x,y,u,0.26+i*0.06,462+i); T(x,y+85,m,u,0.34+i*0.06,'m',20,BLUE); stroke(wob([(x+(75 if x<640 else -75),y),(640+(-70 if x<640 else 70),320)],470+i,0.8),P(u,0.4+i*0.06,0.46+i*0.06),GRAY,3)
    T(640,560,"the switch uses MAC addresses. They say nothing about location.",u,0.8,'b',30,ORANGE)
def n33(t,u):
    text(640,110,"IP address",'b',66,GREEN,P(u,0.04,0.2)); box(380,190,900,280,WHITE,P(u,0.18,0.28),480,r=14); T(640,235,"192.168.1.10",u,0.26,'m',40)
    chip(120,360,560,460,BLUE_P,u,0.4,481,"logical address\n(assigned by the network)",26); chip(720,360,1160,460,YEL_P,u,0.52,482,"which network it belongs to\n+ which device it is",24)
    T(640,560,"like a postal address: it changes when you move networks",u,0.76,'b',32,ORANGE)
def n34(t,u):
    draw_ic(ic_cloud,P(u,0.04,0.14),250,250,490,170,70); text(250,250,"across the city",'h',28,INK,P(u,0.12,0.22)); chip(100,350,400,440,GREEN_P,u,0.24,491,"IP address\npostal address",28,'b')
    draw_ic(ic_building,P(u,0.4,0.52),880,230,492); T(880,320,"inside the building",u,0.5,'h',28,GRAY); chip(740,360,1060,450,BLUE_P,u,0.6,493,"MAC address\nthe specific person",28,'b')
    arrow((420,250),(780,230),P(u,0.34,0.5),GRAY,4,494) if False else None
    T(640,570,"both are needed",u,0.82,'b',44,ORANGE)
def n35(t,u):
    box(80,200,360,330,(255,253,246),P(u,0.04,0.14),500,r=10); T(220,265,"report.pdf",u,0.12,'m',32)
    arrow((380,265),(480,265),P(u,0.2,0.28),GRAY,4,501)
    for i in range(4):
        a=0.3+i*0.07; x=500+i*180
        box(x,160,x+160,370,WHITE,P(u,a,a+0.06),502+i,r=8)
        if P(u,a,a+0.06)>=1:
            box(x+8,168,x+152,218,BLUE_P,1,510+i,r=4); text(x+80,193,"header",'h',22,INK,P(u,a+0.05,a+0.1)); text(x+80,300,f"data {i+1}",'h',28,INK,P(u,a+0.06,a+0.12))
    T(740,440,"header: source + destination addresses",u,0.66,'b',34,BLUE); T(640,520,"a file is chopped into packets",u,0.8,'b',40,ORANGE)
def n36(t,u):
    for i,(s,fc) in enumerate([("Efficient: small pieces move easily",GREEN_P),("Fair: many people share the same links",BLUE_P),("Resend only the lost packet, not the whole file",YEL_P)]): chip(160,120+i*130,1120,210+i*130,fc,u,0.06+i*0.2,520+i,s,32,'b')
    for i in range(5): box(300+i*120,520,390+i*120,570,WHITE if i!=2 else (255,215,210),P(u,0.7,0.78),530+i,r=6)
    cross(540,545,P(u,0.8,0.9)) if False else None; T(640,610,"one packet lost? resend just that one",u,0.82,'h',28,RED)
def n37(t,u):
    pass
    lap(130,330,u,0.04,540,"Anita"); draw_ic(ic_switch,P(u,0.06,0.14),640,330,541); lap(1150,330,u,0.08,542,"Ravi"); T(640,380,"switch",u,0.14,'h',22,GRAY)
    stroke(wob([(210,330),(560,330)],543,0.8),P(u,0.1,0.18),GRAY,3); stroke(wob([(720,330),(1070,330)],544,0.8),P(u,0.12,0.2),GRAY,3)
    box(80,150,380,220,(255,253,246),P(u,0.2,0.28),545,r=10); T(230,185,"split into packets",u,0.26,'h',26)
    for i in range(3): pk(u,0.34+i*0.05,0.5+i*0.05,0.58+i*0.05,(220,330),(560,330),f"to Ravi's IP",'q',(0,-46))
    T(640,480,"switch: checks the MAC address",u,0.56,'h',30,GREEN)
    for i in range(3): pk(u,0.64+i*0.05,0.8+i*0.05,0.88+i*0.05,(720,330),(1060,330),"to Ravi's IP",'q',(0,-46))
    T(640,540,"forwards out of the port where Ravi is connected",u,0.76,'b',30,ORANGE)
def n38(t,u):
    lap(640,250,u,0.04,550,"Ravi")
    for i,x in enumerate((360,540,720,900)):
        a=0.14+i*0.08; box(x-70,420,x+70,500,WHITE,P(u,a,a+0.06),551+i,r=8); T(x,460,f"data {[2,1,4,3][i]}",u,a+0.05,'h',26)
        arrow((x,415),(640,330) if False else (x+(640-x)*0.4,340),P(u,a+0.06,a+0.12),GRAY,3,560+i)
    T(640,560,"reassembled in the right order: the report opens, complete",u,0.64,'b',34,GREEN); tick(1010,250,P(u,0.76,0.86))
    T(640,150,"(maybe arriving in a different order)",u,0.2,'h',28,GRAY)
    if u>0.84: T(640,615,"another network? the router forwards the packets onward",u,0.86,'h',28,ORANGE)
def n39(t,u):
    lap(150,300,u,0.04,570,"Anita"); lap(550,300,u,0.08,571,"Ravi"); lap(950,300,u,0.12,572,"Dev C"); draw_ic(ic_switch,P(u,0.16,0.24),550,520,573)
    bubble(350,170,"Who has\n192.168.1.11?",WHITE,BLUE,26) if u>0.3 else None
    if u>0.5: bubble(550,170,"Me! MAC ...07",GREEN_P,GREEN,26)
    T(640,100,"ARP",u,0.04,'b',60,PURPLE); T(640,420,"asks the whole local network, then Ravi answers with its MAC address",u,0.6,'h',28,GRAY)
    T(640,600,"ARP: Address Resolution Protocol",u,0.8,'b',32,ORANGE)
# ---------- 8 protocols
def n40(t,u):
    text(640,200,"Protocols",'b',90,INK,P(u,0.04,0.3)); T(640,310,"a set of rules everyone agrees to follow",u,0.3,'h',44,GRAY)
    for i,(s,fc) in enumerate([("IP",BLUE_P),("TCP",GREEN_P),("UDP",ORANGE_P),("HTTP(S)",YEL_P),("DNS",PURPLE_P),("DHCP",BLUE_P)]): chip(70+i*195,420,245+i*195,500,fc,u,0.45+i*0.08,580+i,s,32,'b')
    T(640,580,"like the rules of a language",u,0.88,'h',32,ORANGE)
def n41(t,u):
    text(640,100,"IP: Internet Protocol",'b',54,BLUE,P(u,0.04,0.2)); lap(150,330,u,0.1,590); lap(1130,330,u,0.14,591)
    for i,x in enumerate((380,640,900)): draw_ic(ic_cloud,P(u,0.2+i*0.06,0.28+i*0.06),x,330,592+i,80,36)
    pk(u,0.46,0.8,0.86,(230,330),(1060,330),"packet",'q',(0,-60))
    T(640,470,"addressing and routing",u,0.5,'b',42,INK); T(640,540,"best effort: no guarantee of delivery",u,0.7,'h',32,GRAY)
def n42(t,u):
    text(640,100,"TCP: reliable",'b',54,GREEN,P(u,0.04,0.2)); lap(150,330,u,0.08,600); lap(1130,330,u,0.12,601)
    for i,(s,y) in enumerate([("connect",230),("numbered packets",330),("got it! (ACK)",430)]):
        a=0.2+i*0.16; arrow((260,y),(1020,y),P(u,a,a+0.1),GREEN if i!=2 else BLUE,4,602+i) if i<2 else arrow((1020,y),(260,y),P(u,a,a+0.1),BLUE,4,604); T(640,y-26,s,u,a+0.06,'h',26,INK)
    T(640,540,"resends anything missing",u,0.7,'b',36,ORANGE); T(640,600,"web pages, email, file transfers",u,0.84,'h',30,GRAY)
def n43(t,u):
    text(640,100,"UDP: fast and light",'b',54,ORANGE,P(u,0.04,0.2)); lap(150,330,u,0.08,610); lap(1130,330,u,0.12,611)
    for i in range(4): pk(u,0.2+i*0.1,0.4+i*0.1,0.5+i*0.1,(240,330),(1040,330),"data",'q',(0,-46+ (i%2)*30))
    T(640,470,"no checking, no resending",u,0.5,'b',40,INK)
    for i,s in enumerate(["video calls","online games","live streaming"]): chip(160+i*340,540,440+i*340,610,YEL_P,u,0.7+i*0.08,612+i,s,28,'b')
def n44(t,u):
    box(120,130,520,230,WHITE,P(u,0.04,0.14),620,r=14); T(320,180,"Browser",u,0.1,'b',36); box(760,130,1160,230,GREEN_P,P(u,0.1,0.2),621,r=14); T(960,180,"Web server",u,0.16,'b',36)
    arrow((520,160),(750,160),P(u,0.24,0.34),BLUE,5,622); T(635,125,"GET this page",u,0.3,'m',22,BLUE); arrow((750,205),(520,205),P(u,0.4,0.5),GREEN,5,623); T(635,245,"here it is",u,0.46,'m',22,GREEN)
    chip(120,340,560,430,BLUE_P,u,0.56,624,"HTTP: the web's protocol",30,'b'); chip(640,340,1160,430,GREEN_P,u,0.66,625,"HTTPS: HTTP + encryption",30,'b')
    lock(900,530,P(u,0.76,0.86)); T(640,600,"the padlock in your browser",u,0.84,'h',32,GRAY)
def n45(t,u):
    chip(120,150,500,250,BLUE_P,u,0.04,630,"example.com",36,'m'); arrow((520,200),(660,200),P(u,0.16,0.26),GRAY,5,631)
    box(680,130,980,270,YEL_P,P(u,0.24,0.36),632,r=16); T(830,200,"DNS\nphone book",u,0.34,'b',34); arrow((1000,200),(1100,200),P(u,0.42,0.5),GRAY,5,633)
    box(1090,150,1260,250,GREEN_P,P(u,0.48,0.58),634,r=10); T(1175,200,"93.184\n.216.34",u,0.56,'m',20)
    T(640,400,"you type a name, DNS finds the IP address",u,0.6,'b',38,INK); T(640,480,"full video: How DNS Works",u,0.78,'h',34,ORANGE)
def n46(t,u):
    lap(180,300,u,0.04,640,"Laptop"); draw_ic(ic_router,P(u,0.1,0.2),700,300,641); T(700,370,"router = DHCP server",u,0.2,'h',26,GRAY)
    pk(u,0.24,0.4,0.48,(250,300),(630,300),"I need an\naddress!",'q',(0,-60)); pk(u,0.5,0.66,0.74,(630,300),(250,300),"Use 192.168.1.15",'a',(0,60))
    chip(880,230,1220,330,YEL_P,u,0.7,642,"DHCP: addresses\nhanded out automatically",24,'b'); T(640,500,"no manual setup",u,0.8,'b',40,ORANGE); T(640,570,"full video: IP address explained",u,0.88,'h',32,GRAY)
def n47(t,u):
    rows=[("IP","addresses and delivers",BLUE_P),("TCP","makes it reliable",GREEN_P),("UDP","makes it fast",ORANGE_P),("HTTP / HTTPS","carry the web",YEL_P),("DNS","finds the name",PURPLE_P),("DHCP","gives the address",BLUE_P)]
    for i,(a_,b_,fc) in enumerate(rows): chip(180,100+i*80,480,164+i*80,fc,u,0.04+i*0.13,650+i,a_,30,'b'); T(520,132+i*80,b_,u,0.1+i*0.13,'h',32,INK,'l')
# ---------- 9 wired vs wireless
def n48(t,u):
    text(640,100,"Wired networks",'b',54,BLUE,P(u,0.04,0.18)); lap(180,330,u,0.1,660); draw_ic(ic_switch,P(u,0.14,0.24),640,330,661); draw_ic(ic_rack,P(u,0.18,0.3),1100,330,662,GREEN_P)
    stroke(wob([(260,330),(560,330)],663,1),P(u,0.28,0.4),INK,5); stroke(wob([(720,330),(1030,330)],664,1),P(u,0.34,0.46),INK,5); T(640,290,"Ethernet",u,0.4,'b',32,BLUE)
    for i,s in enumerate(["fast","stable","secure","low delay"]): chip(120+i*270,480,340+i*270,550,GREEN_P,u,0.54+i*0.08,665+i,s,30,'b')
    T(640,610,"servers and office desktops are usually wired",u,0.88,'h',28,GRAY)
def n49(t,u):
    text(640,100,"Wireless networks",'b',54,PURPLE,P(u,0.04,0.18)); draw_ic(ic_ap,P(u,0.1,0.2),640,260,670)
    for i,(x,y,ic) in enumerate([(280,400,ic_laptop),(640,440,ic_phone),(1000,400,ic_laptop)]): draw_ic(ic,P(u,0.2+i*0.06,0.28+i*0.06),x,y,671+i)
    for i,(s,fc,x) in enumerate([("convenient, mobile",GREEN_P,140),("weaker through walls",YEL_P,500),("needs strong encryption",(255,215,210),860)]): chip(x,520,x+280,590,fc,u,0.46+i*0.12,680+i,s,22,'b')
    T(640,640,"easier to eavesdrop on",u,0.86,'h',26,RED) if False else None
def n50(t,u):
    box(120,170,600,400,BLUE_P,P(u,0.04,0.16),690,r=18); T(360,215,"Wired",u,0.14,'b',44); T(360,300,"fixed, important devices\nservers, desktops, printers",u,0.24,'h',28)
    box(680,170,1160,400,PURPLE_P,P(u,0.14,0.26),691,r=18); T(920,215,"Wireless",u,0.24,'b',44); T(920,300,"phones, laptops, visitors",u,0.34,'h',28)
    T(640,500,"Which is better?   Neither.",u,0.5,'b',54,ORANGE); T(640,580,"most networks use both",u,0.74,'h',36,GRAY)
# ---------- 10 security
def n51(t,u):
    text(640,100,"Basic network security",'b',54,RED,P(u,0.04,0.16))
    for i,(s,fc) in enumerate([("Strong, unique passwords",YEL_P),("Update devices and router software",BLUE_P),("Wi-Fi: use WPA2 or WPA3",GREEN_P),("No open Wi-Fi for private data",(255,215,210))]): chip(200,180+i*100,1080,260+i*100,fc,u,0.1+i*0.2,700+i,s,32,'b')
    lock(1150,300,P(u,0.8,0.9)) if False else None
def n52(t,u):
    draw_ic(ic_wall,P(u,0.04,0.16),640,260,710); T(640,330,"FIREWALL",u,0.14,'b',40,RED)
    box(100,380,620,560,WHITE,P(u,0.24,0.34),711,r=14); T(360,405,"rules",u,0.32,'b',28,BLUE)
    for i,(s,c) in enumerate([("allow  ports 80, 443",GREEN),("allow  my office IPs",GREEN),("block  everything else",RED)]): T(130,450+i*40,s,u,0.38+i*0.1,'m',22,c,'l')
    pk(u,0.62,0.74,0.8,(150,200),(540,260),"ok",'a'); pk(u,0.74,0.86,0.92,(150,330),(540,290),"bad",'r'); cross(700,330,P(u,0.9,0.98)) if False else None
    T(960,420,"at the router\nand on each computer",u,0.6,'h',30,GRAY)
def n53(t,u):
    for i,(s,fc) in enumerate([("Firewall",(255,215,210)),("Antivirus",YEL_P),("Updates",BLUE_P),("Careful users",GREEN_P)]):
        y=470-i*85; chip(260+i*30,y,1020-i*30,y+70,fc,u,0.06+i*0.16,720+i,s,34,'b')
    T(640,570,"good security is layers, not one wall",u,0.82,'b',42,ORANGE)
# ---------- 11 demo
def n54(t,u):
    pass
    lap(250,300,u,0.08,730,"PC 1"); lap(1030,300,u,0.14,731,"PC 2"); stroke(wob([(340,310),(940,310)],732,2),P(u,0.3,0.5),INK,6); T(640,270,"Ethernet cable",u,0.5,'b',32,BLUE)
    T(640,420,"or: both on the same switch / Wi-Fi",u,0.64,'h',32,GRAY); T(640,520,"2 computers + 1 cable = a LAN",u,0.78,'b',40,ORANGE)
def n55(t,u):
    lap(250,230,u,0.04,740,"PC 1"); lap(1030,230,u,0.08,741,"PC 2")
    box(110,330,400,420,WHITE,P(u,0.14,0.24),742,r=12); T(255,375,"192.168.1.10",u,0.22,'m',30,BLUE)
    box(880,330,1170,420,WHITE,P(u,0.24,0.34),743,r=12); T(1025,375,"192.168.1.11",u,0.32,'m',30,BLUE)
    chip(380,470,900,540,YEL_P,u,0.5,744,"subnet mask  255.255.255.0",32,'m'); T(640,330,"same network",u,0.42,'b',34,GREEN)
    T(640,610,"on a normal network DHCP does this for you",u,0.8,'h',30,GRAY)
def n56(t,u): tn(t,u,[("C:\\> ping 192.168.1.11",GREEN_T),("",WHITE),("Pinging 192.168.1.11 with 32 bytes of data:",WHITE)],(160,130,1120,420),0.1,0.2); T(640,500,"ping = a small test message, uses ICMP",u,0.6,'b',38,ORANGE); T(640,570,"it waits for a reply",u,0.78,'h',32,GRAY)
def n57(t,u): tn(t,u,[("C:\\> ping 192.168.1.11",GREEN_T),("Reply from 192.168.1.11: bytes=32 time=2ms",WHITE),("Reply from 192.168.1.11: bytes=32 time=1ms",WHITE),("Reply from 192.168.1.11: bytes=32 time=1ms",WHITE),("Reply from 192.168.1.11: bytes=32 time=2ms",WHITE)],(130,110,1150,400),0.1,0.14); T(640,480,"a few milliseconds on a LAN is normal",u,0.62,'b',36,GREEN); T(640,550,"replies = the computers can reach each other",u,0.78,'h',32,INK); tick(1090,470,P(u,0.8,0.9)) if False else None
def n58(t,u):
    tn(t,u,[("C:\\> ping 192.168.1.11",GREEN_T),("Request timed out.",(255,120,120)),("Request timed out.",(255,120,120))],(130,110,1150,300),0.1,0.2)
    for i,s in enumerate(["Check the cable or Wi-Fi","Both addresses in the same network?","Is a firewall blocking ping?"]): chip(220,350+i*70,1060,410+i*70,[YEL_P,BLUE_P,(255,215,210)][i],u,0.44+i*0.14,750+i,f"{i+1}.  {s}",30,'b')
# ---------- 12 summary
def n59(t,u):
    pass
    lap(130,300,u,0.04,760,"Anita"); draw_ic(ic_switch,P(u,0.06,0.14),520,300,761); draw_ic(ic_wall,P(u,0.1,0.18),840,300,762); lap(1150,300,u,0.12,763,"Ravi") if False else lap(1150,300,u,0.12,763,"Ravi")
    for i,s in enumerate(["split into packets","add IP + MAC addresses","switch delivers","protocols: IP + TCP","firewall guards the edge"]): T(640,440+i*0,"",u,0.1,'h',2)
    steps=["1  split into packets","2  add IP and MAC addresses","3  switch delivers to Ravi","4  IP + TCP rules, wired or Wi-Fi","5  firewall guards the edge"]
    for i,s in enumerate(steps): T(300 if i<3 else 850,450+(i%3)*50 if i<3 else 450+((i-3)%3)*50,s,u,0.2+i*0.14,'b',26,[BLUE,GREEN,ORANGE,PURPLE,RED][i])
    pk(u,0.3,0.55,0.62,(210,300),(450,300),"packets",'q',(0,-46)); pk(u,0.6,0.84,0.9,(590,300),(1070,300),"packets",'q',(0,-46))
def n60(t,u):
    box(60,200,520,520,(255,253,246),P(u,0.04,0.16),770,r=24); T(290,235,"our office = a LAN",u,0.14,'b',30,GREEN)
    draw_ic(ic_switch,P(u,0.18,0.28),290,380,771); lap(150,320,u,0.2,772); lap(430,320,u,0.24,773) if False else None
    draw_ic(ic_router,P(u,0.3,0.4),640,360,774); stroke(wob([(370,380),(570,370)],775,0.8),P(u,0.34,0.44),GRAY,3)
    draw_ic(ic_cloud,P(u,0.44,0.56),960,300,776,200,90); text(960,300,"The Internet\nnetwork of networks",'b',28,INK,P(u,0.54,0.64)); stroke(wob([(710,360),(840,320)],777,0.8),P(u,0.5,0.6),GRAY,3)
    chip(780,430,1000,490,YEL_P,u,0.66,778,"DNS finds names",24,'b'); chip(1020,430,1250,490,BLUE_P,u,0.74,779,"routers pass packets on",22,'b')
    T(640,590,"packet after packet, network after network, until it arrives",u,0.86,'h',28,ORANGE)
def n61(t,u):
    box(110,120,590,260,BLUE_P,P(u,0.06,0.18),780,r=20); T(350,190,"IP Addresses\nExplained",u,0.16,'b',32); draw_ic(ic_box,P(u,0.06,0.18),0,0,0,0,0,WHITE) if False else None
    arrow((600,190),(680,190),P(u,0.24,0.32),GRAY,5,781)
    box(690,120,1170,260,GREEN_P,P(u,0.3,0.42),782,r=20); T(930,190,"How DNS Works",u,0.4,'b',32)
    box(500,310,780,420,RED,P(u,0.46,0.56),783,r=28)
    if u>0.56: CTX.d.polygon([(610*S,335*S),(610*S,395*S),(670*S,365*S)],fill=WHITE)
    T(640,490,"Both are on my channel",u,0.6,'b',44,INK); T(640,560,"Follow for more tech basics. See you there!",u,0.76,'b',38,ORANGE)
SC={f"n{i:02d}":globals()[f"n{i:02d}"] for i in range(1,62)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"n{i:02d}"]=s
_h(4,6,"What is a network?"); _h(7,9,"Why we need networks"); _h(10,15,"Types of networks"); _h(16,23,"Network devices"); _h(24,29,"Topologies")
_h(30,39,"How data finds its way"); _h(40,47,"Protocols"); _h(48,50,"Wired vs wireless"); _h(51,53,"Security"); _h(54,58,"Demo: ping"); _h(59,61,"Putting it together")
