from tlib import *
left_text("CODING","BASICS #5","FUNCTIONS","Write once, reuse anywhere","Beginner friendly")
rbox(700,60,1240,160,(255,255,255),6,14); ctxt(970,75,"def add(a, b):",F(PH,56),BLUE)
for i,(s,c) in enumerate([("3",BP),("4",GP)]):
    x=700+i*130; rbox(x,215,x+110,325,c,5,12); ctxt(x+55,232,s,F(CB,66),INK)
arrow((970,270),(1040,270),(60,160,90),8); rbox(1050,215,1240,325,YP,5,12); ctxt(1145,232,"add",F(CB,60),INK)
arrow((970,345),(970,405),(60,160,90),8)
rbox(700,415,1240,525,GP,6,14); ctxt(970,435,"return 7",F(PH,60),INK)
for i,(m,c) in enumerate([("input",BP),("steps",YP),("output",PP)]):
    x=700+i*185; rbox(x,575,x+165,665,c,5,12); ctxt(x+82,590,m,F(CB,44),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_5_Thumbnail.png")
