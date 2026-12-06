from tlib import *
G=(46,160,100)
left_text("TCP","VS UDP","EXPLAINED","Reliable or fast?","Beginner friendly")
rbox(720,70,990,290,GP,7,16); ctxt(855,80,"TCP",F(PH,110),G); ctxt(855,215,"reliable",F(PH,48),INK)
rbox(1020,70,1250,290,(255,225,200),7,16); ctxt(1135,80,"UDP",F(PH,110),ORANGE); ctxt(1135,215,"fast",F(PH,48),INK)
laptop(790,470,0.8); laptop(1190,470,0.8)
arrow((850,430),(1130,430),G,9); arrow((850,520),(1130,520),ORANGE,9)
ctxt(990,620,"handshake  vs  no handshake",F(PH,44),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("TCP_vs_UDP_Thumbnail.png")
