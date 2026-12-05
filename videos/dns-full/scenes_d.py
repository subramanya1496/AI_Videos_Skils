from ip_base import *
import math
def tick(x,y,p,sd=0): stroke(wob([(x-18,y),(x-6,y+15),(x+20,y-18)],700+sd,0.6),p,GREEN,7)
def cross(x,y,p,sd=0):
    stroke(wob([(x-16,y-16),(x+16,y+16)],710+sd,0.6),clamp(p*2),RED,7); stroke(wob([(x+16,y-16),(x-16,y+16)],711+sd,0.6),clamp(p*2-1),RED,7)
def chip(x0,y0,x1,y1,fc,u,a,sd,s,size=28,kind='h',col=INK):
    p=P(u,a,a+0.07); box(x0,y0,x1,y1,fc,p,sd,r=10)
    if p>=1: text((x0+x1)/2,(y0+y1)/2,s,kind,size,col,P(u,a+0.06,a+0.14))
def T(x,y,s,u,a,kind='h',size=30,col=INK,al='c',d=0.08): text(x,y,s,kind,size,col,P(u,a,a+d),al)
def tn(t,u,lines,box_=(220,130,1060,520),a=0.1,step=0.1,note=True,sd=900):
    x0,y0,x1,y1=box_; pt=P(u,a-0.06,a); term(x0,y0,x1,y1,pt,sd)
    if pt>=1:
        for i,(s,c) in enumerate(lines): text(x0+24,y0+62+i*34,s,'m',22,c,P(u,a+i*step,a+i*step+step*0.9),'l')
        if note: text(x1-14,y1-18,"(illustrative output)",'h',20,GREY_T,P(u,0.9,0.97),'r')
PURPLE=(130,100,200)
def lock(cx,cy,p,col=GREEN):
    if p<=0: return
    stroke([(cx-14,cy-4),(cx-14,cy-20),(cx-6,cy-30),(cx+6,cy-30),(cx+14,cy-20),(cx+14,cy-4)],p,INK,5); box(cx-22,cy-4,cx+22,cy+30,col,p,int(cx)%50,r=6)
BRz=(150,330); RSz=(520,330); ROz=(1020,150); TLz=(1020,335); AUz=(1020,520)
def amap(hl=(),show=('b','r','o','t','a'),lines=True):
    if 'b' in show: browser(1,1.0)
    if 'r' in show: resolver(1,False)
    if 'o' in show: server(ROz,ORANGE_P,1,"Root server",0,60,24)
    if 't' in show: server(TLz,PURPLE_P,1,".com TLD server",0,61,24)
    if 'a' in show: server(AUz,GREEN_P,1,"Authoritative server",0,62,24)
    if lines:
        arrow((245,330),(425,330),1,GRAY,3,77)
        for i,s in enumerate((ROz,TLz,AUz)): arrow((610,330),(935,s[1]),1,GRAY,3,78+i)
    for i,(c,n) in enumerate(zip("bota",("Browser","Root","TLD","Auth"))): pass
# ---------- intro
def d01(t,u):
    text(640,125,"What happens when you\ntype google.com?",'b',76,INK,P(t,0.2,1.6))
    box(280,260,1000,340,WHITE,P(u,0.1,0.2),1,r=20); text(330,300,"google.com",'m',40,INK,P(u,0.2,0.45),'l')
    laptop(300,470,P(u,0.3,0.42),2); arrow((380,470),(560,470),P(u,0.4,0.5),GRAY,4,3)
    box(600,430,980,510,(255,253,246),P(u,0.5,0.6),4,r=24); text(790,470,"page appears!",'b',40,GREEN,P(u,0.55,0.66))
    bubble(300,385,"where is\nGoogle?",YEL_P,ORANGE,26) if u>0.72 else None
    text(640,585,"(your computer has no idea where Google is)",'h',28,GRAY,P(u,0.76,0.94))
def d02(t,u):
    text(420,200,"DNS",'b',190,BLUE,P(u,0.05,0.2)); text(420,330,"Domain Name System",'h',46,INK,P(u,0.2,0.4))
    draw_ic(ic_cloud,P(u,0.3,0.45),900,210,3,150,70)
    for i,(x,y) in enumerate([(790,230),(850,185),(920,235),(980,195),(900,150)]):
        if u>0.4+i*0.04: dot_=CTX.d.ellipse([(x-9)*S,(y-9)*S,(x+9)*S,(y+9)*S],fill=ORANGE)
    draw_ic(ic_clock,P(u,0.6,0.72),480,450,4,44); text(840,450,"answers in milliseconds",'b',44,GREEN,P(u,0.66,0.84))
    text(640,570,"again and again, all day long",'h',34,GRAY,P(u,0.82,0.96))
def d03(t,u):
    for i,(s,fc) in enumerate([("Follow one request",BLUE_P),("Meet every server",GREEN_P),("Look at the records",YEL_P),("Run real commands",PURPLE_P)]):
        a=0.06+i*0.2; chip(300,130+i*110,980,215+i*110,fc,u,a,10+i,f"{i+1}.  {s}",44,'b')
    T(640,605,"about 15 minutes. Let's go!",u,0.86,'b',44,ORANGE)
# ---------- why
def d04(t,u):
    laptop(250,250,P(u,0.04,0.16),20); text(250,330,"Computers love numbers",'b',36,BLUE,P(u,0.14,0.28))
    box(120,380,380,460,WHITE,P(u,0.2,0.3),21,r=14); text(250,420,"203.0.113.7",'m',34,INK,P(u,0.28,0.42))
    text(1030,230,"Humans\nforget numbers",'b',44,ORANGE,P(u,0.4,0.56)); box(900,330,1160,410,WHITE,P(u,0.5,0.6),22,r=14); text(1030,370,"google.com",'m',34,INK,P(u,0.58,0.7))
    cross(640,420,P(u,0.62,0.74),1); T(640,500,"which one is easier to remember?",u,0.78,'h',36,GRAY)
def d05(t,u):
    pf=P(u,0.04,0.2); box(480,160,800,420,WHITE,pf,30,r=10)
    if pf>=1:
        text(640,190,"HOSTS.TXT",'b',40,INK,P(u,0.18,0.3))
        for i,s in enumerate(["mit      10.0.0.1","sri-nic  10.0.0.2","ucla     10.0.0.3","...      ..."]): text(510,250+i*45,s,'m',24,GRAY,P(u,0.28+i*0.05,0.34+i*0.05),'l')
    for i,(x,y) in enumerate([(150,200),(150,420),(1130,200),(1130,420)]):
        a=0.5+i*0.08; laptop(x,y,P(u,a,a+0.08),31+i); arrow((480 if x<640 else 800,290),(x+(80 if x<640 else -80),y),P(u,a+0.04,a+0.12),GRAY,3,40+i)
    T(640,520,"one central file, copied by everyone",u,0.84,'b',40,ORANGE)
def d06(t,u):
    pf=P(u,0.04,0.2); box(150,120,430,560,WHITE,pf,50,r=10)
    if pf>=1:
        for i in range(int(2+ 9*ease(P(u,0.15,0.6)))): text(170,150+i*34,f"host{i:02d}   10.0.{i}.1",'m',20,GRAY,1.0,'l')
    for i in range(9):
        x=640+(i%3)*150; y=170+(i//3)*120; a=0.3+i*0.04; laptop(x,y,P(u,a,a+0.06),51+i)
    T(790,95,"thousands of machines, changing daily",u,0.4,'b',36,BLUE)
    cross(300,330,P(u,0.72,0.84),2); T(790,560,"one file could not keep up",u,0.82,'b',42,RED)
def d07(t,u):
    box(80,170,400,330,(255,230,225),P(u,0.04,0.14),60,r=14); text(240,225,"One giant\nfile",'b',40,INK,P(u,0.1,0.2)); cross(240,300,P(u,0.18,0.28),3)
    arrow((420,250),(560,250),P(u,0.28,0.36),GRAY,4,61); text(490,215,"1980s",'b',34,ORANGE,P(u,0.3,0.4))
    for i in range(12):
        x=620+(i%4)*160; y=170+(i//4)*95; a=0.34+i*0.03; draw_ic(ic_rack,P(u,a,a+0.06),x+50,y+40,62+i,GREEN_P) if False else box(x,y,x+120,y+68,GREEN_P if i%3 else BLUE_P,P(u,a,a+0.06),62+i,r=8)
    T(900,470,"a distributed database",u,0.62,'b',44,GREEN)
    T(640,560,"described in RFC 1034 and RFC 1035 - still used today",u,0.78,'h',32,GRAY)
def d08(t,u):
    pb=P(u,0.04,0.2); box(300,150,800,520,YEL_P,pb,70,r=18)
    if pb>=1:
        text(550,200,"PHONE BOOK",'b',50,INK,P(u,0.18,0.3)); T(550,300,"google.com   -> 203.0.113.7",u,0.3,'m',22); T(550,360,"example.org  -> 198.51.100.4",u,0.38,'m',22); T(550,420,"mysite.in    -> 192.0.2.55",u,0.46,'m',22)
    for i,(s,fc) in enumerate([(".com",BLUE_P),(".org",GREEN_P),(".in",ORANGE_P),(".uk",PURPLE_P)]): chip(840,170+i*90,1010,235+i*90,fc,u,0.52+i*0.07,71+i,s,36,'b')
    T(920,560,"split into chapters, each kept by\na different publisher",u,0.84,'h',30,GRAY)
# ---------- hierarchy
def d09(t,u):
    s="www.google.com."; x0=640-tw(s,'m',72)/2; wc=tw("w",'m',72)
    parts=[("www",0,3,BLUE),(".",3,1,GRAY),("google",4,6,GREEN),(".",10,1,GRAY),("com",11,3,ORANGE),(".",14,1,RED)]
    for txt_,st,ln,col in parts: text(x0+st*wc,200,txt_,'m',72,col,P(u,0.04,0.2),'l')
    for i,(lab,idx,col,a) in enumerate([("root (the hidden dot)",14.5,RED,0.34),("TLD",12.5,ORANGE,0.5),("domain",7,GREEN,0.64),("subdomain",1.5,BLUE,0.78)]):
        cx=x0+idx*wc; arrow((cx,250),(cx,[440,380,330,330][i]),P(u,a,a+0.08),col,4,80+i); T(1250 if i==0 else cx,[475,415,365,365][i],lab,u,a+0.04,'b',32,col,'r' if i==0 else 'c')
    T(640,520,"read it from right to left",u,0.86,'h',38,GRAY)
def d10(t,u):
    box(570,110,710,170,RED if False else ORANGE_P,P(u,0.04,0.12),90,"root  ( . )",30,'b',1.0)
    tl=[(".com",250),(".org",470),(".in",690),(".uk",910)]
    for i,(s,x) in enumerate(tl):
        a=0.14+i*0.06; arrow((640,175),(x+60,250),P(u,a,a+0.06),GRAY,3,91+i); chip(x,250,x+120,310,PURPLE_P,u,a+0.02,95+i,s,30,'b')
    arrow((310,315),(310,390),P(u,0.4,0.48),GRAY,3,100); chip(210,395,420,455,GREEN_P,u,0.44,101,"google.com",30,'b')
    arrow((310,460),(310,515),P(u,0.54,0.62),GRAY,3,102); chip(200,520,430,580,BLUE_P,u,0.58,103,"www.google.com",28,'b')
    T(800,440,"top level domains",u,0.3,'b',34,ORANGE,'l'); T(800,500,"second level (owner picks)",u,0.5,'b',34,GREEN,'l'); T(800,560,"subdomains (owner creates)",u,0.66,'b',34,BLUE,'l')
def d11(t,u):
    for i,(s,fc,sub) in enumerate([("Root","\u0000",""),(".com",PURPLE_P,"delegates .com"),("google.com",GREEN_P,"delegates google.com"),("Google",BLUE_P,"decides everything below")]):
        pass
    items=[("Root ( . )",ORANGE_P,"manages the top level"),(".com",PURPLE_P,"manages every .com domain"),("google.com",GREEN_P,"manages everything below it")]
    for i,(s,fc,sub) in enumerate(items):
        a=0.06+i*0.26; y=140+i*165; chip(200,y,520,y+90,fc,u,a,110+i,s,40,'b'); T(560,y+45,sub,u,a+0.1,'h',34,GRAY,'l')
        if i<2: arrow((360,y+95),(360,y+160),P(u,a+0.12,a+0.2),ORANGE,4,120+i); T(240,y+130,"delegates",u,a+0.14,'b',26,ORANGE,'r')
    T(640,610,"delegation keeps DNS scalable",u,0.84,'b',40,INK)
# ---------- cast
def d12(t,u):
    box(80,200,560,420,BLUE_P,P(u,0.04,0.16),130,r=18); text(320,235,"Your computer",'b',34,INK,P(u,0.12,0.2))
    draw_ic(ic_browser,P(u,0.14,0.26),200,330,131); chip(310,300,540,380,YEL_P,u,0.3,132,"stub resolver\n(in your OS)",24)
    arrow((570,310),(760,310),P(u,0.5,0.6),GRAY,4,133); T(665,275,"asks",u,0.56,'b',32,ORANGE)
    draw_ic(ic_cloud,P(u,0.56,0.68),950,310,134,150,66); text(950,310,"someone\nelse",'b',40,INK,P(u,0.66,0.76))
    T(640,540,"it does not do the hard work",u,0.84,'h',38,GRAY)
def d13(t,u):
    resolver(P(u,0.04,0.16),True,(300,300)); 
    T(300,470,"does the legwork + remembers answers",u,0.26,'b',34,ORANGE)
    for i,(s,sub,fc) in enumerate([("Your ISP","default",YEL_P),("Google","8.8.8.8",BLUE_P),("Cloudflare","1.1.1.1",GREEN_P)]):
        a=0.4+i*0.14; chip(700,170+i*110,1180,250+i*110,fc,u,a,140+i,f"{s}   {sub}",34,'b')
    T(940,130,"who runs it?",u,0.36,'b',40,INK)
    T(940,560,"you can choose your own",u,0.84,'h',32,GRAY)
def d14(t,u):
    T(640,110,"Root servers",u,0.04,'b',60,ORANGE)
    for i,l in enumerate("ABCDEFGHIJKLM"):
        a=0.12+i*0.035; x=190+(i%7)*140; y=190+(i//7)*95; chip(x,y,x+110,y+70,ORANGE_P,u,a,150+i,l+" root",28,'b')
    T(640,420,"13 names  =  many hundreds of machines worldwide",u,0.62,'b',38,INK)
    T(640,500,"they don't know google.com...",u,0.74,'h',34,GRAY); T(640,550,"but they know who runs every TLD",u,0.86,'h',34,GREEN)
def d15(t,u):
    server((300,300),PURPLE_P,P(u,0.04,0.2),".com TLD servers",0,160,34)
    box(600,150,1200,500,WHITE,P(u,0.2,0.32),161,r=14); T(900,190,"every .com domain...",u,0.3,'b',34,PURPLE)
    for i,(a_,b_) in enumerate([("example.com","its name servers"),("mysite.com","its name servers"),("google.com","its name servers")]):
        T(640,270+i*70,a_,u,0.38+i*0.1,'m',26,INK,'l'); T(900,270+i*70,"->  "+b_,u,0.42+i*0.1,'h',28,GRAY,'l')
    T(900,560,"a pointer to the right name servers",u,0.86,'b',38,ORANGE)
def d16(t,u):
    server((300,280),GREEN_P,P(u,0.04,0.2),"Authoritative server",0,170,26)
    pb=P(u,0.2,0.32); box(600,140,1220,420,(255,253,246),pb,171,r=14)
    if pb>=1:
        T(910,180,"records for the domain",u,0.3,'b',34,GREEN)
        for i,s in enumerate(["google.com   A     203.0.113.46","google.com   MX    ...","google.com   TXT   ..."]): T(630,250+i*55,s,u,0.38+i*0.08,'m',22,INK,'l')
    box(640,460,1180,540,YEL,P(u,0.7,0.8),172,r=16); T(910,500,"the FINAL answer",u,0.78,'b',44,INK)
    T(300,500,"your own, a host, or a DNS service",u,0.58,'h',28,GRAY)
# ---------- journey
def d17(t,u):
    amap(show=('b','r'),lines=True) if False else None
    browser(1,P(u,0.04,0.2),(250,300)); T(250,420,"Browser",u,0.1,'b',38,INK)
    bubble(480,230,"google.com?",WHITE,BLUE,32) if u>0.2 else None
    pc=P(u,0.3,0.4); box(620,240,1000,380,YEL_P,pc,180,r=14)
    if pc>=1:
        T(810,275,"browser cache",u,0.4,'b',36,INK); T(810,335,"google.com = 203.0.113.46",u,0.5,'m',20,GRAY)
    tick(1060,310,P(u,0.62,0.72)); T(810,450,"found! journey over",u,0.72,'b',46,GREEN)
    T(640,555,"(if it looked it up a moment ago)",u,0.84,'h',30,GRAY)
def d18(t,u):
    chip(100,160,500,250,YEL_P,u,0.06,190,"OS cache",40,'b'); cross(550,205,P(u,0.2,0.3),3)
    chip(100,300,500,390,BLUE_P,u,0.3,191,"hosts file (manual overrides)",30,'b'); cross(550,345,P(u,0.44,0.54),4)
    T(300,440,"still nothing...",u,0.54,'b',40,RED)
    chip(720,160,1180,250,PURPLE_P,u,0.6,192,"stub resolver",40,'b'); arrow((950,260),(950,390),P(u,0.7,0.8),ORANGE,5,193)
    resolver(P(u,0.76,0.86),False,(950,470)); T(1130,330,"asks",u,0.8,'b',34,ORANGE)
def d19(t,u):
    amap(show=('b','r'),lines=False); arrow((245,330),(425,330),1,GRAY,3,77)
    packet(u,0.08,0.3,0.4,(245,330),(425,330),"google.com?",'q',(0,-50))
    pc=P(u,0.4,0.5); box(430,130,760,200,WHITE,pc,200,r=12)
    if pc>=1: T(595,165,"resolver cache: empty",u,0.5,'h',28,INK); cross(790,165,P(u,0.62,0.72),5)
    T(870,330,"Many users share a resolver,\nso it is often already cached",u,0.74,'h',30,GRAY,'l') if False else None
    T(640,520,"we assume the cache is empty",u,0.78,'b',42,ORANGE)
def d20(t,u):
    amap(show=('b','r','o'),lines=False); arrow((610,330),(935,150),1,GRAY,3,78)
    packet(u,0.06,0.3,0.34,(610,330),(935,150),"google.com?",'q',(0,-44)); packet(u,0.4,0.62,0.7,(935,150),(610,330),"Ask the .com\nservers",'r',(0,-34))
    T(790,215,"referral",u,0.6,'b',34,ORANGE); T(640,590,"\"I don't know, but they do\"",u,0.76,'h',34,GRAY)
def d21(t,u):
    amap(show=('b','r','o','t'),lines=False); arrow((610,330),(935,335),1,GRAY,3,79)
    packet(u,0.06,0.3,0.34,(610,330),(935,335),"google.com?",'q',(0,-44)); packet(u,0.4,0.62,0.7,(935,335),(610,330),"Ask google.com's\nname servers",'r',(0,38))
    T(640,590,"another referral - still no final answer",u,0.76,'h',34,GRAY)
def d22(t,u):
    amap(show=('b','r','a'),lines=False); arrow((610,330),(935,520),1,GRAY,3,80)
    packet(u,0.06,0.3,0.34,(610,330),(935,520),"google.com?",'q',(0,-44)); packet(u,0.4,0.62,0.7,(935,520),(610,330),"A record:\n203.0.113.46",'a',(0,38))
    T(780,575,"the authority itself",u,0.5,'b',34,GREEN); tick(1160,520,P(u,0.66,0.76))
def d23(t,u):
    amap(show=('b','r'),lines=False); arrow((245,330),(425,330),1,GRAY,3,77)
    pc=P(u,0.06,0.2); box(400,140,640,230,YEL_P,pc,210,r=12)
    if pc>=1: T(520,172,"cache",u,0.16,'b',32,INK); T(520,205,"203.0.113.46",u,0.2,'m',18,GRAY)
    packet(u,0.34,0.56,0.64,(425,330),(245,330),"203.0.113.46",'a',(0,-50)); T(150,420,"cached here too",u,0.66,'h',30,GRAY)
    T(640,560,"stored for the next person",u,0.8,'b',42,ORANGE)
def d24(t,u):
    browser(1,1.0,(200,300)); server((1000,300),GREEN_P,P(u,0.06,0.18),"Google's server",0,220,32)
    text(640,230,"203.0.113.46",'m',32,INK,P(u,0.12,0.24)); arrow((300,300),(900,300),P(u,0.2,0.32),GRAY,4,221)
    for i,(s,a) in enumerate([("connect",0.36),("secure session",0.5),("GET the page",0.64)]): T(600,350+i*55,f"{i+1}. {s}",u,a,'b',34,[BLUE,GREEN,ORANGE][i])
    draw_ic(ic_clock,P(u,0.76,0.86),1000,470,222,36); T(1000,540,"a few milliseconds",u,0.82,'b',34,GREEN)
def d25(t,u):
    draw_ic(ic_cloud,P(u,0.04,0.14),640,250,230,200,80); text(640,250,"google.com",'b',48,INK,P(u,0.1,0.2))
    for i,(x,place,ip) in enumerate([(220,"user in India","203.0.113.10"),(1060,"user elsewhere","203.0.113.20")]):
        a=0.24+i*0.2; laptop(x,470,P(u,a,a+0.08),231+i,place,P(u,a+0.06,a+0.12)); arrow((x,420),(640 + (-120 if x<640 else 120),325),P(u,a+0.06,a+0.14),GRAY,3,235+i); T(x,578,ip,u,a+0.1,'m',26,ORANGE)
    T(640,620,"different locations can get different answers",u,0.72,'b',38,INK)
# ---------- recursive vs iterative
def d26(t,u):
    laptop(150,330,P(u,0.04,0.14),240); resolver(P(u,0.1,0.2),False,(520,320))
    arrow((235,330),(425,330),P(u,0.2,0.3),BLUE,5,241); T(330,290,"final answer\nplease",u,0.26,'b',28,BLUE)
    draw_ic(ic_cloud,P(u,0.4,0.5),960,320,242,180,90); T(960,320,"does whatever\nit takes",u,0.5,'b',36,INK)
    arrow((610,330),(790,330),P(u,0.5,0.6),GRAY,3,243)
    T(640,520,"RECURSIVE: \"get me the final answer\"",u,0.7,'b',46,BLUE)
def d27(t,u):
    resolver(P(u,0.04,0.14),False,(200,330))
    for i,(s,sub,fc,y) in enumerate([("Root","\"ask .com\"",ORANGE_P,160),("TLD","\"ask ns of google.com\"",PURPLE_P,330),("Authoritative","\"here is the IP\"",GREEN_P,500)]):
        a=0.2+i*0.2; arrow((300,330),(640,y+30),P(u,a,a+0.08),GRAY,3,250+i); chip(650,y,910,y+70,fc,u,a+0.04,253+i,s,34,'b'); T(940,y+35,sub,u,a+0.12,'h',28,GRAY,'l')
    T(200,470,"ITERATIVE",u,0.8,'b',44,GREEN); T(200,520,"\"your best answer\nright now\"",u,0.84,'h',26,GRAY)
def d28(t,u):
    for i,(s,fc,x) in enumerate([("You",BLUE_P,110),("Assistant\n(recursive)",YEL_P,380),("Receptionist",ORANGE_P,690),("Department",GREEN_P,990)]):
        a=0.06+i*0.17; chip(x-20,250,x+190,350,fc,u,a,260+i,s,30,'b')
        if i<3: arrow((x+195,300),(x+(260 if i==0 else 290 if i==1 else 270)-30,300),P(u,a+0.1,a+0.17),GRAY,4,265+i)
    T(640,170,"find a phone number and call me back",u,0.1,'h',34,BLUE); T(850,430,"\"try this department\"",u,0.5,'h',30,ORANGE); T(640,520,"the assistant follows each pointer",u,0.78,'b',40,INK)
def d29(t,u):
    box(60,130,620,470,BLUE_P,P(u,0.04,0.16),270,r=16); box(660,130,1220,470,GREEN_P,P(u,0.1,0.22),271,r=16)
    T(340,175,"Recursive resolver",u,0.16,'b',42,INK); T(940,175,"Authoritative server",u,0.22,'b',42,INK)
    for i,s in enumerate(["owns no records","finds answers for you","remembers them (cache)"]): T(100,260+i*60,"- "+s,u,0.3+i*0.1,'h',32,INK,'l')
    for i,s in enumerate(["owns the records","for its own domains","never goes searching"]): T(700,260+i*60,"- "+s,u,0.5+i*0.1,'h',32,INK,'l')
    T(640,560,"two different jobs",u,0.86,'b',44,ORANGE)
# ---------- records
def d30(t,u):
    for i,(s,fc) in enumerate([("Name",BLUE_P),("Type",GREEN_P),("Value",YEL_P),("TTL",PURPLE_P)]): chip(120+i*270,130,360+i*270,200,fc,u,0.04+i*0.05,280+i,s,36,'b')
    for i,s in enumerate(["example.com","A","203.0.113.7","300"]): T(240+i*270,260,s,u,0.3+i*0.05,'m',28)
    for i,(s,fc) in enumerate([("A",BLUE_P),("AAAA",GREEN_P),("CNAME",ORANGE_P),("MX",PURPLE_P),("NS",YEL_P),("TXT",BLUE_P),("PTR",GREEN_P)]): chip(90+i*165,380,235+i*165,450,fc,u,0.5+i*0.06,290+i,s,32,'b')
    T(640,530,"each record = a different kind of information",u,0.88,'h',34,GRAY)
def d31(t,u):
    chip(80,140,560,230,BLUE_P,u,0.04,300,"A record",50,'b'); T(320,300,"name  ->  IPv4 address",u,0.16,'h',34,GRAY); box(120,350,520,430,WHITE,P(u,0.2,0.3),301,r=10); T(320,390,"203.0.113.7",u,0.3,'m',32)
    chip(720,140,1200,230,GREEN_P,u,0.4,302,"AAAA record",50,'b'); T(960,300,"name  ->  IPv6 address",u,0.5,'h',34,GRAY); box(740,350,1180,430,WHITE,P(u,0.54,0.64),303,r=10); T(960,390,"2001:db8::7",u,0.62,'m',32)
    T(640,540,"most modern sites have both",u,0.8,'b',42,ORANGE)
def d32(t,u):
    chip(60,200,520,290,ORANGE_P,u,0.04,310,"www.example.com",38,'m'); arrow((530,245),(720,245),P(u,0.2,0.3),ORANGE,5,311); T(625,205,"CNAME",u,0.24,'b',34,ORANGE)
    chip(730,200,1190,290,YEL_P,u,0.3,312,"example.com",38,'m'); arrow((960,300),(960,400),P(u,0.46,0.56),GRAY,5,313); T(1060,350,"A",u,0.5,'b',34,BLUE,'l')
    chip(730,410,1190,500,BLUE_P,u,0.52,314,"203.0.113.7",38,'m'); T(640,580,"\"this name is really that name\"",u,0.74,'h',36,GRAY)
def d33(t,u):
    draw_ic(ic_envelope,P(u,0.04,0.16),220,250,320,200,120); T(220,370,"email for example.com",u,0.14,'h',30,GRAY)
    arrow((340,250),(560,250),P(u,0.2,0.3),GRAY,4,321)
    chip(580,150,1180,230,GREEN_P,u,0.3,322,"10   mail1.example.com",34,'m'); chip(580,290,1180,370,YEL_P,u,0.46,323,"20   backup.example.com",34,'m')
    T(1210,190,"main",u,0.4,'b',30,GREEN,'r') if False else None
    T(880,420,"lower number = higher priority",u,0.6,'b',36,ORANGE); T(640,540,"MX: where to deliver email",u,0.78,'b',44,INK)
def d34(t,u):
    box(60,120,620,500,BLUE_P,P(u,0.04,0.14),330,r=16); box(660,120,1220,500,PURPLE_P,P(u,0.3,0.4),331,r=16)
    T(340,160,"NS record",u,0.12,'b',46,INK); T(940,160,"TXT record",u,0.38,'b',46,INK)
    T(340,250,"who runs this domain's DNS",u,0.18,'h',30,GRAY); T(340,330,"ns1.example.com",u,0.24,'m',28); T(340,380,"ns2.example.com",u,0.3,'m',28); T(340,450,"(how referrals work)",u,0.34,'h',28,ORANGE)
    T(940,250,"free text",u,0.44,'h',30,GRAY); T(940,330,"\"verify-owner=abc123\"",u,0.5,'m',26); T(940,450,"prove ownership / email security",u,0.64,'h',28,ORANGE)
    T(640,570,"NS = who is in charge   TXT = notes",u,0.84,'b',36,INK)
def d35(t,u):
    chip(100,140,560,230,BLUE_P,u,0.04,340,"example.com",44,'m'); chip(100,370,560,460,GREEN_P,u,0.04,341,"203.0.113.7",44,'m')
    arrow((330,240),(330,360),P(u,0.2,0.3),GRAY,4,342); T(220,300,"A",u,0.26,'b',34,BLUE,'r')
    arrow((470,360),(470,240),P(u,0.4,0.5),ORANGE,5,343); T(600,300,"PTR",u,0.46,'b',40,ORANGE,'l')
    T(900,200,"reverse DNS",u,0.56,'b',48,INK); box(660,280,1220,350,WHITE,P(u,0.62,0.72),344,r=10); T(940,315,"7.113.0.203.in-addr.arpa",u,0.7,'m',24)
    T(940,420,"used in email checks and\nnetwork troubleshooting",u,0.8,'h',30,GRAY)
# ---------- caching
def d36(t,u):
    for i,(s,fc,y) in enumerate([("Browser cache",BLUE_P,170),("OS cache",YEL_P,290),("Resolver cache",GREEN_P,410)]): chip(110,y,490,y+90,fc,u,0.06+i*0.12,350+i,s,36,'b')
    draw_ic(ic_clock,P(u,0.5,0.6),720,300,353,60); T(720,390,"TTL",u,0.56,'b',60,ORANGE); T(720,455,"time to live,\nin seconds",u,0.66,'h',32,GRAY)
    T(1030,300,"every record\ncomes with one",u,0.74,'b',40,INK)
    T(640,600,"without caching, the internet would crawl",u,0.86,'h',34,GRAY) if False else None
def d37(t,u):
    T(640,120,"TTL = 300",u,0.04,'b',70,ORANGE)
    pb=P(u,0.14,0.22); box(160,200,1120,260,WHITE,pb,360,r=14)
    if pb>=1:
        w=int(940*(1-ease(P(u,0.22,0.7)))); 
        if w>4: fill(rrect_pts(170,208,170+w,252,8),GREEN_P,(0,0))
    T(160,300,"300 s",u,0.2,'m',26,GRAY,'l'); T(1120,300,"0 s: ask again",u,0.6,'m',26,RED,'r')
    chip(140,380,600,500,BLUE_P,u,0.7,361,"short TTL\nchange quickly",32,'b'); chip(680,380,1140,500,GREEN_P,u,0.78,362,"long TTL\nfewer lookups, faster",32,'b')
    T(640,570,"300 seconds = 5 minutes",u,0.88,'h',32,GRAY)
def d38(t,u):
    text(640,110,"The owner changes the IP address...",'b',48,INK,P(u,0.04,0.2))
    chip(100,170,500,250,BLUE_P,u,0.2,370,"old IP  203.0.113.7",30,'m'); arrow((510,210),(640,210),P(u,0.3,0.38),ORANGE,5,371); chip(650,170,1180,250,GREEN_P,u,0.34,372,"new IP  203.0.113.99",30,'m')
    laptop(280,430,P(u,0.5,0.6),373,"sees old site\n(cached)",P(u,0.58,0.68),RED); laptop(920,430,P(u,0.6,0.7),374,"sees new site",P(u,0.68,0.78),GREEN)
    T(640,610,"until the old caches expire",u,0.84,'b',38,ORANGE)
# ---------- protocols
def d39(t,u):
    laptop(170,320,P(u,0.04,0.14),380); resolver(P(u,0.08,0.18),False,(1000,320))
    packet(u,0.2,0.45,0.5,(250,300),(930,300),"query",'q',(0,-40)); packet(u,0.5,0.72,0.8,(930,350),(250,350),"answer",'a',(0,30))
    chip(440,430,840,520,BLUE_P,u,0.54,381,"UDP  port 53",44,'b'); T(640,570,"light, fast, no connection setup",u,0.8,'h',34,GRAY)
def d40(t,u):
    laptop(170,260,P(u,0.04,0.14),390); resolver(P(u,0.08,0.18),False,(1000,260))
    bubble(640,200,"answer too big\n(truncated)",(255,230,225),RED,28) if u>0.2 else None
    for i,s in enumerate(["SYN","SYN-ACK","ACK"]):
        a=0.34+i*0.1; arrow((300,330+i*0),(900,330),P(u,a,a+0.01),GRAY,1,1) if False else None
    chip(380,330,900,420,GREEN_P,u,0.4,391,"falls back to  TCP  port 53",42,'b')
    T(640,490,"also used for zone transfers between servers",u,0.7,'h',32,GRAY); T(640,560,"UDP first, TCP when needed",u,0.86,'b',40,ORANGE)
def d41(t,u):
    laptop(150,320,P(u,0.04,0.14),400); draw_ic(ic_router,P(u,0.1,0.2),520,320,401); T(520,375,"public Wi-Fi",u,0.16,'h',28,GRAY); resolver(P(u,0.14,0.24),False,(1000,320))
    arrow((240,320),(440,320),P(u,0.24,0.32),GRAY,3,402); arrow((600,320),(910,320),P(u,0.3,0.4),GRAY,3,403)
    bubble(380,260,"google.com?",WHITE,BLUE,26) if u>0.42 else None
    text(520,180,"anyone on the path\ncan read it",'b',36,RED,P(u,0.5,0.62)); cross(520,240,P(u,0.62,0.72),6)
    T(640,540,"classic DNS is not encrypted",u,0.8,'b',44,RED)
def d42(t,u):
    chip(60,130,600,230,BLUE_P,u,0.04,410,"DNS over TLS  (DoT)",42,'b'); T(330,290,"port 853",u,0.16,'m',44,INK); T(330,350,"encrypted queries",u,0.24,'h',32,GRAY)
    chip(680,130,1220,230,GREEN_P,u,0.3,411,"DNS over HTTPS  (DoH)",40,'b'); T(950,290,"port 443",u,0.4,'m',44,INK); T(950,350,"looks like normal web traffic",u,0.48,'h',32,GRAY)
    lock(330,460,P(u,0.56,0.66)); lock(950,460,P(u,0.62,0.72)); T(640,580,"supported by public resolvers like Google and Cloudflare",u,0.8,'h',30,GRAY)
# ---------- security
def d43(t,u):
    resolver(P(u,0.04,0.14),False,(300,300))
    box(560,130,980,210,(255,215,210),P(u,0.14,0.24),420,r=14); T(770,170,"attacker's fake answer",u,0.24,'b',30,RED)
    packet(u,0.3,0.5,0.56,(770,215),(380,300),"198.51.100.66",'r',(0,-30)); 
    box(150,430,450,500,(255,215,210),P(u,0.55,0.65),421,r=12); T(300,465,"poisoned cache",u,0.64,'b',32,RED)
    for i,x in enumerate([700,860,1020]): laptop(x,420,P(u,0.7+i*0.05,0.78+i*0.05),422+i); arrow((x,370),(x-420,330),P(u,0.8,0.9),RED,3,430+i)
    T(900,540,"everyone sent to the wrong place",u,0.88,'b',34,RED)
def d44(t,u):
    T(640,130,"making forgery harder",u,0.04,'b',56,INK)
    chip(120,230,560,330,YEL_P,u,0.14,440,"random source ports",36,'b'); chip(720,230,1160,330,BLUE_P,u,0.3,441,"random query IDs",36,'b')
    T(640,430,"the attacker has to guess more",u,0.5,'h',40,GRAY); tick(640,500,P(u,0.62,0.72))
    T(640,580,"the real fix for forged data: DNSSEC",u,0.76,'b',44,GREEN)
def d45(t,u):
    for i,(s,fc,x) in enumerate([("root",ORANGE_P,110),(".com",PURPLE_P,480),("example.com",GREEN_P,850)]):
        a=0.06+i*0.2; chip(x,170,x+290,250,fc,u,a,450+i,s,36,'b')
        if i<2: arrow((x+295,210),(x+375,210),P(u,a+0.1,a+0.18),ORANGE,4,455+i); T(x+335,175,"signs",u,a+0.12,'h',24,ORANGE)
    T(640,320,"chain of trust",u,0.5,'b',52,INK)
    box(120,380,600,500,WHITE,P(u,0.62,0.72),460,r=12); T(360,420,"authenticity",u,0.7,'b',38,GREEN); T(360,465,"answer was not changed",u,0.74,'h',28,GRAY)
    box(680,380,1160,500,(255,230,225),P(u,0.74,0.84),461,r=12); T(920,420,"NOT encryption",u,0.82,'b',38,RED); T(920,465,"use DoT / DoH for privacy",u,0.88,'h',28,GRAY)
# ---------- demos
def d46(t,u): tn(t,u,[("> nslookup google.com",GREEN_T),("Server:   dns.example.net",WHITE),("Address:  203.0.113.1",WHITE),("",WHITE),("Non-authoritative answer:",GREY_T),("Name:     google.com",WHITE),("Address:  203.0.113.46",WHITE)],(160,110,1120,530),0.1,0.09)
def d47(t,u):
    tn(t,u,[("$ dig google.com",GREEN_T),(";; ANSWER SECTION:",GREY_T),("google.com.   300  IN  A  203.0.113.46",WHITE),("",WHITE),("$ dig google.com   (a bit later)",GREEN_T),("google.com.   245  IN  A  203.0.113.46",WHITE)],(130,110,1150,490),0.1,0.1,sd=910)
    T(640,560,"TTL goes down: that is caching, live",u,0.78,'b',42,ORANGE)
def d48(t,u): tn(t,u,[("$ dig +trace google.com",GREEN_T),(".               IN NS  a.root-servers.net.",WHITE),("                     (root: refers to .com)",GREY_T),("com.            IN NS  a.gtld-servers.net.",WHITE),("                     (.com: refers to name servers)",GREY_T),("google.com.     IN NS  ns1.google.com.",WHITE),("google.com. 300 IN A   203.0.113.46",GREEN_T)],(100,110,1180,540),0.1,0.09)
# ---------- recap
def d49(t,u):
    steps=["Type a name","Browser +\nOS cache","Stub asks\nresolver","Root","TLD","Authoritative"]
    cols=[BLUE_P,YEL_P,PURPLE_P,ORANGE_P,PURPLE_P,GREEN_P]
    for i,(s,c) in enumerate(zip(steps,cols)):
        a=0.04+i*0.13; x=70+i*195; chip(x,230,x+170,330,c,u,a,470+i,s,26,'b')
        if i<5: arrow((x+172,280),(x+192,280),P(u,a+0.08,a+0.13),GRAY,3,480+i)
    arrow((640,345),(640,420),P(u,0.84,0.9),GREEN,5,490); chip(380,430,900,520,GREEN_P,u,0.86,491,"203.0.113.46  (example)",36,'m')
    T(640,130,"the full journey",u,0.02,'b',58,INK)
def d50(t,u):
    for i,(s,sub,fc) in enumerate([("Hierarchy","root > TLD > domain",BLUE_P),("Delegation","each level manages the next",YEL_P),("Caching","TTL keeps it fast",GREEN_P)]):
        a=0.06+i*0.2; chip(80+i*380,170,400+i*380,330,fc,u,a,500+i,s,48,'b'); T(240+i*380,380,sub,u,a+0.1,'h',28,GRAY)
    T(640,500,"from a few hundred computers\nto the entire internet",u,0.74,'b',48,ORANGE)
def d51(t,u):
    box(500,90,780,230,RED,P(u,0.04,0.16),510,r=34)
    if u>0.18: CTX.d.polygon([(610*S,125*S),(610*S,195*S),(690*S,160*S)],fill=WHITE)
    T(640,320,"Follow for more tech basics",u,0.2,'b',64,INK,d=0.2)
    for i,s in enumerate(["TCP vs UDP","Ports","How HTTPS works"]): chip(150+i*370,420,450+i*370,500,[BLUE_P,GREEN_P,YEL_P][i],u,0.5+i*0.1,520+i,s,36,'b')
    T(640,580,"Thanks for watching!",u,0.86,'b',44,ORANGE)
import sys
SC={f"d{i:02d}":globals()[f"d{i:02d}"] for i in range(1,52)}
HEAD={'d04':"Why DNS exists",'d05':"The old way",'d06':"It could not scale",'d07':"The solution",'d08':"What is DNS?",'d09':"Reading a domain",'d10':"The DNS tree",'d11':"Delegation",'d12':"The cast: client",'d13':"The cast: recursive resolver",'d14':"The cast: root servers",'d15':"The cast: TLD servers",'d16':"The cast: authoritative servers",
 'd17':"The journey: step 1",'d18':"The journey: step 2",'d19':"The journey: step 3",'d20':"The journey: step 4",'d21':"The journey: step 5",'d22':"The journey: step 6",'d23':"The journey: step 7",'d24':"The journey: step 8",'d25':"Answers vary",
 'd26':"Recursive queries",'d27':"Iterative queries",'d28':"Remember the difference",'d29':"Two kinds of server",'d30':"DNS records",'d31':"A and AAAA",'d32':"CNAME",'d33':"MX",'d34':"NS and TXT",'d35':"PTR",
 'd36':"Caching",'d37':"TTL",'d38':"Why changes take time",'d39':"DNS over UDP",'d40':"DNS over TCP",'d41':"The privacy problem",'d42':"DoT and DoH",'d43':"Spoofing and cache poisoning",'d44':"Defenses",'d45':"DNSSEC",'d46':"Demo: nslookup",'d47':"Demo: dig",'d48':"Demo: dig +trace",'d49':"Recap",'d50':"The big idea"}
