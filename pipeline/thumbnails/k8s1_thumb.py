import os,sys
os.environ['NS']='1.5'; sys.path.insert(0,'../../linux1/neon')
import lib
from ncommon import *
b=make_base(); c=C(b)
c.rect((0,0,W,44),0,(15,21,36))
for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(26+i*22,22,6,col)
c.text(640,22,"simple-stacks — k8s",F("monor",16),DIM)
c.glow(60,215,"K8s",F("mono",170),CY,blur=20,anchor='lm',k=0.9)
c.text(66,360,"KUBERNETES",F("inter",64),TX,'lm'); c.glow(66,440,"pods · deployments · services",F("mono",32),GR,blur=10,anchor='lm'); c.text(66,510,"FOR BEGINNERS",F("inter",50),YE,'lm')
c.rect((66,560,470,620),30,CY); c.text(268,590,"BEGINNER · KUBERNETES #1",F("mono",22),(8,12,20))
c.glowrect((800,110,1240,660),22,CY,16,0.25); c.rect((800,110,1240,660),22,PANEL,CY+(200,),3)
c.text(1020,150,"$ kubectl",F("mono",26),GR)
names=[("get pods",GR),("apply -f",CY),("scale",YE),("logs",MG),("describe",PU),("exec -it",OR),("rollout",CY),("port-forward",RD)]
for i,(n,col) in enumerate(names): c.text(825+(i//4)*205,225+(i%4)*100,n,F("mono",26 if len(n)<9 else 20),col,"lm")
c.rect((0,684,W,H),0,(15,21,36)); c.rect((14,692,190,712),10,CY); c.text(102,702,"● SIMPLE STACKS",F("mono",13),(8,12,20))
c.out().save('Kubernetes_Basics_Thumbnail.png')
