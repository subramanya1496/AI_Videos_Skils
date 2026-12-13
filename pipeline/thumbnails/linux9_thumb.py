import os,sys
os.environ['NS']='1.5'; sys.path.insert(0,'../../linux1/neon')
import lib
from ncommon import *
b=make_base(); c=C(b)
c.rect((0,0,W,44),0,(15,21,36))
for i,col in enumerate([(255,95,86),(255,189,46),(39,201,63)]): c.circle(26+i*22,22,6,col)
c.text(640,22,"simple-stacks — linux",F("monor",16),DIM)
c.glow(60,215,"ssh",F("mono",200),CY,blur=20,anchor='lm',k=0.9)
c.text(66,370,"SSH + REMOTE",F("inter",56),TX,'lm'); c.glow(66,455,"SERVERS",F("mono",70),GR,blur=10,anchor='lm')
c.rect((66,540,410,600),30,CY); c.text(238,570,"BEGINNER · SERIES #9",F("mono",22),(8,12,20))
c.glowrect((800,110,1240,660),22,CY,16,0.25); c.rect((800,110,1240,660),22,PANEL,CY+(200,),3)
c.text(1020,150,"$ ssh user@server",F("mono",26),GR)
names=[("keygen",CY),("copy-id",GR),("scp",YE),("rsync",RD),("config",MG),("tmux",PU),("sftp",OR),("sshd",CY)]
for i,(n,col) in enumerate(names): c.text(835+(i//4)*210,225+(i%4)*100,n,F("mono",30),col,'lm')
c.rect((0,684,W,H),0,(15,21,36)); c.rect((14,692,190,712),10,CY); c.text(102,702,"● SIMPLE STACKS",F("mono",13),(8,12,20))
c.out().save('Linux_SSH_and_Remote_Servers_Thumbnail.png')
