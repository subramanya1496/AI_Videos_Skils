from tlib import *
left_text("OSI","MODEL","EXPLAINED","7 layers, made easy","Beginner friendly")
names=[("7","Application",(255,214,214)),("6","Presentation",(255,229,200)),("5","Session",(255,243,196)),("4","Transport",(205,238,215)),("3","Network",(205,225,250)),("2","Data Link",(225,215,240)),("1","Physical",(232,232,232))]
for i,(n,s,c) in enumerate(names):
    y=50+i*92; rbox(700,y,1240,y+78,c,6,14); ctxt(970,y+8,f"{n}  {s}",F(PH,50),INK)
im=im.resize((W,H),Image.LANCZOS); im.save("OSI_Model_Thumbnail.png")
