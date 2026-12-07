from hdr import *
def a(t,u):
    text(540,200,"The\npadlock",'b',170,INK,P(t,0.2,1.6)); blk(540,730,P(u,0.2,0.6),2.6); text(540,1150,"= HTTPS",'b',130,ORANGE,P(u,0.55,0.85))
def b(t,u):
    text(540,150,"plain HTTP",'b',100,RED,P(u,0.02,0.2)); vbox(60,300,1020,560,RED_P,P(u,0.2,0.35),20,"user=anita\npassword=1234",72,P(u,0.3,0.5),'m')
    vbox(120,680,960,860,WHITE,P(u,0.5,0.65),21,"anyone on the path\ncan read it!",64,P(u,0.6,0.8)); text(540,1000,"Wi-Fi, ISP, other networks",'h',54,GRAY,P(u,0.75,0.95))
def c(t,u):
    vbox(60,170,1020,380,YEL_P,P(u,0.05,0.2),30,"HTTP",110,P(u,0.12,0.25)); text(540,470,"+",'b',120,INK,P(u,0.25,0.35)); vbox(60,560,1020,770,GREEN_P,P(u,0.3,0.45),31,"TLS",110,P(u,0.37,0.5))
    text(540,870,"=",'b',120,INK,P(u,0.5,0.6)); vbox(60,960,1020,1170,ORANGE_P,P(u,0.55,0.7),32,"HTTPS",110,P(u,0.62,0.75))
def d(t,u):
    vbox(60,170,1020,430,GREEN_P,P(u,0.05,0.2),40,"x9#Qz!7Lp\nK2@w8Rt5",76,P(u,0.15,0.35),'m'); text(540,560,"encrypted: scrambled bytes",'h',58,GRAY,P(u,0.3,0.5))
    vbox(120,680,960,880,RED_P,P(u,0.5,0.65),41,"the spy sees\nonly this",66,P(u,0.6,0.8)); blk(540,1120,P(u,0.75,0.95),1.1,sd=3)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
