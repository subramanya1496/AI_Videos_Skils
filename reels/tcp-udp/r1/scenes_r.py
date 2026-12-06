from nr_common import *
def a(t,u):
    text(540,230,"Two ways to\nsend data",'b',110,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),250,800,2.0,1); bigic(ic_laptop,P(u,0.25,0.4),830,800,2.0,2)
    arrow((350,740),(730,740),P(u,0.4,0.55),GREEN,8,3); text(540,690,"careful",'b',60,GREEN,P(u,0.5,0.65))
    arrow((350,880),(730,880),P(u,0.6,0.75),ORANGE,8,4); text(540,950,"fast",'b',60,ORANGE,P(u,0.7,0.85))
    text(540,1150,"TCP  vs  UDP",'b',110,BLUE,P(u,0.78,0.95))
def b(t,u):
    text(540,150,"TCP",'b',130,GREEN,P(u,0.04,0.16)); text(540,260,"like a phone call",'h',64,GRAY,P(u,0.12,0.24))
    for i,(s,fc) in enumerate([("handshake first",BLUE_P),("numbers every packet",YEL_P),("resends what is lost",GREEN_P)]): vbox(100,380+i*220,980,530+i*220,fc,P(u,0.25+i*0.22,0.35+i*0.22),10+i,s,66,P(u,0.3+i*0.22,0.42+i*0.22))
    text(540,1090,"reliable, a bit slower",'b',70,ORANGE,P(u,0.78,0.9))
def c(t,u):
    text(540,150,"UDP",'b',130,ORANGE,P(u,0.04,0.16)); text(540,260,"like postcards in a mailbox",'h',60,GRAY,P(u,0.12,0.24))
    for i,(s,fc) in enumerate([("no handshake",(255,215,210)),("no receipts",(255,215,210)),("no resending",(255,215,210))]): vbox(100,380+i*220,980,530+i*220,fc,P(u,0.25+i*0.22,0.35+i*0.22),20+i,s,66,P(u,0.3+i*0.22,0.42+i*0.22)); 
    text(540,1090,"lost is lost, but super fast",'b',64,ORANGE,P(u,0.78,0.9))
def d(t,u):
    vbox(60,170,520,520,GREEN_P,P(u,0.04,0.14),30,"",10,0); text(290,230,"TCP",'b',90,GREEN,P(u,0.1,0.2))
    for i,s in enumerate(["web pages","email"]): text(290,350+i*90,s,'h',58,INK,P(u,0.2+i*0.1,0.3+i*0.1))
    vbox(560,170,1020,520,ORANGE_P,P(u,0.5,0.6),31,"",10,0); text(790,230,"UDP",'b',90,ORANGE,P(u,0.56,0.66))
    for i,s in enumerate(["video calls","games","DNS"]): text(790,330+i*80,s,'h',58,INK,P(u,0.6+i*0.08,0.7+i*0.08))
def e(t,u): cta2(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
