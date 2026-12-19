from hdr import *
def a(t,u):
    text(540,330,"What is a\nfunction?",'b',130,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"reusable code",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"the idea",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,560,BLUE_P,P(u,0.15,0.35),81,"a named block\nof code",80,P(u,0.25,0.45)); text(540,700,"write it once",'b',84,INK,P(u,0.5,0.7))
    vbox(60,850,1020,1050,GREEN_P,P(u,0.7,0.85),82,"use it anywhere",76,P(u,0.76,0.92))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,700,YEL_P,P(u,0.1,0.3),83,"def greet():\n    print(hello)\n\ngreet()\ngreet()\ngreet()",56,P(u,0.2,0.5),'m')
    vbox(60,830,1020,1030,GREEN_P,P(u,0.65,0.85),84,"hello x 3",76,P(u,0.72,0.92))
def d(t,u):
    text(540,150,"fix once",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,520,BLUE_P,P(u,0.1,0.3),85,"edit the function\nonce",72,P(u,0.18,0.4)); vbox(60,620,1020,840,GREEN_P,P(u,0.4,0.6),86,"every call\nis fixed",72,P(u,0.48,0.68))
    text(540,1010,"don't repeat yourself",'b',66,INK,P(u,0.78,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
