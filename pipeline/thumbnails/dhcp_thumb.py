from tlib import *
left_text("DHCP","& ARP","EXPLAINED","How devices get addresses","Beginner friendly")
for i,(m,c,p) in enumerate([("D",(205,225,250),"Discover"),("O",(214,240,226),"Offer"),("R",(255,243,200),"Request"),("A",(232,222,246),"Acknowledge")]):
    y=50+i*128; rbox(700,y,1240,y+108,c,6,14); ctxt(780,y+14,m,F(CB,72),ORANGE); ctxt(1030,y+24,p,F(PH,50),INK)
rbox(700,570,1240,680,(255,240,190),6,14); ctxt(970,585,"who has 192.168.1.20?",F(PH,50),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("DHCP_and_ARP_Thumbnail.png")
