import os,sys
os.environ['NW']='1080'; os.environ['NH']='1920'; os.environ['NS']='1.0'; sys.path.insert(0,'../../linux1/neon')
from ncommon import *
B=make_base()
def cover(fn,big,bc,t1,t2,items):
    c=C(B); c.rect((0,0,W,60),0,(15,21,36))
    for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(40+i*30,30,9,col)
    # safe 4:5 area: y 285..1635
    c.glow(W/2,520,big,F("mono",230 if len(big)<7 else 170),bc,blur=20,k=0.9)
    c.text(W/2,720,t1,F("inter",84),TX); c.text(W/2,820,t2,F("inter",84),YE)
    for i,(a,col) in enumerate(items):
        y=930+i*150; c.glowrect((150,y,W-150,y+110),22,col,12,0.3); c.rect((150,y,W-150,y+110),22,PANEL,col+(210,),3); c.text(W/2,y+55,a,F("mono",46),col)
    c.rect((W/2-200,1560,W/2+200,1620),30,CY); c.text(W/2,1590,"● SIMPLE STACKS",F("mono",26),(8,12,20))
    c.out().save(fn)
cover('Cover_1_Docker_network_names.png',"names",CY,"Containers can't","find each other?",[("docker network create",CY),("--network appnet",GR),("ping db",YE),("use the name, not localhost",MG)])
cover('Cover_2_Docker_volumes.png',"volume",GR,"Keep your data","after the container",[("docker volume create",CY),("-v db_data:/data",GR),("docker rm -f db",YE),("data is still there",MG)])
cover('Cover_3_Docker_port_localhost.png',"-p warn",RD,"Your database","open to everyone?",[("-p 5432:5432 = ALL",RD),("127.0.0.1:5432:5432",GR),("only your machine",YE),("publish what you need",MG)])
