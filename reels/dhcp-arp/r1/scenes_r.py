from hdr import *
def a(t,u):
    text(540,320,"What is\nDHCP?",'b',140,INK,P(t,0.2,1.6)); vbox(60,800,1020,980,YEL_P,P(u,0.3,0.5),40,"automatic address",76,P(u,0.4,0.6))
def b(t,u):
    vbox(60,150,1020,300,BLUE_P,P(u,0.05,0.2),41,"your router = DHCP server",58,P(u,0.12,0.28))
    for i,(s,fc) in enumerate([("IP address",GREEN_P),("subnet mask",YEL_P),("gateway",PURPLE_P),("DNS",ORANGE_P)]): vbox(120,380+i*180,960,520+i*180,fc,P(u,0.3+i*0.14,0.42+i*0.14),42+i,s,70,P(u,0.36+i*0.14,0.5+i*0.14))
def c(t,u):
    vbox(60,200,1020,400,BLUE_P,P(u,0.05,0.25),50,"lease: 24 hours",84,P(u,0.15,0.35)); text(540,540,"like a hotel room",'b',80,ORANGE,P(u,0.3,0.5)); vbox(60,680,1020,880,GREEN_P,P(u,0.55,0.75),51,"time up: back to the pool",64,P(u,0.65,0.85))
def d(t,u):
    vbox(60,200,1020,400,RED_P,P(u,0.05,0.25),52,"169.254.x.x",100,P(u,0.15,0.35),'m'); text(540,540,"no answer from DHCP",'b',76,GRAY,P(u,0.3,0.5)); vbox(60,680,1020,880,YEL_P,P(u,0.55,0.75),53,"DHCP failed",90,P(u,0.65,0.85)); cross(540,1060,P(u,0.8,1.0),0,3)
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
