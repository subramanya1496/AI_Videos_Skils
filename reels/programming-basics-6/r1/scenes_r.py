from hdr import *
def a(t,u):
    text(540,330,"What is\na list?",'b',140,INK,P(t,0.2,1.6)); vbox(60,900,1020,1100,YEL_P,P(u,0.3,0.5),80,"many items, one variable",66,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"the idea",'b',100,ORANGE,P(u,0.02,0.15)); vbox(60,300,1020,560,BLUE_P,P(u,0.15,0.35),81,"one variable\nmany items",80,P(u,0.25,0.45)); text(540,700,"in order",'b',84,INK,P(u,0.5,0.7))
    vbox(60,850,1020,1050,GREEN_P,P(u,0.7,0.85),82,"like a shopping list",72,P(u,0.76,0.92))
def c(t,u):
    text(540,150,"example",'b',100,ORANGE,P(u,0.02,0.15)); vbox(40,300,1040,520,YEL_P,P(u,0.1,0.3),83,"names = [\"Asha\",\n  \"Ravi\", \"Meena\"]",58,P(u,0.2,0.45),'m')
    for i,s in enumerate(["Asha","Ravi","Meena"]): vbox(60+i*330,660,360+i*330,820,[BLUE_P,GREEN_P,YEL_P][i],P(u,0.55+i*0.1,0.7+i*0.1),84+i,s,56,P(u,0.6+i*0.1,0.75+i*0.1))
def d(t,u):
    text(540,150,"index",'b',100,ORANGE,P(u,0.02,0.15))
    for i,s in enumerate(["0","1","2"]): vbox(60+i*330,300,360+i*330,460,[BLUE_P,GREEN_P,YEL_P][i],P(u,0.1+i*0.12,0.25+i*0.12),90+i,s,100,P(u,0.15+i*0.12,0.3+i*0.12))
    vbox(60,620,1020,840,GREEN_P,P(u,0.6,0.8),95,"counting starts at 0",76,P(u,0.68,0.88)); text(540,1000,"names[0] is Asha",'b',66,INK,P(u,0.8,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
