from hdr import *
def a(t,u):
    text(540,330,"What is a\nvariable?",'b',140,INK,P(t,0.2,1.6)); vbox(60,820,1020,1040,YEL_P,P(u,0.3,0.5),80,"a labelled box\nthat stores a value",68,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"a labelled box",'b',96,ORANGE,P(u,0.02,0.15))
    text(540,420,"age",'b',110,INK,P(u,0.15,0.3)); vbox(260,520,820,820,BLUE_P,P(u,0.3,0.5),81,"25",170,P(u,0.4,0.6))
    vbox(60,960,1020,1160,GREEN_P,P(u,0.6,0.8),82,"label = the name",72,P(u,0.7,0.9))
def c(t,u):
    vbox(60,200,1020,420,BLUE_P,P(u,0.05,0.25),83,"name: age",84,P(u,0.15,0.35)); vbox(60,520,1020,740,GREEN_P,P(u,0.35,0.55),84,"value: 25",84,P(u,0.45,0.65))
    vbox(60,880,1020,1100,YEL_P,P(u,0.65,0.85),85,"age = 25",90,P(u,0.72,0.92),'m')
def d(t,u):
    vbox(60,200,1020,420,BLUE_P,P(u,0.05,0.2),86,"score = 0",90,P(u,0.12,0.3),'m'); text(540,560,"then",'b',80,ORANGE,P(u,0.3,0.45))
    vbox(60,680,1020,900,GREEN_P,P(u,0.4,0.6),87,"score = 10",90,P(u,0.5,0.7),'m'); text(540,1060,"the old value is replaced",'b',64,INK,P(u,0.75,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
