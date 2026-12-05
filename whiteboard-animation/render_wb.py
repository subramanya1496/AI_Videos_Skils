import math, json, sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
from script_text import SCENES
W,H,S,FPS=1280,720,2,30
LEAD,TAIL=0.35,0.6
INK=(43,43,58); BLUE=(59,130,196); ORANGE=(232,131,58); GREEN=(60,160,105); RED=(217,83,79); GRAY=(120,120,135)
BLUE_P=(214,232,247); ORANGE_P=(253,229,208); GREEN_P=(214,240,226); PURPLE_P=(232,222,246); YEL_P=(255,243,200); YEL=(255,217,102); WHITE=(255,255,255)
FONTS={'b':"fonts/CaveatBrush-Regular.ttf",'h':"fonts/PatrickHand-Regular.ttf",'m':"/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"}
_fc={}
def F(k,size):
    if (k,size) not in _fc: _fc[(k,size)]=ImageFont.truetype(FONTS[k],int(size*S))
    return _fc[(k,size)]
class C: tip=None
CTX=C()
def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def P(u,a,b): return clamp((u-a)/(b-a))
def ease(p): return p*p*(3-2*p)
def rnd(a,b):
    v=math.sin(a*12.9898+b*78.233)*43758.5453; return (v-math.floor(v))-0.5
def wob(pts,seed,amp=1.5,step=28,closed=False):
    dense=[pts[0]]
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(L/step))
        for k in range(1,n+1):
            f=k/n; dense.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f))
    m=len(dense); out=[]
    for i,(x,y) in enumerate(dense):
        j=0 if (closed and i==m-1) else i
        out.append((x+rnd(seed*31+j,CTX.boil*3+1)*2*amp,y+rnd(seed*17+j,CTX.boil*5+2)*2*amp))
    return out
def rrect_pts(x0,y0,x1,y1,r=12):
    pts=[]
    def arc(cx,cy,a0,a1):
        for k in range(6):
            a=math.radians(a0+(a1-a0)*k/5); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    arc(x1-r,y0+r,-90,0); arc(x1-r,y1-r,0,90); arc(x0+r,y1-r,90,180); arc(x0+r,y0+r,180,270)
    pts.append(pts[0]); return pts
def ell_pts(cx,cy,rx,ry,n=28):
    return [(cx+rx*math.cos(math.radians(-90+360*k/n)),cy+ry*math.sin(math.radians(-90+360*k/n))) for k in range(n+3)]
def fill(pts,color,off=(3,3)):
    CTX.d.polygon([((x+off[0])*S,(y+off[1])*S) for x,y in pts],fill=color)
def stroke(pts,p,color,w):
    if p<=0 or len(pts)<2: return
    L=[0.0]
    for a,b in zip(pts,pts[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    if p<1:
        tgt=L[-1]*p; q=[pts[0]]
        for i in range(1,len(pts)):
            if L[i]<=tgt: q.append(pts[i])
            else:
                f=(tgt-L[i-1])/max(1e-6,L[i]-L[i-1]); a,b=pts[i-1],pts[i]
                q.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)); break
        pts=q; CTX.tip=pts[-1]
    pp=[(x*S,y*S) for x,y in pts]
    CTX.d.line(pp,fill=color,width=int(w*S),joint="curve")
    r=w*S/2
    for (x,y) in (pp[0],pp[-1]): CTX.d.ellipse([x-r,y-r,x+r,y+r],fill=color)
def strokes_draw(st,p):
    n=len(st)
    for k,(pts,c,w) in enumerate(st):
        pk=clamp(p*n-k)
        if pk>0: stroke(pts,pk,c,w)
def text(x,y,s,kind='h',size=26,color=INK,p=1.0,align='c'):
    lines=s.split("\n"); lh=size*1.18; n=int(sum(len(l) for l in lines)*p+1e-6)
    y0=y-(len(lines)-1)*lh/2; f=F(kind,size)
    for i,l in enumerate(lines):
        if n<=0: break
        w=CTX.d.textlength(l,font=f)/S
        xl=x-w/2 if align=='c' else (x if align=='l' else x-w)
        if n<len(l): CTX.tip=(xl+CTX.d.textlength(l[:n],font=f)/S,y0+i*lh+size*0.2)
        CTX.d.text((xl*S,(y0+i*lh)*S),l[:n],font=f,fill=color,anchor='lm'); n-=len(l)
def tw(s,kind,size): return max(CTX.d.textlength(l,font=F(kind,size))/S for l in s.split("\n"))
def draw_ic(fn,p,*a):
    if p<=0: return
    fills,st=fn(*a)
    if p>0.55:
        for pts,c in fills: fill(pts,c)
    strokes_draw(st,p)
# ---- icons
def ic_browser(cx,cy,sd):
    x0,y0,x1,y1=cx-85,cy-60,cx+85,cy+60; body=rrect_pts(x0,y0,x1,y1,8)
    st=[(wob(body,sd,1.5,closed=True),INK,3.5),(wob([(x0,cy-33),(x1,cy-33)],sd+1,1.0),INK,3)]
    for i,dx in enumerate((-70,-57,-44)): st.append((wob(ell_pts(cx+dx,cy-47,4,4,10),sd+2+i,0.4),INK,2.5))
    st.append((wob(rrect_pts(cx-28,cy-53,cx+78,cy-40,5),sd+5,0.7,closed=True),INK,2))
    st+= [(wob([(x0+14,cy-8),(x0+100,cy-8)],sd+6,1),INK,3),(wob([(x0+14,cy+12),(x0+70,cy+12)],sd+7,1),INK,3),(wob(rrect_pts(x0+14,cy+26,x0+60,cy+48,3),sd+8,0.8,closed=True),INK,2.5)]
    return [(body,BLUE_P)],st
def ic_building(cx,cy,sd):
    roof=[(cx-75,cy-28),(cx,cy-66),(cx+75,cy-28),(cx-75,cy-28)]; base=rrect_pts(cx-62,cy-28,cx+62,cy+44,3); steps=rrect_pts(cx-75,cy+44,cx+75,cy+60,3)
    st=[(wob(roof,sd,1.3,closed=True),INK,3.5),(wob(base,sd+1,1.3,closed=True),INK,3.5),(wob(steps,sd+2,1.2,closed=True),INK,3.5)]
    for i,dx in enumerate((-36,0,36)): st.append((wob([(cx+dx,cy-18),(cx+dx,cy+36)],sd+3+i,1),INK,3))
    return [(roof,ORANGE_P),(base,ORANGE_P),(steps,ORANGE_P)],st
def ic_rack(cx,cy,sd,fc):
    fills=[];st=[]
    for i in range(3):
        y=cy-50+i*33; r=rrect_pts(cx-70,y,cx+70,y+30,5); fills.append((r,fc))
        st+=[(wob(r,sd+i*3,1.2,closed=True),INK,3),(wob(ell_pts(cx-52,y+15,4,4,10),sd+i*3+1,0.4),INK,2.5),(wob([(cx-34,y+15),(cx+44,y+15)],sd+i*3+2,0.8),INK,2.5)]
    return fills,st
def ic_chip(cx,cy,sd,w=84,h=40):
    body=rrect_pts(cx-w/2,cy-h/2,cx+w/2,cy+h/2,5); st=[(wob(body,sd,1,closed=True),INK,2.5)]
    for i in range(4):
        x=cx-w/2+14+i*(w-28)/3
        st+=[(wob([(x,cy-h/2),(x,cy-h/2-8)],sd+1+i,0.4),INK,2.5),(wob([(x,cy+h/2),(x,cy+h/2+8)],sd+9+i,0.4),INK,2.5)]
    return [(body,GREEN_P)],st
def ic_clock(cx,cy,sd,r=30):
    c=ell_pts(cx,cy,r,r,24); st=[(wob(c,sd,1,closed=True),INK,3),(wob([(cx,cy),(cx,cy-r*0.6)],sd+1,0.3),INK,3),(wob([(cx,cy),(cx+r*0.45,cy+r*0.2)],sd+2,0.3),INK,3)]
    return [(c,YEL_P)],st
def ic_diamond(cx,cy,hw,hh,sd,fc):
    pts=[(cx,cy-hh),(cx+hw,cy),(cx,cy+hh),(cx-hw,cy),(cx,cy-hh)]
    return [(pts,fc)],[(wob(pts,sd,1.5,closed=True),INK,3.5)]
def ic_box(x0,y0,x1,y1,sd,fc,r=12,w=3.5):
    b=rrect_pts(x0,y0,x1,y1,r); return [(b,fc)],[(wob(b,sd,1.4,closed=True),INK,w)]
def box(x0,y0,x1,y1,fc,p,sd,txt=None,size=28,kind='h',tp=None,r=12):
    draw_ic(ic_box,p,x0,y0,x1,y1,sd,fc,r)
    if txt and p>=1: text((x0+x1)/2,(y0+y1)/2,txt,kind,size,INK,1.0 if tp is None else tp)
def arrow(p0,p1,p,color=INK,w=3.5,sd=50):
    stroke(wob([p0,p1],sd,1.2),p,color,w)
    if p>=0.98:
        a=math.atan2(p1[1]-p0[1],p1[0]-p0[0])
        for da in (2.6,-2.6):
            stroke([p1,(p1[0]+16*math.cos(a+da),p1[1]+16*math.sin(a+da))],1,color,w)
def badge(cx,cy,n,p):
    if p<0.5 or n==0: return
    CTX.d.ellipse([(cx-16)*S,(cy-16)*S,(cx+16)*S,(cy+16)*S],fill=INK); text(cx,cy-1,str(n),'b',26,WHITE)
def bubble(x,y,s,fc,bc,size=24):
    w=tw(s,'h',size)+30; h=len(s.split("\n"))*size*1.18+16
    b=rrect_pts(x-w/2,y-h/2,x+w/2,y+h/2,12); fill(b,WHITE,(0,0)); fill(b,fc,(0,0))
    stroke(wob(b,int(x+y)%97,1.0,closed=True),1,bc,3); text(x,y,s,'h',size,INK)
KINDS={'q':(WHITE,BLUE),'r':(ORANGE_P,ORANGE),'a':(GREEN_P,GREEN)}
def packet(u,a,b,end,A,B,s,kind,off=(0,0)):
    if u<a or u>end: return
    f=ease(P(u,a,b)); x=A[0]+(B[0]-A[0])*f+off[0]; y=A[1]+(B[1]-A[1])*f+off[1]
    bubble(x,y,s,*KINDS[kind])
# ---- map layout
BR=(150,330); RS=(520,330); ROOT=(1020,150); TLD=(1020,335); AUTH=(1020,520)
def srv_line(srv,p,sd): arrow((600,330),(935,srv[1]),p,GRAY,3,sd)
def browser(p=1,typed=1.0,pos=BR):
    draw_ic(ic_browser,p,pos[0],pos[1],11)
    if p>=1: text(pos[0]+25,pos[1]-46,"example.com",'h',15,INK,typed)
def resolver(p=1,sub=True,pos=RS):
    draw_ic(ic_building,p,pos[0],pos[1],21)
    if p>=1:
        text(pos[0],pos[1]+84,"DNS Resolver",'b',30,INK)
        if sub: text(pos[0],pos[1]+112,"(ISP / Google / Cloudflare)",'h',20,GRAY)
    badge(pos[0]-80,pos[1]-62,2,p)
def server(pos,fc,p,label,n,sd,lsize=28):
    draw_ic(ic_rack,p,pos[0],pos[1],sd,fc)
    if p>=1: text(pos[0],pos[1]+72,label,'b',lsize,INK)
    badge(pos[0]-80,pos[1]-58,n,p)
def link_br(p): arrow((245,330),(440,330),p,GRAY,3,77)
# ---- scenes
def s1(t,u):
    text(640,140,"How does DNS work?",'b',104,INK,P(t,0.2,1.5))
    stroke(wob([(330+i*26,214+(8 if i%2 else -2)) for i in range(25)],5,0.8),P(t,1.5,2.4),ORANGE,5)
    box(100,350,400,450,BLUE_P,P(u,0.2,0.3),1); 
    if P(u,0.2,0.3)>=1: text(250,400,"example.com",'b',46,INK,P(u,0.3,0.42))
    arrow((410,400),(520,400),P(u,0.42,0.5),INK,4,2)
    box(530,340,750,460,YEL_P,P(u,0.5,0.6),2); 
    if P(u,0.5,0.6)>=1: text(640,400,"DNS",'b',70,INK)
    arrow((760,400),(870,400),P(u,0.62,0.7),INK,4,3)
    box(880,350,1180,450,GREEN_P,P(u,0.7,0.78),4)
    if P(u,0.7,0.78)>=1: text(1030,400,"203.0.113.10",'b',46,INK,P(u,0.78,0.92))
    text(250,490,"a name\n(what humans use)",'h',26,BLUE,P(u,0.4,0.5)); text(1030,490,"an IP address\n(what computers use)",'h',26,GREEN,P(u,0.9,1.0))
def s2(t,u):
    page=rrect_pts(260,100,1020,610,10); fill(page,(255,253,246),(4,4)); fill(page,(255,253,246),(0,0))
    stroke(wob(page,7,1.5,closed=True),P(t,0.2,1.0),INK,3.5)
    for k,y in enumerate((300,370,440,510,580)): stroke(wob([(275,y),(1005,y)],20+k,1),P(u,0.1,0.25),(170,200,235),2)
    stroke(wob([(330,110),(330,600)],30,1),P(u,0.1,0.25),(235,150,150),2.5)
    text(480,170,"Name",'b',40,BLUE,P(u,0.18,0.26)); text(860,170,"IP address",'b',40,GREEN,P(u,0.2,0.3))
    text(480,205,"(for humans)",'h',22,GRAY,P(u,0.24,0.3)); text(860,205,"(for computers)",'h',22,GRAY,P(u,0.26,0.32))
    rows=[("example.com","203.0.113.10"),("mail.example.com","198.51.100.7"),("docs.example.org","192.0.2.55"),("shop.example.net","203.0.113.42")]
    if u>0.9: fill([(380,255),(970,255),(970,297),(380,297)],YEL,(0,0))
    for i,(a,b) in enumerate(rows):
        y=275+i*70; s0=0.32+i*0.14
        text(480,y,a,'h',34,INK,P(u,s0,s0+0.06)); arrow((600,y),(700,y),P(u,s0+0.05,s0+0.1),INK,3,40+i); text(860,y,b,'h',34,INK,P(u,s0+0.09,s0+0.14))
def s3(t,u):
    browser(P(u,0.02,0.15),P(u,0.08,0.2),(150,260)); 
    arrow((245,260),(490,260),P(u,0.18,0.26),INK,3.5,31)
    draw_ic(ic_diamond,P(u,0.24,0.36),600,260,105,70,32,BLUE_P)
    if P(u,0.24,0.36)>=1: text(600,260,"browser\ncache?",'h',26)
    arrow((710,260),(850,260),P(u,0.42,0.5),GREEN,3.5,33); text(780,236,"yes",'h',26,GREEN,P(u,0.44,0.5))
    box(860,222,1190,298,GREEN_P,P(u,0.5,0.56),34,"Use it. Done!",30)
    arrow((600,330),(600,395),P(u,0.6,0.68),RED,3.5,35); text(640,362,"no",'h',26,RED,P(u,0.62,0.68))
    draw_ic(ic_diamond,P(u,0.66,0.78),600,470,105,70,36,PURPLE_P)
    if P(u,0.66,0.78)>=1: text(600,470,"OS\ncache?",'h',26)
    arrow((495,470),(440,470),P(u,0.78,0.82),GREEN,3.5,37); text(468,446,"yes",'h',24,GREEN,P(u,0.78,0.82))
    box(160,438,440,502,GREEN_P,P(u,0.8,0.86),38,"Use it. Done!",28)
    arrow((710,470),(850,470),P(u,0.86,0.92),RED,3.5,39); text(780,446,"no",'h',26,RED,P(u,0.87,0.92))
    box(860,432,1190,508,ORANGE_P,P(u,0.9,0.97),40,"Ask the DNS resolver",28)
def s4(t,u):
    browser(1); link_br(1); resolver(P(u,0.2,0.4))
    packet(u,0.42,0.56,0.7,(250,330),(380,330),"example.com?",'q',(0,-44))
    if u>0.7: chip=P(u,0.72,0.88); draw_ic(ic_chip,chip,520,520,60); 
    if u>0.88: text(520,520,"cache",'h',20)
def s5(t,u):
    browser(1); link_br(1); resolver(1); srv_line(ROOT,P(u,0.16,0.3),61); server(ROOT,PURPLE_P,P(u,0.14,0.34),"Root server  ( . )",3,62)
    packet(u,0.34,0.48,0.6,(640,330),(815,ROOT[1]),"Where is\nexample.com?",'q',(0,-34))
    packet(u,0.6,0.74,1.1,(815,ROOT[1]),(640,330),"Ask the\n.com servers!",'r',(0,34))
def s6(t,u):
    browser(1); link_br(1); resolver(1); srv_line(ROOT,1,61); server(ROOT,PURPLE_P,1,"Root server  ( . )",3,62)
    srv_line(TLD,P(u,0.08,0.2),63); server(TLD,GREEN_P,P(u,0.06,0.26),".com server (TLD)",4,64)
    packet(u,0.3,0.44,0.58,(640,330),(815,TLD[1]),"Where is\nexample.com?",'q',(0,-34))
    packet(u,0.6,0.74,1.1,(815,TLD[1]),(640,330),"Ask the name server\nfor example.com!",'r',(0,34))
def s7(t,u):
    browser(1); link_br(1); resolver(1); srv_line(ROOT,1,61); server(ROOT,PURPLE_P,1,"Root server  ( . )",3,62)
    srv_line(TLD,1,63); server(TLD,GREEN_P,1,".com server (TLD)",4,64)
    srv_line(AUTH,P(u,0.08,0.2),65); server(AUTH,YEL_P,P(u,0.06,0.26),"Authoritative name server",5,66,26)
    packet(u,0.3,0.44,0.52,(640,330),(815,AUTH[1]),"Where is\nexample.com?",'q',(0,-34))
    packet(u,0.54,0.68,1.1,(815,AUTH[1]),(640,330),"203.0.113.10",'a',(0,34))
    text(1020,445,"Got it!",'b',38,GREEN,P(u,0.7,0.8)); 
    if u>0.8: stroke(wob([(975,462),(1065,462)],9,1),P(u,0.8,0.9),GREEN,4)
def s8(t,u):
    browser(1); link_br(1); resolver(1,sub=False)
    packet(u,0.04,0.16,0.42,(440,330),(343,330),"203.0.113.10",'a',(0,-52))
    draw_ic(ic_clock,P(u,0.24,0.4),520,515,70)
    text(520,574,"cached for a limited\ntime (TTL)",'h',22,GRAY,P(u,0.38,0.48))
    server((1020,330),PURPLE_P,P(u,0.46,0.62),"Web server",0,81); 
    pth=[(150,395),(150,455),(1105,455),(1105,360)]
    stroke(wob(pth,82,1.2),P(u,0.55,0.66),GRAY,3)
    packet(u,0.66,0.78,0.8,(220,455),(940,455),"GET the page",'q')
    packet(u,0.8,0.92,1.2,(940,455),(220,455),"Here's the page!",'a')
def s9(t,u):
    names=["Browser &\nOS cache","DNS\nresolver","Root\nserver",".com TLD\nserver","Authoritative\nserver"]; cols=[BLUE_P,ORANGE_P,PURPLE_P,GREEN_P,YEL_P]
    for i,n in enumerate(names):
        x0=80+i*230; a=0.04+i*0.09
        box(x0,130,x0+200,205,cols[i],P(u,a,a+0.06),90+i,n,24)
        if i<4: arrow((x0+204,168),(x0+228,168),P(u,a+0.05,a+0.09),INK,3,95+i)
    term=rrect_pts(170,290,1110,590,12); fill(term,(30,32,44),(5,5)); fill(term,(30,32,44),(0,0))
    stroke(wob(term,99,1.3,closed=True),P(u,0.4,0.55),INK,3.5)
    if u>0.55:
        for i,c in enumerate(((235,95,86),(245,190,60),(80,200,100))): CTX.d.ellipse([(205+i*28-8)*S,(318-8)*S,(205+i*28+8)*S,(318+8)*S],fill=c)
    text(210,380,"$ dig example.com",'m',32,(120,230,150),P(u,0.58,0.76),'l')
    text(210,445,";; ANSWER SECTION:",'m',26,(160,170,190),P(u,0.78,0.84),'l')
    text(210,495,"example.com.   3600   IN   A   203.0.113.10",'m',27,WHITE,P(u,0.82,0.96),'l')
    text(1090,568,"(illustrative output)",'h',20,(150,155,170),P(u,0.9,1.0),'r')
SC={'s1':s1,'s2':s2,'s3':s3,'s4':s4,'s5':s5,'s6':s6,'s7':s7,'s8':s8,'s9':s9}
HEAD={'s2':"DNS = the internet's phonebook",'s3':"Step 1: Check the caches",'s4':"Step 2: Ask the resolver",'s5':"Step 3: Ask a root server",'s6':"Step 4: Ask the .com (TLD) server",'s7':"Step 5: Ask the authoritative server",'s8':"Back to your browser",'s9':"Recap: the DNS journey"}
CAP={s['id']:s['cap'] for s in SCENES}
def wrap(s,kind,size,maxw):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if tw(t,kind,size)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def caption(sid):
    s=CAP[sid]
    if sid in HEAD and s.startswith("Step"): s=s.split(": ",1)[1]
    lines=wrap(s,'h',30,1120); h=len(lines)*36+22; w=max(tw(l,'h',30) for l in lines)+50
    y1=708; y0=y1-h; b=rrect_pts(640-w/2,y0,640+w/2,y1,14)
    fill(b,(255,250,235),(0,0)); stroke(wob(b,3,1,closed=True),1,INK,2.5)
    text(640,(y0+y1)/2,"\n".join(lines),'h',30,INK)
BG=None
def make_bg():
    im=Image.new("RGB",(W*S,H*S),(251,247,238)); d=ImageDraw.Draw(im)
    for x in range(0,W,40): d.line([(x*S,0),(x*S,H*S)],fill=(240,233,216),width=2)
    for y in range(0,H,40): d.line([(0,y*S),(W*S,y*S)],fill=(240,233,216),width=2)
    return im
def frame(sid,t,fi,meta):
    CTX.img=BG.copy(); CTX.d=ImageDraw.Draw(CTX.img); CTX.boil=(fi//4)%3
    a=meta[sid]['dur']; u=clamp((t-LEAD)/a)
    if sid in HEAD:
        text(640,42,HEAD[sid],'b',54,INK,P(t,0.15,0.9)); stroke(wob([(190,76),(1090,76)],4,1),P(t,0.8,1.4),ORANGE,4)
    SC[sid](t,u); caption(sid)
    return CTX.img.reduce(S)
def init():
    global BG; BG=make_bg(); return json.load(open("audio/meta.json"))
def render_scene(sid):
    meta=init(); dur=LEAD+meta[sid]['dur']+TAIL; n=int(round(dur*FPS)); tmp=f"video/{sid}.part.mp4"; out=f"video/{sid}.mp4"
    os.makedirs("video",exist_ok=True)
    pr=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
    for i in range(n): pr.stdin.write(frame(sid,i/FPS,i,meta).tobytes())
    pr.stdin.close()
    if pr.wait()==0: os.rename(tmp,out); print(sid,"done",n,"frames",flush=True)
    else: print(sid,"FAILED",flush=True); sys.exit(1)

BGC=(250,251,253)
def make_bg():
    im=Image.new("RGB",(W*S,H*S),BGC); d=ImageDraw.Draw(im)
    for k,(x,y,w,h) in enumerate([(120,90,520,140),(700,420,420,160),(300,520,560,90),(820,110,300,120),(60,300,200,200)]):
        d.ellipse([x*S,y*S,(x+w)*S,(y+h)*S],fill=(246,247,250))
    for t_,c in ((0,(196,201,210)),(14,(228,231,236))):
        d.rectangle([t_*S,t_*S,(W-t_)*S-1,(H-t_)*S-1],outline=c,width=14*S if t_==0 else 3*S)
    return im
def draw_head(sid,t):
    if sid in HEAD:
        text(640,48,HEAD[sid],'b',54,INK,P(t,0.15,0.9)); stroke(wob([(190,82),(1090,82)],4,1),P(t,0.8,1.4),BLUE,4)
def tip_at(sid,t,meta):
    img=Image.new("RGB",(8,8)); CTX.img=img; CTX.d=ImageDraw.Draw(img); CTX.tip=None; CTX.boil=0
    u=clamp((t-LEAD)/meta[sid]['dur']); draw_head(sid,t); SC[sid](t,u); return CTX.tip
def draw_hand(img,x,y,alpha):
    ov=Image.new("RGBA",img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    sk=(244,201,166,255); ol=(105,70,52,255); K=0.38; Q=lambda dx,dy:((x+dx*K)*S,(y+dy*K)*S)
    def cap(a,b,w,c):
        w=w*K; p0,p1=Q(*a),Q(*b); d.line([p0,p1],fill=c,width=int(w*S))
        r=w*S/2
        for p in (p0,p1): d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=c)
    def part(a,b,w,fc): cap(a,b,w+6,ol); cap(a,b,w,fc)
    part((300,-135),(470,-230),80,sk)
    part((14,-6),(200,-88),17,(66,104,196,255)); cap((0,0),(24,-10),9,(30,30,38,255))
    p0=Q(255,-112); d.ellipse([p0[0]-74*K*S,p0[1]-58*K*S,p0[0]+74*K*S,p0[1]+58*K*S],fill=ol); d.ellipse([p0[0]-68*K*S,p0[1]-52*K*S,p0[0]+68*K*S,p0[1]+52*K*S],fill=sk)
    part((238,-126),(166,-84),23,sk); part((243,-108),(180,-67),21,sk); part((215,-80),(152,-57),21,sk)
    a=ov.getchannel('A').point(lambda v:int(v*alpha)); ov.putalpha(a)
    return Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")
def frame(sid,t,fi,meta):
    a=meta[sid]['dur']; T=LEAD+a+TAIL; hand=None
    for k in sorted(range(-6,7),key=abs):
        tt=t+k*0.1
        if tt<0 or tt>T: continue
        tp=tip_at(sid,tt,meta)
        if tp: hand=(tp,1-abs(k)*0.1/0.6); break
    CTX.img=BG.copy(); CTX.d=ImageDraw.Draw(CTX.img); CTX.boil=(fi//4)%3; CTX.tip=None
    u=clamp((t-LEAD)/a); draw_head(sid,t); SC[sid](t,u); caption(sid)
    if hand and hand[1]>0.02:
        (hx,hy),al=hand; jx=math.sin(t*23)*1.2; jy=math.cos(t*19)*1.2
        CTX.img=draw_hand(CTX.img,hx+jx+2,hy+jy+2,min(1,al*1.4))
    sw0=T-0.55
    if t>sw0:
        px=int(W*ease(clamp((t-sw0)/0.5)))
        if px>16:
            CTX.img.paste(BG.crop((14*S,14*S,px*S,(H-14)*S)),(14*S,14*S))
            d=ImageDraw.Draw(CTX.img); ex=px
            d.rounded_rectangle([(ex-34)*S,(H/2-70)*S,(ex+34)*S,(H/2+70)*S],radius=10*S,fill=(176,181,192),outline=(90,96,110),width=3*S)
            d.rounded_rectangle([(ex-34)*S,(H/2-70)*S,(ex+34)*S,(H/2-30)*S],radius=10*S,fill=(78,104,170))
    return CTX.img.reduce(S)
if __name__=="__main__":
    if sys.argv[1]=="preview":
        meta=init(); os.makedirs("prev",exist_ok=True)
        for spec in sys.argv[2:]:
            sid,tt=spec.split("@"); t=LEAD+float(tt)*meta[sid]['dur']
            frame(sid,t,int(t*FPS),meta).save(f"prev/{sid}_{tt}.png")
    else: render_scene(sys.argv[1])
