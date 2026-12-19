from tlib import *
left_text("CODING","BASICS #2","VARIABLES","Variables and data types","Beginner friendly")
for i,(lab,val,c) in enumerate([("age","25",BP),("name","\"Asha\"",GP),("is_ok","True",PP)]):
    x=700+i*180; ctxt(x+80,70,lab,F(PH,46),INK); rbox(x,125,x+160,245,c,6,14); ctxt(x+80,150,val,F(CB,58),INK)
rbox(700,300,1240,400,(255,255,255),6,14); ctxt(970,315,"age = 25",F(PH,64),BLUE)
arrow((970,410),(970,465),ORANGE,8)
for i,(m,c) in enumerate([("int  25",BP),("float  3.14",GP),("str  \"hi\"",YP),("bool  True",PP)]):
    x=700+(i%2)*280; y=480+(i//2)*105; rbox(x,y,x+260,y+90,c,5,12); ctxt(x+130,y+18,m,F(PH,46),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Programming_Basics_2_Thumbnail.png")
