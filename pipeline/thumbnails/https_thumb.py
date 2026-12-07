from tlib import *
left_text("HTTPS","& TLS","EXPLAINED","how the padlock works","Beginner friendly")
rbox(700,60,1240,200,(255,243,200),6,14); ctxt(970,100,"HTTP",F(PH,80),INK)
ctxt(970,215,"+",F(PH,60),INK)
rbox(700,280,1240,420,(214,240,226),6,14); ctxt(970,320,"TLS",F(PH,80),INK)
ctxt(970,435,"=",F(PH,60),INK)
rbox(700,500,1240,650,(253,229,208),6,14); ctxt(1010,545,"HTTPS",F(PH,80),INK)
# padlock
sh=[(745,590),(745,545),(765,520),(790,512),(815,520),(835,545),(835,590)]
line(sh,8)
rbox(725,585,855,665,(60,160,105),4,10)
im=im.resize((W,H),Image.LANCZOS); im.save("HTTPS_and_TLS_Thumbnail.png")
