from tlib import *
left_text("NAT","& FIREWALLS","EXPLAINED","Share one IP, stay safe","Beginner friendly")
rbox(790,50,1250,160,BP,6,14); ctxt(1020,68,"192.168.1.10",F(PH,60),INK)
rbox(790,200,1250,310,ORANGE,6,14); ctxt(1020,218,"NAT",F(CB,70),(255,255,255))
rbox(790,350,1250,460,GP,6,14); ctxt(1020,368,"203.0.113.5",F(PH,60),INK)
rbox(790,510,1250,670,(255,214,214),6,14); ctxt(1020,545,"FIREWALL",F(CB,80),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("NAT_and_Firewalls_Thumbnail.png")
