from hdr import *
def a(t,u):
    text(540,230,"API status\ncodes",'b',150,INK,P(t,0.2,1.6))
    for i,(c_,fc) in enumerate([("2xx",GREEN_P),("4xx",YEL_P),("5xx",RED_P)]): vbox(60+i*330,700,330+i*330,900,fc,P(u,0.3+i*0.15,0.42+i*0.15),60+i,c_,90,P(u,0.36+i*0.15,0.48+i*0.15))
def b(t,u):
    vbox(60,160,1020,420,GREEN_P,P(u,0.05,0.25),61,"2xx\nsuccess",110,P(u,0.15,0.35)); text(540,560,"200  OK",'b',100,GREEN,P(u,0.3,0.55)); text(540,730,"201  Created",'b',100,GREEN,P(u,0.55,0.85)); tick(540,950,P(u,0.8,1.0),0)
def c(t,u):
    vbox(60,160,1020,420,YEL_P,P(u,0.05,0.2),62,"4xx\nyour mistake",110,P(u,0.12,0.3)); text(540,560,"400  Bad Request",'b',84,INK,P(u,0.3,0.5)); text(540,720,"404  Not Found",'b',90,ORANGE,P(u,0.5,0.75)); text(540,900,"fix the request",'h',64,GRAY,P(u,0.75,0.95))
def d(t,u):
    vbox(60,160,1020,420,RED_P,P(u,0.05,0.25),63,"5xx\nserver failed",110,P(u,0.15,0.35)); text(540,570,"500  Internal\nServer Error",'b',90,RED,P(u,0.3,0.6)); text(540,900,"not your mistake",'h',66,GRAY,P(u,0.65,0.9))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
