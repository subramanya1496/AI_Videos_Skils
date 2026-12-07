from tlib import *
left_text("SUBNETTING","& CIDR","EXPLAINED","/24, /26 and subnet masks","Beginner friendly")
rows=[("192.168.1.0/24",(255,240,190),"256 addresses"),(None,None,None)]
rbox(790,60,1250,170,YP,6,14); ctxt(1020,78,"192.168.1.0 /24",F(PH,60),INK)
for i,(a,c) in enumerate([(".0/26",BP),(".64/26",GP),(".128/26",YP),(".192/26",PP)]):
    y=215+i*115; rbox(790,y,1250,y+95,c,6,14); ctxt(1020,y+12,a,F(PH,58),INK)
ctxt(1020,675,"",F(PH,10),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("Subnetting_and_CIDR_Thumbnail.png")
