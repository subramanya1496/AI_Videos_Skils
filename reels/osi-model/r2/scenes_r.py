from hdr import *
def a(t,u):
    text(540,250,"Open a\nwebsite...",'b',130,INK,P(t,0.2,1.6))
    bigic(ic_laptop,P(u,0.15,0.3),540,720,2.6,1); vbox(120,900,960,1030,BLUE_P,P(u,0.4,0.5),10,"https://example.com",56,P(u,0.45,0.6),'m')
    text(540,1150,"7 layers, one journey",'b',70,ORANGE,P(u,0.7,0.9))
def b(t,u):
    rows=[("DATA",[("DATA",YEL_P)]),("+ layer 4",[("H4",LC[4]),("DATA",YEL_P)]),("+ layer 3",[("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)]),("+ layer 2",[("H2",LC[2]),("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)])]
    for i,(lab,parts) in enumerate(rows):
        y=200+i*250; text(540,y-50,lab,'b',56,GRAY,P(u,0.05+i*0.2,0.15+i*0.2)); x=540-sum(150 if s!="DATA" else 300 for s,_ in parts)/2
        for j,(s,fc) in enumerate(parts):
            w=150 if s!="DATA" else 300; vbox(x,y,x+w-10,y+130,fc,P(u,0.06+i*0.2+j*0.03,0.14+i*0.2+j*0.03),20+i*5+j,s,60,P(u,0.1+i*0.2+j*0.03,0.18+i*0.2+j*0.03)); x+=w
def c(t,u):
    for i,(L,s) in enumerate([(4,"ports"),(3,"I P addresses"),(2,"M A C addresses")]): layer(u,L,150+i*330,0.05+i*0.25,30+i,260,txt=f"Layer {L}\n{s}",size=70)
def d(t,u):
    rows=[("H2",LC[2]),("H3",LC[3]),("H4",LC[4]),("DATA",YEL_P)]
    for i,(s,fc) in enumerate(rows):
        y=150+i*270; vbox(240,y,840,y+180,fc,P(u,0.05+i*0.2,0.15+i*0.2),40+i,s+("  removed" if i<3 else "  delivered!"),64,P(u,0.1+i*0.2,0.2+i*0.2))
    text(540,1250,"going up: labels come off",'h',60,GRAY,P(u,0.8,0.95))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
