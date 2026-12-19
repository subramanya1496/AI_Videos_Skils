from hdr import *
def a(t,u):
    text(540,330,"=  or  ==",'b',170,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"beginners mix them up",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"one  =",'b',110,BLUE,P(u,0.02,0.15)); vbox(60,300,1020,520,BLUE_P,P(u,0.15,0.35),81,"age = 18",110,P(u,0.25,0.45),'m'); text(540,680,"assigns",'b',100,ORANGE,P(u,0.5,0.7))
    text(540,850,"puts 18 in the box",'h',66,INK,P(u,0.72,0.9))
def c(t,u):
    text(540,150,"two  ==",'b',110,GREEN,P(u,0.02,0.15)); vbox(60,300,1020,520,GREEN_P,P(u,0.15,0.35),82,"age == 18",110,P(u,0.25,0.45),'m'); text(540,680,"compares",'b',100,ORANGE,P(u,0.5,0.7))
    text(540,850,"is it 18?  True or False",'h',66,INK,P(u,0.72,0.9))
def d(t,u):
    vbox(60,260,1020,520,BLUE_P,P(u,0.05,0.3),83,"assign with one  =",76,P(u,0.15,0.4),'m'); vbox(60,660,1020,920,GREEN_P,P(u,0.45,0.7),84,"compare with two  ==",76,P(u,0.55,0.8),'m')
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
