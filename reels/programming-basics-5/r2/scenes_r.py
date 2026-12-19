from hdr import *
def a(t,u):
    text(540,330,"print or\nreturn?",'b',140,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"beginners mix them up",66,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"print",'b',130,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),81,"shows text\non the screen",76,P(u,0.25,0.45)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),82,"for humans",76,P(u,0.62,0.85))
def c(t,u):
    text(540,150,"return",'b',130,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.12,0.32),83,"hands a value\nback to the program",70,P(u,0.2,0.4)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),84,"to use later",76,P(u,0.62,0.85))
def d(t,u):
    text(540,150,"remember",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,540,BLUE_P,P(u,0.15,0.35),85,"need the answer\nlater?",74,P(u,0.25,0.45)); vbox(60,660,1020,880,GREEN_P,P(u,0.5,0.7),86,"use return",80,P(u,0.6,0.8))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
