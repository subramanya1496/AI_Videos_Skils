from nr_common import *
def cta3(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"Ports and Sockets Explained",'b',62,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"on my YouTube channel",58,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.7,0.77),912,"Simple Stacks: follow!",70,P(u,0.77,0.9))

def a(t,u):
    text(540,260,"6 ports every\ndeveloper\nshould know",'b',110,INK,P(t,0.2,1.6))
    for i,s in enumerate(["80","443","22","53","25","3306"]): r,c=divmod(i,3); vbox(80+c*310,720+r*260,330+c*310,930+r*260,[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P,BLUE_P][i],P(u,0.2+i*0.1,0.3+i*0.1),10+i,s,80,P(u,0.25+i*0.1,0.38+i*0.1),'m')
def pair(u,items,col):
    for i,(n,s,fc) in enumerate(items): y=200+i*420; vbox(80,y,500,y+300,fc,P(u,0.1+i*0.35,0.25+i*0.35),20+i,n,150,P(u,0.15+i*0.35,0.3+i*0.35),'m'); text(790,y+150,s,'b',100,INK,P(u,0.2+i*0.35,0.4+i*0.35))
def b(t,u): pair(u,[("80","H T T P",BLUE_P),("443","H T T P S",GREEN_P)],0)
def c(t,u): pair(u,[("22","S S H",YEL_P),("53","D N S",ORANGE_P)],0)
def d(t,u): pair(u,[("25","email\nsending",PURPLE_P),("3306","My S Q L",BLUE_P)],0)
def e(t,u): cta3(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
