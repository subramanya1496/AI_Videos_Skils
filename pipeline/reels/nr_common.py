from common_r import *
import math
PURPLE=(130,100,200); PURPLE_P=globals().get("PURPLE_P",(225,215,240)); ORANGE_P=globals().get("ORANGE_P",(255,225,200))
def ic_switch(cx,cy,sd):
    b=rrect_pts(cx-80,cy-22,cx+80,cy+22,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(6): st.append((wob(rrect_pts(cx-62+i*25,cy-8,cx-48+i*25,cy+10,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,GREEN_P)],st
def ic_hub(cx,cy,sd):
    b=rrect_pts(cx-70,cy-20,cx+70,cy+20,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(4): st.append((wob(rrect_pts(cx-48+i*32,cy-7,cx-34+i*32,cy+9,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,(235,235,235))],st
def ic_phone(cx,cy,sd):
    b=rrect_pts(cx-24,cy-42,cx+24,cy+42,8); return [(b,BLUE_P)],[(wob(b,sd,0.8,closed=True),INK,3.5),(wob([(cx-10,cy+31),(cx+10,cy+31)],sd+1,0.3),INK,3)]
def ic_tv(cx,cy,sd):
    b=rrect_pts(cx-60,cy-38,cx+60,cy+32,6); s=wob([(cx-20,cy+32),(cx-30,cy+48),(cx+30,cy+48),(cx+20,cy+32)],sd+1,0.5)
    return [(b,PURPLE_P)],[(wob(b,sd,1,closed=True),INK,3.5),(s,INK,3)]
def pkt(x,y,p,sd,txt="",w=110,h=70,fc=YEL_P):
    if p<=0: return
    box(x-w//2,y-h//2,x+w//2,y+h//2,fc,p,sd,txt,34,'h',1 if p>=1 else 0,r=10)
def lerp(a,b,p): return (a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p)
def cta_r(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"Computer Networks Explained",'b',62,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"Watch it on my YouTube channel",56,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.78,0.85),912,"Follow for more tech!",70,P(u,0.85,0.97))
from common_r import *
import math
PURPLE=(130,100,200); PURPLE_P=globals().get("PURPLE_P",(225,215,240)); ORANGE_P=globals().get("ORANGE_P",(255,225,200))
def ic_switch(cx,cy,sd):
    b=rrect_pts(cx-80,cy-22,cx+80,cy+22,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(6): st.append((wob(rrect_pts(cx-62+i*25,cy-8,cx-48+i*25,cy+10,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,GREEN_P)],st
def ic_hub(cx,cy,sd):
    b=rrect_pts(cx-70,cy-20,cx+70,cy+20,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(4): st.append((wob(rrect_pts(cx-48+i*32,cy-7,cx-34+i*32,cy+9,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,(235,235,235))],st
def ic_phone(cx,cy,sd):
    b=rrect_pts(cx-24,cy-42,cx+24,cy+42,8); return [(b,BLUE_P)],[(wob(b,sd,0.8,closed=True),INK,3.5),(wob([(cx-10,cy+31),(cx+10,cy+31)],sd+1,0.3),INK,3)]
def ic_tv(cx,cy,sd):
    b=rrect_pts(cx-60,cy-38,cx+60,cy+32,6); s=wob([(cx-20,cy+32),(cx-30,cy+48),(cx+30,cy+48),(cx+20,cy+32)],sd+1,0.5)
    return [(b,PURPLE_P)],[(wob(b,sd,1,closed=True),INK,3.5),(s,INK,3)]
def pkt(x,y,p,sd,txt="",w=110,h=70,fc=YEL_P):
    if p<=0: return
    box(x-w//2,y-h//2,x+w//2,y+h//2,fc,p,sd,txt,34,'h',1 if p>=1 else 0,r=10)
def lerp(a,b,p): return (a[0]+(b[0]-a[0])*p,a[1]+(b[1]-a[1])*p)
def cta_r(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"Computer Networks Explained",'b',62,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"Watch it on my YouTube channel",56,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.78,0.85),912,"Follow for more tech!",70,P(u,0.85,0.97))
def cta2(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"TCP vs UDP Explained",'b',66,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"on my YouTube channel",58,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.7,0.77),912,"Simple Stacks: follow!",70,P(u,0.77,0.9))
