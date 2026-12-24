from tlib import *
left_text("CODING","BASICS #7","DEBUGGING","Find and fix bugs, step by step","Beginner friendly")
rbox(700,60,1240,160,(255,225,222),6,14); ctxt(970,75,"NameError: 'totl'",F(PH,52),(200,60,60))
for i,(s,c) in enumerate([("syntax",BP),("runtime",YP),("logic",PP)]):
    x=700+i*185; rbox(x,200,x+165,290,c,5,12); ctxt(x+82,218,s,F(CB,34),INK)
rbox(700,350,1240,450,(255,255,255),6,14); ctxt(970,368,'print("total", total)',F(PH,50),BLUE)
arrow((970,465),(970,525),(60,160,90),8)
rbox(700,540,1240,660,GP,6,14); ctxt(970,565,"read it. fix it.",F(PH,60),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_7_Thumbnail.png")
