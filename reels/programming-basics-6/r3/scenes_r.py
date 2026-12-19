from hdr import *
def a(t,u):
    text(540,330,"Why start\nat zero?",'b',130,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"lists count from 0",72,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"why?",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,580,BLUE_P,P(u,0.15,0.35),81,"index = distance\nfrom the start",76,P(u,0.25,0.45)); vbox(60,720,1020,920,GREEN_P,P(u,0.6,0.8),82,"first item: 0 steps",76,P(u,0.68,0.88))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15))
    for i,s in enumerate(["0","1","2"]): vbox(60+i*330,300,360+i*330,440,[BLUE_P,GREEN_P,YEL_P][i],P(u,0.1+i*0.1,0.25+i*0.1),90+i,s,90,P(u,0.15+i*0.1,0.3+i*0.1))
    vbox(60,600,1020,800,RED_P,P(u,0.55,0.75),95,"index 3: IndexError",70,P(u,0.62,0.85))
def d(t,u):
    text(540,150,"remember",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,320,1020,580,BLUE_P,P(u,0.15,0.35),85,"last index =\nlength - 1",86,P(u,0.25,0.45)); vbox(60,720,1020,920,GREEN_P,P(u,0.6,0.8),86,"3 items: last is 2",74,P(u,0.68,0.88))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
