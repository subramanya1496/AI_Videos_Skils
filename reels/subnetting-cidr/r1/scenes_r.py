from hdr import *
def a(t,u):
    text(540,320,"What does\n/24\nmean?",'b',130,INK,P(t,0.2,1.6)); vbox(60,780,1020,960,WHITE,P(u,0.3,0.5),10,"192.168.1.0/24",76,P(u,0.4,0.6),'m')
def b(t,u):
    text(540,130,"The number after /",'b',84,ORANGE,P(u,0.02,0.2)); vbox(60,300,1020,520,BLUE_P,P(u,0.2,0.4),11,"24 network bits",80,P(u,0.3,0.5)); text(540,650,"= which network",'h',64,GRAY,P(u,0.5,0.7))
    vbox(60,800,1020,960,GREEN_P,P(u,0.6,0.75),12,"8 host bits",76,P(u,0.68,0.82)); text(540,1060,"= which device",'h',64,GRAY,P(u,0.8,0.95))
def c(t,u):
    vbox(60,170,1020,350,BLUE_P,P(u,0.05,0.2),13,"24  +  8  =  32",84,P(u,0.12,0.28)); text(540,500,"8 host bits",'b',90,GREEN,P(u,0.3,0.5)); vbox(60,640,1020,860,YEL_P,P(u,0.5,0.7),14,"2^8 = 256",110,P(u,0.6,0.8),'m'); text(540,1000,"addresses",'h',70,GRAY,P(u,0.8,0.95))
def d(t,u):
    vbox(60,170,1020,350,YEL_P,P(u,0.05,0.2),15,"256 addresses",76,P(u,0.12,0.28)); text(540,480,"- network address",'h',64,RED,P(u,0.25,0.4)); text(540,590,"- broadcast address",'h',64,RED,P(u,0.4,0.55))
    vbox(60,720,1020,960,GREEN_P,P(u,0.6,0.8),16,"254 usable hosts",84,P(u,0.7,0.9)); tick(540,1100,P(u,0.85,1.0),0)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
