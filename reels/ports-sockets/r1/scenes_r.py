from nr_common import *
def cta3(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"Ports and Sockets Explained",'b',62,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"on my YouTube channel",58,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.7,0.77),912,"Simple Stacks: follow!",70,P(u,0.77,0.9))

def a(t,u):
    text(540,230,"Which app\ngets the data?",'b',110,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),540,800,2.6,1); text(540,990,"one I P address",'h',60,GRAY,P(u,0.3,0.5))
    for i,(s,fc,x) in enumerate([("web",BLUE_P,190),("chat",GREEN_P,540),("game",ORANGE_P,890)]): vbox(x-120,1120,x+120,1220,fc,P(u,0.5+i*0.1,0.6+i*0.1),10+i,s,56,P(u,0.56+i*0.1,0.68+i*0.1))
def b(t,u):
    text(540,170,"PORT",'b',140,ORANGE,P(u,0.04,0.2)); text(540,290,"a number that points to one app",'h',56,GRAY,P(u,0.15,0.4))
    for i,(n,s,fc) in enumerate([("80","web",BLUE_P),("443","secure web",GREEN_P),("22","remote login",YEL_P)]): vbox(100,400+i*230,420,570+i*230,fc,P(u,0.4+i*0.15,0.5+i*0.15),20+i,n,110,P(u,0.45+i*0.15,0.57+i*0.15),'b'); text(700,485+i*230,s,'b',70,INK,P(u,0.5+i*0.15,0.62+i*0.15))
def c(t,u):
    vbox(240,170,840,720,YEL_P,P(u,0.04,0.2),30,"",10,0)
    for r in range(3):
        for k in range(3): vbox(280+k*180,210+r*170,430+k*180,340+r*170,WHITE,P(u,0.15+(r*3+k)*0.03,0.2+(r*3+k)*0.03),31+r*3+k,["80","443","22","53","25","110","21","23","8080"][r*3+k],48,P(u,0.2+(r*3+k)*0.03,0.25+(r*3+k)*0.03),'m')
    text(540,860,"I P address = the building",'b',72,BLUE,P(u,0.5,0.7)); text(540,980,"port = the apartment",'b',72,ORANGE,P(u,0.7,0.9))
def d(t,u):
    vbox(100,260,980,460,BLUE_P,P(u,0.06,0.16),40,"203.0.113.7",96,P(u,0.12,0.24),'m'); text(540,550,"+",'b',120,ORANGE,P(u,0.28,0.38))
    vbox(300,640,780,840,GREEN_P,P(u,0.36,0.46),41,"443",120,P(u,0.42,0.54),'m'); text(540,960,"= a socket",'b',110,ORANGE,P(u,0.55,0.75))
    text(540,1100,"one end of a connection",'h',62,GRAY,P(u,0.78,0.92))
def e(t,u): cta3(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
