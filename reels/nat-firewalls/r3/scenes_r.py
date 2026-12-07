from hdr import *
def a(t,u):
    text(540,300,"NAT\nvs\nfirewall",'b',140,INK,P(t,0.2,1.6)); vbox(60,860,1020,1020,YEL_P,P(u,0.3,0.5),100,"same thing?",90,P(u,0.4,0.6)); cross(540,1160,P(u,0.6,0.9),0,3)
def b(t,u):
    vbox(60,200,1020,420,BLUE_P,P(u,0.05,0.3),101,"NAT",130,P(u,0.15,0.4)); text(540,560,"changes addresses",'b',76,ORANGE,P(u,0.35,0.55)); text(540,680,"many devices, one IP",'h',66,GRAY,P(u,0.6,0.8))
def c(t,u):
    vbox(60,200,1020,420,RED_P,P(u,0.05,0.3),102,"firewall",120,P(u,0.15,0.4)); text(540,560,"decides what is allowed",'b',70,ORANGE,P(u,0.35,0.55)); text(540,680,"allow or block",'h',66,GRAY,P(u,0.6,0.8))
def d(t,u):
    vbox(60,170,1020,350,GREEN_P,P(u,0.05,0.25),103,"one router",100,P(u,0.12,0.32)); text(540,470,"two jobs",'b',90,ORANGE,P(u,0.3,0.5)); vbox(60,600,1020,760,BLUE_P,P(u,0.5,0.7),104,"NAT",90,P(u,0.58,0.78)); vbox(60,820,1020,980,RED_P,P(u,0.65,0.85),105,"firewall",90,P(u,0.72,0.9))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
