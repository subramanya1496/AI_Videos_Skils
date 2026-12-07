from nr_common import *
GREY_T=(160,170,190); GREEN_T=(120,230,150)
RED_P=(255,214,214)
def cta4(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"Subnetting and CIDR Explained",'b',68,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"on my YouTube channel",58,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.7,0.77),912,"Simple Stacks: follow!",70,P(u,0.77,0.9))
def blk(cx,cy,p,k=2.2,col=GREEN_P,open_=False,sd=0):
    if p<=0: return
    sh=[(-40,-8),(-40,-60),(-25,-90),(0,-100),(25,-90),(40,-60),(40,-30 if open_ else -8)]
    stroke(wob([(cx+x*k,cy+y*k) for x,y in sh],1100+sd,1.0),p,INK,9); box(cx-62*k,cy-8*k,cx+62*k,cy+72*k,col,p,1110+sd,r=14)
    if p>=1: stroke(wob([(cx,cy+18*k),(cx,cy+46*k)],1120+sd,0.5),1,INK,9)
def cross(x,y,p,sd=0,k=3):
    stroke(wob([(x-16*k,y-16*k),(x+16*k,y+16*k)],710+sd,0.6),clamp(p*2),RED,12); stroke(wob([(x+16*k,y-16*k),(x-16*k,y+16*k)],711+sd,0.6),clamp(p*2-1),RED,12)
MC={'GET':BLUE_P,'POST':GREEN_P,'PUT':YEL_P,'PATCH':PURPLE_P,'DELETE':RED_P}
def tick(x,y,p,sd=0,k=4):
    stroke(wob([(x-18*k,y),(x-6*k,y+15*k),(x+20*k,y-18*k)],700+sd,0.6),p,GREEN,14)
def tick(x,y,p,sd=0,k=4):
    stroke(wob([(x-18*k,y),(x-6*k,y+15*k),(x+20*k,y-18*k)],700+sd,0.6),p,GREEN,14)
