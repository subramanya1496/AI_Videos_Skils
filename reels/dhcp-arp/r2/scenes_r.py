from hdr import *
def a(t,u):
    text(540,320,"DHCP:\nD O R A",'b',150,INK,P(t,0.2,1.6)); vbox(60,820,1020,980,YEL_P,P(u,0.3,0.5),60,"4 easy steps",84,P(u,0.4,0.6))
def b(t,u):
    text(540,130,"Step 1 and 2",'b',84,ORANGE,P(u,0.02,0.2)); vbox(60,260,1020,440,BLUE_P,P(u,0.15,0.35),61,"Discover",100,P(u,0.25,0.45)); text(540,540,"\"is there a server?\"",'h',64,GRAY,P(u,0.4,0.55))
    vbox(60,700,1020,880,GREEN_P,P(u,0.6,0.78),62,"Offer",100,P(u,0.68,0.85)); text(540,980,"\"use this address\"",'h',64,GRAY,P(u,0.8,0.95))
def c(t,u):
    text(540,130,"Step 3 and 4",'b',84,ORANGE,P(u,0.02,0.2)); vbox(60,260,1020,440,YEL_P,P(u,0.15,0.35),63,"Request",100,P(u,0.25,0.45)); text(540,540,"\"yes, I want it\"",'h',64,GRAY,P(u,0.4,0.55))
    vbox(60,700,1020,880,PURPLE_P,P(u,0.6,0.78),64,"Acknowledge",90,P(u,0.68,0.85)); text(540,980,"\"it is yours\"",'h',64,GRAY,P(u,0.8,0.95))
def d(t,u):
    vbox(60,200,1020,400,GREEN_P,P(u,0.05,0.25),65,"4 steps",110,P(u,0.15,0.35)); text(540,540,"a fraction of a second",'b',70,GRAY,P(u,0.3,0.5)); vbox(60,680,1020,880,BLUE_P,P(u,0.55,0.75),66,"phone is online",84,P(u,0.65,0.85)); tick(540,1060,P(u,0.8,1.0),0)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
