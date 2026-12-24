from hdr import *
def a(t,u):
    text(540,330,"3 kinds of\nerrors",'b',130,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"do you know them?",70,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"syntax",'b',120,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),81,"breaks the\nlanguage rules",76,P(u,0.25,0.45)); vbox(60,700,1020,900,GREEN_P,P(u,0.55,0.75),82,"will not start",76,P(u,0.62,0.85))
def c(t,u):
    text(540,150,"runtime + logic",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,520,YEL_P,P(u,0.12,0.3),83,"runtime:\ncrashes while running",64,P(u,0.2,0.4)); vbox(60,640,1020,860,PURPLE_P,P(u,0.5,0.7),84,"logic:\nwrong answer",68,P(u,0.58,0.8))
def d(t,u):
    text(540,150,"hardest",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,RED_P,P(u,0.15,0.35),85,"logic errors",86,P(u,0.25,0.45)); vbox(60,700,1020,900,GREEN_P,P(u,0.55,0.75),86,"no message",80,P(u,0.62,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
