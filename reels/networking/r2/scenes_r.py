from nr_common import *
def a(t,u):
    text(540,200,"Hub  Switch  Router",'b',100,INK,P(t,0.2,1.8))
    bigic(ic_hub,P(u,0.2,0.35),540,520,2.4,1); text(540,640,"HUB",'b',80,GRAY,P(u,0.3,0.4))
    bigic(ic_switch,P(u,0.4,0.55),540,820,2.2,2); text(540,940,"SWITCH",'b',80,GREEN,P(u,0.5,0.6))
    bigic(ic_router,P(u,0.62,0.78),540,1120,2.4,3); text(540,1250,"ROUTER",'b',80,ORANGE,P(u,0.74,0.86))
def b(t,u):
    text(540,130,"HUB",'b',110,GRAY,P(u,0.04,0.16)); bigic(ic_hub,P(u,0.08,0.2),540,650,2.6,10)
    ps=[(200,350),(880,350),(200,950),(880,950)]
    for i,(x,y) in enumerate(ps): bigic(ic_laptop,P(u,0.14+i*0.04,0.24+i*0.04),x,y,1.5,11+i)
    for i,(x,y) in enumerate(ps): stroke(wob([(540+(-90 if x<540 else 90),650),(x+(60 if x<540 else -60),y+(60 if y<650 else -60))],20+i,1),P(u,0.4+i*0.06,0.5+i*0.06),ORANGE,6)
    text(540,1130,"data goes to EVERYONE",'b',72,RED,P(u,0.72,0.88)); text(540,1220,"noisy, slow, not private",'h',56,GRAY,P(u,0.84,0.96))
def c(t,u):
    text(540,130,"SWITCH",'b',110,GREEN,P(u,0.04,0.16)); bigic(ic_switch,P(u,0.08,0.2),540,650,2.4,30)
    ps=[(200,350),(880,350),(200,950),(880,950)]; labs=["A","B","C","D"]
    for i,(x,y) in enumerate(ps): bigic(ic_laptop,P(u,0.14+i*0.04,0.24+i*0.04),x,y,1.5,31+i); text(x,y+120,labs[i],'b',56,INK,P(u,0.26+i*0.04,0.32+i*0.04))
    for i,(x,y) in enumerate(ps): stroke(wob([(540+(-90 if x<540 else 90),650),(x+(60 if x<540 else -60),y+(60 if y<650 else -60))],40+i,1),P(u,0.4+i*0.03,0.46+i*0.03),GRAY,5)
    stroke(wob([(260,410),(450,630)],50,1),P(u,0.6,0.72),BLUE,10); stroke(wob([(630,670),(820,890)],51,1),P(u,0.7,0.82),BLUE,10)
    text(540,1130,"A  to  D only",'b',80,GREEN,P(u,0.78,0.92)); text(540,1220,"fast, quiet, private",'h',56,GRAY,P(u,0.86,0.98))
def d(t,u):
    text(540,130,"ROUTER",'b',110,ORANGE,P(u,0.04,0.16))
    bigic(ic_cloud,P(u,0.1,0.22),270,430,1.2,60,150,70); text(270,430,"Home\nnetwork",'b',44,INK,P(u,0.2,0.3))
    bigic(ic_cloud,P(u,0.16,0.28),810,430,1.2,61,150,70); text(810,430,"Internet",'b',44,INK,P(u,0.26,0.36))
    bigic(ic_router,P(u,0.3,0.45),540,760,2.8,62)
    stroke(wob([(380,520),(480,700)],63,1),P(u,0.46,0.56),GRAY,7); stroke(wob([(700,700),(800,520)],64,1),P(u,0.54,0.64),GRAY,7)
    pkt(380+(420)*P(u,0.62,0.9)*0.5,500+(180)*P(u,0.62,0.9),P(u,0.6,0.64),65,"data") if False else None
    text(540,1040,"connects networks",'b',80,INK,P(u,0.66,0.8)); text(540,1140,"picks the best path",'h',60,GRAY,P(u,0.78,0.92))
SC={'a':a,'b':b,'c':c,'d':d,'e':cta_r}; HEAD={}
