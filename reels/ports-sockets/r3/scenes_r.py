from nr_common import *
GREY_T=(160,170,190); GREEN_T=(120,230,150)
def cta3(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"Ports and Sockets Explained",'b',62,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"on my YouTube channel",58,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.7,0.77),912,"Simple Stacks: follow!",70,P(u,0.77,0.9))

def a(t,u):
    text(540,260,"Which ports\nare open on\nyour computer?",'b',105,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),540,900,3.0,1)
    for i,x in enumerate([200,540,880]): vbox(x-90,1180,x+90,1260,GREEN_P if i<2 else (240,236,226),P(u,0.4+i*0.12,0.5+i*0.12),10+i,["80","443","?"][i],50,P(u,0.46+i*0.12,0.58+i*0.12),'m')
def b(t,u):
    vbox(60,200,1020,480,(34,36,50),P(u,0.04,0.16),20,"",10,0)
    for i,(s,c) in enumerate([("# Linux",GREY_T),("$ ss -tulnp",GREEN_T)]): text(100,260+i*80,s,'m',58,c,P(u,0.15+i*0.2,0.3+i*0.2),'l')
    vbox(60,600,1020,880,(34,36,50),P(u,0.5,0.6),21,"",10,0)
    for i,(s,c) in enumerate([("# Windows",GREY_T),("C:\\> netstat -ano",GREEN_T)]): text(100,660+i*80,s,'m',58 if i==0 else 50,c,P(u,0.6+i*0.15,0.75+i*0.15),'l')
def c(t,u):
    for i,(s,p) in enumerate([("tcp  LISTEN  0.0.0.0:22  sshd","22"),("tcp  LISTEN  0.0.0.0:80  nginx","80"),("udp  UNCONN  127.0.0.53:53","53")]):
        y=220+i*250; vbox(40,y,1040,y+180,(34,36,50),P(u,0.05+i*0.22,0.15+i*0.22),30+i,"",10,0); text(80,y+90,s,'m',44,WHITE,P(u,0.1+i*0.22,0.22+i*0.22),'l')
    text(540,1020,"number after the colon = the port",'b',64,GREEN,P(u,0.75,0.95))
def d(t,u):
    vbox(80,200,1000,420,ORANGE_P,P(u,0.06,0.16),40,"unknown process?",80,P(u,0.12,0.26)); text(540,540,"check what it is",'b',80,INK,P(u,0.3,0.5))
    vbox(80,680,1000,900,GREEN_P,P(u,0.55,0.65),41,"fewer open ports",80,P(u,0.6,0.75)); text(540,1020,"= a safer computer",'b',90,GREEN,P(u,0.76,0.92))
def e(t,u): cta3(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
