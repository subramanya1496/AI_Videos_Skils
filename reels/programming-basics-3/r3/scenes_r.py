from hdr import *
def a(t,u):
    text(540,330,"and\nor\nnot",'b',150,INK,P(t,0.2,1.6)); vbox(60,1000,1020,1200,YEL_P,P(u,0.3,0.5),80,"in 30 seconds",80,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"and",'b',120,BLUE,P(u,0.02,0.15)); vbox(60,300,1020,500,GREEN_P,P(u,0.12,0.3),81,"has ticket: True",72,P(u,0.2,0.4)); vbox(60,580,1020,780,GREEN_P,P(u,0.4,0.6),82,"has seat: True",72,P(u,0.48,0.68))
    vbox(60,900,1020,1100,GREEN_P,P(u,0.7,0.88),83,"both true: ENTER",76,P(u,0.76,0.94))
def c(t,u):
    text(540,150,"or",'b',120,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,500,RED_P,P(u,0.12,0.3),84,"has card: False",72,P(u,0.2,0.4)); vbox(60,580,1020,780,GREEN_P,P(u,0.4,0.6),85,"has cash: True",72,P(u,0.48,0.68))
    vbox(60,900,1020,1100,GREEN_P,P(u,0.7,0.88),86,"one is enough: PAY",72,P(u,0.76,0.94))
def d(t,u):
    text(540,150,"not",'b',120,RED,P(u,0.02,0.15)); vbox(60,300,1020,500,GREEN_P,P(u,0.12,0.3),87,"is_raining = True",70,P(u,0.2,0.4),'m'); text(540,640,"not flips it",'b',80,INK,P(u,0.45,0.6))
    vbox(60,760,1020,960,RED_P,P(u,0.6,0.8),88,"not is_raining = False",62,P(u,0.68,0.9),'m')
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
