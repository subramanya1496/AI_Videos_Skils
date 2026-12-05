from render import *
def w1(t,u):
    txt(640,200,"DOCKER",'b',96,TXT,P(u,0.05,0.25)); txt(640,290,"in one minute",'r',44,CY,P(u,0.2,0.4))
    terminal(300,370,980,560,[("$ ./run-app",TXT),("Error: works on my machine only",RD),("$ docker run myapp",TXT),("App started on port 8080",GR)],P(u,0.3,0.42),P(u,0.45,0.92))
def w2(t,u):
    laptop(260,330,P(u,0.04,0.16)); txt(260,420,"Your laptop",'b',22,TXT,P(u,0.1,0.2)); txt(260,452,"Python 3.12",'m',22,CY,P(u,0.5,0.62))
    card(190,170,330,226,P(u,0.12,0.22),GR,CARD,12); txt(260,198,"my app",'r',22,TXT,P(u,0.18,0.26)); check(370,198,P(u,0.26,0.34))
    server(1020,330,P(u,0.3,0.45)); txt(1020,450,"Server",'b',22,TXT,P(u,0.4,0.5)); txt(1020,482,"Python 3.8",'m',22,AM,P(u,0.62,0.74))
    line([(400,330),(900,330)],P(u,0.36,0.5),DIM,3); txt(650,300,"deploy",'r',20,DIM,P(u,0.4,0.5)); packet([(400,330),(900,330)],P(u,0.5,0.66))
    card(950,170,1090,226,P(u,0.62,0.7),RD,CARD,12); txt(1020,198,"my app",'r',22,TXT,P(u,0.66,0.72)); cross(1130,198,P(u,0.7,0.8))
    terminal(380,520,900,630,[("SyntaxError: invalid syntax",RD),("Python 3.8 ≠ Python 3.12",AM)],P(u,0.78,0.86),P(u,0.82,0.95))
def w3(t,u):
    card(260,120,1020,560,P(u,0.02,0.18),CY,(16,24,44),28,3,True); txt(640,155,"CONTAINER",'b',24,CY,P(u,0.1,0.2))
    for i,(nm,col) in enumerate([("code",CY),("libraries",VI),("settings",AM)]):
        a=0.26+i*0.14; x=300+i*240; card(x,215,x+200,295,P(u,a,a+0.1),col,CARD,14); txt(x+100,255,nm,'b',24,TXT,P(u,a+0.05,a+0.14))
    card(300,350,980,440,P(u,0.14,0.28),GR,CARD,14,2); txt(640,395,"your app",'b',28,TXT,P(u,0.2,0.3))
    line([(300,490),(980,490)],P(u,0.74,0.86),RD,6,False)
    txt(640,520,"sealed",'b',26,RD,P(u,0.82,0.95))
def w4(t,u):
    cloud(640,190,P(u,0.04,0.14)); txt(640,250,"Docker",'b',24,CY,P(u,0.08,0.18))
    for i,(x,lab) in enumerate([(220,"Your laptop"),(640,"A server"),(1060,"The cloud")]):
        a=0.2+i*0.2; pts=[(640,260),(x,360)] if x!=640 else [(640,260),(640,360)]
        line(pts,P(u,a,a+0.08),LINE,3,False); packet(pts,P(u,a+0.04,a+0.16))
        card(x-110,380,x+110,470,P(u,a+0.08,a+0.18),GR,CARD,16); txt(x,414,"container",'b',22,TXT,P(u,a+0.12,a+0.22)); txt(x,444,lab,'r',18,DIM,P(u,a+0.14,a+0.24)); check(x+80,500,P(u,a+0.18,a+0.28))
    txt(640,580,"Same result. Everywhere.",'b',34,GR,P(u,0.86,1.0))
def w5(t,u):
    txt(340,110,"VIRTUAL MACHINES",'b',22,AM,P(u,0.03,0.12)); txt(940,110,"CONTAINERS",'b',22,GR,P(u,0.18,0.28))
    card(110,510,570,552,P(u,0.04,0.12),LINE,CARD,8); txt(340,531,"Hardware",'r',18,DIM,P(u,0.08,0.14))
    card(110,468,570,502,P(u,0.1,0.16),VI,CARD,8); txt(340,485,"Hypervisor",'r',18,TXT,P(u,0.12,0.18))
    for i in range(3):
        x=110+i*155; a=0.14+i*0.03
        card(x,350,x+150,460,P(u,a,a+0.06),AM,CARD,8); txt(x+75,405,"Guest OS\n(full)",'r',17,TXT,P(u,a+0.03,a+0.09))
        card(x,250,x+150,340,P(u,a+0.04,a+0.1),CY,CARD,8); txt(x+75,295,"App",'b',20,TXT,P(u,a+0.07,a+0.13))
    card(710,510,1170,552,P(u,0.2,0.28),LINE,CARD,8); txt(940,531,"Hardware",'r',18,DIM,P(u,0.24,0.3))
    card(710,466,1170,502,P(u,0.26,0.32),VI,CARD,8); txt(940,484,"Host OS (shared)",'r',18,TXT,P(u,0.28,0.34))
    card(710,424,1170,458,P(u,0.3,0.36),GR,CARD,8); txt(940,441,"Docker",'b',18,TXT,P(u,0.32,0.38))
    for i in range(3):
        x=710+i*155; card(x,340,x+150,414,P(u,0.34+i*0.03,0.4+i*0.03),CY,CARD,8); txt(x+75,377,"App",'b',20,TXT,P(u,0.37+i*0.03,0.43+i*0.03))
    for cx,lab,col,p in ((340,"starts in minutes",AM,P(u,0.62,0.9)),(940,"starts in seconds",GR,P(u,0.62,0.7))):
        X.d.rounded_rectangle([(cx-150)*S,190*S,(cx+150)*S,206*S],radius=8*S,fill=(24,31,52)); X.d.rounded_rectangle([(cx-150)*S,190*S,(cx-150+300*p)*S,206*S],radius=8*S,fill=col)
        txt(cx,222,lab,'b',20,col,P(u,0.55,0.65))
def w6(t,u):
    card(100,230,380,430,P(u,0.04,0.18),AM,(30,26,16),18,3,True); txt(240,300,"IMAGE",'b',32,AM,P(u,0.1,0.2)); txt(240,345,"the recipe",'r',20,DIM,P(u,0.14,0.24)); txt(240,385,"built once",'b',20,TXT,P(u,0.18,0.28))
    for i,y in enumerate((170,330,490)):
        a=0.3+i*0.14; pts=[(380,330),(520,y),(700,y)] if y!=330 else [(380,330),(700,330)]
        line(pts,P(u,a,a+0.08),LINE,3,False); packet(pts,P(u,a+0.05,a+0.17))
        card(700,y-45,1160,y+45,P(u,a+0.1,a+0.2),GR,CARD,14); txt(930,y,f"container {i+1}",'b',26,TXT,P(u,a+0.14,a+0.24)); check(1110,y,P(u,a+0.18,a+0.28))
    txt(640,610,"docker run myapp",'m',26,CY,P(u,0.8,0.95))
def w7(t,u):
    card(520,130,760,260,P(u,0.04,0.2),RD,(60,20,28),28,3,True)
    if u>0.1:
        e=eo(P(u,0.1,0.25)); X.d.polygon([(610*S,165*S),(610*S,225*S),(670*S,195*S)],fill=mix(TXT,e))
    txt(640,330,"Follow for more tech basics",'b',46,TXT,P(u,0.3,0.55)); txt(640,400,"Full explainers on my YouTube channel",'r',28,CY,P(u,0.55,0.8))
SC={'w1':w1,'w2':w2,'w3':w3,'w4':w4,'w5':w5,'w6':w6,'w7':w7}
HEAD={'w2':"The problem",'w3':"The container",'w4':"Runs anywhere",'w5':"Containers vs VMs",'w6':"Image to containers"}
