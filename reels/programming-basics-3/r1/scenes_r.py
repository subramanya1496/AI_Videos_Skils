from hdr import *
def a(t,u):
    text(540,330,"What is an\nif statement?",'b',130,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"how programs decide",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"the idea",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,560,BLUE_P,P(u,0.15,0.35),81,"if the condition\nis True",76,P(u,0.25,0.45)); text(540,700,"run this code",'b',84,INK,P(u,0.5,0.7))
    vbox(60,850,1020,1050,RED_P,P(u,0.7,0.85),82,"False: skip it",76,P(u,0.76,0.92))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,640,YEL_P,P(u,0.1,0.3),83,"if is_raining:\n    take umbrella",70,P(u,0.2,0.45),'m')
    vbox(60,780,1020,980,GREEN_P,P(u,0.6,0.8),84,"raining = True: umbrella",64,P(u,0.68,0.88))
def d(t,u):
    text(540,150,"add else",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,520,BLUE_P,P(u,0.1,0.3),85,"if raining: umbrella",66,P(u,0.18,0.38),'m'); vbox(60,620,1020,840,GREEN_P,P(u,0.4,0.6),86,"else: sunglasses",70,P(u,0.48,0.68),'m')
    text(540,1010,"exactly one always runs",'b',66,INK,P(u,0.78,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
