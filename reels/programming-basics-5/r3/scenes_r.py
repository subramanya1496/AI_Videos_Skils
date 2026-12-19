from hdr import *
def a(t,u):
    text(540,330,"Parameter\nor argument?",'b',120,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"two words, one idea",70,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"parameter",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),81,"the blank in the\nfunction definition",70,P(u,0.25,0.45)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),82,"def greet(name)",72,P(u,0.62,0.85),'m')
def c(t,u):
    text(540,150,"argument",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.12,0.32),83,"the real value\nyou pass in",72,P(u,0.2,0.4)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),84,"greet(\"Asha\")",72,P(u,0.62,0.85),'m')
def d(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,560,YEL_P,P(u,0.1,0.3),85,"def greet(name):\ngreet(\"Asha\")",66,P(u,0.2,0.45),'m')
    vbox(60,680,1020,860,BLUE_P,P(u,0.5,0.7),86,"name = parameter",70,P(u,0.58,0.78)); vbox(60,940,1020,1120,GREEN_P,P(u,0.72,0.9),87,"Asha = argument",70,P(u,0.78,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
