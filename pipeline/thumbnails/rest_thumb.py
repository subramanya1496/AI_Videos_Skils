from tlib import *
left_text("REST","APIs","EXPLAINED","GET, POST, PUT, DELETE","Beginner friendly")
for i,(m,c,p) in enumerate([("GET",(205,225,250),"read"),("POST",(214,240,226),"create"),("PUT",(255,243,200),"replace"),("PATCH",(232,222,246),"change"),("DELETE",(255,214,214),"remove")]):
    y=50+i*128; rbox(700,y,1240,y+108,c,6,14); ctxt(830,y+14,m,F(PH,64),INK); ctxt(1090,y+24,p,F(PH,48),(120,120,135))
im=im.resize((W,H),Image.LANCZOS); im.save("REST_APIs_Thumbnail.png")
