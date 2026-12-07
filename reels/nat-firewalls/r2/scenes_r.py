from hdr import *
def a(t,u):
    text(540,320,"What is a\nfirewall?",'b',140,INK,P(t,0.2,1.6)); vbox(60,820,1020,980,YEL_P,P(u,0.3,0.5),90,"a guard with a list",80,P(u,0.4,0.6))
def b(t,u):
    text(540,130,"Rules",'b',90,ORANGE,P(u,0.02,0.2)); vbox(60,260,1020,420,GREEN_P,P(u,0.15,0.35),91,"ALLOW  TCP  443",76,P(u,0.25,0.45),'m'); vbox(60,480,1020,640,RED_P,P(u,0.35,0.55),92,"DENY   TCP  23",76,P(u,0.45,0.65),'m')
    text(540,780,"address, port, protocol",'h',66,GRAY,P(u,0.7,0.9))
def c(t,u):
    vbox(60,200,1020,400,GREEN_P,P(u,0.05,0.25),93,"default deny",100,P(u,0.15,0.35)); text(540,520,"block everything",'b',76,RED,P(u,0.3,0.5)); vbox(60,660,1020,860,BLUE_P,P(u,0.55,0.75),94,"allow only\nwhat you need",76,P(u,0.65,0.85)); tick(540,1040,P(u,0.8,1.0),0)
def d(t,u):
    vbox(60,200,1020,400,YEL_P,P(u,0.05,0.25),95,"stateful",110,P(u,0.15,0.35)); text(540,520,"remembers connections",'b',70,ORANGE,P(u,0.3,0.5)); vbox(60,660,1020,860,GREEN_P,P(u,0.55,0.75),96,"reply allowed back",76,P(u,0.65,0.85)); tick(540,1040,P(u,0.8,1.0),0)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
