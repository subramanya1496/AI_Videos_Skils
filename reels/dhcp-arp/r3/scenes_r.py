from hdr import *
def a(t,u):
    text(540,320,"What is\nARP?",'b',150,INK,P(t,0.2,1.6)); vbox(60,820,1020,980,YEL_P,P(u,0.3,0.5),70,"IP address to MAC",84,P(u,0.4,0.6))
def b(t,u):
    vbox(60,170,1020,350,BLUE_P,P(u,0.05,0.25),71,"I know the IP",84,P(u,0.12,0.32)); text(540,470,"but need the MAC",'b',76,RED,P(u,0.25,0.4)); vbox(60,620,1020,860,YEL_P,P(u,0.45,0.7),72,"who has\n192.168.1.20?",80,P(u,0.55,0.8),'m'); text(540,980,"shouted to everyone",'h',64,GRAY,P(u,0.8,0.95))
def c(t,u):
    vbox(60,200,1020,440,GREEN_P,P(u,0.05,0.3),73,"I am here!",100,P(u,0.15,0.4)); vbox(60,560,1020,760,WHITE,P(u,0.45,0.65),74,"AA:BB:CC:11:22:33",70,P(u,0.55,0.75),'m'); text(540,880,"only the owner replies",'h',66,GRAY,P(u,0.75,0.92))
def d(t,u):
    vbox(60,170,1020,380,BLUE_P,P(u,0.05,0.25),75,"ARP cache",100,P(u,0.12,0.32)); text(540,500,"remembers the answer",'h',66,GRAY,P(u,0.3,0.5)); vbox(60,640,1020,820,WHITE,P(u,0.55,0.75),76,"arp -a",100,P(u,0.62,0.82),'m'); tick(540,1000,P(u,0.82,1.0),0)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
