from hdr import *
def a(t,u):
    text(540,330,"Compiler\nvs\nInterpreter",'b',140,INK,P(t,0.2,1.6)); vbox(60,1000,1020,1180,YEL_P,P(u,0.3,0.5),80,"what is the difference?",68,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"Compiler",'b',120,BLUE,P(u,0.02,0.15)); vbox(60,300,1020,560,BLUE_P,P(u,0.15,0.35),81,"translates the WHOLE\nprogram first",72,P(u,0.25,0.45))
    text(540,700,"like translating a book,\nthen handing over the copy",'h',62,INK,P(u,0.5,0.7)); vbox(60,900,1020,1090,GREEN_P,P(u,0.7,0.85),82,"Go, C, Rust",80,P(u,0.78,0.92))
def c(t,u):
    text(540,150,"Interpreter",'b',120,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,560,YEL_P,P(u,0.15,0.35),83,"translates ONE line\nat a time, while running",68,P(u,0.25,0.45))
    text(540,700,"like a live translator\nat a meeting",'h',62,INK,P(u,0.5,0.7)); vbox(60,900,1020,1090,PURPLE_P,P(u,0.7,0.85),84,"Python, JavaScript",72,P(u,0.78,0.92))
def d(t,u):
    vbox(60,260,1020,540,BLUE_P,P(u,0.05,0.3),85,"compiled:\nusually faster",84,P(u,0.15,0.4)); vbox(60,700,1020,980,YEL_P,P(u,0.4,0.65),86,"interpreted:\nquicker to try",84,P(u,0.5,0.75))
    text(540,1140,"both turn code into\nsomething a computer runs",'b',62,ORANGE,P(u,0.8,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
