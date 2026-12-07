from hdr import *
def a(t,u):
    text(540,320,"What is\nNAT?",'b',150,INK,P(t,0.2,1.6)); vbox(60,800,1020,980,YEL_P,P(u,0.3,0.5),80,"many devices, one IP",76,P(u,0.4,0.6))
def b(t,u):
    vbox(60,170,1020,350,BLUE_P,P(u,0.05,0.25),81,"192.168.1.10",90,P(u,0.12,0.32),'m'); text(540,470,"becomes",'b',76,ORANGE,P(u,0.3,0.45)); vbox(60,580,1020,760,GREEN_P,P(u,0.45,0.65),82,"203.0.113.5",90,P(u,0.52,0.72),'m'); text(540,880,"private  to  public",'h',66,GRAY,P(u,0.75,0.92))
def c(t,u):
    text(540,130,"The NAT table",'b',84,ORANGE,P(u,0.02,0.2))
    for i,s in enumerate([":50000  <->  :40000",":51000  <->  :40001",":52000  <->  :40002"]): vbox(60,260+i*190,1020,420+i*190,[BLUE_P,GREEN_P,YEL_P][i],P(u,0.2+i*0.15,0.35+i*0.15),83+i,s,64,P(u,0.28+i*0.15,0.45+i*0.15),'m')
    text(540,900,"ports keep devices apart",'h',66,GRAY,P(u,0.8,0.95))
def d(t,u):
    vbox(60,200,1020,400,GREEN_P,P(u,0.05,0.25),86,"one public IP",100,P(u,0.15,0.35)); text(540,540,"many devices",'b',84,ORANGE,P(u,0.3,0.5)); vbox(60,680,1020,880,BLUE_P,P(u,0.55,0.75),87,"whole house online",76,P(u,0.65,0.85)); tick(540,1060,P(u,0.8,1.0),0)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
