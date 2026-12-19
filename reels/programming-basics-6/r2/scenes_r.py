from hdr import *
def a(t,u):
    text(540,330,"list or\ndictionary?",'b',130,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"which one to use",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"list",'b',130,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),81,"an ordered group\nof items",76,P(u,0.25,0.45)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),82,"names, prices",76,P(u,0.62,0.85))
def c(t,u):
    text(540,150,"dictionary",'b',120,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.12,0.32),83,"look up a value\nby its label",74,P(u,0.2,0.4)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),84,"a phone book",76,P(u,0.62,0.85))
def d(t,u):
    text(540,150,"remember",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,540,BLUE_P,P(u,0.15,0.35),85,"position:\nuse a list",78,P(u,0.25,0.45)); vbox(60,660,1020,880,GREEN_P,P(u,0.5,0.7),86,"label:\nuse a dictionary",74,P(u,0.6,0.8))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
