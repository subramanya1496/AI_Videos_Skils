from dhelp import *
import math
PURPLE=(130,100,200)
# ---------- extra icons
def ic_switch(cx,cy,sd):
    b=rrect_pts(cx-80,cy-22,cx+80,cy+22,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(6): st.append((wob(rrect_pts(cx-62+i*25,cy-8,cx-48+i*25,cy+10,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,GREEN_P)],st
def ic_hub(cx,cy,sd):
    b=rrect_pts(cx-70,cy-20,cx+70,cy+20,6); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(4): st.append((wob(rrect_pts(cx-48+i*32,cy-7,cx-34+i*32,cy+9,2),sd+1+i,0.4,closed=True),INK,2.5))
    return [(b,(235,235,235))],st
def ic_modem(cx,cy,sd):
    b=rrect_pts(cx-62,cy-26,cx+62,cy+26,8); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for i in range(3): st.append((wob(ell_pts(cx-34+i*22,cy,5,5,10),sd+1+i,0.3),INK,2.5))
    st.append((wob([(cx+22,cy),(cx+48,cy)],sd+5,0.5),INK,3))
    return [(b,YEL_P)],st
def ic_ap(cx,cy,sd):
    b=rrect_pts(cx-46,cy+4,cx+46,cy+30,8); st=[(wob(b,sd,1.2,closed=True),INK,3.5)]
    for r in (22,38,54):
        pts=[(cx+r*math.cos(math.radians(a)),cy-4+r*math.sin(math.radians(a))) for a in range(-135,-44,10)]; st.append((wob(pts,sd+r,0.5),BLUE,4))
    return [(b,PURPLE_P)],st
def ic_wall(cx,cy,sd):
    fills=[];st=[]
    for r in range(3):
        for c in range(3):
            x=cx-60+c*40+(20 if r%2 else 0)-(20 if r%2 and c==2 else 0); w=40 if not(r%2 and c in (0,2)) else 20
            x=cx-60+c*40 if r%2==0 else cx-60+(c*40-20)
    rows=[(0,[(-60,-20),(-20,20),(20,60)]),(1,[(-60,-40),(-40,0),(0,40),(40,60)]),(2,[(-60,-20),(-20,20),(20,60)])]
    for r,cells in rows:
        for a,b_ in cells:
            p=rrect_pts(cx+a,cy-40+r*28,cx+b_,cy-14+r*28,2); fills.append((p,ORANGE_P)); st.append((wob(p,sd+r*7+a,0.6,closed=True),INK,3))
    return fills,st
def ic_printer(cx,cy,sd):
    b=rrect_pts(cx-50,cy-12,cx+50,cy+32,6); t=rrect_pts(cx-28,cy-42,cx+28,cy-12,3); o=rrect_pts(cx-34,cy+22,cx+34,cy+48,3)
    return [(b,BLUE_P),(t,WHITE),(o,WHITE)],[(wob(b,sd,1,closed=True),INK,3.5),(wob(t,sd+1,0.8,closed=True),INK,3),(wob(o,sd+2,0.8,closed=True),INK,3)]
def ic_phone(cx,cy,sd):
    b=rrect_pts(cx-24,cy-42,cx+24,cy+42,8); return [(b,BLUE_P)],[(wob(b,sd,0.8,closed=True),INK,3.5),(wob([(cx-10,cy+31),(cx+10,cy+31)],sd+1,0.3),INK,3)]
def ic_usb(cx,cy,sd):
    b=rrect_pts(cx-40,cy-16,cx+20,cy+16,4); c=rrect_pts(cx+20,cy-10,cx+48,cy+10,2)
    return [(b,YEL_P),(c,(220,220,225))],[(wob(b,sd,0.8,closed=True),INK,3.5),(wob(c,sd+1,0.6,closed=True),INK,3)]
def ic_cable(pts,p,sd,col=INK): stroke(wob(pts,sd,1.0),p,col,4)
def N(ic,p,x,y,sd,lab=None,lp=1.0,*a):
    draw_ic(ic,p,x,y,sd,*a)
    if lab and p>=1: text(x,y+(70 if ic in (ic_laptop,ic_rack) else 58),lab,'b',26,INK,lp)
def lap(x,y,u,a,sd,lab=None,col=INK): N(ic_laptop,P(u,a,a+0.08),x,y,sd,lab,P(u,a+0.06,a+0.14))
def lnk(p0,p1,u,a,sd,col=GRAY,w=3): arrow(p0,p1,P(u,a,a+0.08),col,w,sd) if False else stroke(wob([p0,p1],sd,1.0),P(u,a,a+0.08),col,w)
def dots(pts,col=ORANGE,r=9):
    for x,y in pts: CTX.d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=col,outline=INK,width=2*S//2)
def node(x,y,p,sd,lab=None,fc=BLUE_P,r=26):
    if p<=0: return
    draw_ic(ic_box,p,x-r,y-r*0.8,x+r,y+r*0.8,sd,fc,8)
    if lab and p>=1: text(x,y+r+16,lab,'h',20,GRAY)
def pk(u,a,b,end,A,B,s,kind='q',off=(0,0)): packet(u,a,b,end,A,B,s,kind,off)
