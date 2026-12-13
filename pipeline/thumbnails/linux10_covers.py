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
cover('Cover_Linux_ping_troubleshoot.png',"ping",GR,"Fix network","problems fast",[("ping gateway",CY),("ping 8.8.8.8",GR),("ping name",YE),("dig for DNS",MG)])
cover('Cover_Linux_ss_ports.png',"ss",CY,"Which port is","open?",[("ss -tulnp",CY),("0.0.0.0 = everyone",GR),("127.0.0.1 = local",YE),("port in use?",RD)])
cover('Cover_Linux_curl_basics.png',"curl",YE,"curl in","30 seconds",[("curl -I url",CY),("curl -L url",GR),("--max-time 10",YE),("-X POST -d",MG)])
