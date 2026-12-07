from hdr import *
def a(t,u):
    text(540,260,"The OSI\nModel",'b',150,INK,P(t,0.2,1.6)); text(540,650,"7 layers",'b',130,ORANGE,P(u,0.3,0.6))
    for i in range(7): vbox(190,830+i*55,890,880+i*55,LC[7-i],P(u,0.4+i*0.07,0.5+i*0.07),10+i,"",10,0)
def b(t,u):
    for i,L in enumerate([7,6,5,4]): layer(u,L,160+i*200,0.05+i*0.18,20+i,170,size=72)
    text(540,1010,"top four layers",'h',64,GRAY,P(u,0.8,0.95))
def c(t,u):
    for i,L in enumerate([3,2,1]): layer(u,L,200+i*260,0.05+i*0.25,30+i,200,size=80)
    text(540,1040,"bottom three layers",'h',64,GRAY,P(u,0.85,0.97))
def d(t,u):
    for i,(w,L) in enumerate(zip("All People Seem To Need Data Processing".split(),range(7,0,-1))): layer(u,L,110+i*155,0.03+i*0.1,40+i,130,txt=f"{w}   ({L})",size=64)
    text(540,1220,"top to bottom: 7 to 1",'h',58,GRAY,P(u,0.8,0.92))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
