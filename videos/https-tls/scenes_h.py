from scenes_t import *
RED_P=(255,214,214); BROWN_P=(222,196,170)
def biglock(cx,cy,p,col=GREEN_P,open_=False,sd=0):
    if p<=0: return
    sh=[(cx-40,cy-8),(cx-40,cy-60),(cx-25,cy-90),(cx,cy-100),(cx+25,cy-90),(cx+40,cy-60),(cx+40,cy-30 if open_ else cy-8)]
    stroke(wob(sh,1100+sd,1.0),p,INK,7); box(cx-62,cy-8,cx+62,cy+72,col,p,1110+sd,r=10)
    if p>=1: stroke(wob([(cx,cy+18),(cx,cy+46)],1120+sd,0.5),1,INK,7)
def srv(u,a,x,y,sd,lab="Server"): N(ic_rack,P(u,a,a+0.1),x,y,sd,lab,P(u,a+0.08,a+0.16),GREEN_P)
def brw(u,a,x,y,sd,lab="Browser"): lap(x,y,u,a,sd,lab)
def spy(u,a,x0,y0,x1,y1,sd,s): chip(x0,y0,x1,y1,RED_P,u,a,sd,s,30,'b')
def rows(u,items,x0,x1,y0,dy,h,a0,step,sz=32,fcs=(BLUE_P,GREEN_P,YEL_P,PURPLE_P),ticks=None,sd=1200,kind='b'):
    for i,s in enumerate(items):
        y=y0+i*dy; a=a0+i*step; chip(x0,y,x1,y+h,fcs[i%len(fcs)],u,a,sd+i,s,sz,kind)
        if ticks is not None:
            (tick if ticks[i] else cross)(x0-32,y+h/2,P(u,a+0.07,a+0.15),i)
# ---------- intro
def h01(t,u):
    text(640,100,"HTTPS",'b',120,ORANGE,P(t,0.2,1.4)); biglock(240,330,P(u,0.1,0.3)); box(380,260,1140,350,WHITE,P(u,0.25,0.4),1130,"https://simplestacks.example",36,'m',P(u,0.35,0.5),r=14)
    T(640,500,"what happens behind the padlock?",u,0.6,'b',46,ORANGE)
def h02(t,u):
    items=["Networks","IP","DNS","TCP/UDP","Ports","OSI","HTTPS\n(here)"]
    for i,s in enumerate(items): box(30+i*177,230,180+i*177,360,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,BLUE_P,GREEN_P][i],P(u,0.04+i*0.09,0.12+i*0.09),1140+i,s,24,'b',P(u,0.08+i*0.09,0.18+i*0.09),r=14)
    T(640,490,"the padlock = TLS, near layer 6 of the OSI model",u,0.75,'b',38,ORANGE)
def h03(t,u):
    for i,(s,fc) in enumerate([("1. A quick look at HTTP",BLUE_P),("2. The problem with plain HTTP",RED_P),("3. Encryption, keys, certificates",YEL_P),("4. The TLS handshake, step by step",GREEN_P),("5. Real world and developer tips",PURPLE_P),("6. A demo and a quiz",ORANGE_P)]):
        chip(240,95+i*88,1040,165+i*88,fc,u,0.04+i*0.13,1150+i,s,32,'b')
# ---------- HTTP
def h04(t,u):
    brw(u,0.05,150,300,1160); srv(u,0.1,1130,300,1161)
    arrow((290,250),(980,250),P(u,0.3,0.45),ORANGE,6,1162); T(640,215,"request:  GET /  (give me the home page)",u,0.35,'b',34,ORANGE)
    arrow((980,350),(290,350),P(u,0.55,0.7),GREEN,6,1163); T(640,400,"response:  200 OK  +  the web page",u,0.6,'b',34,GREEN)
    T(640,540,"the browser asks, the server answers",u,0.8,'b',42,INK)
def h05(t,u):
    tn(t,u,[("GET / HTTP/1.1                    <- what you want",WHITE),("Host: simplestacks.example       <- which website",WHITE),("User-Agent: Chrome",WHITE),("Accept: text/html",WHITE)],(80,110,1200,330),0.1,0.14,note=False)
    T(640,440,"a request is just text",u,0.75,'b',46,ORANGE); T(640,510,"request line  +  headers",u,0.85,'h',36,GRAY)
def h06(t,u):
    tn(t,u,[("HTTP/1.1 200 OK                   <- status",WHITE),("Content-Type: text/html           <- header",WHITE),("",WHITE),("<html><h1>Hello!</h1></html>      <- body",WHITE)],(80,110,1200,330),0.1,0.14,note=False)
    T(640,440,"the body is the web page itself",u,0.75,'b',46,ORANGE); T(640,510,"your browser reads the HTML and draws it",u,0.85,'h',36,GRAY)
def h07(t,u):
    rows(u,["200   OK: success","301   Moved: go to the new address","404   Not Found","500   Server error"],140,900,130,105,80,0.06,0.2,34,(GREEN_P,BLUE_P,YEL_P,RED_P))
    T(1070,230,"first digit\ntells the story",u,0.7,'b',34,ORANGE); T(1070,400,"2 ok   3 move\n4 you   5 server",u,0.82,'h',30,GRAY)
def h08(t,u):
    brw(u,0.03,130,230,1170); srv(u,0.08,1150,230,1171); draw_ic(ic_cloud,P(u,0.15,0.25),640,220,1172,170,62); T(640,220,"Wi-Fi, ISP, other networks",u,0.22,'h',26,GRAY)
    arrow((260,215),(450,215),P(u,0.28,0.38),GRAY,4,1173); arrow((830,215),(1030,215),P(u,0.4,0.5),GRAY,4,1174)
    chip(170,350,1110,420,RED_P,u,0.5,1175,"user=anita   password=1234    (readable text)",30,'m')
    spy(u,0.7,430,470,850,540,1176,"anyone on the path can read it!")
def h09(t,u):
    rows(u,["1  Eavesdropping: someone reads your data","2  Tampering: someone changes it on the way","3  Impersonation: someone pretends to be your bank"],100,1180,150,130,90,0.05,0.25,34,(RED_P,YEL_P,ORANGE_P),[0,0,0],1190)
    T(640,560,"we need a fix for all three",u,0.85,'b',44,ORANGE)
def h10(t,u):
    box(60,170,420,300,YEL_P,P(u,0.05,0.2),1200,"HTTP",64,'b',P(u,0.12,0.25),r=18); T(480,235,"+",u,0.25,'b',80,INK)
    box(540,170,800,300,GREEN_P,P(u,0.3,0.45),1201,"TLS",64,'b',P(u,0.37,0.5),r=18); T(860,235,"=",u,0.5,'b',80,INK)
    box(920,170,1240,300,ORANGE_P,P(u,0.55,0.7),1202,"HTTPS",64,'b',P(u,0.62,0.75),r=18); biglock(1080,440,P(u,0.7,0.85),sd=3)
    T(400,420,"TLS = Transport Layer Security",u,0.82,'b',38,GREEN); T(400,480,"(its old name was SSL)",u,0.9,'h',32,GRAY)
def h11(t,u):
    rows(u,["Privacy:  data is encrypted","Integrity:  any change is detected","Authentication:  the server proves who it is"],140,1140,150,130,90,0.06,0.25,38,(BLUE_P,GREEN_P,YEL_P),[1,1,1],1210)
    T(640,560,"fixes eavesdropping, tampering, impersonation",u,0.85,'h',34,GRAY)
# ---------- keys
def h12(t,u):
    box(40,200,360,310,YEL_P,P(u,0.05,0.15),1220,"hello Ravi",44,'b',P(u,0.1,0.2),r=14); arrow((370,255),(500,255),P(u,0.2,0.3),ORANGE,6,1221); T(435,215,"key",u,0.25,'b',32,ORANGE)
    box(510,200,830,310,RED_P,P(u,0.3,0.4),1222,"x7#Kq!9z",44,'m',P(u,0.35,0.45),r=14); arrow((840,255),(970,255),P(u,0.5,0.6),ORANGE,6,1223); T(905,215,"key",u,0.55,'b',32,ORANGE)
    box(980,200,1260,310,GREEN_P,P(u,0.6,0.7),1224,"hello Ravi",44,'b',P(u,0.65,0.75),r=14)
    T(670,400,"scrambled: random nonsense",u,0.7,'h',32,GRAY); T(640,500,"without the key, nobody can read it",u,0.82,'b',42,ORANGE)
def h13(t,u):
    brw(u,0.04,150,280,1230); srv(u,0.08,1130,280,1231)
    chip(40,120,290,180,YEL_P,u,0.2,1232,"secret key",32,'b'); chip(990,120,1240,180,YEL_P,u,0.3,1233,"same secret key",32,'b')
    arrow((290,260),(990,260),P(u,0.4,0.55),GRAY,5,1234); T(640,225,"same key locks AND unlocks",u,0.45,'b',34,GREEN); T(640,310,"fast!",u,0.55,'h',34,GREEN)
    T(640,480,"but how to send the key safely?",u,0.72,'b',46,RED)
def h14(t,u):
    box(40,130,560,240,GREEN_P,P(u,0.05,0.18),1240,"Public key: share with everyone",32,'b',P(u,0.12,0.25),r=14)
    box(40,290,560,400,RED_P,P(u,0.25,0.38),1241,"Private key: never share",32,'b',P(u,0.32,0.45),r=14)
    biglock(790,320,P(u,0.45,0.6),GREEN_P,True,1)
    T(1060,230,"anyone can\nsnap it shut",u,0.62,'b',34,GREEN); T(1060,400,"only the owner\nhas the key",u,0.75,'b',34,RED)
    T(640,540,"a pair of keys: two different keys that match",u,0.85,'h',34,GRAY)
def h15(t,u):
    rows(u,["Asymmetric: slow, but clever","Symmetric: fast"],60,560,150,200,100,0.05,0.4,34,(BLUE_P,GREEN_P))
    arrow((570,200),(660,200),P(u,0.2,0.3),GRAY,5,1250); chip(670,150,1230,250,YEL_P,u,0.25,1251,"agrees on a secret key",34,'b')
    arrow((570,400),(660,400),P(u,0.6,0.7),GRAY,5,1252); chip(670,350,1230,450,ORANGE_P,u,0.65,1253,"encrypts the real data",34,'b')
    T(640,560,"TLS uses both",u,0.85,'b',46,ORANGE)
# ---------- certificates
def h16(t,u):
    brw(u,0.04,130,300,1260); srv(u,0.12,1130,190,1261,"your bank?")
    box(990,380,1250,470,RED_P,P(u,0.3,0.4),1262,"a thief?",36,'b',P(u,0.36,0.46),r=14)
    arrow((270,270),(980,200),P(u,0.2,0.35),GRAY,4,1263); arrow((270,330),(980,420),P(u,0.4,0.55),GRAY,4,1264)
    chip(480,255,780,315,GREEN_P,u,0.45,1265,"public key",30,'b')
    T(640,550,"how do we know who sent it?",u,0.75,'b',46,RED)
def h17(t,u):
    box(230,100,1050,540,YEL_P,P(u,0.04,0.2),1270,r=18); T(640,150,"CERTIFICATE",u,0.1,'b',44,ORANGE)
    for i,s in enumerate(["Website name:  simplestacks.example","Public key:  3F:A9:C1:...","Valid:  Jan 2026  to  Apr 2026","Issued by:  Let's Encrypt (a CA)","Signature:  verified"]): T(280,230+i*62,s,u,0.2+i*0.14,'h',34,INK,'l')
    tick(960,478,P(u,0.9,0.98),1)
def h18(t,u):
    brw(u,0.04,130,290,1280,"Website owner"); box(480,190,820,390,GREEN_P,P(u,0.15,0.3),1281,"Certificate\nAuthority (CA)\nchecks, then signs",34,'b',P(u,0.25,0.4),r=18)
    arrow((260,290),(470,290),P(u,0.3,0.4),GRAY,5,1282); T(365,250,"I own\nthis site",u,0.35,'h',26,GRAY); arrow((830,290),(940,290),P(u,0.45,0.55),GRAY,5,1283); chip(950,240,1250,340,YEL_P,u,0.5,1284,"signed\ncertificate",30,'b')
    T(640,480,"like a passport office for websites",u,0.7,'b',42,ORANGE); T(640,550,"Let's Encrypt,  DigiCert,  Sectigo",u,0.85,'h',34,GRAY)
def h19(t,u):
    rows(u,["Root CA  (built into your browser)","Intermediate CA","Website certificate"],80,640,130,150,90,0.05,0.22,32,(PURPLE_P,BLUE_P,GREEN_P),sd=1290)
    arrow((360,225),(360,275),P(u,0.2,0.3),GRAY,5,1295); arrow((360,375),(360,425),P(u,0.42,0.52),GRAY,5,1296)
    chip(720,150,1240,290,YEL_P,u,0.6,1297,"your browser already\ntrusts the roots",32,'b'); tick(690,220,P(u,0.68,0.76),0)
    T(980,400,"leads to a trusted root?\nthen the site is trusted",u,0.8,'b',32,GREEN)
def h20(t,u):
    rows(u,["CA signs the certificate with its PRIVATE key","Browser checks it with the CA's PUBLIC key","One letter changed in the certificate"],130,1150,140,135,90,0.05,0.25,32,(BLUE_P,GREEN_P,RED_P),[1,1,0],1300)
    T(640,560,"a fake certificate is easy to spot: the check fails",u,0.88,'b',38,ORANGE)
# ---------- handshake
MS=[(1,"1 Client Hello",BLUE),(-1,"2 Server Hello + cert",GREEN),(0,"3 check certificate",ORANGE),(2,"4 key exchange",PURPLE),(2,"5 Finished",RED)]
def hs(u,n,a=0.05):
    brw(1,0,110,150,1310,"Browser") if False else None
    lap(110,150,1,0,1310,"Browser"); N(ic_rack,1,520,150,1311,"Server",1.0,GREEN_P)
    stroke(wob([(110,230),(110,570)],1312,1),1,GRAY,3); stroke(wob([(520,230),(520,570)],1313,1),1,GRAY,3)
    for i in range(n):
        d,lab,col=MS[i]; y=285+i*68; p=1 if i<n-1 else P(u,a,a+0.12)
        if p<=0: continue
        if d==1: arrow((120,y),(510,y),p,col,5,1320+i)
        elif d==-1: arrow((510,y),(120,y),p,col,5,1320+i)
        elif d==2: arrow((120,y),(510,y),p,col,5,1320+i); arrow((510,y+14),(120,y+14),p,col,5,1330+i)
        else: box(140,y-22,300,y+22,ORANGE_P,p,1320+i,"check!",24,'b',p,r=10)
        text(430 if d==0 else 315,(y if d==0 else y-26),lab,'h',22,INK,p)
def panel(u,title,items,a0=0.25,step=0.17,fcs=(BLUE_P,GREEN_P,YEL_P,PURPLE_P)):
    T(930,125,title,u,0.2,'b',44,ORANGE)
    rows(u,items,620,1250,170,100,80,a0,step,28,fcs,sd=1340)
def h21(t,u):
    brw(u,0.04,170,300,1350); srv(u,0.08,1110,300,1351)
    arrow((300,260),(980,260),P(u,0.25,0.4),BLUE,5,1352); arrow((980,340),(300,340),P(u,0.4,0.55),GREEN,5,1353)
    chip(380,130,900,190,YEL_P,u,0.55,1354,"a short conversation at the start",30,'b'); chip(380,400,900,460,GREEN_P,u,0.7,1355,"agree how to protect the connection",30,'b'); T(640,540,"takes only milliseconds",u,0.85,'b',40,ORANGE)
def h22(t,u): hs(u,1,0.08); panel(u,"Client Hello",["TLS versions I support","encryption methods I know","a random number","the website name I want"])
def h23(t,u): hs(u,2,0.08); panel(u,"Server Hello",["I choose this TLS version","I choose this method","my random number","my certificate + public key"],fcs=(GREEN_P,GREEN_P,YEL_P,YEL_P))
def h24(t,u):
    hs(u,3,0.08); T(930,125,"Browser checks",u,0.2,'b',44,ORANGE)
    rows(u,["name matches the website?","still valid today?","signed by a trusted CA?"],620,1250,170,100,80,0.25,0.18,30,(GREEN_P,GREEN_P,GREEN_P),[1,1,1],1360)
    chip(620,480,1250,560,RED_P,u,0.8,1365,"any 'no'  =  browser warning",30,'b'); cross(588,520,P(u,0.86,0.94),5)
def h25(t,u): hs(u,4,0.08); panel(u,"Key exchange",["both sides make the SAME secret key","the key is never sent","a clever math trick","like mixing paint colors"],fcs=(GREEN_P,YEL_P,PURPLE_P,ORANGE_P))
def h26(t,u):
    chip(420,95,860,155,YEL_P,u,0.04,1370,"same public paint: yellow",30,'b')
    chip(60,200,600,270,ORANGE_P,u,0.14,1371,"+ my secret red  =  orange mix",28,'b'); chip(680,200,1220,270,GREEN_P,u,0.14,1372,"+ my secret blue  =  green mix",28,'b')
    arrow((600,300),(680,360),P(u,0.3,0.4),GRAY,4,1373); arrow((680,300),(600,360),P(u,0.3,0.4),GRAY,4,1374); T(640,285,"swap",u,0.33,'h',26,GRAY)
    chip(60,380,600,450,BROWN_P,u,0.45,1375,"green mix + my red  =  brown",28,'b'); chip(680,380,1220,450,BROWN_P,u,0.45,1376,"orange mix + my blue  =  brown",28,'b')
    T(640,520,"same secret color!  the spy saw only the mixtures",u,0.75,'b',38,ORANGE)
def h27(t,u):
    hs(u,5,0.05); T(930,125,"Finished",u,0.2,'b',44,ORANGE)
    rows(u,["both say: Finished","check that all matches","all data is now encrypted"],620,1250,170,75,62,0.25,0.18,30,(BLUE_P,GREEN_P,YEL_P),sd=1380); biglock(930,490,P(u,0.65,0.85),sd=7)
# ---------- tunnel
def h28(t,u):
    brw(u,0.04,130,260,1390); srv(u,0.08,1150,260,1391)
    box(290,200,990,320,GREEN_P,P(u,0.2,0.35),1392,"a7F#k9Lq2!x   Zp3@w8Rt   m5$Hd0",34,'m',P(u,0.3,0.45),r=30)
    T(640,170,"encrypted tunnel",u,0.35,'b',34,GREEN)
    spy(u,0.55,400,400,880,470,1393,"spy sees only scrambled bytes")
    T(640,550,"the HTTP request and response travel inside",u,0.8,'b',38,ORANGE)
def h29(t,u):
    for i,(s,sub,fc) in enumerate([("1  TCP\nhandshake","SYN, SYN-ACK, ACK",GREEN_P),("2  TLS\nhandshake","hello, certificate, keys",PURPLE_P),("3  Encrypted\nHTTP","GET /  and  200 OK",ORANGE_P)]):
        x=70+i*400; box(x,170,x+320,320,fc,P(u,0.05+i*0.25,0.15+i*0.25),1400+i,s,40,'b',P(u,0.1+i*0.25,0.2+i*0.25),r=18); T(x+160,385,sub,u,0.2+i*0.25,'h',30,GRAY)
        if i<2: arrow((x+330,245),(x+390,245),P(u,0.15+i*0.25,0.25+i*0.25),GRAY,6,1405+i)
    T(640,520,"each step builds on the one before",u,0.85,'b',42,ORANGE)
def h30(t,u):
    rows(u,["7  Application:  HTTP","6  TLS  (the padlock)","4  Transport:  TCP"],60,700,130,100,80,0.05,0.2,32,((255,214,214),(255,229,200),(205,238,215)),sd=1410)
    chip(790,160,1240,250,BLUE_P,u,0.55,1415,"HTTP:   port 80",34,'b'); chip(790,290,1240,380,GREEN_P,u,0.7,1416,"HTTPS:  port 443",34,'b')
    T(640,520,"TLS sits between transport and application",u,0.85,'h',34,GRAY)
def h31(t,u):
    rows(u,["faster: handshake needs 1 round trip","more secure: weak methods removed"],140,1140,130,110,80,0.05,0.25,34,(GREEN_P,GREEN_P),[1,1],1420)
    chip(140,370,1140,450,RED_P,u,0.6,1425,"SSL and early TLS: retired",34,'b'); cross(108,410,P(u,0.66,0.74),3)
    T(640,540,"modern browsers use TLS 1.3",u,0.82,'b',44,ORANGE)
# ---------- reality
def h32(t,u):
    box(40,130,620,420,RED_P,P(u,0.05,0.2),1430,r=18); T(330,170,"HTTP",u,0.1,'b',42,RED); T(330,260,"user=anita\npassword=1234",u,0.2,'m',32,INK); T(330,370,"spy reads everything",u,0.3,'h',32,RED)
    box(660,130,1240,420,GREEN_P,P(u,0.4,0.55),1431,r=18); T(950,170,"HTTPS",u,0.45,'b',42,GREEN); T(950,260,"x9#Qz!7Lp\nK2@w8Rt5",u,0.55,'m',32,INK); T(950,370,"spy sees scrambled bytes",u,0.65,'h',32,GREEN)
    T(640,510,"still visible: which server, and roughly how much data",u,0.82,'h',34,GRAY)
def h33(t,u):
    chip(140,110,1140,185,GREEN_P,u,0.05,1440,"padlock = the connection is private",34,'b'); tick(108,148,P(u,0.12,0.2),0)
    chip(140,215,1140,290,RED_P,u,0.28,1441,"padlock  ≠  the website is honest",34,'b'); cross(108,252,P(u,0.35,0.43),1)
    box(200,350,1080,430,WHITE,P(u,0.55,0.7),1442,"https://my-bank-login.example",34,'m',P(u,0.65,0.8),r=14); lock(250,392,P(u,0.6,0.7))
    T(640,500,"a scam site can have a padlock too",u,0.78,'b',38,RED); T(640,560,"always check the web address",u,0.88,'b',40,ORANGE)
def h34(t,u):
    box(180,100,1100,540,RED_P,P(u,0.04,0.2),1450,r=18); T(640,160,"Your connection is not private",u,0.1,'b',46,RED)
    for i,s in enumerate(["certificate expired","name does not match the site","CA is not trusted"]): T(300,260+i*70,s,u,0.25+i*0.15,'h',36,INK,'l'); cross(260,260+i*70,P(u,0.3+i*0.15,0.38+i*0.15),i)
    T(640,490,"do not click through, especially on login pages",u,0.8,'b',34,RED)
def h35(t,u):
    rows(u,["free certificates","issued automatically","valid 90 days, renewed by tools"],200,1080,130,110,80,0.05,0.22,34,(GREEN_P,BLUE_P,YEL_P),[1,1,1],1460)
    T(640,500,"Let's Encrypt: why almost every site uses HTTPS now",u,0.8,'b',38,ORANGE)
def h36(t,u):
    tn(t,u,[("$ curl -I http://example.com",GREEN_T),("HTTP/1.1 301 Moved Permanently",WHITE),("Location: https://example.com/    <- go to HTTPS",WHITE),("Strict-Transport-Security: max-age=31536000   <- HSTS",WHITE)],(40,110,1240,350),0.08,0.16)
    T(640,450,"HSTS: \"always use HTTPS for this site\"",u,0.78,'b',40,ORANGE); T(640,520,"prevents downgrade attacks",u,0.88,'h',34,GRAY)
def h37(t,u):
    box(180,100,1100,300,WHITE,P(u,0.04,0.18),1470,r=14); T(640,140,"https://shop.example   (a secure page)",u,0.1,'m',30,INK); lock(230,140,P(u,0.1,0.18))
    chip(260,185,1020,235,GREEN_P,u,0.25,1471,"style.css  loaded over HTTPS",28,'b'); tick(228,210,P(u,0.3,0.38),0)
    chip(260,250,1020,300,RED_P,u,0.45,1472,"ad.js  loaded over plain HTTP",28,'b'); cross(228,275,P(u,0.5,0.58),1)
    T(640,380,"mixed content: blocked or warned by browsers",u,0.65,'b',38,RED); T(640,460,"one weak link can break the protection",u,0.8,'b',38,ORANGE)
# ---------- demo
def h38(t,u):
    box(120,100,1160,165,WHITE,P(u,0.05,0.15),1480,r=30); lock(175,132,P(u,0.1,0.2)); T(240,132,"https://example.com",u,0.15,'m',28,INK,'l')
    box(120,200,760,500,YEL_P,P(u,0.25,0.4),1481,r=14)
    for i,s in enumerate(["Connection is secure","Certificate is valid","Issued to:  example.com","Issued by:  Let's Encrypt","Expires:  Mar 2027"]): T(160,245+i*58,s,u,0.35+i*0.1,'h',30,INK,'l')
    T(980,320,"click the\npadlock to\ninspect",u,0.75,'b',42,ORANGE)
def h39(t,u):
    tn(t,u,[("$ curl -v https://example.com",GREEN_T),("* TLSv1.3 (OUT), Client hello      <- step 1",WHITE),("* TLSv1.3 (IN), Server hello       <- step 2",WHITE),("* Server certificate: example.com",WHITE),("* issuer: Let's Encrypt",WHITE),("> GET / HTTP/1.1",WHITE),("< HTTP/1.1 200 OK",WHITE)],(40,100,1240,420),0.06,0.1)
    T(640,490,"the handshake, then the encrypted HTTP",u,0.85,'b',38,ORANGE)
def h40(t,u):
    tn(t,u,[("$ openssl s_client -connect example.com:443 </dev/null \\",GREEN_T),("    | openssl x509 -noout -subject -issuer -dates",GREEN_T),("subject=CN = example.com",WHITE),("issuer=C = US, O = Let's Encrypt",WHITE),("notBefore=Dec  1 00:00:00 2026 GMT",WHITE),("notAfter=Mar  1 00:00:00 2027 GMT",WHITE)],(40,110,1240,400),0.06,0.12)
    T(640,480,"subject, issuer, and dates",u,0.85,'b',40,ORANGE)
def h41(t,u):
    brw(u,0.03,130,190,1490,"You"); N(ic_router,P(u,0.1,0.2),640,190,1491,"cafe Wi-Fi",P(u,0.18,0.26)); srv(u,0.15,1150,190,1492)
    arrow((260,185),(530,185),P(u,0.25,0.35),GRAY,4,1493); arrow((750,185),(1040,185),P(u,0.3,0.4),GRAY,4,1494)
    chip(140,330,1140,400,RED_P,u,0.45,1495,"HTTP:   the spy on the same Wi-Fi reads everything",32,'b'); cross(108,365,P(u,0.52,0.6),0)
    chip(140,430,1140,500,GREEN_P,u,0.65,1496,"HTTPS:   the spy sees only scrambled bytes",32,'b'); tick(108,465,P(u,0.72,0.8),1)
def h42(t,u): checklist(u,["Use HTTPS everywhere","Redirect HTTP to HTTPS","Renew certificates before they expire","Use TLS 1.2 or higher","Never ignore certificate errors in code"],200,110,95,0.05,0.16,[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P],32)
def h43(t,u):
    text(640,128,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. What does the S in HTTPS stand for?","2. Which key do you share: public or private?","3. Who signs a website's certificate?","4. Which port does HTTPS use?"]): chip(100,170+i*105,1180,250+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.12+i*0.2,1500+i,s,34,'b')
def h44(t,u):
    for i,s in enumerate(["1. Secure","2. The public key","3. A Certificate Authority (CA)","4. Port 443"]): chip(130,130+i*105,1150,210+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.06+i*0.2,1510+i,s,36,'b'); tick(95,170+i*105,P(u,0.12+i*0.2,0.2+i*0.2),i)
    T(640,580,"how many did you get right?",u,0.85,'b',42,ORANGE)
def h45(t,u):
    for i,(a,b) in enumerate([("padlock = a safe website","only a private connection"),("HTTPS hides which site you visit","the server is still visible"),("HTTPS is slow","TLS adds only a tiny delay")]):
        y=130+i*150; chip(80,y,600,y+100,(255,215,210),u,0.06+i*0.26,1520+i,a,28,'b'); cross(55,y+50,P(u,0.1+i*0.26,0.18+i*0.26),i); arrow((605,y+50),(690,y+50),P(u,0.16+i*0.26,0.22+i*0.26),GRAY,4,1525+i); chip(695,y,1220,y+100,GREEN_P,u,0.2+i*0.26,1530+i,b,28,'b')
def h46(t,u): checklist(u,["HTTP is plain text: anyone can read it","HTTPS = HTTP + TLS","TLS gives privacy, integrity, identity","asymmetric keys agree on a secret","symmetric keys encrypt the data","certificates signed by CAs prove identity","the handshake sets it up in milliseconds"],200,95,78,0.04,0.12,[BLUE_P,GREEN_P,YEL_P,ORANGE_P],28)
def h47(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: how REST APIs work",u,0.55,'b',40,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"h{i:02d}":globals()[f"h{i:02d}"] for i in range(1,48)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"h{i:02d}"]=s
_h(4,7,"A quick look at HTTP"); _h(8,9,"The problem"); _h(10,11,"HTTPS = HTTP + TLS"); _h(12,15,"Encryption and keys"); _h(16,20,"Certificates"); _h(21,27,"The TLS handshake"); _h(28,31,"Putting it together"); _h(32,37,"In the real world"); _h(38,41,"Demo"); _h(42,47,"Wrap up")
