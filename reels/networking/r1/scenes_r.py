from nr_common import *
def a(t,u):
    text(540,200,"How do your\ndevices talk?",'b',112,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),270,700,2.2,1); bigic(ic_phone,P(u,0.3,0.45),800,680,2.4,2); bigic(ic_tv,P(u,0.45,0.6),540,1000,2.0,3)
    for i,(a_,b_) in enumerate([((370,740),(700,700)),((760,760),(600,940)),((340,780),(480,930))]): stroke(wob([a_,b_],10+i,1),P(u,0.6+i*0.07,0.7+i*0.07),BLUE,6)
    text(540,1200,"= a NETWORK!",'b',96,ORANGE,P(u,0.82,0.96))
def b(t,u):
    text(540,150,"Network",'b',110,INK,P(u,0.04,0.2))
    for i,(x,y,ic) in enumerate([(220,500,ic_laptop),(860,500,ic_phone),(220,950,ic_tv),(860,950,ic_laptop)]): bigic(ic,P(u,0.16+i*0.07,0.26+i*0.07),x,y,2.0,20+i)
    for i,(a_,b_) in enumerate([((330,500),(750,500)),((860,590),(860,870)),((330,950),(750,950)),((220,590),(220,860))]): stroke(wob([a_,b_],30+i,1),P(u,0.5+i*0.07,0.6+i*0.07),BLUE,7)
    text(540,1170,"devices + links",'b',90,ORANGE,P(u,0.78,0.92)); text(540,1260,"cable or Wi-Fi",'h',60,GRAY,P(u,0.86,0.98))
def c(t,u):
    vbox(60,110,1020,560,GREEN_P,P(u,0.04,0.16),40,"",10,0)
    text(540,170,"LAN",'b',120,GREEN,P(u,0.1,0.2)); text(540,265,"home / office",'h',60,GRAY,P(u,0.18,0.3))
    bigic(ic_switch,P(u,0.2,0.3),540,430,2.0,41)
    for i,x in enumerate((220,860)): bigic(ic_laptop,P(u,0.26+i*0.05,0.34+i*0.05),x,430,1.3,42+i)
    for i,(a_,b_) in enumerate([((310,440),(430,430)),((650,430),(770,440))]): stroke(wob([a_,b_],50+i,0.8),P(u,0.34+i*0.04,0.4+i*0.04),GRAY,5)
    text(540,700,"WAN",'b',120,PURPLE,P(u,0.5,0.62)); text(540,790,"across countries",'h',60,GRAY,P(u,0.6,0.7))
    for i,(x,y,l) in enumerate([(220,980,"India"),(540,900,"UK"),(860,980,"USA")]): bigic(ic_cloud,P(u,0.66+i*0.07,0.76+i*0.07),x,y,0.95,60+i,150,70); text(x,y,l,'b',44,INK,P(u,0.74+i*0.07,0.82+i*0.07))
    for i,(a_,b_) in enumerate([((330,960),(430,920)),((650,920),(750,960))]): stroke(wob([a_,b_],70+i,0.8),P(u,0.84+i*0.05,0.9+i*0.05),PURPLE,6)
def d(t,u):
    bigic(ic_cloud,P(u,0.04,0.2),540,300,2.2,80,150,70); text(540,300,"INTERNET",'b',80,INK,P(u,0.16,0.3))
    for i,(x,y) in enumerate([(200,800),(540,900),(880,800)]):
        a_=0.3+i*0.1; bigic(ic_cloud,P(u,a_,a_+0.1),x,y,1.0,81+i,110,55); text(x,y,"LAN",'b',46,INK,P(u,a_+0.08,a_+0.16))
        bigic(ic_router,P(u,a_+0.12,a_+0.2),x,y-160,1.0,85+i); stroke(wob([(x,y-110),(540,420) if i!=1 else (540,420)],90+i,1),P(u,a_+0.18,a_+0.26),GRAY,5)
    text(540,1130,"a network of networks",'b',80,ORANGE,P(u,0.8,0.96))
SC={'a':a,'b':b,'c':c,'d':d,'e':cta_r}; HEAD={}
