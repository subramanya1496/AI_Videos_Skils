from icons_n import *
TCPC=GREEN; UDPC=ORANGE
def play(cx,cy,p):
    if p<=0: return
    b=rrect_pts(cx-110,cy-75,cx+110,cy+75,34); fill(b,RED,(0,0)); stroke(wob(b,901,1.2,closed=True),p,INK,5)
    if p>=1: fill([(cx-28,cy-42),(cx-28,cy+42),(cx+44,cy)],WHITE,(0,0))
def bigic(fn,p,cx,cy,k,sd,*extra):
    if p<=0: return
    fills,st=fn(0,0,sd,*extra)
    Tt=lambda pts:[(cx+x*k,cy+y*k) for x,y in pts]
    if p>0.55:
        for pts,c in fills: fill(Tt(pts),c)
    strokes_draw([(Tt(pts),c,w*min(k,1.8)) for pts,c,w in st],p)
def ttl(x,y,s,u,a,size=64,col=INK): text(x,y,s,'b',size,col,P(u,a,a+0.12))
def seq(u,steps,y0=170,gap=95,xa=260,xr=1020,show=None):
    """sequence diagram: steps=[(dir,label,color,start_frac)] dir 1 = Anita->Ravi, -1 = Ravi->Anita"""
    lap(xa,y0-80,1,0,0,"Anita"); lap(xr,y0-80,1,0,1,"Ravi")
    stroke(wob([(xa,y0+20),(xa,y0+gap*len(steps)+10)],2,1),1,GRAY,3); stroke(wob([(xr,y0+20),(xr,y0+gap*len(steps)+10)],3,1),1,GRAY,3)
    for i,(d,lab,col,a) in enumerate(steps):
        y=y0+gap*(i+0.5); p=P(u,a,a+0.1)
        if p>0:
            A=(xa+10,y-25) if d>0 else (xr-10,y-25); B=(xr-10,y+25) if d>0 else (xa+10,y+25)
            arrow(A,B,p,col,5,10+i)
            text(640,y-34,lab,'m',24,INK,P(u,a+0.05,a+0.15))
def table(u,rows,x0=90,y0=130,w=1100,rh=62,a0=0.05,step=0.1,hdr=True):
    if hdr:
        chip(x0+300,y0-56,x0+680,y0-4,GREEN_P,u,0.0,20,"TCP",34,'b',GREEN); chip(x0+720,y0-56,x0+1100,y0-4,ORANGE_P,u,0.03,21,"UDP",34,'b',ORANGE)
    for i,(k,a,b) in enumerate(rows):
        y=y0+i*rh; f=a0+i*step
        T(x0+130,y+rh/2,k,u,f,'b',28,INK,'c'); T(x0+490,y+rh/2,a,u,f+0.02,'h',26,INK); T(x0+910,y+rh/2,b,u,f+0.04,'h',26,INK)
        stroke(wob([(x0,y+rh),(x0+w,y+rh)],30+i,0.8),P(u,f,f+0.06),(200,195,180),2)
def hdrbar(u,fields,x0,y0,w,h,a0,col,sd):
    tot=sum(f[1] for f in fields); x=x0
    for i,(n,wt,fc) in enumerate(fields):
        ww=w*wt/tot; chip(x,y0,x+ww-4,y0+h,fc,u,a0+i*0.08,sd+i,n,22,'h'); x+=ww
def checklist(u,items,x=200,y0=150,rh=72,a0=0.05,step=0.12,fc=GREEN_P,size=32):
    for i,s in enumerate(items):
        f=a0+i*step; chip(x,y0+i*rh,1080,y0+i*rh+58,fc if not isinstance(fc,list) else fc[i%len(fc)],u,f,40+i,s,size,'b'); tick(x-30,y0+i*rh+29,P(u,f+0.07,f+0.14),i)
def bar(u,x0,y0,x1,y1,a,b,fc,sd,txt=None):
    box(x0,y0,x0+(x1-x0)*P(u,a,b),y1,fc,1 if u>a else 0,sd,txt,24,'h',r=6) if u>a else None
# ===== intro
def t01(t,u):
    text(640,110,"TCP  vs  UDP",'b',120,INK,P(t,0.2,1.6))
    lap(170,370,u,0.1,100,"Anita"); lap(1110,370,u,0.14,101,"Ravi")
    arrow((270,330),(1010,330),P(u,0.3,0.5),GREEN,6,102); T(640,290,"careful and reliable",u,0.45,'b',34,GREEN)
    arrow((270,420),(1010,420),P(u,0.55,0.7),ORANGE,6,103); T(640,465,"fast and carefree",u,0.65,'b',34,ORANGE)
    T(640,560,"when is each one used?",u,0.8,'b',46,BLUE)
def t02(t,u):
    items=[("Computer\nNetworks",BLUE_P),("IP\nAddresses",GREEN_P),("How DNS\nWorks",YEL_P),("TCP vs UDP\n(you are here)",ORANGE_P)]
    for i,(s,fc) in enumerate(items):
        x=70+i*300; box(x,200,x+250,370,fc,P(u,0.05+i*0.15,0.15+i*0.15),110+i,s,30,'b',P(u,0.12+i*0.15,0.22+i*0.15),r=18)
        if i<3: arrow((x+255,285),(x+295,285),P(u,0.2+i*0.15,0.28+i*0.15),GRAY,4,120+i)
    T(640,500,"each video builds on the last",u,0.72,'b',40,ORANGE); T(640,570,"watch the first three if you can",u,0.84,'h',32,GRAY)
def t03(t,u):
    for i,(s,fc) in enumerate([("1. The problem TCP and UDP solve",BLUE_P),("2. Ports",GREEN_P),("3. TCP in detail",YEL_P),("4. UDP in detail",ORANGE_P),("5. Compare + real examples",PURPLE_P),("6. A demo you can try",BLUE_P)]):
        chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,130+i,s,32,'b')
# ===== the problem
def t04(t,u):
    lap(150,300,u,0.04,140,"Sender"); lap(1130,300,u,0.08,141,"Receiver")
    draw_ic(ic_cloud,P(u,0.12,0.22),640,300,142,190,80); text(640,300,"IP network",'b',34,INK,P(u,0.2,0.3))
    for i in range(3): pk(u,0.32+i*0.12,0.5+i*0.12,0.6+i*0.12,(230,300),(1050,300),"packet",'q',(0,-80+i*20))
    T(640,470,"best effort",u,0.6,'b',60,ORANGE); T(640,540,"tries its hardest, promises nothing",u,0.74,'h',36,GRAY)
def t05(t,u):
    for i,(s,fc) in enumerate([("LOST",(255,215,210)),("DUPLICATED",YEL_P),("OUT OF ORDER",BLUE_P)]):
        x=70+i*400; box(x,120,x+360,560,fc,P(u,0.05+i*0.25,0.15+i*0.25),150+i,None,36,'b',None,r=20); T(x+180,175,s,u,0.12+i*0.25,'b',40,INK)
    for k in range(2): pkb=P(u,0.18,0.3); box(120+k*100,300,200+k*100,360,WHITE,pkb,160+k,str(k+1),30,'b',r=8)
    cross(270+0,330,P(u,0.3,0.4)) if False else cross(300,330,P(u,0.3,0.4))
    for k in range(2): box(520+k*100,300,600+k*100,360,WHITE,P(u,0.43,0.55),165+k,"3",30,'b',r=8)
    for k,n in enumerate(["3","1","2"]): box(920+k*80-30,300,990+k*80-30,360,WHITE,P(u,0.68,0.8),170+k,n,30,'b',r=8)
def t06(t,u):
    for i in range(10):
        x=60+i*115; bad=(i==3); box(x,200,x+95,280,(255,215,210) if bad else WHITE,P(u,0.04+i*0.03,0.1+i*0.03),180+i,str(i+1),34,'b',r=8)
    cross(60+3*115+47,240,P(u,0.4,0.5)); T(640,380,"packet 4 lost = broken file",u,0.45,'b',44,RED)
    for i,n in enumerate([1,2,7,4,5,6,3,8,9,10]):
        x=60+i*115; box(x,470,x+95,540,YEL_P if n in(7,3) else WHITE,P(u,0.6+i*0.015,0.66+i*0.015),190+i,str(n),30,'b',r=8)
    T(640,600,"scrambled pages",u,0.8,'b',38,ORANGE)
def t07(t,u):
    for i,(s,fc) in enumerate([("Application  (browser, chat, game)",BLUE_P),("Transport  (TCP / UDP)",YEL_P),("Internet  (IP)",GREEN_P),("Link  (Wi-Fi / Ethernet)",PURPLE_P)]):
        chip(170,130+i*100,820,210+i*100,fc,u,0.05+i*0.1,200+i,s,30,'b')
    box(870,230,1180,290,GREEN_P,P(u,0.5,0.6),210,"TCP = reliable",32,'b',P(u,0.56,0.66),r=10); box(870,310,1180,370,ORANGE_P,P(u,0.62,0.72),211,"UDP = fast",32,'b',P(u,0.68,0.78),r=10)
    T(640,600,"transport carries data between two applications",u,0.8,'b',34,BLUE)
# ===== ports
def t08(t,u):
    lap(250,300,u,0.04,220,"Computer"); chip(100,400,400,460,YEL_P,u,0.14,221,"IP: 203.0.113.7",28,'m')
    for i,(s,fc) in enumerate([("browser",BLUE_P),("chat",GREEN_P),("game",ORANGE_P)]): chip(560,150+i*110,800,215+i*110,fc,u,0.24+i*0.1,222+i,s,30,'b')
    T(1000,300,"?",u,0.62,'b',160,ORANGE); T(640,600,"which app does this packet belong to?",u,0.7,'b',40,INK)
def t09(t,u):
    draw_ic(ic_box,P(u,0.04,0.14),260,110,640,560,230,(255,253,246),18)
    for r in range(4):
        for c in range(3):
            a=0.12+(r*3+c)*0.03; n=[80,443,22,53,25,110,21,23,3389,8080,3306,5432][r*3+c]; box(290+c*115,140+r*100,380+c*115,220+r*100,WHITE,P(u,a,a+0.06),231+r*3+c,str(n),26,'m',r=6)
    T(450,590,"building = IP address",u,0.52,'b',34,BLUE); T(960,300,"each window =\na port number",u,0.66,'b',40,ORANGE); T(960,420,"apartment number",u,0.78,'h',34,GRAY)
def t10(t,u):
    for i,(n,s,fc) in enumerate([("80","web (HTTP)",BLUE_P),("443","secure web (HTTPS)",GREEN_P),("22","secure shell (SSH)",YEL_P),("53","DNS",ORANGE_P)]):
        x=90+i*270; box(x,150,x+240,360,fc,P(u,0.06+i*0.15,0.16+i*0.15),240+i,n,90,'b',P(u,0.12+i*0.15,0.22+i*0.15),r=20); T(x+120,400,s,u,0.18+i*0.15,'h',28,INK)
    stroke(wob([(90,520),(1190,520)],250,1),P(u,0.7,0.85),INK,6); T(90,560,"0",u,0.82,'b',30,INK,'l'); T(1190,560,"65535",u,0.82,'b',30,INK,'r'); T(640,480,"ports: 0 to 65535",u,0.72,'b',40,ORANGE)
def t11(t,u):
    box(90,200,500,340,BLUE_P,P(u,0.05,0.15),260,"Anita's browser",34,'b',P(u,0.1,0.2),r=18); T(295,380,"192.168.1.10 : 50000",u,0.2,'m',26,INK)
    box(780,200,1190,340,GREEN_P,P(u,0.1,0.2),261,"Web server",34,'b',P(u,0.16,0.26),r=18); T(985,380,"203.0.113.7 : 443",u,0.26,'m',26,INK)
    arrow((510,270),(770,270),P(u,0.4,0.55),GRAY,5,262); T(640,235,"connection",u,0.5,'h',28,GRAY)
    T(640,500,"IP + port = socket",u,0.6,'b',60,ORANGE); T(640,580,"a connection = two sockets",u,0.78,'h',36,GRAY)
# ===== TCP
def t12(t,u):
    text(640,128,"TCP = Transmission Control Protocol",'b',48,GREEN,P(u,0.04,0.2))
    draw_ic(ic_phone,P(u,0.1,0.2),250,330,270); draw_ic(ic_phone,P(u,0.14,0.24),1030,330,271)
    bubble(400,230,"Hello?",WHITE,BLUE,34) if u>0.3 else None; bubble(880,270,"Hi!",GREEN_P,GREEN,34) if u>0.42 else None
    bubble(420,380,"Can you hear me?",WHITE,BLUE,30) if u>0.54 else None; bubble(860,420,"Yes, loud and clear",GREEN_P,GREEN,30) if u>0.66 else None
    T(640,570,"first confirm, then talk",u,0.78,'b',44,ORANGE)
def t13(t,u):
    for i,(s,fc) in enumerate([("1. Set up",BLUE_P),("2. Transfer data",GREEN_P),("3. Close politely",YEL_P)]):
        x=70+i*410; box(x,200,x+370,380,fc,P(u,0.06+i*0.2,0.16+i*0.2),280+i,s,38,'b',P(u,0.12+i*0.2,0.22+i*0.2),r=20)
        if i<2: arrow((x+375,290),(x+405,290),P(u,0.2+i*0.2,0.28+i*0.2),GRAY,5,290+i)
    T(640,520,"connection-oriented: nothing is sent blindly",u,0.7,'b',40,GREEN); T(640,590,"default choice when data must arrive perfectly",u,0.84,'h',32,GRAY)
def t14(t,u):
    text(640,128,"Three-way handshake",'b',60,GREEN,P(u,0.04,0.2))
    lap(260,260,u,0.1,300,"Anita"); lap(1020,260,u,0.14,301,"Ravi")
    for i,(s,fc,x) in enumerate([("SYN",BLUE_P,330),("SYN-ACK",YEL_P,560),("ACK",GREEN_P,790)]): chip(x-20,430,x+170,500,fc,u,0.3+i*0.15,302+i,s,32,'m')
    T(640,580,"asked in every networking interview",u,0.78,'b',36,ORANGE)
def hs(u,n,a=(0.04,0.3,0.56)):
    seq(u,[(1,"SYN   seq=1000",BLUE,a[0]),(-1,"SYN, ACK   seq=5000  ack=1001",GREEN,a[1]),(1,"ACK   ack=5001",ORANGE,a[2])][:n],y0=240,gap=100)
def t15(t,u): hs(u,1,(0.15,9,9)); T(640,560,"\"hello Ravi, I'd like to start. My first number is 1000\"",u,0.55,'h',30,GRAY); T(640,600,"SYN = synchronize",u,0.35,'b',36,BLUE)
def t16(t,u): hs(u,2,(0.0,0.15,9)); T(640,590,"\"got it! Mine is 5000. I expect your byte 1001 next\"",u,0.55,'h',30,GRAY)
def t17(t,u): hs(u,3,(0.0,0.0,0.15)); box(340,575,940,640,GREEN_P,P(u,0.55,0.65),320,"Connection open!",38,'b',P(u,0.6,0.7),r=14); tick(980,607,P(u,0.7,0.8))
def t18(t,u):
    lap(150,260,u,0.04,330,"Anita"); draw_ic(ic_laptop,P(u,0.08,0.16),1130,260,331); T(1130,330,"(switched off)",u,0.14,'h',26,GRAY)
    pk(u,0.2,0.4,0.5,(230,240),(1050,240),"SYN",'q'); cross(1050,240,P(u,0.5,0.6)); T(640,350,"found out after a few tiny packets",u,0.55,'b',36,GREEN)
    box(100,430,640,520,(255,215,210),P(u,0.68,0.76),332,"send the whole file into nowhere",30,'b',P(u,0.72,0.82),r=12); cross(670,475,P(u,0.8,0.9)); T(640,590,"the handshake avoids wasted effort",u,0.82,'b',36,ORANGE)
def t19(t,u):
    text(640,128,"Every byte is numbered",'b',54,GREEN,P(u,0.04,0.16))
    for i in range(10): box(110+i*105,220,200+i*105,290,BLUE_P if i<5 else WHITE,P(u,0.12+i*0.03,0.18+i*0.03),340+i,"",24,'m',r=6); T(155+i*105,255,str(1001+i*50) if False else str(1001+i*100)[0:4],u,0.16+i*0.03,'m',22)
    box(110,330,110+5*105-10,400,GREEN_P,P(u,0.5,0.6),350,"chunk: starts at 1001, 500 bytes",28,'b',P(u,0.56,0.66),r=10); T(640,520,"sequence numbers: a label on every byte",u,0.74,'b',38,ORANGE)
def t20(t,u):
    seq(u,[(1,"data: bytes 1001-1500",BLUE,0.05),(-1,"ACK 1501",GREEN,0.35)],y0=240,gap=120)
    T(640,520,"\"I have everything up to 1500. Send 1501 next\"",u,0.6,'h',30,GRAY); T(640,590,"a running receipt for the data",u,0.76,'b',38,ORANGE)
def t21(t,u):
    lap(150,300,u,0.04,360,"Anita"); lap(1130,300,u,0.08,361,"Ravi")
    pk(u,0.12,0.3,0.36,(230,300),(1050,300),"chunk",'q'); cross(700,300,P(u,0.3,0.4))
    draw_ic(ic_clock,P(u,0.4,0.5),400,470,362); T(400,540,"timer runs out",u,0.48,'h',28,GRAY)
    arrow((470,470),(1000,470),P(u,0.6,0.75),ORANGE,6,363); T(740,435,"retransmit",u,0.7,'b',34,ORANGE); T(640,610,"Ravi never even knows",u,0.82,'b',40,GREEN)
def t22(t,u):
    for i,n in enumerate([3,1,2]): box(330+i*190,150,470+i*190,230,WHITE,P(u,0.05+i*0.06,0.12+i*0.06),370+i,str(n),44,'b',r=10)
    T(640,290,"arrives out of order",u,0.3,'h',34,GRAY); arrow((640,320),(640,400),P(u,0.42,0.52),GREEN,6,380)
    for i,n in enumerate([1,2,3]): box(330+i*190,430,470+i*190,510,GREEN_P,P(u,0.55+i*0.06,0.62+i*0.06),381+i,str(n),44,'b',r=10)
    T(640,590,"the app sees a clean, perfect stream",u,0.8,'b',40,GREEN)
def t23(t,u):
    lap(180,300,u,0.04,390,"Anita"); lap(780,300,u,0.08,391,"Ravi")
    arrow((260,300),(690,300),P(u,0.15,0.3),BLUE,5,392); T(475,265,"data",u,0.3,'h',28,BLUE)
    box(950,150,1130,450,WHITE,P(u,0.3,0.4),393,r=10); fh=int(240*(0.55)); box(955,445-fh,1125,445,BLUE_P,P(u,0.4,0.55),394,r=6)
    T(1040,500,"Ravi's buffer",u,0.5,'h',28,INK); T(640,590,"receive window = free space left",u,0.65,'b',40,ORANGE)
def t24(t,u):
    box(500,130,700,430,WHITE,P(u,0.04,0.12),400,r=10); box(505,135,695,425,(255,215,210),P(u,0.12,0.3),401,r=6); T(600,280,"FULL",u,0.26,'b',50,RED)
    T(600,480,"window = 0",u,0.32,'b',44,RED); lap(180,300,u,0.2,402,"Anita"); T(180,215,"STOP, wait",u,0.4,'b',32,RED)
    box(880,200,1160,430,WHITE,P(u,0.55,0.62),403,r=10); box(885,380,1155,425,GREEN_P,P(u,0.62,0.7),404,r=6); T(1020,300,"window opens",u,0.68,'b',34,GREEN); T(640,590,"like a conveyor belt that slows when the box is full",u,0.78,'h',30,GRAY)
def t25(t,u):
    text(640,128,"Congestion control",'b',54,TCPC,P(u,0.04,0.16))
    stroke(wob([(100,300),(1180,300)],410,1),P(u,0.1,0.2),INK,5); stroke(wob([(100,400),(1180,400)],411,1),P(u,0.1,0.2),INK,5)
    for i in range(7): x=140+i*150 if u<0.5 else 140+i*80; box(x,325,x+60,375,YEL_P,P(u,0.2,0.28),412+i,r=6)
    T(640,200,"network getting crowded...",u,0.35,'h',32,GRAY); T(640,500,"packets lost = slow down",u,0.5,'b',44,RED); T(640,570,"looks healthy = speed up carefully",u,0.7,'b',38,GREEN)
def t26(t,u):
    stroke(wob([(140,130),(140,520),(1150,520)],420,1),P(u,0.04,0.14),INK,5); T(100,130,"speed",u,0.1,'h',26,INK,'l'); T(1150,555,"time",u,0.1,'h',26,INK,'r')
    pts=[(140,500),(300,320),(300,420),(460,230),(460,380),(620,200),(620,350),(780,190),(780,330),(940,180),(940,300),(1100,170)]
    stroke(wob(pts,421,2),P(u,0.15,0.85),TCPC,6)
    for x in (300,460,620,780,940): T(x,570,"loss",u,0.5,'h',22,RED)
    T(640,100,"grow fast, cut on loss, grow again",u,0.2,'b',40,ORANGE)
def t27(t,u):
    seq(u,[(1,"FIN   (I am done sending)",BLUE,0.05),(-1,"ACK",GREEN,0.22),(-1,"FIN   (me too)",BLUE,0.4),(1,"ACK",GREEN,0.58)],y0=250,gap=82)
    T(640,620,"four short packets, closed cleanly",u,0.76,'b',38,ORANGE)
def t28(t,u):
    text(640,128,"TCP header: at least 20 bytes",'b',50,TCPC,P(u,0.04,0.16))
    hdrbar(u,[("Source\nport",2,BLUE_P),("Dest\nport",2,BLUE_P),("Sequence\nnumber",4,GREEN_P),("ACK\nnumber",4,GREEN_P)],60,180,1160,110,0.1,GREEN,430)
    hdrbar(u,[("Flags",2,YEL_P),("Window",2,YEL_P),("Checksum",2,PURPLE_P),("Options",3,(235,235,235))],60,320,1160,110,0.5,GREEN,440)
    T(640,520,"+ the handshake + the acknowledgements",u,0.78,'b',36,ORANGE); T(640,580,"dependable, but not free",u,0.88,'h',32,GRAY)
def t29(t,u): checklist(u,["connection-oriented, three-way handshake","every byte numbered, acknowledged","lost data is retransmitted","data delivered in order","flow control + congestion control"],y0=130,rh=84,step=0.14)
# ===== UDP
def t30(t,u):
    text(640,128,"UDP = User Datagram Protocol",'b',48,UDPC,P(u,0.04,0.2))
    bigic(ic_envelope,P(u,0.1,0.25),300,330,0.6,450); bigic(ic_envelope,P(u,0.2,0.35),480,260,0.5,451); bigic(ic_envelope,P(u,0.3,0.45),640,350,0.5,452)
    draw_ic(ic_box,P(u,0.4,0.55),850,260,1110,470,453,(255,215,210),16); T(980,365,"mailbox",u,0.5,'b',40,INK)
    T(640,570,"write the address, drop it in, walk away",u,0.7,'b',38,ORANGE)
def t31(t,u):
    lap(150,300,u,0.04,460,"Anita"); lap(1130,300,u,0.08,461,"Ravi")
    for i in range(3): pk(u,0.18+i*0.12,0.38+i*0.12,0.48+i*0.12,(230,300),(1050,300),"datagram",'a' if False else 'r',(0,-70+i*50))
    chip(380,470,900,540,YEL_P,u,0.6,462,"no handshake: connectionless",32,'b'); cross(950,505,P(u,0.7,0.8))
    T(640,600,"each datagram stands alone",u,0.8,'h',32,GRAY)
def t32(t,u):
    text(640,128,"UDP header: only 8 bytes",'b',50,UDPC,P(u,0.04,0.16))
    hdrbar(u,[("Source port",1,BLUE_P),("Dest port",1,BLUE_P),("Length",1,YEL_P),("Checksum",1,PURPLE_P)],340,200,600,100,0.1,ORANGE,470)
    hdrbar(u,[("TCP: 20 bytes or more",1,GREEN_P)],60,380,1160,90,0.5,GREEN,480); box(60,500,60+1160*0.4,560,ORANGE_P,P(u,0.62,0.72),481,"UDP: 8",30,'b',P(u,0.68,0.78),r=8)
    T(640,610,"small header, no bookkeeping = light and quick",u,0.8,'b',34,ORANGE)
def t33(t,u):
    for i,s in enumerate(["no resend of lost datagrams","no fixing of the order","no flow control","no congestion control"]):
        chip(280,110+i*100,1000,180+i*100,(255,235,230),u,0.06+i*0.14,490+i,s,34,'b'); cross(240,145+i*100,P(u,0.12+i*0.14,0.2+i*0.14))
    T(640,560,"raw packets: the rest is up to the app",u,0.8,'b',38,ORANGE)
def t34(t,u):
    lap(200,250,u,0.04,500,"Anita"); lap(1080,250,u,0.08,501,"Ravi")
    stroke(wob([(300,250),(400,250),(430,210),(450,290),(480,250),(980,250)],502,1),P(u,0.15,0.4),BLUE,5); T(640,330,"tiny audio glitch",u,0.36,'b',36,GREEN)
    box(200,420,1080,520,(255,215,210),P(u,0.5,0.6),503,"wait for a resend?  everyone pauses",34,'b',P(u,0.56,0.66),r=14); T(640,590,"sometimes late is worse than lost",u,0.76,'b',42,ORANGE)
def t35(t,u):
    for i in range(5): x=150+i*200; box(x,300,x+90,390,(235,235,235) if i<4 else GREEN_P,P(u,0.06+i*0.1,0.14+i*0.1),510+i,"old" if i<4 else "NOW",30,'b',r=10)
    T(640,160,"your character's position",u,0.05,'b',40,INK); T(640,470,"the game wants the newest update",u,0.6,'b',40,GREEN); T(640,545,"old data is simply forgotten",u,0.74,'h',34,GRAY)
def t36(t,u):
    chip(100,150,520,230,BLUE_P,u,0.06,520,"DNS question: tiny",34,'b'); chip(760,150,1180,230,GREEN_P,u,0.14,521,"DNS answer: tiny",34,'b')
    box(100,330,620,450,(255,215,210),P(u,0.3,0.4),522,"hire a moving truck",34,'b',P(u,0.36,0.46),r=14); T(870,390,"to deliver a postcard?",u,0.46,'h',34,INK); cross(670,390,P(u,0.5,0.6))
    T(640,540,"DNS normally uses UDP, port 53",u,0.64,'b',46,ORANGE); T(640,605,"(it switches to TCP for large answers)",u,0.82,'h',28,GRAY)
def t37(t,u):
    lap(200,330,u,0.04,530,"Sender")
    for i,(x,y) in enumerate([(700,190),(900,280),(1050,380),(900,480),(700,570)]): lap(x,y,u,0.2+i*0.07,531+i); stroke(wob([(290,330),(x-70,y)],540+i,1),P(u,0.4+i*0.05,0.5+i*0.05),UDPC,4)
    T(400,520,"broadcast / multicast",u,0.7,'b',42,ORANGE); T(400,590,"TCP is always exactly one to one",u,0.82,'h',30,GRAY)
# ===== comparison
def t38(t,u): table(u,[("Connection","sets one up first","none"),("Reliability","guaranteed delivery","no guarantee"),("Ordering","kept in order","can be scrambled")],y0=170,rh=100,a0=0.1,step=0.2)
def t39(t,u): table(u,[("Speed","slower","faster, lower delay"),("Header","20+ bytes","8 bytes"),("Control","flow + congestion","none"),("Data unit","byte stream","separate datagrams")],y0=150,rh=100,a0=0.08,step=0.2)
def t40(t,u):
    box(80,120,610,520,GREEN_P,P(u,0.05,0.15),550,r=22); T(345,170,"TCP",u,0.12,'b',60,GREEN); T(345,280,"registered courier",u,0.2,'b',36,INK); T(345,340,"signature, tracking,\nresend if lost",u,0.3,'h',30,GRAY)
    box(670,120,1200,520,ORANGE_P,P(u,0.4,0.5),551,r=22); T(935,170,"UDP",u,0.47,'b',60,ORANGE); T(935,280,"flyers in every letter box",u,0.55,'b',36,INK); T(935,340,"cheap and fast,\nnever know who read it",u,0.65,'h',30,GRAY)
def t41(t,u):
    box(120,180,520,300,GREEN_P,P(u,0.05,0.15),560,"TCP",60,'b',P(u,0.1,0.2),r=20); box(760,180,1160,300,ORANGE_P,P(u,0.1,0.2),561,"UDP",60,'b',P(u,0.15,0.25),r=20)
    T(640,240,"≠",u,0.3,'b',80,RED); T(640,430,"Which is better?",u,0.45,'b',54,INK); T(640,520,"it depends on the job",u,0.7,'b',60,ORANGE)
# ===== real world
def t42(t,u):
    text(640,128,"TCP: every byte matters",'b',54,TCPC,P(u,0.04,0.16))
    for i,(s,fc) in enumerate([("Web: HTTP / HTTPS",BLUE_P),("Email",YEL_P),("File transfer",PURPLE_P),("Secure shell (SSH)",GREEN_P)]): chip(260,185+i*100,1020,260+i*100,fc,u,0.1+i*0.16,570+i,s,36,'b')
def t43(t,u):
    text(640,128,"UDP: speed and freshness",'b',54,UDPC,P(u,0.04,0.16))
    for i,(s,fc) in enumerate([("DNS lookups",YEL_P),("Video + voice calls",BLUE_P),("Online games",GREEN_P),("Live streaming",PURPLE_P),("DHCP",ORANGE_P)]): chip(260,170+i*85,1020,238+i*85,fc,u,0.08+i*0.14,580+i,s,34,'b')
def t44(t,u):
    for cx,col,lab,sd in [(500,GREEN,"TCP",590),(780,ORANGE,"UDP",591)]:
        pts=ell_pts(cx,330,190,190,40); stroke(wob(pts,sd,2,closed=True),P(u,0.05,0.2),col,7); text(cx+(-100 if col==GREEN else 100),330,lab,'b',54,col,P(u,0.15,0.25))
    T(640,300,"DNS",u,0.35,'b',40,PURPLE); 
    T(640,590,"many apps use both: login on TCP, live video on UDP",u,0.7,'b',34,INK)
def t45(t,u):
    for i,(s,fc) in enumerate([("HTTP/3",BLUE_P),("QUIC  (reliability, order, encryption)",GREEN_P),("UDP",ORANGE_P),("IP",YEL_P)]): chip(260,140+i*105,1020,225+i*105,fc,u,0.08+i*0.16,600+i,s,34,'b')
    T(640,600,"UDP is a foundation for smarter protocols",u,0.8,'b',38,ORANGE)
def t46(t,u):
    lap(120,250,u,0.04,610,"Anita"); draw_ic(ic_cloud,P(u,0.1,0.2),520,200,611,120,50); text(520,200,"DNS",'b',30,INK,P(u,0.18,0.26)); draw_ic(ic_rack,P(u,0.14,0.24),1100,260,612,GREEN_P); T(1100,340,"web server",u,0.22,'h',24,GRAY)
    arrow((200,230),(400,210),P(u,0.3,0.4),ORANGE,5,613); T(300,170,"UDP, port 53",u,0.36,'b',28,ORANGE)
    arrow((200,300),(1000,300),P(u,0.5,0.62),GREEN,5,614); T(600,340,"TCP handshake, port 443",u,0.58,'b',30,GREEN)
    arrow((1000,360),(200,360),P(u,0.66,0.76),GREEN,5,615); T(600,400,"page data",u,0.72,'h',28,GREEN)
    T(640,540,"one page load, both protocols",u,0.82,'b',46,INK)
# ===== demo
def t47(t,u):
    tn(t,u,[("# Linux",GREY_T),("$ ss -tun",GREEN_T),("",WHITE),("# Windows",GREY_T),("C:\\> netstat -an",GREEN_T)],(150,120,1130,400),0.1,0.14)
    T(640,500,"look at your real connections",u,0.7,'b',44,ORANGE)
def t48(t,u):
    tn(t,u,[("Proto  Local Address        Remote Address       State",GREY_T),("tcp    192.168.1.10:50000   203.0.113.7:443      ESTABLISHED",WHITE),("tcp    192.168.1.10:50012   203.0.113.9:443      ESTABLISHED",WHITE),("udp    192.168.1.10:41234   198.51.100.5:53      -",WHITE)],(80,110,1200,380),0.1,0.14)
    T(640,470,"protocol  |  local address:port  |  remote address:port  |  state",u,0.6,'h',28,GRAY); T(640,550,"ESTABLISHED = an open TCP connection",u,0.76,'b',38,GREEN)
def t49(t,u):
    box(110,130,600,500,GREEN_P,P(u,0.05,0.15),620,r=20); T(355,175,"TCP lines",u,0.12,'b',44,GREEN)
    for i,s in enumerate(["ESTABLISHED","LISTEN","TIME-WAIT"]): chip(190,240+i*70,520,295+i*70,WHITE,u,0.2+i*0.1,621+i,s,28,'m')
    box(680,130,1170,500,ORANGE_P,P(u,0.5,0.6),625,r=20); T(925,175,"UDP lines",u,0.57,'b',44,ORANGE); T(925,320,"no state at all",u,0.66,'b',44,INK); T(925,390,"no connection to remember",u,0.76,'h',30,GRAY)
def t50(t,u):
    tn(t,u,[("$ ss -tun",GREEN_T),("tcp  ESTAB  192.168.1.10:50034  203.0.113.7:443   <- new page",WHITE),("tcp  ESTAB  192.168.1.10:50035  203.0.113.7:443",WHITE),("udp  UNCONN 192.168.1.10:51821  198.51.100.5:53    <- DNS lookup",WHITE)],(80,110,1200,380),0.1,0.18)
    T(640,470,"open a site and watch new lines appear",u,0.62,'b',40,ORANGE)
# ===== wrap up
def t51(t,u):
    text(640,128,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. Which protocol uses a three-way handshake?","2. Which one has an 8-byte header?","3. Which for a live video call?"]): chip(120,180+i*120,1160,270+i*120,[YEL_P,BLUE_P,GREEN_P][i],u,0.14+i*0.22,630+i,s,36,'b')
def t52(t,u):
    for i,(q,a_,c) in enumerate([("1. Three-way handshake","TCP",GREEN),("2. 8-byte header","UDP",ORANGE),("3. Live video call","UDP",ORANGE)]):
        chip(120,150+i*130,800,240+i*130,WHITE,u,0.08+i*0.22,640+i,q,34,'b'); T(960,195+i*130,a_,u,0.14+i*0.22,'b',60,c); tick(1130,195+i*130,P(u,0.2+i*0.22,0.28+i*0.22),i)
    T(640,580,"you know the idea of the transport layer",u,0.82,'b',38,ORANGE)
def t53(t,u):
    for i,s in enumerate(["UDP is bad / unreliable","TCP is always slower","a port is a physical socket"]):
        chip(170,130+i*130,950,215+i*130,(255,235,230),u,0.06+i*0.2,650+i,s,36,'b'); cross(1020,172+i*130,P(u,0.14+i*0.2,0.22+i*0.2))
    T(640,560,"UDP is light, networks are fast, a port is just a number",u,0.82,'h',30,GRAY)
def t54(t,u): checklist(u,["IP delivers packets but promises nothing","ports pick the right app","TCP: handshake, numbers, ACKs, resend, flow + congestion control","UDP: light, fast, simple"],y0=140,rh=105,step=0.18,fc=[BLUE_P,GREEN_P,YEL_P,ORANGE_P],size=30)
def t55(t,u):
    box(80,150,620,330,GREEN_P,P(u,0.05,0.15),660,"every byte must\narrive correctly",34,'b',P(u,0.1,0.2),r=20); arrow((620,240),(700,240),P(u,0.2,0.3),GRAY,5,661) if False else None
    T(350,390,"use TCP",u,0.2,'b',60,GREEN)
    box(660,150,1200,330,ORANGE_P,P(u,0.4,0.5),662,"speed and freshness\nmatter more",34,'b',P(u,0.46,0.56),r=20); T(930,390,"use UDP",u,0.56,'b',60,ORANGE)
    T(640,540,"clever protocols like QUIC add their own rules on top",u,0.75,'h',34,GRAY)
def t56(t,u):
    for i,(s,fc) in enumerate([("Computer Networks\nExplained",BLUE_P),("IP Addresses\nExplained",GREEN_P),("How DNS Works",YEL_P)]):
        x=70+i*400; box(x,170,x+360,360,fc,P(u,0.06+i*0.2,0.16+i*0.2),670+i,s,34,'b',P(u,0.12+i*0.2,0.22+i*0.2),r=20)
    play(640,520,P(u,0.7,0.85)); T(640,620,"on Simple Stacks",u,0.8,'b',40,ORANGE)
def t57(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"which networking topic next? tell me below",u,0.55,'b',40,BLUE); T(640,600,"next: ports and the OSI model",u,0.75,'h',34,GRAY)
SC={f"t{i:02d}":globals()[f"t{i:02d}"] for i in range(1,58)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"t{i:02d}"]=s
_h(4,7,"The problem"); _h(8,11,"Ports"); _h(12,29,"TCP: reliable"); _h(30,37,"UDP: fast"); _h(38,41,"TCP vs UDP"); _h(42,46,"Real world"); _h(47,50,"Demo"); _h(51,57,"Wrap up")
