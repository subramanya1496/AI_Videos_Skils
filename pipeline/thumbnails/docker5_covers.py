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
cover('Cover_1_Docker_socket_danger.png',"sock",RD,"Never mount","docker.sock",[("-v /var/run/docker.sock",RD),("controls Docker",YE),("= root on the host",CY),("avoid it",GR)])
cover('Cover_2_Docker_harden.png',"harden",GR,"Run containers","with fewer powers",[("--read-only",GR),("--cap-drop ALL",CY),("no-new-privileges",YE),("--user 1000:1000",MG)])
cover('Cover_3_Docker_tag_commit_sha.png',"tags",YE,"Stop using","the latest tag",[("latest moves",RD),("tag = commit SHA",GR),("deploy that exact tag",CY),("easy rollback",MG)])
