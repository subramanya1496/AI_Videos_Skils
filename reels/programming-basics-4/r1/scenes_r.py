from hdr import *
def a(t,u):
    text(540,330,"What is\na loop?",'b',140,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"repeat steps, easily",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"the idea",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,560,BLUE_P,P(u,0.15,0.35),81,"repeat\nthese steps",80,P(u,0.25,0.45)); text(540,700,"write them once",'b',84,INK,P(u,0.5,0.7))
    vbox(60,850,1020,1050,GREEN_P,P(u,0.7,0.85),82,"runs 100 times",76,P(u,0.76,0.92))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,640,YEL_P,P(u,0.1,0.3),83,"for i in range(100):\n    print(hello)",64,P(u,0.2,0.45),'m')
    vbox(60,780,1020,980,GREEN_P,P(u,0.6,0.8),84,"hello x 100",76,P(u,0.68,0.88))
def d(t,u):
    text(540,150,"it counts",'b',100,ORANGE,P(u,0.02,0.15))
    for i in range(5): vbox(60+i*190,320,230+i*190,480,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P][i],P(u,0.1+i*0.1,0.25+i*0.1),85+i,str(i),90,P(u,0.15+i*0.1,0.3+i*0.1))
    vbox(60,650,1020,860,GREEN_P,P(u,0.6,0.8),90,"stops by itself",76,P(u,0.68,0.88)); text(540,1010,"when counting is done",'b',66,INK,P(u,0.8,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
