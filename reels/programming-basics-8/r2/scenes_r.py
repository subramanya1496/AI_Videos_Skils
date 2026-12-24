from hdr import *
def a(t,u):
    text(540,330,"What is\npseudo code?",'b',130,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"plan before you code",70,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"the idea",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),81,"fake code:\nplain English steps",76,P(u,0.25,0.45)); vbox(60,700,1020,900,RED_P,P(u,0.55,0.75),82,"computers cannot run it",66,P(u,0.62,0.85))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,720,YEL_P,P(u,0.1,0.3),83,"set biggest = first\nfor each number:\n  if bigger: update\nshow biggest",50,P(u,0.2,0.5),'m')
def d(t,u):
    text(540,150,"why?",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,540,BLUE_P,P(u,0.15,0.35),85,"it helps you think",80,P(u,0.25,0.45)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),86,"before you code",80,P(u,0.62,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
