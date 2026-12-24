from hdr import *
def a(t,u):
    text(540,330,"Stuck on a\nproblem?",'b',140,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"try this",80,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"shrink it",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,BLUE_P,P(u,0.15,0.35),81,"solve a smaller\nversion first",78,P(u,0.25,0.45)); vbox(60,700,1020,900,GREEN_P,P(u,0.55,0.75),82,"then grow it",80,P(u,0.62,0.85))
def c(t,u):
    text(540,150,"explain it",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,560,YEL_P,P(u,0.15,0.35),83,"tell a rubber duck\nout loud",76,P(u,0.25,0.45)); vbox(60,700,1020,900,GREEN_P,P(u,0.55,0.75),84,"you spot the bug",72,P(u,0.62,0.85))
def d(t,u):
    text(540,150,"also",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,540,BLUE_P,P(u,0.15,0.35),85,"take a walk",90,P(u,0.25,0.45)); vbox(60,680,1020,900,PURPLE_P,P(u,0.55,0.75),86,"ask for help:\nshow what you tried",68,P(u,0.62,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
