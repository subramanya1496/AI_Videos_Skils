from tlib import *
left_text("IP ADDRESS","EXPLAINED","FULL GUIDE","IPv4, IPv6, subnet, NAT, DHCP","Beginner friendly")
# house + address tag
rbox(780,330,1100,560,YP,7); line([(760,335),(940,200),(1120,335)],7); d.polygon([(c*S) for p in [(760,335),(940,200),(1120,335)] for c in p],fill=(240,190,170)); line([(760,335),(940,200),(1120,335),(760,335)],7)
rbox(900,440,980,560,BP,5,8)
rbox(740,70,1180,170,(255,255,255),7,18); ctxt(960,80,"192.168.1.10",F(PH,70),BLUE)
arrow((960,175),(960,210),ORANGE,7)
# binary strip
for i,b in enumerate("11000000"):
    x=745+i*52; rbox(x,600,x+44,660,GP if b=="1" else (255,255,255),4,6); ctxt(x+22,598,b,F(PH,52))
ctxt(960,665,"= 192 in binary",F(PH,36),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("IP_Address_Explained_Thumbnail.png")
