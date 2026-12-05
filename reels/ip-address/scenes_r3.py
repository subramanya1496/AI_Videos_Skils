from common_r import *
def a(t,u):
    text(540,380,"Why is the internet\nrunning out of\naddresses?",'b',100,INK,P(t,0.2,1.8))
    tag(540,720,"available addresses",P(u,0.2,0.3),GRAY,52,'h')
    pb=P(u,0.2,0.3); draw_ic(ic_box,pb,100,770,980,860,1,WHITE,16)
    if pb>=1: fill(rrect_pts(108,778,108+860*(1-0.9*ease(P(u,0.3,0.55))),852,10),GREEN_P,(0,0))
    tag(540,1000,"and what is the fix?",P(u,0.5,0.7),ORANGE,90)
def b(t,u):
    tag(540,200,"IPv4",P(u,0.02,0.12),BLUE,140)
    for k in range(32):
        r,c_=k//8,k%8; a_=0.12+k*0.008; x=120+c_*100; y=330+r*115
        pb=P(u,a_,a_+0.03); draw_ic(ic_box,pb,x,y,x+90,y+90,k,YEL_P if r%2==0 else GREEN_P,10,3)
        if pb>=1: text(x+45,y+45,str((k*7)%2),'m',48,INK) if False else None
    tag(540,860,"32 bits",P(u,0.38,0.55),ORANGE,110)
    tag(540,1020,"about 4.3 billion\naddresses",P(u,0.58,0.85),GREEN,84)
def c(t,u):
    for i,(w,fc) in enumerate([("Phones",YEL_P),("Laptops",BLUE_P),("TVs",GREEN_P),("Cameras",ORANGE_P),("Cars",PURPLE_P)]):
        a_=0.06+i*0.11; vbox(190,170+i*140,890,270+i*140,fc,P(u,a_,a_+0.05),30+i,w,64,P(u,a_+0.04,a_+0.1))
    tag(540,940,"more devices\nthan addresses",P(u,0.62,0.78),GRAY,76,'h'); tag(540,1100,"OUT OF ADDRESSES",P(u,0.78,0.95),RED,86)
def d(t,u):
    tag(540,200,"IPv6",P(u,0.02,0.12),GREEN,140)
    box(100,330,980,420,GREEN_P,P(u,0.15,0.3),1,"128 bits",64,'b',P(u,0.28,0.4),r=20); box(100,450,320,530,BLUE_P,P(u,0.2,0.3),2,"32 bits",44,'b',P(u,0.3,0.4),r=20)
    tag(540,700,"about 340\nundecillion",P(u,0.42,0.68),INK,110); tag(540,900,"addresses",P(u,0.62,0.72),GRAY,70,'h')
    tag(540,1040,"enough for everything",P(u,0.82,0.98),ORANGE,76)
def e(t,u):
    tag(540,260,"IPv6 address",P(u,0.02,0.18),GREEN,90)
    text(540,470,"2001:db8::1",'m',108,INK,P(u,0.24,0.52))
    tag(540,640,":: = a run of zeros",P(u,0.5,0.66),BLUE,58,'h'); tag(540,720,"hex digits: 0-9 and a-f",P(u,0.58,0.7),GRAY,52,'h')
    tag(540,920,"different look,\nsame job",P(u,0.74,0.95),GREEN,100)
SC={'a':a,'b':b,'c':c,'d':d,'e':e,'f':cta}; HEAD={}
