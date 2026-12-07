from hdr import *
def a(t,u):
    text(540,230,"The TLS\nhandshake",'b',150,INK,P(t,0.2,1.6)); vbox(60,620,460,820,BLUE_P,P(u,0.3,0.45),50,"Browser",64,P(u,0.38,0.52)); vbox(620,620,1020,820,GREEN_P,P(u,0.4,0.55),51,"Server",64,P(u,0.48,0.62))
    arrow((470,720),(610,720),P(u,0.6,0.75),ORANGE,8,52); text(540,1000,"a secure start, in milliseconds",'h',58,GRAY,P(u,0.75,0.95))
def b(t,u):
    text(540,150,"1  Client Hello",'b',100,BLUE,P(u,0.02,0.2))
    for i,s in enumerate(["TLS versions I support","encryption methods I know","a random number","website name I want"]): vbox(60,290+i*200,1020,460+i*200,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],P(u,0.2+i*0.18,0.3+i*0.18),60+i,s,58,P(u,0.26+i*0.18,0.36+i*0.18))
def c(t,u):
    text(540,150,"2  Server Hello",'b',100,GREEN,P(u,0.02,0.2))
    for i,s in enumerate(["I choose TLS 1.3","my random number","my certificate\n+ public key"]): vbox(60,300+i*250,1020,500+i*250,[GREEN_P,YEL_P,ORANGE_P][i],P(u,0.2+i*0.22,0.3+i*0.22),70+i,s,62,P(u,0.26+i*0.22,0.36+i*0.22))
    text(540,1130,"the browser checks the certificate",'h',54,GRAY,P(u,0.8,0.95))
def d(t,u):
    text(540,150,"3  Secret key",'b',100,PURPLE,P(u,0.02,0.2)); vbox(60,300,1020,500,PURPLE_P,P(u,0.15,0.3),80,"both make the\nsame secret key",64,P(u,0.22,0.4)); blk(540,820,P(u,0.4,0.65),1.8)
    text(540,1180,"now everything is encrypted",'b',60,ORANGE,P(u,0.7,0.92))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
