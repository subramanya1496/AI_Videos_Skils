from tlib import *
left_text("CODING","BASICS #1","START HERE","Programming for beginners","Beginner friendly")
# code window
rbox(700,70,1240,330,(255,255,255),7,18)
for i,c in enumerate([(235,100,90),(240,190,60),(90,190,110)]): d.ellipse([(730+i*40)*S,(95)*S,(752+i*40)*S,(117)*S],fill=c)
ctxt(970,135,'print("Hello, World!")',F(PH,52),BLUE)
ctxt(970,205,'for i in 1 to 3:',F(PH,46),INK)
ctxt(970,255,'    say hello',F(PH,46),INK)
arrow((970,340),(970,400),ORANGE,8)
rbox(760,410,1180,520,GP,7,18); ctxt(970,430,"Hello, World!",F(CB,64),INK)
rbox(700,570,1240,680,YP,6,14); ctxt(970,585,"steps a computer can follow",F(PH,46),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_1_Thumbnail.png")
