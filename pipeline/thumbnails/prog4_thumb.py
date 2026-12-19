from tlib import *
left_text("CODING","BASICS #4","LOOPS","Repeat anything, easily","Beginner friendly")
rbox(700,60,1240,160,(255,255,255),6,14); ctxt(970,75,"for i in range(5):",F(PH,56),BLUE)
for i in range(5):
    x=700+i*112; rbox(x,215,x+100,325,[BP,GP,YP,PP,(255,225,200)][i],5,12); ctxt(x+50,232,str(i),F(CB,66),INK)
arrow((970,340),(970,405),(60,160,90),8)
rbox(700,415,1240,525,GP,6,14); ctxt(970,435,"repeat. stop. done.",F(PH,52),INK)
for i,(m,c) in enumerate([("for",BP),("while",YP),("break",(255,215,210))]):
    x=700+i*185; rbox(x,575,x+165,665,c,5,12); ctxt(x+82,590,m,F(CB,46),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_4_Thumbnail.png")
