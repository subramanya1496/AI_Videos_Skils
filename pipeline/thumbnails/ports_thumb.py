from tlib import *
left_text("PORTS &","SOCKETS","EXPLAINED","IP address + port","Beginner friendly")
rbox(720,60,1240,400,YP,7,16)
nums=[80,443,22,53,25,110]
for i,n in enumerate(nums):
    r,c=divmod(i,3); x=750+c*160; y=90+r*150; rbox(x,y,x+140,y+120,(255,255,255),6,10); ctxt(x+70,y+22,str(n),F(PH,60),INK)
ctxt(980,415,"apartment = port",F(PH,44),ORANGE)
rbox(740,490,1000,590,BP,6,12); ctxt(870,505,"203.0.113.7",F(PH,40),INK)
txt(1010,510,"+",F(PH,70),ORANGE)
rbox(1070,490,1230,590,GP,6,12); ctxt(1150,500,":443",F(PH,58),INK)
ctxt(980,625,"= socket",F(PH,50),ORANGE)
im=im.resize((W,H),Image.LANCZOS); im.save("Ports_and_Sockets_Thumbnail.png")
