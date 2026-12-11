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
cover('Cover_Linux_Permissions_rwx.png',"rwx",CY,"Permission denied?","Read rwx",[("r = read",CY),("w = write",GR),("x = execute",YE),("owner group others",MG)])
cover('Cover_Linux_chmod_Numbers.png',"755",GR,"chmod numbers","in 30 seconds",[("r=4  w=2  x=1",CY),("755  scripts",GR),("644  files",YE),("777  never",RD)])
cover('Cover_Linux_sudo.png',"sudo",YE,"What does","sudo mean?",[("super user do",CY),("one command as root",GR),("read it twice",YE),("never paste blindly",RD)])
