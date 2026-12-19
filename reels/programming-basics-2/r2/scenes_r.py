from hdr import *
def a(t,u):
    text(540,330,"4 basic\ndata types",'b',150,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"in 30 seconds",80,P(u,0.4,0.6))
def b(t,u):
    vbox(60,170,1020,470,BLUE_P,P(u,0.05,0.3),81,"integer\n25",96,P(u,0.15,0.4)); text(540,540,"whole numbers",'h',60,INK,P(u,0.3,0.45))
    vbox(60,720,1020,1020,GREEN_P,P(u,0.5,0.75),82,"float\n19.99",96,P(u,0.6,0.85)); text(540,1090,"decimal numbers",'h',60,INK,P(u,0.8,0.95))
def c(t,u):
    vbox(60,170,1020,470,YEL_P,P(u,0.05,0.3),83,"string\n\"Asha\"",96,P(u,0.15,0.4)); text(540,540,"text in quotes",'h',60,INK,P(u,0.3,0.45))
    vbox(60,720,1020,1020,PURPLE_P,P(u,0.5,0.75),84,"boolean\nTrue / False",90,P(u,0.6,0.85)); text(540,1090,"only two values",'h',60,INK,P(u,0.8,0.95))
def d(t,u):
    for i,(s,fc) in enumerate([("integer",BLUE_P),("float",GREEN_P),("string",YEL_P),("boolean",PURPLE_P)]): vbox(120,180+i*220,960,360+i*220,fc,P(u,0.05+i*0.17,0.18+i*0.17),85+i,s,84,P(u,0.1+i*0.17,0.24+i*0.17))
    text(540,1120,"almost everything is\nbuilt from these four",'b',62,ORANGE,P(u,0.8,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
