from hdr import *
def a(t,u):
    text(540,330,"Solve any\ncoding problem",'b',120,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"4 simple steps",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"step 1",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,540,BLUE_P,P(u,0.15,0.35),81,"understand\nthe problem",84,P(u,0.25,0.45)); vbox(60,680,1020,900,GREEN_P,P(u,0.55,0.75),82,"what goes in?\nwhat comes out?",70,P(u,0.62,0.85))
def c(t,u):
    text(540,150,"steps 2 and 3",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,520,YEL_P,P(u,0.12,0.3),83,"plan in\nsmall steps",80,P(u,0.2,0.4)); vbox(60,640,1020,860,PURPLE_P,P(u,0.5,0.7),84,"code one piece\nat a time",74,P(u,0.58,0.8))
def d(t,u):
    text(540,150,"step 4",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,540,GREEN_P,P(u,0.15,0.35),85,"test it",96,P(u,0.25,0.45)); vbox(60,680,1020,900,RED_P,P(u,0.55,0.75),86,"normal case\nand strange ones",68,P(u,0.62,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
