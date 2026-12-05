from common_r import *
def a(t,u):
    text(540,330,"Millions of homes\nshare the SAME\nIP address?!",'b',100,INK,P(t,0.2,1.8))
    bigic(ic_house,P(u,0.15,0.3),290,830,1.7,1); bigic(ic_house,P(u,0.2,0.34),790,830,1.7,2)
    tag(290,960,"192.168.1.10",P(u,0.3,0.45),ORANGE,46); tag(790,960,"192.168.1.10",P(u,0.36,0.5),ORANGE,46)
    tag(540,830,"=",P(u,0.45,0.55),GREEN,150)
    tag(540,1100,"How?",P(u,0.62,0.78),RED,140)
def b(t,u):
    tag(540,190,"Private IPs",P(u,0.02,0.1),ORANGE,120)
    for i,s in enumerate(["192.168.x.x","10.x.x.x","172.16-31.x.x"]):
        a_=0.12+i*0.1; box(120,300+i*140,960,410+i*140,ORANGE_P if i==0 else YEL_P,P(u,a_,a_+0.05),20+i,r=20)
        if P(u,a_,a_+0.05)>=1: text(540,355+i*140,s,'m',70,INK,P(u,a_+0.05,a_+0.12))
    tag(540,780,"only work inside\nyour network",P(u,0.46,0.68),GRAY,66,'h')
    tag(540,960,"every home can\nreuse them",P(u,0.72,0.96),GREEN,84)
def c(t,u):
    bigic(ic_router,P(u,0.05,0.2),540,880,2.3,1); tag(540,1020,"203.0.113.10",P(u,0.18,0.34),GREEN,80); tag(540,1085,"public IP",P(u,0.22,0.34),GREEN,56,'h')
    bigic(ic_building,P(u,0.36,0.5),540,320,2.1,3); tag(540,470,"your internet provider",P(u,0.42,0.56),INK,56)
    arrow((540,520),(540,720),P(u,0.5,0.6),GRAY,6,7); tag(540,620,"gives",P(u,0.52,0.6),GRAY,50,'h')
    tag(750,880,"unique on the\nwhole internet",P(u,0.7,0.9),BLUE,50,'h') if False else None
    tag(540,1185,"unique on the whole internet",P(u,0.7,0.92),BLUE,56,'h')
def d(t,u):
    bigic(ic_laptop,P(u,0.02,0.14),540,260,1.8,1); tag(540,380,"192.168.1.10 (private)",P(u,0.08,0.22),ORANGE,52,'h')
    arrow((540,430),(540,560),P(u,0.15,0.25),GRAY,6,2)
    bigic(ic_router,P(u,0.25,0.38),540,690,2.0,3); tag(820,690,"swap!",P(u,0.4,0.5),RED,90)
    arrow((540,790),(540,920),P(u,0.42,0.52),GRAY,6,4)
    draw_ic(ic_cloud,P(u,0.5,0.62),540,1040,5,250,80); tag(540,1040,"203.0.113.10",P(u,0.58,0.68),GREEN,56)
    arrow((250,920),(250,440),P(u,0.62,0.78),GREEN,6,6) if False else None
    tag(200,760,"reply:\nswap back",P(u,0.6,0.78),GREEN,52,'h')
    tag(830,830,"NAT",P(u,0.8,0.95),ORANGE,150)
def e(t,u):
    tag(540,320,"IPv4 ran out\nof addresses",P(u,0.05,0.5),RED,120)
    tag(540,640,"so we share",P(u,0.5,0.65),GRAY,72,'h')
    bigic(ic_router,P(u,0.6,0.75),540,860,2.0,1)
    for i,x in enumerate((200,540,880)):
        a_=0.68+i*0.07; stroke(wob([(540,910),(x,1010)],10+i,1.5),P(u,a_,a_+0.08),GRAY,4); bigic(ic_laptop,P(u,a_,a_+0.1),x,1080,1.4,11+i)
SC={'a':a,'b':b,'c':c,'d':d,'e':e,'f':cta}; HEAD={}
