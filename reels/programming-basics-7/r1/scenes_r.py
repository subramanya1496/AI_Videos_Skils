from hdr import *
def a(t,u):
    text(540,330,"What is\na bug?",'b',140,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"a mistake in a program",66,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"the idea",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,560,BLUE_P,P(u,0.15,0.35),81,"the computer does\nwhat you wrote",76,P(u,0.25,0.45)); vbox(60,700,1020,920,RED_P,P(u,0.5,0.7),82,"not what you meant",76,P(u,0.58,0.8))
def c(t,u):
    text(540,150,"debugging",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,520,GREEN_P,P(u,0.15,0.35),83,"find the mistake",80,P(u,0.25,0.45)); vbox(60,660,1020,880,YEL_P,P(u,0.55,0.75),84,"then fix it",80,P(u,0.62,0.85))
def d(t,u):
    text(540,150,"remember",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,540,BLUE_P,P(u,0.15,0.35),85,"bugs are normal",84,P(u,0.25,0.45)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),86,"read the\nerror message",76,P(u,0.62,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
