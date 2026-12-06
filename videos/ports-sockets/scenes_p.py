from scenes_t import *
def grid(u,items,x0,y0,cw,ch,gx,gy,cols,a0=0.05,step=0.1,fcs=None,size=30,kind='b',sd=300):
    for i,s in enumerate(items):
        r,c=divmod(i,cols); x=x0+c*(cw+gx); y=y0+r*(ch+gy)
        chip(x,y,x+cw,y+ch,(fcs[i%len(fcs)] if fcs else WHITE),u,a0+i*step,sd+i,s,size,kind)
def cmdrow(u,y,cmd,note,a,sd,fc=YEL_P,size=28):
    chip(120,y,620,y+62,fc,u,a,sd,cmd,size,'m'); T(660,y+31,note,u,a+0.06,'h',30,GRAY,'l')
# ===== intro
def p01(t,u):
    text(640,100,"Ports  &  Sockets",'b',110,INK,P(t,0.2,1.6))
    lap(260,400,u,0.08,200,"one I P address")
    for i,(s,fc) in enumerate([("Browser",BLUE_P),("Chat",GREEN_P),("Music",YEL_P),("Game",ORANGE_P)]):
        y=250+i*80; chip(800,y,1100,y+62,fc,u,0.25+i*0.1,210+i,s,32,'b'); arrow((370,400),(790,y+31),P(u,0.3+i*0.1,0.4+i*0.1),GRAY,4,220+i)
    T(640,590,"how does each packet reach the right app?",u,0.75,'b',42,ORANGE)
def p02(t,u):
    items=[("Computer\nNetworks",BLUE_P),("IP\nAddresses",GREEN_P),("How DNS\nWorks",YEL_P),("TCP vs UDP",PURPLE_P),("Ports & Sockets\n(you are here)",ORANGE_P)]
    for i,(s,fc) in enumerate(items):
        x=40+i*245; box(x,230,x+210,380,fc,P(u,0.05+i*0.13,0.14+i*0.13),230+i,s,28,'b',P(u,0.1+i*0.13,0.2+i*0.13),r=18)
        if i<4: arrow((x+214,305),(x+241,305),P(u,0.15+i*0.13,0.22+i*0.13),GRAY,4,240+i)
    T(640,500,"each video builds on the last",u,0.75,'b',40,ORANGE)
def p03(t,u):
    for i,(s,fc) in enumerate([("1. The problem ports solve",BLUE_P),("2. Port numbers and ranges",GREEN_P),("3. Famous ports",YEL_P),("4. Sockets: servers and clients",ORANGE_P),("5. One server, many clients",PURPLE_P),("6. Firewalls + a demo",BLUE_P)]):
        chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,250+i,s,32,'b')
# ===== problem
def p04(t,u):
    stroke(wob([(60,380),(330,380)],260,1.2),P(u,0.04,0.2),INK,6); T(190,340,"network cable",u,0.1,'h',28,GRAY)
    lap(430,380,u,0.15,261,"one I P address")
    apps=["Browser","Music","Chat","Updates","Game","Backup"]
    for i,s in enumerate(apps):
        y=130+i*76; chip(800,y,1100,y+62,[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P,BLUE_P][i],u,0.3+i*0.09,270+i,s,30,'b'); arrow((530,380),(794,y+31),P(u,0.35+i*0.09,0.42+i*0.09),GRAY,3,280+i)
    T(640,600,"one cable, one address, many programs",u,0.85,'b',42,ORANGE)
def p05(t,u):
    pk(u,0.05,0.3,0.4,(80,380),(420,380),"packet",'q')
    box(440,160,1180,560,WHITE,P(u,0.15,0.25),290,r=20); T(810,200,"Ravi's computer",u,0.25,'b',38,INK)
    for i,s in enumerate(["browser","chat app","game","updater"]): chip(520+(i%2)*330,260+(i//2)*120,780+(i%2)*330,350+(i//2)*120,[BLUE_P,GREEN_P,YEL_P,ORANGE_P][i],u,0.35+i*0.08,291+i,s,30,'b')
    T(810,590,"which program should get it?",u,0.7,'b',48,ORANGE)
def apt(u,a0=0.05,extra=True):
    box(330,110,950,500,YEL_P,P(u,a0,a0+0.1),300,r=18)
    nums=[80,443,22,53,25,110,21,23,8080]
    for i,n in enumerate(nums):
        r,c=divmod(i,3); x=370+c*190; y=140+r*115; chip(x,y,x+160,y+90,WHITE,u,a0+0.1+i*0.04,301+i,str(n),40,'m')
def p06(t,u):
    apt(u)
    T(640,535,"I P address = the building",u,0.55,'b',42,BLUE); T(640,585,"port number = the apartment",u,0.72,'b',42,ORANGE); T(640,630,"T C P / U D P = the mail room",u,0.86,'h',30,GRAY)
# ===== port numbers
def p07(t,u):
    for i in range(16): chip(130+i*62,150,130+i*62+54,210,[BLUE_P,GREEN_P][i%2],u,0.04+i*0.015,320+i,"0" if i%3 else "1",30,'m')
    T(640,270,"16 bits",u,0.3,'b',54,BLUE); T(640,360,"2 to the power 16 = 65,536 values",u,0.42,'b',44,INK)
    T(640,460,"0   to   65,535",u,0.58,'b',80,ORANGE)
    T(640,570,"separate sets for T C P and U D P",u,0.78,'h',36,GRAY)
def p08(t,u):
    box(180,150,1100,450,WHITE,P(u,0.05,0.15),340,r=18); T(640,190,"one packet",u,0.14,'b',36,GRAY)
    chip(220,240,620,330,BLUE_P,u,0.2,341,"source port: 50000",32,'m'); chip(660,240,1060,330,GREEN_P,u,0.3,342,"dest port: 443",32,'m'); chip(220,360,1060,420,YEL_P,u,0.4,343,"data ...",30,'m')
    T(420,510,"which app sent it",u,0.55,'b',40,BLUE); T(860,510,"which app should get it",u,0.68,'b',40,GREEN)
    arrow((420,470),(420,335),P(u,0.55,0.62),BLUE,4,344); arrow((860,470),(860,335),P(u,0.68,0.75),GREEN,4,345)
def p09(t,u):
    chip(100,230,460,330,BLUE_P,u,0.08,350,"Source port",36,'b'); chip(470,230,830,330,GREEN_P,u,0.16,351,"Destination port",36,'b'); chip(840,230,1180,330,YEL_P,u,0.24,352,"rest of the header ...",30,'b')
    T(280,375,"16 bits",u,0.4,'b',36,BLUE); T(650,375,"16 bits",u,0.5,'b',36,GREEN)
    T(640,500,"start of every T C P and U D P header",u,0.65,'b',44,ORANGE); T(640,570,"that is how the data finds its app",u,0.8,'h',34,GRAY)
def p10(t,u):
    box(110,150,610,360,GREEN_P,P(u,0.05,0.15),360,r=20); T(360,200,"T C P  port 53",u,0.12,'b',48,GREEN); T(360,290,"large D N S answers",u,0.25,'h',34,INK)
    box(670,150,1170,360,ORANGE_P,P(u,0.4,0.5),361,r=20); T(920,200,"U D P  port 53",u,0.47,'b',48,ORANGE); T(920,290,"quick D N S lookups",u,0.6,'h',34,INK)
    T(640,470,"different doors, same number",u,0.8,'b',46,BLUE)
# ===== port ranges
def ranges(u,hl,title,rng,note,note2=""):
    segs=[(90,400,"0 - 1023",BLUE_P,BLUE),(400,860,"1024 - 49151",GREEN_P,GREEN),(860,1190,"49152 - 65535",ORANGE_P,ORANGE)]
    for i,(a,b,s,fc,col) in enumerate(segs):
        box(a,150,b,250,fc if i==hl else (240,236,226),P(u,0.04+i*0.04,0.14+i*0.04),370+i,r=10)
        T((a+b)/2,200,s,u,0.12+i*0.04,'b',34 if i==hl else 30,col if i==hl else GRAY)
    T(245,290,"well known",u,0.2,'h',28,GRAY); T(630,290,"registered",u,0.22,'h',28,GRAY); T(1025,290,"dynamic",u,0.24,'h',28,GRAY)
    if title:
        T(640,380,title,u,0.3,'b',64,segs[hl][4]); T(640,460,rng,u,0.4,'b',46,INK); T(640,550,note,u,0.55,'h',36,GRAY)
        if note2: T(640,610,note2,u,0.75,'h',34,GRAY)
def p11(t,u): ranges(u,0,"Well-known ports","0 to 1023","reserved for standard services","80   443   22   25   53")
def p12(t,u): ranges(u,1,"Registered ports","1024 to 49151","software vendors register these","MySQL 3306     Postgres 5432")
def p13(t,u): ranges(u,2,"Dynamic ports","49152 to 65535","temporary ports for clients","also called ephemeral ports")
def p14(t,u):
    ranges(u,-1,None,"","")
    chip(140,380,620,520,BLUE_P,u,0.3,380,"server: a FIXED port",34,'b'); chip(660,380,1140,520,ORANGE_P,u,0.5,381,"client: a RANDOM port",34,'b')
    T(380,590,"so people can find it",u,0.62,'h',32,GRAY); T(900,590,"picked by the O S for each connection",u,0.75,'h',32,GRAY)
# ===== famous ports
def p15(t,u):
    for i,(n,s,fc) in enumerate([("80","H T T P  web",BLUE_P),("443","H T T P S  secure web",GREEN_P),("22","S S H  secure login",YEL_P),("25","S M T P  send email",ORANGE_P)]):
        y=120+i*130; chip(120,y,400,y+100,fc,u,0.05+i*0.2,390+i,n,64,'b'); T(460,y+50,s,u,0.1+i*0.2,'b',46,INK,'l')
def p16(t,u):
    for i,(n,s,fc) in enumerate([("53","D N S",BLUE_P),("110","P O P 3  read email",GREEN_P),("143","I M A P  read email",YEL_P),("21","F T P  file transfer",ORANGE_P),("3389","Remote Desktop",PURPLE_P)]):
        y=110+i*105; chip(120,y,400,y+85,fc,u,0.05+i*0.16,400+i,n,54,'b'); T(460,y+42,s,u,0.09+i*0.16,'b',42,INK,'l')
def p17(t,u):
    chip(150,150,1130,240,WHITE,u,0.06,410,"https://example.com",44,'m'); chip(930,255,1130,325,GREEN_P,u,0.25,411,":443",40,'m'); T(1030,360,"hidden by default",u,0.32,'h',28,GRAY)
    chip(150,430,1130,520,WHITE,u,0.5,412,"http://localhost:3000",44,'m'); chip(660,535,1130,605,ORANGE_P,u,0.68,413,":3000  my own port",32,'m')
    T(400,300,"browser picks 443 for you",u,0.35,'b',36,GREEN)
def p18(t,u):
    items=[("3000","Node app"),("8000","Django"),("8080","web proxy"),("3306","My S Q L"),("5432","Postgres"),("6379","Redis")]
    for i,(n,s) in enumerate(items):
        r,c=divmod(i,3); x=110+c*370; y=170+r*200; chip(x,y,x+330,y+100,[BLUE_P,GREEN_P,YEL_P][c],u,0.05+i*0.12,420+i,n,56,'m'); T(x+165,y+135,s,u,0.1+i*0.12,'b',34,INK)
    T(640,600,"many programs, each on its own port",u,0.85,'b',40,ORANGE)
# ===== delivery
def p19(t,u):
    pk(u,0.05,0.3,0.38,(60,200),(400,200),"dst port 443",'q')
    box(420,100,1210,540,WHITE,P(u,0.12,0.22),430,r=20); T(815,140,"Ravi's computer: port table",u,0.22,'b',34,INK)
    for i,(n,s) in enumerate([("22","ssh server"),("53","D N S"),("443","web server"),("3306","database")]):
        y=190+i*80; hit=(n=="443"); chip(470,y,1160,y+64,GREEN_P if hit else (245,242,232),u,0.3+i*0.07,431+i,f"{n}  ->  {s}",32,'m')
    T(815,570,"delivered to the web server only",u,0.75,'b',42,GREEN)
    if u>0.6: tick(1180,350,P(u,0.62,0.72),3)
def p20(t,u):
    for i,(s,fc) in enumerate([("app A",BLUE_P),("app B",GREEN_P),("app C",YEL_P)]):
        chip(60,150+i*130,260,230+i*130,fc,u,0.05+i*0.06,440+i,s,32,'b'); arrow((265,190+i*130),(480,320),P(u,0.2+i*0.04,0.3+i*0.04),GRAY,3,445+i)
        chip(1020,150+i*130,1220,230+i*130,fc,u,0.55+i*0.06,450+i,s,32,'b'); arrow((800,320),(1015,190+i*130),P(u,0.6+i*0.04,0.7+i*0.04),GRAY,3,455+i)
    box(480,280,800,360,ORANGE_P,P(u,0.3,0.4),460,"one network link",30,'b',P(u,0.35,0.45),r=14)
    T(300,540,"multiplexing: many apps send",u,0.4,'b',36,BLUE); T(980,540,"demultiplexing: split by port",u,0.75,'b',36,GREEN)
def p21(t,u):
    lap(150,250,u,0.04,470,"Anita"); N(ic_rack,P(u,0.1,0.2),1100,250,471,"Ravi",1.0,GREEN_P)
    arrow((260,230),(990,230),P(u,0.2,0.32),BLUE,5,472); T(620,190,"T C P to port 9999",u,0.3,'m',26,BLUE)
    arrow((990,300),(260,300),P(u,0.4,0.52),RED,5,473); T(620,345,"RST: nothing here",u,0.5,'m',26,RED)
    arrow((260,440),(990,440),P(u,0.6,0.7),ORANGE,5,474); T(620,400,"U D P to port 9999",u,0.62,'m',26,ORANGE)
    arrow((990,510),(260,510),P(u,0.75,0.85),RED,5,475); T(620,555,"I C M P: port unreachable",u,0.8,'m',26,RED)
# ===== sockets
def p22(t,u):
    chip(100,230,570,350,BLUE_P,u,0.08,480,"203.0.113.7",52,'m'); T(640,290,"+",u,0.25,'b',90,ORANGE)
    chip(710,230,970,350,GREEN_P,u,0.3,481,":443",52,'m'); T(1060,290,"=",u,0.5,'b',90,ORANGE)
    box(240,430,1040,560,YEL_P,P(u,0.55,0.65),482,"203.0.113.7:443  = a socket",34,'m',P(u,0.62,0.78),r=16)
    T(640,605,"one end of a conversation",u,0.82,'b',40,GRAY)
def p23(t,u):
    for i,(s,fc,c) in enumerate([("your app",BLUE_P,'b'),("socket",YEL_P,'m'),("operating\nsystem",GREEN_P,'b'),("network",ORANGE_P,'b')]):
        x=60+i*300; box(x,250,x+230,370,fc,P(u,0.05+i*0.15,0.15+i*0.15),490+i,s,32,c,P(u,0.1+i*0.15,0.2+i*0.15),r=16)
        if i<3: arrow((x+234,310),(x+296,310),P(u,0.15+i*0.15,0.22+i*0.15),GRAY,4,495+i)
    T(640,470,"the app reads and writes bytes through the socket",u,0.7,'b',40,ORANGE); T(640,540,"almost like a file",u,0.85,'h',34,GRAY)
def p24(t,u):
    lap(180,300,u,0.04,500,"Anita"); N(ic_rack,P(u,0.1,0.2),1100,300,501,"Ravi",1.0,GREEN_P)
    chip(60,420,420,490,BLUE_P,u,0.25,502,"192.168.1.10:50000",30,'m'); chip(860,420,1220,490,GREEN_P,u,0.4,503,"203.0.113.7:443",30,'m')
    arrow((300,290),(990,290),P(u,0.55,0.7),BLUE,5,504); arrow((990,340),(300,340),P(u,0.6,0.75),GREEN,5,505)
    T(640,580,"two sockets = one connection",u,0.8,'b',46,ORANGE)
def p25(t,u):
    for i,(s,fc) in enumerate([("source\nI P",BLUE_P),("source\nport",BLUE_P),("dest\nI P",GREEN_P),("dest\nport",GREEN_P)]):
        x=70+i*230; box(x,200,x+200,320,fc,P(u,0.05+i*0.1,0.14+i*0.1),510+i,s,32,'b',P(u,0.1+i*0.1,0.2+i*0.1),r=14)
    T(380,370,"4-tuple",u,0.5,'b',50,ORANGE) if False else None
    T(490,400,"= the four-tuple",u,0.5,'b',48,ORANGE)
    box(970,200,1210,320,YEL_P,P(u,0.62,0.72),515,"+ protocol\nT C P / U D P",28,'b',P(u,0.68,0.78),r=14); T(1090,370,"= five-tuple",u,0.74,'b',40,PURPLE)
    T(640,520,"used to tell connections apart",u,0.85,'h',38,GRAY)
# ===== tcp server/client
def p26(t,u):
    cmdrow(u,130,"s = socket()","create a socket",0.08,520); cmdrow(u,230,"s.bind(8080)","this program owns port 8080",0.3,521); cmdrow(u,330,"s.listen()","accept incoming connections",0.52,522)
    T(640,500,"server: socket, bind, listen",u,0.75,'b',50,GREEN)
def p27(t,u):
    cmdrow(u,140,"c = socket()","create a socket",0.08,530); cmdrow(u,240,"c.connect(ip, 8080)","server's I P and port",0.3,531)
    T(640,400,"the O S picks a free ephemeral port",u,0.55,'b',42,ORANGE); chip(300,440,980,510,BLUE_P,u,0.65,532,"my socket: 192.168.1.10:50000",28,'m')
    T(640,590,"then the three-way handshake begins",u,0.82,'h',36,GRAY)
def p28(t,u):
    box(80,150,520,260,GREEN_P,P(u,0.04,0.14),540,"listening socket :8080",30,'m',P(u,0.1,0.2),r=14)
    for i in range(3):
        y=330+i*100; chip(80,y,330,y+70,BLUE_P,u,0.25+i*0.18,541+i,f"client {chr(65+i)}",30,'b')
        arrow((335,y+35),(580,y+35),P(u,0.3+i*0.18,0.38+i*0.18),GRAY,4,545+i); chip(585,y,1190,y+70,YEL_P,u,0.36+i*0.18,548+i,f"new socket for client {chr(65+i)}",28,'m')
    T(800,205,"keeps waiting for the next visitor",u,0.78,'h',32,GRAY)
def p29(t,u):
    box(90,130,600,520,GREEN_P,P(u,0.05,0.15),550,r=20); T(345,175,"Server",u,0.12,'b',48,GREEN)
    for i,s in enumerate(["socket","bind","listen","accept"]): chip(190,230+i*68,500,285+i*68,WHITE,u,0.18+i*0.08,551+i,s,28,'m')
    box(680,130,1190,520,BLUE_P,P(u,0.55,0.65),560,r=20); T(935,175,"Client",u,0.62,'b',48,BLUE)
    for i,s in enumerate(["socket","connect"]): chip(780,230+i*68,1090,285+i*68,WHITE,u,0.68+i*0.08,561+i,s,28,'m')
    T(935,420,"then send / receive,\nthen close",u,0.85,'h',32,GRAY)
def p30(t,u):
    tn(t,u,[("# server",GREY_T),("s = socket.socket()",WHITE),("s.bind((\"0.0.0.0\", 8080))",WHITE),("s.listen()",WHITE),("conn, addr = s.accept()",GREEN_T),("# client",GREY_T),("c = socket.socket()",WHITE),("c.connect((\"203.0.113.7\", 8080))",GREEN_T)],(140,100,1140,430),0.08,0.1,note=False)
    T(640,520,"just a few calls on top of T C P",u,0.8,'b',44,ORANGE)
# ===== udp sockets
def p31(t,u):
    box(90,130,600,430,ORANGE_P,P(u,0.05,0.15),570,r=20); T(345,175,"U D P server",u,0.12,'b',44,ORANGE)
    for i,s in enumerate(["socket","bind","recvfrom"]): chip(190,230+i*68,500,285+i*68,WHITE,u,0.18+i*0.1,571+i,s,28,'m')
    box(680,130,1190,430,BLUE_P,P(u,0.55,0.65),575,r=20); T(935,175,"U D P client",u,0.62,'b',44,BLUE)
    for i,s in enumerate(["socket","sendto"]): chip(780,230+i*68,1090,285+i*68,WHITE,u,0.68+i*0.1,576+i,s,28,'m')
    T(640,520,"no listen, no accept, no connect",u,0.82,'b',46,GREEN)
def p32(t,u):
    box(480,250,800,380,ORANGE_P,P(u,0.05,0.15),580,"one socket :53",30,'m',P(u,0.12,0.22),r=18)
    for i,(x,y) in enumerate([(120,140),(120,470),(1000,140),(1000,470)]):
        chip(x,y,x+160,y+70,BLUE_P,u,0.25+i*0.12,581+i,f"client {i+1}",28,'b'); arrow(((x+80),(y+70 if y<300 else y)),((470 if x<500 else 810),(290 if y<300 else 340)),P(u,0.3+i*0.12,0.4+i*0.12),GRAY,3,590+i)
    T(640,600,"thousands of clients, no connection to remember",u,0.82,'b',40,ORANGE)
# ===== many clients
def p33(t,u):
    T(640,130,"server port is always 443",u,0.05,'b',44,GREEN)
    hdr=["client I P : port","server I P : port"]; chip(120,180,620,235,PURPLE_P,u,0.1,600,hdr[0],28,'b'); chip(660,180,1160,235,PURPLE_P,u,0.12,601,hdr[1],28,'b')
    rows=[("198.51.100.5:50000","203.0.113.7:443"),("198.51.100.5:50001","203.0.113.7:443"),("192.0.2.9:50000","203.0.113.7:443"),("192.0.2.77:61234","203.0.113.7:443")]
    for i,(a,b) in enumerate(rows): chip(120,250+i*80,620,320+i*80,BLUE_P,u,0.2+i*0.14,602+i,a,28,'m'); chip(660,250+i*80,1160,320+i*80,GREEN_P,u,0.22+i*0.14,610+i,b,28,'m')
    T(640,590,"different tuple = different conversation",u,0.82,'b',42,ORANGE)
def p34(t,u):
    box(60,120,560,540,WHITE,P(u,0.04,0.14),620,r=18); T(310,160,"your browser",u,0.12,'b',36,INK)
    for i in range(3): chip(110,210+i*100,510,290+i*100,[BLUE_P,GREEN_P,YEL_P][i],u,0.2+i*0.15,621+i,f"tab {i+1}: local port {50001+i}",28,'m')
    box(880,260,1220,400,ORANGE_P,P(u,0.1,0.2),625,"server :443",36,'m',P(u,0.18,0.28),r=16)
    for i in range(3): arrow((515,250+i*100),(875,330),P(u,0.25+i*0.15,0.38+i*0.15),GRAY,4,630+i)
    T(640,610,"three tabs, three sockets, no mix up",u,0.85,'b',42,ORANGE)
def p35(t,u):
    tn(t,u,[("$ python3 server.py",GREEN_T),("OSError: [Errno 98] Address already in use",RED)],(140,130,1140,330),0.1,0.35,note=False)
    T(640,430,"only one program per port (normally)",u,0.55,'b',44,ORANGE); T(640,510,"find the old one and stop it,",u,0.72,'h',36,GRAY); T(640,560,"or choose another port",u,0.82,'h',36,GRAY)
# ===== security
def p36(t,u):
    N(ic_laptop,P(u,0.05,0.15),250,330,640)
    for i,(n,ok) in enumerate([("80",True),("443",True),("22",True),("3306",False)]):
        y=150+i*105; chip(650,y,1000,y+80,GREEN_P if ok else (240,236,226),u,0.18+i*0.14,641+i,f"port {n}  "+("OPEN" if ok else "closed"),32,'m'); arrow((340,330),(645,y+40),P(u,0.2+i*0.14,0.28+i*0.14),GRAY,3,650+i)
    T(640,595,"fewer open doors = smaller attack surface",u,0.8,'b',42,ORANGE)
def p37(t,u):
    N(ic_wall,P(u,0.05,0.15),640,330,660,"firewall")
    chip(60,210,330,290,BLUE_P,u,0.2,661,"to port 443",30,'m'); arrow((335,250),(560,250),P(u,0.3,0.4),GREEN,5,662); chip(760,210,1230,290,GREEN_P,u,0.4,663,"allowed: web server",30,'m')
    chip(60,400,330,480,BLUE_P,u,0.55,664,"to port 3306",30,'m'); arrow((335,440),(560,440),P(u,0.62,0.7),RED,5,665); cross(620,440,P(u,0.72,0.82)); T(900,440,"blocked",u,0.78,'b',46,RED)
    T(640,590,"unreachable app? check the port rule",u,0.88,'h',36,GRAY)
def p38(t,u):
    chip(120,170,1160,260,YEL_P,u,0.08,670,"port 2000  ->  a web server?  possible!",36,'m'); chip(120,310,1160,400,ORANGE_P,u,0.3,671,"port 80  ->  something else?  possible!",36,'m')
    T(640,520,"ports are conventions, not laws",u,0.55,'b',56,ORANGE); T(640,600,"never trust a service just because of its port",u,0.75,'h',36,GRAY)
# ===== demo
def p39(t,u):
    tn(t,u,[("# Linux",GREY_T),("$ ss -tulnp",GREEN_T),("",WHITE),("# Windows",GREY_T),("C:\\> netstat -ano",GREEN_T)],(150,120,1130,400),0.1,0.14,note=False)
    T(640,500,"list every listening socket",u,0.7,'b',44,ORANGE)
def p40(t,u):
    tn(t,u,[("Netid State   Local Address:Port   Process",GREY_T),("tcp   LISTEN  0.0.0.0:22          sshd",WHITE),("tcp   LISTEN  0.0.0.0:80          nginx",WHITE),("udp   UNCONN  127.0.0.53:53       systemd-resolved",WHITE)],(80,110,1200,380),0.1,0.14)
    T(640,470,"the number after the colon is the port",u,0.6,'b',40,GREEN); T(640,550,"unknown process? look it up",u,0.76,'h',34,GRAY)
def p41(t,u):
    tn(t,u,[("$ nc -vz example.com 443",GREEN_T),("Connection to example.com 443 port succeeded!",WHITE),("",WHITE),("$ nc -vz example.com 3306",GREEN_T),("nc: connect to example.com port 3306 timed out",RED)],(100,110,1180,400),0.1,0.14)
    T(640,500,"connected = open.   timed out = closed or blocked",u,0.75,'b',38,ORANGE)
def p42(t,u):
    tn(t,u,[("$ python3 -m http.server 8000",GREEN_T),("Serving HTTP on 0.0.0.0 port 8000",WHITE),("",WHITE),("$ ss -tln | grep 8000",GREEN_T),("LISTEN 0 5 0.0.0.0:8000",WHITE)],(120,110,1160,400),0.1,0.16)
    T(640,500,"then open  localhost:8000  in your browser",u,0.75,'b',40,ORANGE)
# ===== wrap up
def p43(t,u):
    text(640,128,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. How many bits is a port number?","2. Which port does H T T P S use?","3. Which 4 values identify a T C P connection?"]): chip(100,180+i*120,1180,270+i*120,[YEL_P,BLUE_P,GREEN_P][i],u,0.14+i*0.22,680+i,s,36,'b')
def p44(t,u):
    for i,s in enumerate(["1. 16 bits","2. Port 443","3. source I P, source port, dest I P, dest port"]): chip(130,150+i*120,1150,240+i*120,[YEL_P,BLUE_P,GREEN_P][i],u,0.08+i*0.25,690+i,s,36,'b'); tick(95,195+i*120,P(u,0.14+i*0.25,0.22+i*0.25),i)
    T(640,560,"how did you do?",u,0.85,'b',46,ORANGE)
def p45(t,u):
    for i,(a,b) in enumerate([("a port is a physical plug","just a number"),("a socket is a port","I P address + port"),("bigger port = better","only a label")]):
        y=130+i*150; chip(80,y,600,y+100,(255,215,210),u,0.06+i*0.26,700+i,a,32,'b'); cross(55,y+50,P(u,0.1+i*0.26,0.18+i*0.26),i); arrow((605,y+50),(690,y+50),P(u,0.16+i*0.26,0.22+i*0.26),GRAY,4,705+i); chip(695,y,1200,y+100,GREEN_P,u,0.2+i*0.26,710+i,b,32,'b')
def p46(t,u):
    checklist(u,["I P finds the computer","a port finds the application","socket = I P address + port","connection = a four-tuple","servers: fixed ports. clients: temporary","firewalls control which ports are open"],200,100,85,0.04,0.13,[BLUE_P,GREEN_P,YEL_P,ORANGE_P],28)
def p47(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: the O S I model",u,0.55,'b',44,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"p{i:02d}":globals()[f"p{i:02d}"] for i in range(1,48)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"p{i:02d}"]=s
_h(4,6,"The problem"); _h(7,10,"Port numbers"); _h(11,14,"Port ranges"); _h(15,18,"Famous ports"); _h(19,21,"How delivery works"); _h(22,25,"Sockets"); _h(26,30,"A T C P server and client"); _h(31,32,"U D P sockets"); _h(33,35,"One server, many clients"); _h(36,38,"Ports and security"); _h(39,42,"Demo"); _h(43,47,"Wrap up")
