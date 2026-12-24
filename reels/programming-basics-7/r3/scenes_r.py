from hdr import *
def a(t,u):
    text(540,330,"Print\ndebugging",'b',140,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"the easiest tool",70,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"print",'b',120,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,580,BLUE_P,P(u,0.15,0.35),81,"print a value\nwhere you doubt",76,P(u,0.25,0.45)); vbox(60,720,1020,920,GREEN_P,P(u,0.6,0.8),82,"see what it is",76,P(u,0.68,0.88))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,520,YEL_P,P(u,0.1,0.3),83,"print(\"price\", price)\nprint(\"tax\", tax)",56,P(u,0.2,0.45),'m'); vbox(60,660,1020,860,RED_P,P(u,0.6,0.8),84,"tax is 0: bug found",72,P(u,0.68,0.88))
def d(t,u):
    text(540,150,"remember",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),85,"follow the data",84,P(u,0.25,0.45)); vbox(60,700,1020,940,GREEN_P,P(u,0.55,0.75),86,"find where it\nfirst goes wrong",72,P(u,0.62,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
