from hdr import *
def a(t,u):
    text(540,230,"REST\nAPI",'b',200,INK,P(t,0.2,1.6)); text(540,800,"in 30 seconds",'b',90,ORANGE,P(u,0.3,0.8))
def b(t,u):
    text(540,130,"An API = a menu",'b',90,ORANGE,P(u,0.02,0.2)); vbox(60,260,1020,430,BLUE_P,P(u,0.2,0.35),10,"You  (the app)",70,P(u,0.28,0.42)); arrow((540,440),(540,540),P(u,0.4,0.5),GRAY,8,11)
    vbox(60,550,1020,720,ORANGE_P,P(u,0.5,0.62),12,"Waiter  =  the API",70,P(u,0.56,0.68)); arrow((540,730),(540,830),P(u,0.68,0.78),GRAY,8,13); vbox(60,840,1020,1010,GREEN_P,P(u,0.78,0.9),14,"Kitchen  =  server",70,P(u,0.84,0.96))
def c(t,u):
    text(540,130,"Resources\nhave URLs",'b',100,INK,P(u,0.02,0.2))
    for i,(a_,b_) in enumerate([("/users","all users"),("/users/42","user number 42"),("/users/42/orders","their orders")]):
        y=420+i*270; vbox(60,y,1020,y+120,YEL_P,P(u,0.2+i*0.22,0.3+i*0.22),20+i,a_,66,P(u,0.25+i*0.22,0.35+i*0.22),'m'); text(540,y+175,b_,'h',54,GRAY,P(u,0.3+i*0.22,0.4+i*0.22))
def d(t,u):
    text(540,130,"Methods say\nwhat to do",'b',100,INK,P(u,0.02,0.2))
    for i,m in enumerate(["GET","POST","PUT","DELETE"]): vbox(60,400+i*210,1020,570+i*210,MC[m],P(u,0.2+i*0.17,0.3+i*0.17),30+i,m,90,P(u,0.25+i*0.17,0.35+i*0.17))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
