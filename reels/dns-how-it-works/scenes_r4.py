from common_r import *
def tick(x,y,p,sd=0): stroke(wob([(x-26,y),(x-8,y+22),(x+30,y-26)],700+sd,0.8),p,GREEN,11)
def cross(x,y,p,sd=0):
    stroke(wob([(x-24,y-24),(x+24,y+24)],710+sd,0.8),clamp(p*2),RED,11); stroke(wob([(x+24,y-24),(x-24,y+24)],711+sd,0.8),clamp(p*2-1),RED,11)
def a(t,u):
    text(540,220,"Type a website\nname...",'b',110,INK,P(t,0.2,1.6))
    draw_ic(ic_box,P(u,0.15,0.3),90,420,990,640,1,WHITE,28)
    draw_ic(ic_box,P(u,0.2,0.3),120,455,960,560,2,BLUE_P,40)
    text(540,508,"google.com",'m',70,INK,P(u,0.3,0.6))
    text(540,780,"what happens next?",'b',84,ORANGE,P(u,0.55,0.7))
    bigic(ic_clock,P(u,0.72,0.82),540,980,2.4,5); text(540,1140,"in milliseconds",'b',84,GREEN,P(u,0.8,0.95))
def b(t,u):
    vbox(200,130,880,270,BLUE_P,P(u,0.04,0.14),10,"google.com",80,P(u,0.1,0.2),'m')
    arrow((540,290),(540,430),P(u,0.2,0.3),GRAY,6,11)
    vbox(200,450,880,640,YEL_P,P(u,0.28,0.4),12,"DNS",120,P(u,0.36,0.48))
    text(540,700,"the internet's phonebook",'h',58,ORANGE,P(u,0.46,0.6))
    arrow((540,750),(540,890),P(u,0.58,0.68),GRAY,6,13)
    vbox(150,910,930,1050,GREEN_P,P(u,0.66,0.76),14,"203.0.113.7",78,P(u,0.72,0.84),'m')
    text(540,1110,"(example IP address)",'h',44,GRAY,P(u,0.84,0.94))
def c(t,u):
    vbox(240,120,840,260,BLUE_P,P(u,0.04,0.14),20,"Browser",76,P(u,0.1,0.2))
    text(540,330,"checks its own memory",'h',58,GRAY,P(u,0.2,0.34)); text(540,400,"(cache)",'h',52,GRAY,P(u,0.26,0.36))
    cross(840,400,P(u,0.4,0.5),1); text(540,470,"not found!",'b',72,RED,P(u,0.42,0.52))
    arrow((540,520),(540,660),P(u,0.55,0.65),GRAY,6,21)
    vbox(180,680,900,850,YEL_P,P(u,0.62,0.74),22,"DNS resolver",76,P(u,0.7,0.8))
    text(540,910,"run by your internet provider",'h',54,ORANGE,P(u,0.8,0.94))
def d(t,u):
    ys=[110,380,650,920]; labs=[("DNS resolver",YEL_P),("Root server  ( . )",ORANGE_P),(".com server",PURPLE_P),("Website's server",GREEN_P)]
    for i,(l,fc) in enumerate(labs):
        a_=0.04+i*0.2; vbox(150,ys[i],930,ys[i]+120,fc,P(u,a_,a_+0.08),30+i,l,64,P(u,a_+0.05,a_+0.13))
        if i<3: arrow((540,ys[i]+130),(540,ys[i+1]-10),P(u,a_+0.1,a_+0.17),GRAY,6,40+i)
    for i,s in enumerate(["where is .com?","ask the .com server","ask the website"]):
        a_=0.12+i*0.2; text(880,ys[i]+195,s,'h',40,GRAY,P(u,a_,a_+0.08),'r')
    stroke(wob([(120,ys[3]+60),(80,ys[3]+60),(80,ys[0]+60),(120,ys[0]+60)],55,1.2),P(u,0.8,0.92),GREEN,8)
    text(540,1110,"203.0.113.7",'m',84,GREEN,P(u,0.84,0.97)); text(540,1180,"(answer comes back)",'h',44,GRAY,P(u,0.9,1.0))
def e(t,u):
    vbox(130,130,950,270,BLUE_P,P(u,0.04,0.14),50,"Browser",72,P(u,0.1,0.2))
    arrow((540,290),(540,470),P(u,0.2,0.3),GRAY,6,51); text(780,380,"connects to\n203.0.113.7",'m',40,INK,P(u,0.26,0.36),'l')
    bigic(ic_rack,P(u,0.3,0.45),540,590,2.4,52,GREEN_P)
    draw_ic(ic_box,P(u,0.5,0.62),130,780,950,1030,53,WHITE,26); text(540,905,"Page loads!",'b',100,GREEN,P(u,0.58,0.74)); tick(860,830,P(u,0.72,0.82))
    text(540,1130,"only a few milliseconds",'b',72,ORANGE,P(u,0.82,0.96))
def f(t,u):
    play(540,260,P(u,0.02,0.14))
    vbox(60,420,1020,610,YEL_P,P(u,0.15,0.25),910,"FULL EXPLAINERS",84,P(u,0.25,0.5))
    vbox(60,670,1020,860,BLUE_P,P(u,0.52,0.6),911,"on my YouTube channel",68,P(u,0.6,0.74))
    vbox(60,920,1020,1110,GREEN_P,P(u,0.74,0.82),912,"Follow for more tech!",72,P(u,0.82,0.96))
SC={'a':a,'b':b,'c':c,'d':d,'e':e,'f':f}; HEAD={}
