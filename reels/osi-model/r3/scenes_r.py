from hdr import *
def a(t,u):
    text(540,260,"Network\nnot working?",'b',130,INK,P(t,0.2,1.6)); bigic(ic_laptop,P(u,0.15,0.3),540,800,2.6,1)
    text(540,1060,"check from the bottom",'b',80,ORANGE,P(u,0.5,0.8)); text(540,1180,"layer 1  to  layer 7",'h',64,GRAY,P(u,0.75,0.95))
def b(t,u):
    layer(u,1,250,0.08,10,300,txt="Layer 1\ncable plugged in?\nWi-Fi on?",size=64); layer(u,2,640,0.45,11,300,txt="Layer 2\nright network?",size=64)
def c(t,u):
    layer(u,3,250,0.08,20,300,txt="Layer 3\ncan you ping?",size=70); layer(u,4,640,0.5,21,300,txt="Layer 4\nis the port open?",size=70)
def d(t,u):
    layer(u,7,300,0.1,30,380,txt="Layer 7\nis the website or\napp itself working?",size=68)
    text(540,880,"bottom to top",'b',90,ORANGE,P(u,0.5,0.75)); text(540,1010,"finds the problem faster",'h',64,GRAY,P(u,0.72,0.9))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
