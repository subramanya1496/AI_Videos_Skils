from tlib import *
left_text("CODING","BASICS #3","IF / ELSE","Operators and conditions","Beginner friendly")
rbox(700,60,1240,160,(255,255,255),6,14); ctxt(970,75,"age >= 18",F(PH,64),BLUE)
arrow((850,175),(790,245),(60,160,90),8); arrow((1090,175),(1120,245),(210,70,70),8)
rbox(680,255,920,365,GP,6,14); ctxt(800,275,"True",F(CB,62),INK); rbox(1000,255,1240,365,(255,215,210),6,14); ctxt(1120,275,"False",F(CB,62),INK)
for i,(m,c) in enumerate([("and",BP),("or",YP),("not",PP)]): 
    x=700+i*185; rbox(x,420,x+165,510,c,5,12); ctxt(x+82,436,m,F(CB,52),INK)
rbox(700,560,1240,670,YP,6,14); ctxt(970,578,"== compare,  = assign",F(PH,46),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_3_Thumbnail.png")
