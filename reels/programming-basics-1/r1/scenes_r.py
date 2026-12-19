from hdr import *
def a(t,u):
    text(540,330,"What is\nprogramming?",'b',130,INK,P(t,0.2,1.6)); vbox(60,820,1020,1040,YEL_P,P(u,0.3,0.5),80,"instructions for\na computer",70,P(u,0.4,0.6))
def b(t,u):
    text(540,150,"a recipe",'b',100,ORANGE,P(u,0.02,0.15))
    for i,s in enumerate(["1  boil water","2  add tea leaves","3  wait 3 minutes","4  pour into a cup"]): vbox(60,290+i*270,1020,490+i*270,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],P(u,0.1+i*0.2,0.25+i*0.2),81+i,s,76,P(u,0.18+i*0.2,0.33+i*0.2))
def c(t,u):
    vbox(60,200,1020,400,YEL_P,P(u,0.05,0.2),85,"\"make me tea\"",84,P(u,0.12,0.28))
    for i,s in enumerate(["which cup?","where is the kettle?","how much water?"]): vbox(60,520+i*230,1020,720+i*230,RED_P,P(u,0.3+i*0.15,0.45+i*0.15),86+i,s,72,P(u,0.38+i*0.15,0.53+i*0.15))
    text(540,1250,"a computer cannot guess",'b',64,ORANGE,P(u,0.8,0.95))
def d(t,u):
    vbox(60,260,1020,480,BLUE_P,P(u,0.05,0.25),90,"recipe: steps for a cook",72,P(u,0.15,0.35)); text(540,600,"=",'b',150,ORANGE,P(u,0.4,0.55))
    vbox(60,720,1020,940,GREEN_P,P(u,0.5,0.7),91,"program: steps for a computer",64,P(u,0.6,0.8)); text(540,1150,"written in a language\nthe computer understands",'b',66,INK,P(u,0.8,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
