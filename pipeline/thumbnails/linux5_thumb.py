import os,sys
os.environ['NS']='1.5'; sys.path.insert(0,'../../linux1/neon')
import lib
from ncommon import *
# thumbnail 1280x720
b=make_base(); c=C(b)
c.rect((0,0,W,44),0,(15,21,36))
for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(26+i*22,22,6,col)
c.text(640,22,"simple-stacks — linux",F("monor",16),DIM)
c.glow(60,215,"PS",F("mono",190),CY,blur=20,anchor='lm',k=0.9)
c.text(66,370,"PROCESSES",F("inter",64),TX,'lm'); c.glow(66,455,"+ SERVICES",F("mono",84),GR,blur=10,anchor='lm')
c.rect((66,540,410,600),30,CY); c.text(238,570,"BEGINNER · SERIES #5",F("mono",22),(8,12,20))
# right side tree card
c.glowrect((800,110,1240,660),22,CY,16,0.25); c.rect((800,110,1240,660),22,PANEL,CY+(200,),3)
c.text(1020,150,"$ top",F("mono",34),GR)
names=[("ps",CY),("top",GR),("kill",RD),("htop",YE),("systemctl",MG),("jobs",PU),("nice",OR),("journalctl",CY)]
for i,(n,col) in enumerate(names): c.text(835+(i//4)*210,225+(i%4)*100,n,F("mono",30 if len(n)>6 else 38),col,'lm')
c.rect((0,684,W,H),0,(15,21,36)); c.rect((14,692,190,712),10,CY); c.text(102,702,"● SIMPLE STACKS",F("mono",13),(8,12,20))
c.out().save('Linux_Processes_and_Services_Thumbnail.png')
