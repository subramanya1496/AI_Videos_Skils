from render import *
import math
GREEN_T=(120,230,150); GREY_T=(160,170,190)
def ic_laptop(cx,cy,sd):
    scr=rrect_pts(cx-55,cy-40,cx+55,cy+22,6); base=[(cx-75,cy+22),(cx+75,cy+22),(cx+62,cy+38),(cx-62,cy+38),(cx-75,cy+22)]
    return [(scr,BLUE_P),(base,BLUE_P)],[(wob(scr,sd,1.2,closed=True),INK,3.5),(wob(base,sd+1,1.0,closed=True),INK,3.5)]
def ic_house(cx,cy,sd):
    roof=[(cx-70,cy-10),(cx,cy-65),(cx+70,cy-10),(cx-70,cy-10)]; body=rrect_pts(cx-56,cy-10,cx+56,cy+55,3); door=rrect_pts(cx-14,cy+15,cx+14,cy+55,3)
    return [(roof,ORANGE_P),(body,YEL_P)],[(wob(roof,sd,1.2,closed=True),INK,3.5),(wob(body,sd+1,1.2,closed=True),INK,3.5),(wob(door,sd+2,0.8,closed=True),INK,3)]
def ic_envelope(cx,cy,sd,w=240,h=150):
    body=rrect_pts(cx-w/2,cy-h/2,cx+w/2,cy+h/2,6); flap=[(cx-w/2,cy-h/2),(cx,cy-5),(cx+w/2,cy-h/2)]
    return [(body,(255,253,246))],[(wob(body,sd,1.3,closed=True),INK,3.5),(wob(flap,sd+1,1.0),INK,3)]
def ic_router(cx,cy,sd):
    body=rrect_pts(cx-70,cy-12,cx+70,cy+28,8)
    st=[(wob(body,sd,1.3,closed=True),INK,3.5),(wob([(cx-45,cy-12),(cx-55,cy-60)],sd+1,0.8),INK,3.5),(wob([(cx+45,cy-12),(cx+55,cy-60)],sd+2,0.8),INK,3.5)]
    for i in range(3): st.append((wob(ell_pts(cx-35+i*25,cy+8,4,4,10),sd+3+i,0.3),INK,2.5))
    return [(body,GREEN_P)],st
def ic_cloud(cx,cy,sd,rx=150,ry=62):
    pts=[(cx+rx*(1+0.13*abs(math.sin(5*math.radians(k*6))))*math.cos(math.radians(k*6)),cy+ry*(1+0.13*abs(math.sin(5*math.radians(k*6))))*math.sin(math.radians(k*6))) for k in range(61)]
    return [(pts,BLUE_P)],[(wob(pts,sd,1.2,step=40,closed=True),INK,3.5)]
def term(x0,y0,x1,y1,p,sd):
    t=rrect_pts(x0,y0,x1,y1,12)
    if p>0.2: fill(t,(30,32,44),(5,5)); fill(t,(30,32,44),(0,0))
    stroke(wob(t,sd,1.3,closed=True),p,INK,3.5)
    if p>=1:
        for i,c in enumerate(((235,95,86),(245,190,60),(80,200,100))): CTX.d.ellipse([(x0+28+i*26-7)*S,(y0+24-7)*S,(x0+28+i*26+7)*S,(y0+24+7)*S],fill=c)
def laptop(cx,cy,p,sd,tag=None,tp=1.0,tc=BLUE):
    draw_ic(ic_laptop,p,cx,cy,sd)
    if tag: text(cx,cy+62,tag,'h',26,tc,tp)
def a1(t,u):
    text(640,140,"What is an IP address?",'b',92,INK,P(t,0.2,1.6))
    stroke(wob([(260+i*26,205+(8 if i%2 else -2)) for i in range(29)],5,0.8),P(t,1.6,2.5),ORANGE,5)
    draw_ic(ic_router,P(u,0.15,0.3),640,320,11)
    for i,(x,tag) in enumerate([(260,"192.168.1.10"),(640,"192.168.1.11"),(1020,"192.168.1.12")]):
        a=0.3+i*0.1; stroke(wob([(640,350),(x,445)],20+i,1.2),P(u,a,a+0.08),GRAY,3)
        laptop(x,490,P(u,a+0.04,a+0.14),30+i,tag,P(u,a+0.12,a+0.22))
def a2(t,u):
    draw_ic(ic_house,P(u,0.05,0.2),220,330,41); text(220,415,"12 Park Street",'h',28,INK,P(u,0.18,0.26)); text(220,455,"street address",'h',26,ORANGE,P(u,0.24,0.3))
    laptop(1060,330,P(u,0.3,0.42),42); text(1060,415,"203.0.113.10",'h',28,INK,P(u,0.4,0.48)); text(1060,455,"IP address",'h',26,BLUE,P(u,0.46,0.52))
    pe=P(u,0.5,0.62); draw_ic(ic_envelope,pe,640,300,43)
    if pe>=1:
        text(535,326,"FROM: 198.51.100.7",'h',22,INK,P(u,0.62,0.7),'l'); text(535,352,"TO:      203.0.113.10",'h',22,INK,P(u,0.66,0.74),'l')
    arrow((300,320),(505,305),P(u,0.55,0.62),GRAY,3,44); arrow((775,305),(985,320),P(u,0.75,0.83),GRAY,3,45)
    text(640,415,"a packet",'b',38,INK,P(u,0.7,0.78)); text(640,470,"source IP  +  destination IP",'h',30,BLUE,P(u,0.84,1.0))
def a3(t,u):
    text(640,150,"IPv4 address",'b',54,BLUE,P(u,0.02,0.1))
    xs=[135,405,675,945]
    for i,v in enumerate(["192","168","1","15"]):
        a=0.1+i*0.12; pb=P(u,a,a+0.08)
        text(xs[i]+100,232,["1st","2nd","3rd","4th"][i]+" number",'h',24,GRAY,P(u,a+0.04,a+0.1))
        box(xs[i],260,xs[i]+200,380,BLUE_P if i%2==0 else GREEN_P,pb,50+i)
        if pb>=1: text(xs[i]+100,320,v,'b',80,INK,P(u,a+0.08,a+0.12))
        if i<3: text(xs[i]+235,362,".",'b',90,INK,P(u,a+0.1,a+0.14))
    text(640,455,"each number: 0 to 255",'b',48,ORANGE,P(u,0.65,0.82)); text(640,530,"256 is not allowed",'h',34,RED,P(u,0.86,1.0))
def a4(t,u):
    text(640,118,"192 in binary",'b',46,BLUE,P(u,0.03,0.1)); bits=[1,1,0,0,0,0,0,0]
    for i,pv in enumerate([128,64,32,16,8,4,2,1]):
        x=240+i*100; a=0.1+i*0.04
        text(x+50,172,str(pv),'h',26,GRAY,P(u,a,a+0.04))
        box(x+4,200,x+96,280,YEL_P if bits[i] else WHITE,P(u,a,a+0.05),60+i,r=8)
        if P(u,a,a+0.05)>=1: text(x+50,240,str(bits[i]),'b',56,INK,P(u,a+0.03,a+0.07))
    text(640,335,"128 + 64 = 192",'b',46,GREEN,P(u,0.45,0.58))
    text(640,430,"4 numbers x 8 bits = 32 bits",'b',46,INK,P(u,0.6,0.76)); text(640,505,"2 to the power of 32 = about 4.3 billion addresses",'h',38,ORANGE,P(u,0.77,0.95))
def a5(t,u):
    f=F('b',96); full="192.168.1.15"; net="192.168.1"
    wf=CTX.d.textlength(full,font=f)/S; wn=CTX.d.textlength(net,font=f)/S; x0=640-wf/2
    if u>0.2: fill([(x0-12,175),(x0+wn+4,175),(x0+wn+4,285),(x0-12,285)],BLUE_P,(0,0))
    if u>0.38: fill([(x0+wn+4,175),(x0+wf+12,175),(x0+wf+12,285),(x0+wn+4,285)],ORANGE_P,(0,0))
    text(640,230,full,'b',96,INK,P(u,0.04,0.14))
    stroke(wob([(x0-8,300),(x0-8,315),(x0+wn,315),(x0+wn,300)],70,1),P(u,0.2,0.28),BLUE,4)
    text(x0+wn/2,360,"network part\n(which network)",'h',30,BLUE,P(u,0.24,0.34))
    stroke(wob([(x0+wn+8,300),(x0+wn+8,315),(x0+wf+8,315),(x0+wf+8,300)],71,1),P(u,0.38,0.46),ORANGE,4)
    text(x0+wn+(wf-wn)/2,360,"host part\n(which device)",'h',30,ORANGE,P(u,0.42,0.52))
    pb=P(u,0.58,0.68); box(280,465,1000,555,YEL_P,pb,72)
    if pb>=1: text(640,510,"Subnet mask:  255.255.255.0",'b',48,INK,P(u,0.68,0.84))
    text(640,592,"255 = network bits,   0 = host bits",'h',28,GRAY,P(u,0.88,1.0))
def a6(t,u):
    box(480,115,760,185,BLUE_P,P(u,0.05,0.12),90,"IPv4",46,'b',1.0); box(860,115,1140,185,GREEN_P,P(u,0.1,0.17),91,"IPv6",46,'b',1.0)
    rows=[("Size","32 bits","128 bits"),("Written in","decimal","hexadecimal"),("Example","192.168.1.15","2001:db8::1"),("Addresses","about 4.3 billion","about 340 undecillion")]
    for i,(l,a4_,a6_) in enumerate(rows):
        y=262+i*84; s0=0.2+i*0.17
        stroke(wob([(80,y+46),(1200,y+46)],95+i,1),P(u,s0,s0+0.04),(200,195,180),2)
        text(90,y,l,'b',34,INK,P(u,s0,s0+0.05),'l'); text(620,y,a4_,'h',32,INK,P(u,s0+0.04,s0+0.1)); text(1000,y,a6_,'h',32,INK,P(u,s0+0.08,s0+0.14))
    text(1000,454,"(:: shortens a run of zeros)",'h',20,GRAY,P(u,0.72,0.8))
def a7(t,u):
    draw_ic(ic_cloud,P(u,0.03,0.15),400,160,80); text(400,160,"Internet",'b',44,BLUE,P(u,0.12,0.18))
    stroke(wob([(400,235),(400,300)],81,1),P(u,0.15,0.22),GRAY,3.5)
    draw_ic(ic_router,P(u,0.2,0.32),400,350,82); text(488,350,"Public IP\n203.0.113.10",'h',26,GREEN,P(u,0.3,0.4),'l')
    for i,(x,tg) in enumerate([(200,"192.168.1.10"),(400,"192.168.1.11"),(600,"192.168.1.12")]):
        a=0.44+i*0.06; stroke(wob([(400,388),(x,478)],83+i,1),P(u,a,a+0.05),GRAY,3); laptop(x,520,P(u,a+0.02,a+0.09),84+i,tg,P(u,a+0.08,a+0.14))
    pb=P(u,0.66,0.74); draw_ic(ic_box,pb,760,130,1230,570,86,(255,253,246))
    if pb>=1:
        text(995,175,"Private ranges",'b',44,ORANGE,P(u,0.74,0.8))
        for i,s in enumerate(["10.0.0.0 - 10.255.255.255","172.16.0.0 - 172.31.255.255","192.168.0.0 - 192.168.255.255"]):
            a=0.8+i*0.06; text(995,255+i*75,s,'m',22,INK,P(u,a,a+0.06))
        text(995,490,"Only work inside your\nlocal network",'h',28,GRAY,P(u,0.97,1.0))
def a8(t,u):
    draw_ic(ic_cloud,P(u,0.03,0.12),1020,330,100); text(1020,330,"Internet",'b',44,BLUE,P(u,0.1,0.16))
    draw_ic(ic_router,P(u,0.1,0.22),560,330,101); text(560,230,"one public IP:\n203.0.113.10",'h',26,GREEN,P(u,0.2,0.28))
    for i,y in enumerate((190,330,470)):
        a=0.2+i*0.05; laptop(140,y,P(u,a,a+0.07),102+i); arrow((225,y),(470,330),P(u,a+0.05,a+0.12),GRAY,3,110+i)
    arrow((650,330),(850,330),P(u,0.34,0.42),GRAY,3,115)
    text(560,395,"NAT",'b',46,INK,P(u,0.4,0.48)); text(560,435,"private IP <-> public IP",'h',24,GRAY,P(u,0.46,0.54))
    packet(u,0.56,0.68,0.72,(250,205),(400,290),"from 192.168.1.10",'q',(0,-28)); packet(u,0.72,0.84,0.86,(650,310),(790,310),"from 203.0.113.10",'r',(0,-34))
    packet(u,0.88,0.99,1.2,(430,350),(250,215),"reply to 192.168.1.10",'a',(0,40))
def a9(t,u):
    laptop(140,330,P(u,0.04,0.14),120); draw_ic(ic_router,P(u,0.1,0.2),500,330,121)
    text(500,405,"Router\n(DHCP server)",'h',26,INK,P(u,0.18,0.26)); arrow((225,330),(415,330),P(u,0.16,0.22),GRAY,3,122)
    packet(u,0.24,0.36,0.46,(290,330),(360,330),"Can I have\nan address?",'q',(0,-66)); packet(u,0.46,0.58,1.2,(360,330),(290,330),"Use\n192.168.1.15",'a',(0,66))
    pa=P(u,0.5,0.6); box(700,130,1230,300,BLUE_P,pa,123)
    if pa>=1: text(965,172,"Dynamic (DHCP)",'b',40,INK,P(u,0.6,0.66)); text(965,240,"Assigned automatically.\nCan change over time.",'h',28,INK,P(u,0.64,0.74))
    pb=P(u,0.74,0.82); box(700,350,1230,520,YEL_P,pb,124)
    if pb>=1: text(965,392,"Static",'b',40,INK,P(u,0.82,0.86)); text(965,460,"Set by hand. Never changes.\nUsed for servers & printers.",'h',28,INK,P(u,0.85,0.97))
def a10(t,u):
    laptop(260,330,P(u,0.04,0.14),130)
    loop=[(262+85*math.cos(math.radians(th)),222+72*math.sin(math.radians(th))) for th in range(40,-221,-10)]; pl=P(u,0.14,0.26)
    stroke(wob(loop[:-1],131,0.8,step=60),pl,ORANGE,4); arrow(loop[-2],loop[-1],1 if pl>=1 else 0,ORANGE,4,132)
    text(260,112,"127.0.0.1",'b',40,ORANGE,P(u,0.22,0.3)); text(260,415,"localhost = this computer",'b',34,INK,P(u,0.3,0.42)); text(260,455,"(talking to yourself)",'h',26,GRAY,P(u,0.55,0.65))
    pt=P(u,0.4,0.5); term(560,150,1230,420,pt,133)
    if pt>=1:
        text(590,225,"$ ping 127.0.0.1",'m',24,GREEN_T,P(u,0.5,0.62),'l'); text(590,285,"64 bytes from 127.0.0.1: time=0.04 ms",'m',22,WHITE,P(u,0.66,0.76),'l')
        text(590,330,"64 bytes from 127.0.0.1: time=0.05 ms",'m',22,WHITE,P(u,0.76,0.86),'l'); text(1200,395,"(illustrative output)",'h',20,GREY_T,P(u,0.88,0.96),'r')
def a11(t,u):
    text(340,112,"Windows",'b',40,BLUE,P(u,0.04,0.1)); text(950,112,"Linux",'b',40,GREEN,P(u,0.04,0.1))
    pt=P(u,0.06,0.16); term(50,140,630,530,pt,140); term(660,140,1240,530,pt,141)
    if pt>=1:
        W=[("> ipconfig",GREEN_T,0.18,0.28),("Wireless LAN adapter Wi-Fi:",GREY_T,0.3,0.36),("   IPv4 Address. . . . : 192.168.1.15",WHITE,0.38,0.5),("   Subnet Mask . . . . : 255.255.255.0",WHITE,0.5,0.6),("   Default Gateway . . : 192.168.1.1",WHITE,0.6,0.7)]
        L=[("$ ip addr",GREEN_T,0.28,0.36),("2: wlan0: <BROADCAST,MULTICAST,UP>",GREY_T,0.4,0.5),("    inet 192.168.1.15/24",WHITE,0.5,0.62),("    inet6 fe80::1a2b:3c4d/64",WHITE,0.62,0.72)]
        for i,(s,c,a,b) in enumerate(W): text(75,200+i*55,s,'m',20,c,P(u,a,b),'l')
        for i,(s,c,a,b) in enumerate(L): text(685,200+i*55,s,'m',20,c,P(u,a,b),'l')
        ip="192.168.1.15"; xw=75+tw("   IPv4 Address. . . . : ",'m',20); xl=685+tw("    inet ",'m',20); wi=tw(ip,'m',20)
        ph=P(u,0.76,0.9)
        stroke(wob(rrect_pts(xw-6,200+2*55-16,xw+wi+6,200+2*55+16,6),142,0.6,closed=True),ph,YEL,3.5); stroke(wob(rrect_pts(xl-6,200+2*55-16,xl+wi+6,200+2*55+16,6),143,0.6,closed=True),ph,YEL,3.5)
        text(1220,505,"(illustrative output)",'h',20,GREY_T,P(u,0.9,1.0),'r')
def a12(t,u):
    items=[("An IP address = a unique label for a device",BLUE_P),("IPv4: 4 numbers, 32 bits   |   IPv6: 128 bits, hex",GREEN_P),("Network part + host part (subnet mask)",PURPLE_P),("Public vs private IPs, NAT shares one public IP",ORANGE_P),("DHCP (dynamic) vs static, localhost = 127.0.0.1",YEL_P)]
    for i,(s,c) in enumerate(items):
        a=0.04+i*0.14; pb=P(u,a,a+0.07); box(140,100+i*80,1140,162+i*80,c,pb,150+i)
        if pb>=1: text(640,131+i*80,s,'h',32,INK,P(u,a+0.07,a+0.14))
    pb=P(u,0.82,0.9); box(240,515,1040,595,YEL,pb,160)
    if pb>=1: text(640,555,"Next video: How DNS turns names into IPs",'b',46,INK,P(u,0.9,1.0))
SC={f"a{i}":globals()[f"a{i}"] for i in range(1,13)}
HEAD={'a2':"Think of a postal address",'a3':"IPv4: four numbers",'a4':"What a number really is",'a5':"Network part + host part",'a6':"IPv4 vs IPv6",'a7':"Public vs private IPs",'a8':"NAT: sharing one public IP",'a9':"How devices get an IP",'a10':"Special address: localhost",'a11':"Find your own IP",'a12':"Recap"}
