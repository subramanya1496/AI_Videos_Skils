from nr_common import *
def a(t,u):
    text(540,230,"What is a\nport number?",'b',110,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),540,780,2.6,1)
    for i,(s,fc,x) in enumerate([("web",BLUE_P,190),("chat",GREEN_P,540),("game",ORANGE_P,890)]): vbox(x-120,1000,x+120,1100,fc,P(u,0.4+i*0.12,0.5+i*0.12),10+i,s,56,P(u,0.46+i*0.12,0.58+i*0.12))
    text(540,1250,"each app needs a door",'b',72,ORANGE,P(u,0.8,0.95))
def b(t,u):
    draw_ic(ic_box,P(u,0.04,0.14),170,170,910,740,20,(255,253,246),24)
    for r in range(4):
        for c in range(3):
            n=[80,443,22,53,25,110,21,23,3389,8080,3306,5432][r*3+c]; a_=0.12+(r*3+c)*0.03; vbox(210+c*230,210+r*130,390+c*230,310+r*130,WHITE,P(u,a_,a_+0.05),21+r*3+c,str(n),52,P(u,a_+0.03,a_+0.08),'m')
    text(540,850,"IP address = the building",'b',66,BLUE,P(u,0.55,0.7)); text(540,960,"port = the apartment",'b',66,ORANGE,P(u,0.7,0.85))
    text(540,1070,"many apps, one computer",'h',58,GRAY,P(u,0.78,0.9))
def c(t,u):
    for i,(n,s,fc) in enumerate([("80","web",BLUE_P),("443","secure web",GREEN_P),("22","secure shell",YEL_P),("53","DNS",ORANGE_P)]):
        y=130+i*270; vbox(80,y,400,y+220,fc,P(u,0.06+i*0.2,0.16+i*0.2),40+i,n,130,P(u,0.12+i*0.2,0.22+i*0.2),'b'); text(700,y+110,s,'b',72,INK,P(u,0.14+i*0.2,0.26+i*0.2))
def d(t,u):
    vbox(100,180,980,380,BLUE_P,P(u,0.06,0.16),50,"203.0.113.7",88,P(u,0.12,0.24),'m'); text(540,450,"+",'b',100,ORANGE,P(u,0.28,0.38))
    vbox(300,520,780,720,GREEN_P,P(u,0.36,0.46),51,"443",110,P(u,0.42,0.54),'m'); text(540,830,"= a socket",'b',100,ORANGE,P(u,0.55,0.75))
    text(540,1000,"data reaches exactly the right app",'h',62,GRAY,P(u,0.78,0.95))
def e(t,u): cta2(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
