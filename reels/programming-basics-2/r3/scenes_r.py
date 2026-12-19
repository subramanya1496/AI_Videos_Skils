from hdr import *
def a(t,u):
    text(540,330,"5 + 5\n= 55 ?",'b',170,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"sometimes, yes!",84,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"numbers add",'b',100,BLUE,P(u,0.02,0.15)); vbox(60,320,1020,620,BLUE_P,P(u,0.15,0.4),81,"5 + 5\n= 10",120,P(u,0.25,0.5),'m')
    text(540,800,"maths works",'h',70,INK,P(u,0.6,0.8))
def c(t,u):
    text(540,150,"text joins",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,620,YEL_P,P(u,0.15,0.4),82,"\"5\" + \"5\"\n= \"55\"",110,P(u,0.25,0.5),'m')
    text(540,800,"joining text is called\nconcatenation",'h',64,INK,P(u,0.6,0.85))
def d(t,u):
    vbox(60,250,1020,490,BLUE_P,P(u,0.05,0.25),83,"same plus sign",84,P(u,0.12,0.3)); vbox(60,600,1020,840,GREEN_P,P(u,0.35,0.55),84,"different type",84,P(u,0.42,0.6)); vbox(60,950,1020,1190,YEL_P,P(u,0.65,0.85),85,"different result",84,P(u,0.72,0.9))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
