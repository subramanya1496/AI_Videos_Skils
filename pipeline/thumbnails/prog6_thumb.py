from tlib import *
left_text("CODING","BASICS #6","LISTS","Plus dictionaries, explained","Beginner friendly")
rbox(700,60,1240,160,(255,255,255),6,14); ctxt(970,75,"names = [ ... ]",F(PH,56),BLUE)
for i,(s,c) in enumerate([("Asha",BP),("Ravi",GP),("Meena",YP)]):
    x=700+i*185; rbox(x,200,x+165,290,c,5,12); ctxt(x+82,215,s,F(CB,40),INK); ctxt(x+82,300,str(i),F(CB,40),(210,110,40))
rbox(700,370,1240,470,(255,255,255),6,14); ctxt(970,385,'{ "Asha": 98 }',F(PH,52),BLUE)
arrow((970,485),(970,545),(60,160,90),8)
rbox(700,555,1240,665,GP,6,14); ctxt(970,575,"key  ->  value",F(PH,56),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_6_Thumbnail.png")
