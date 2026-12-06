from nr_common import *
def a(t,u):
    text(540,200,"3-way\nhandshake",'b',130,GREEN,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),250,800,2.0,1); bigic(ic_rack,P(u,0.25,0.4),830,800,2.0,2,GREEN_P)
    text(540,1130,"interview favourite!",'b',80,ORANGE,P(u,0.6,0.9))
def hsr(u,n,a):
    bigic(ic_laptop,1,250,330,1.5,1); text(250,440,"Client",'b',52,INK); bigic(ic_rack,1,830,330,1.5,2,GREEN_P); text(830,440,"Server",'b',52,INK)
    stroke(wob([(250,490),(250,1200)],3,1),1,GRAY,5); stroke(wob([(830,490),(830,1200)],4,1),1,GRAY,5)
    labs=[("SYN",BLUE,1,560),("SYN-ACK",GREEN,-1,780),("ACK",ORANGE,1,1000)]
    for i in range(n):
        l,c,d_,y=labs[i]; p=P(u,a[i],a[i]+0.2); A=(260,y) if d_>0 else (820,y); B=(820,y+60) if d_>0 else (260,y+60)
        arrow(A,B,p,c,10,10+i); text(540,y-45,l,'b',80,c,P(u,a[i]+0.1,a[i]+0.3))
def b(t,u): hsr(u,1,[0.15]); text(540,1260,"\"I want to connect\"",'h',64,GRAY,P(u,0.55,0.85))
def c(t,u): hsr(u,2,[0.0,0.2]); text(540,1260,"\"got it, ready too\"",'h',64,GRAY,P(u,0.55,0.85))
def d(t,u): hsr(u,3,[0.0,0.0,0.15]); vbox(220,1215,860,1300,GREEN_P,P(u,0.55,0.7),20,"Connection open!",60,P(u,0.62,0.8))
def e(t,u): cta2(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
