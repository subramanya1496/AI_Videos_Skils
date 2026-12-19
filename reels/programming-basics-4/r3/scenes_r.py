from hdr import *
def a(t,u):
    text(540,330,"Infinite\nloop",'b',150,RED,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"every coder does one",70,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"why?",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,580,RED_P,P(u,0.15,0.35),81,"condition never\nbecomes False",76,P(u,0.25,0.45)); vbox(60,720,1020,920,YEL_P,P(u,0.6,0.8),82,"loop never ends",76,P(u,0.68,0.88))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,700,YEL_P,P(u,0.1,0.3),83,"count = 3\nwhile count > 0:\n    print(count)",62,P(u,0.2,0.5),'m')
    vbox(60,830,1020,1030,RED_P,P(u,0.65,0.85),84,"nobody subtracts 1",72,P(u,0.72,0.92))
def d(t,u):
    text(540,150,"escape",'b',100,ORANGE,P(u,0.02,0.15)); vbox(120,320,520,560,YEL_P,P(u,0.1,0.3),85,"Ctrl",100,P(u,0.15,0.35)); text(560,440,"+",'b',100,INK,P(u,0.25,0.4)); vbox(600,320,960,560,YEL_P,P(u,0.2,0.4),86,"C",110,P(u,0.25,0.45))
    vbox(60,720,1020,920,GREEN_P,P(u,0.6,0.8),87,"then add the update",70,P(u,0.68,0.88))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
