from ip_base import *
import math
def tick(x,y,p,sd=0): stroke(wob([(x-16,y),(x-5,y+13),(x+18,y-16)],700+sd,0.5),p,GREEN,7)
def cross(x,y,p,sd=0):
    stroke(wob([(x-14,y-14),(x+14,y+14)],710+sd,0.5),clamp(p*2),RED,7); stroke(wob([(x+14,y-14),(x-14,y+14)],711+sd,0.5),clamp(p*2-1),RED,7)
def sbox(x0,y0,x1,y1,fc,p,sd,txt,size,tp,kind='h'): box(x0,y0,x1,y1,fc,p,sd,txt,size,kind,tp)
def w1(t,u):
    text(640,125,"Docker in one minute",'b',92,INK,P(t,0.2,1.7))
    stroke(wob([(300+i*26,190+(7 if i%2 else -2)) for i in range(28)],5,0.8),P(t,1.7,2.6),BLUE,5)
    laptop(230,470,P(u,0.06,0.2),1)
    box(90,270,370,360,YEL_P,P(u,0.16,0.26),2,r=20); text(230,315,"It works on\nmy machine!",'h',28,INK,P(u,0.26,0.4))
    arrow((420,430),(560,430),P(u,0.46,0.56),INK,4,3); text(490,395,"fix",'b',36,ORANGE,P(u,0.5,0.6))
    for i,(fc,nm) in enumerate([(BLUE_P,"app A"),(GREEN_P,"app B"),(ORANGE_P,"app C")]):
        a=0.52+i*0.1; sbox(700,270+i*80,1040,340+i*80,fc,P(u,a,a+0.07),10+i,nm,30,P(u,a+0.05,a+0.12))
    text(870,545,"Docker",'b',64,BLUE,P(u,0.76,0.92))
def w2(t,u):
    laptop(260,440,P(u,0.04,0.18),20); text(260,505,"Python 3.12",'m',24,BLUE,P(u,0.62,0.74))
    sbox(190,250,330,330,GREEN_P,P(u,0.14,0.24),21,"my app",30,P(u,0.22,0.3)); tick(375,290,P(u,0.28,0.36),1); text(260,375,"runs perfectly!",'h',28,GREEN,P(u,0.24,0.34))
    arrow((420,440),(740,440),P(u,0.34,0.44),INK,4,22); text(580,405,"deploy",'h',28,GRAY,P(u,0.36,0.44))
    draw_ic(ic_rack,P(u,0.4,0.52),960,440,23,GREEN_P); text(960,520,"Python 3.8",'m',24,ORANGE,P(u,0.66,0.78))
    sbox(890,250,1030,330,PURPLE_P,P(u,0.5,0.58),24,"my app",30,P(u,0.56,0.62)); cross(1075,290,P(u,0.56,0.66),2); text(1140,360,"crash!",'b',44,RED,P(u,0.56,0.66))
    text(640,570,"different versions = different behavior",'h',32,INK,P(u,0.82,1.0))
def w3(t,u):
    text(640,150,"container",'b',58,ORANGE,P(u,0.04,0.16))
    box(260,190,1020,530,ORANGE_P,P(u,0.02,0.18),30,r=22)
    sbox(300,270,500,360,BLUE_P,P(u,0.36,0.46),31,"code",32,P(u,0.4,0.5)); sbox(540,270,740,360,GREEN_P,P(u,0.5,0.6),32,"libraries",32,P(u,0.54,0.64)); sbox(780,270,980,360,YEL_P,P(u,0.64,0.74),33,"settings",32,P(u,0.68,0.78))
    sbox(440,400,840,490,PURPLE_P,P(u,0.16,0.3),34,"your app",36,P(u,0.2,0.32))
    stroke(wob([(260,190),(1020,190)],35,1),P(u,0.8,0.9),RED,6)
    text(1140,300,"sealed\nbox!",'b',54,RED,P(u,0.84,1.0)); arrow((1070,330),(1030,380),P(u,0.88,0.96),RED,4,36)
def w4(t,u):
    laptop(210,420,P(u,0.04,0.2),40); draw_ic(ic_rack,P(u,0.04,0.2),640,420,41,GREEN_P); draw_ic(ic_cloud,P(u,0.04,0.2),1070,420,42,130,56)
    for i,(x,lab) in enumerate([(210,"your laptop"),(640,"a server"),(1070,"the cloud")]):
        a=0.3+i*0.2; sbox(x-85,230,x+85,300,ORANGE_P,P(u,a,a+0.08),43+i,"container",26,P(u,a+0.06,a+0.14)); tick(x+115,265,P(u,a+0.12,a+0.2),i)
        text(x,510,lab,'h',30,INK,P(u,a-0.05,a+0.05))
    text(640,570,"same result everywhere",'b',46,GREEN,P(u,0.86,1.0))
def w5(t,u):
    text(330,130,"Virtual machines",'b',42,BLUE,P(u,0.03,0.12)); text(950,130,"Containers",'b',42,GREEN,P(u,0.2,0.3))
    sbox(60,510,610,565,(225,228,235),P(u,0.04,0.12),50,"Hardware",30,P(u,0.1,0.16))
    for i in range(3):
        x=75+i*180; a=0.1+i*0.04
        sbox(x,390,x+165,500,PURPLE_P,P(u,a,a+0.05),51+i,"Guest\nOS",28,P(u,a+0.04,a+0.1)); sbox(x,290,x+165,380,BLUE_P,P(u,a+0.04,a+0.09),54+i,"App",30,P(u,a+0.08,a+0.14))
    sbox(680,510,1230,565,(225,228,235),P(u,0.22,0.3),60,"Hardware",30,P(u,0.28,0.34))
    sbox(680,450,1230,500,PURPLE_P,P(u,0.3,0.38),61,"Host OS (shared)",30,P(u,0.36,0.44)); sbox(680,395,1230,445,YEL_P,P(u,0.4,0.46),62,"Docker",30,P(u,0.44,0.5))
    for i in range(3):
        x=685+i*185; a=0.46+i*0.04; sbox(x,290,x+170,385,BLUE_P,P(u,a,a+0.05),63+i,"App",30,P(u,a+0.04,a+0.1))
    text(330,190,"heavy",'b',40,RED,P(u,0.56,0.66)); text(950,190,"light",'b',40,GREEN,P(u,0.6,0.7))
    draw_ic(ic_clock,P(u,0.72,0.84),1190,200,70,34); text(1110,200,"starts in\nseconds",'h',24,INK,P(u,0.82,0.96),'r')
def w6(t,u):
    box(80,230,400,440,YEL_P,P(u,0.04,0.2),80,r=18); text(240,300,"image",'b',64,INK,P(u,0.18,0.3)); text(240,370,"(like a recipe)",'h',28,GRAY,P(u,0.3,0.44))
    for i in range(3):
        y=170+i*130; a=0.5+i*0.14
        arrow((420,335),(690,y+45),P(u,a,a+0.06),INK,4,81+i); sbox(700,y,1160,y+90,ORANGE_P,P(u,a+0.04,a+0.1),84+i,"container "+str(i+1),34,P(u,a+0.08,a+0.14))
    text(240,500,"build it once",'b',44,BLUE,P(u,0.1,0.3))
def w7(t,u):
    b=rrect_pts(530,110,750,260,34); 
    if u>0.02: fill(b,RED,(0,0)); stroke(wob(b,901,1.2,closed=True),P(u,0.02,0.15),INK,5)
    if P(u,0.15,0.2)>=1: fill([(612,148),(612,222),(684,185)],WHITE,(0,0))
    text(640,350,"Follow for more tech basics",'b',74,INK,P(u,0.2,0.55))
    box(160,440,1120,540,BLUE_P,P(u,0.55,0.66),902,r=22)
    if P(u,0.55,0.66)>=1: text(640,490,"Full explainers on my YouTube channel",'b',46,INK,P(u,0.66,0.95))
SC={f"w{i}":globals()[f"w{i}"] for i in range(1,8)}
HEAD={'w2':"The problem",'w3':"The container",'w4':"Runs anywhere",'w5':"Containers vs virtual machines",'w6':"Image to containers"}
