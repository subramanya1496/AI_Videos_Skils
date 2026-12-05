from nr_common import *
def a(t,u):
    text(540,200,"How does a\nfile travel?",'b',120,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),250,800,2.2,1); text(250,950,"Anita",'b',60,INK,P(u,0.28,0.4))
    bigic(ic_laptop,P(u,0.3,0.45),830,800,2.2,2); text(830,950,"Ravi",'b',60,INK,P(u,0.4,0.5))
    box(300,1030,780,1140,WHITE,P(u,0.5,0.62),3,"report.pdf",64,'m',P(u,0.58,0.72),r=16)
    arrow((540,1180),(540,1260),P(u,0.8,0.95),ORANGE,8,4)
def b(t,u):
    box(260,120,820,260,WHITE,P(u,0.04,0.14),10,"report.pdf",72,'m',P(u,0.1,0.2),r=16)
    arrow((540,290),(540,400),P(u,0.2,0.3),GRAY,7,11)
    for i in range(4):
        a_=0.3+i*0.1; x=70+i*240
        box(x,430,x+220,760,WHITE,P(u,a_,a_+0.08),12+i,"",10,'h',0,r=12)
        text(x+110,500,str(i+1),'b',90,ORANGE,P(u,a_+0.06,a_+0.14)); text(x+110,640,"data",'h',54,GRAY,P(u,a_+0.08,a_+0.16))
    text(540,900,"packets",'b',120,BLUE,P(u,0.72,0.86)); text(540,1020,"small, numbered pieces",'h',60,GRAY,P(u,0.84,0.97))
def c(t,u):
    box(120,120,960,640,WHITE,P(u,0.04,0.16),20,"",10,'h',0,r=22)
    box(150,150,930,280,BLUE_P,P(u,0.14,0.22),21,"HEADER",70,'b',P(u,0.2,0.3),r=14); text(540,430,"data",'h',90,GRAY,P(u,0.24,0.34))
    text(540,760,"IP address",'b',90,GREEN,P(u,0.4,0.55)); text(540,850,"which NETWORK",'h',60,GRAY,P(u,0.52,0.64)); text(540,925,"like a postal address",'h',50,GRAY,P(u,0.6,0.7))
    text(540,1050,"MAC address",'b',90,BLUE,P(u,0.68,0.82)); text(540,1140,"which DEVICE",'h',60,GRAY,P(u,0.8,0.9)); text(540,1215,"like the person inside",'h',50,GRAY,P(u,0.88,0.97))
def d(t,u):
    bigic(ic_laptop,P(u,0.04,0.14),150,300,1.5,30); bigic(ic_switch,P(u,0.1,0.2),540,300,1.6,31); bigic(ic_laptop,P(u,0.16,0.26),930,300,1.5,32)
    stroke(wob([(250,300),(440,300)],33,0.8),P(u,0.2,0.3),GRAY,5); stroke(wob([(640,300),(820,300)],34,0.8),P(u,0.24,0.34),GRAY,5)
    for i in range(3):
        a_=0.34+i*0.1; p=P(u,a_,a_+0.3); pkt(lerp((250,360),(830,360),p)[0],360,P(u,a_,a_+0.03),40+i,str(i+1),70,56)
    text(540,640,"switches and routers\npass them on",'b',64,INK,P(u,0.4,0.55))
    for i,n in enumerate([2,1,3]): box(120+i*300,820,360+i*300,960,WHITE,P(u,0.55+i*0.06,0.63+i*0.06),50+i,str(n),70,'b',P(u,0.6+i*0.06,0.66+i*0.06),r=12)
    text(540,1070,"put back in order",'b',72,GREEN,P(u,0.76,0.88)); tick(900,1070,P(u,0.88,0.97)) if False else None
    text(540,1170,"file opens!",'b',90,ORANGE,P(u,0.86,0.98))
SC={'a':a,'b':b,'c':c,'d':d,'e':cta_r}; HEAD={}
