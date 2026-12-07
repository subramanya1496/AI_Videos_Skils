from hdr import *
def a(t,u):
    text(540,220,"4 HTTP\nmethods",'b',170,INK,P(t,0.2,1.6))
    for i,m in enumerate(["GET","POST","PUT","DELETE"]): vbox(60+(i%2)*500,640+(i//2)*200,520+(i%2)*500,800+(i//2)*200,MC[m],P(u,0.3+i*0.12,0.4+i*0.12),40+i,m,70,P(u,0.35+i*0.12,0.45+i*0.12))
def b(t,u):
    vbox(60,200,1020,480,BLUE_P,P(u,0.05,0.25),50,"GET",160,P(u,0.15,0.35)); text(540,640,"reads data",'b',110,BLUE,P(u,0.3,0.55)); text(540,820,"never changes anything",'h',64,GRAY,P(u,0.6,0.85)); text(540,980,"GET /users/42",'m',60,INK,P(u,0.7,0.95))
def c(t,u):
    vbox(60,200,1020,480,GREEN_P,P(u,0.05,0.25),51,"POST",160,P(u,0.15,0.35)); text(540,640,"creates new data",'b',100,GREEN,P(u,0.3,0.55)); text(540,820,"the server picks the number",'h',60,GRAY,P(u,0.6,0.85)); text(540,980,"POST /users",'m',60,INK,P(u,0.7,0.95))
def d(t,u):
    vbox(60,160,1020,420,YEL_P,P(u,0.05,0.22),52,"PUT",150,P(u,0.12,0.3)); text(540,520,"updates data",'b',90,ORANGE,P(u,0.25,0.45))
    vbox(60,700,1020,960,RED_P,P(u,0.45,0.62),53,"DELETE",150,P(u,0.52,0.7)); text(540,1060,"removes data",'b',90,RED,P(u,0.65,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
