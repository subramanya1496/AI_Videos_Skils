from tlib import *
left_text("HOW DNS","WORKS","EXPLAINED","Domain names to IP addresses","Beginner friendly")
# browser box -> phonebook -> IP
rbox(740,70,1180,190,(255,255,255),7,18); d.rectangle([740*S,70*S,1180*S,105*S],fill=BP); line([(740,105),(1180,105)],5)
for i in range(3): d.ellipse([(758+i*22)*S,(80)*S,(770+i*22)*S,(92)*S],fill=ORANGE)
ctxt(960,115,"example.com",F(PH,62),INK)
arrow((960,195),(960,265),ORANGE,8)
rbox(800,275,1120,465,YP,7,12); line([(960,275),(960,465)],6)
for k in range(4): line([(830,320+k*38),(935,320+k*38)],4); line([(985,320+k*38),(1090,320+k*38)],4)
ctxt(960,478,"DNS = internet phonebook",F(PH,44),INK)
arrow((960,535),(960,590),ORANGE,8)
rbox(780,598,1140,690,GP,7,16); ctxt(960,605,"203.0.113.7",F(PH,68),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("DNS_How_It_Works_Thumbnail.png")
