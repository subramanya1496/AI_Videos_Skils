from PIL import Image, ImageDraw, ImageFont
import random, math
random.seed(7)
W,H,S=1280,720,2
im=Image.new('RGB',(W*S,H*S),(250,246,235)); d=ImageDraw.Draw(im)
INK=(35,35,50); ORANGE=(235,120,40); BLUE=(60,120,200); BP=(205,225,250); GP=(205,238,215); YP=(255,240,190); PP=(225,215,240)
for x in range(0,W,40): d.line([(x*S,0),(x*S,H*S)],fill=(238,233,218),width=2)
for y in range(0,H,40): d.line([(0,y*S),(W*S,y*S)],fill=(238,233,218),width=2)
def wob(pts,j=1.5,n=14):
    out=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        for i in range(n): 
            t=i/n; out.append(((x0+(x1-x0)*t+random.uniform(-j,j))*S,(y0+(y1-y0)*t+random.uniform(-j,j))*S))
    out.append((pts[-1][0]*S,pts[-1][1]*S)); return out
def line(pts,w=6,c=INK): d.line(wob(pts),fill=c,width=w*S,joint='curve')
def rbox(x0,y0,x1,y1,fill,w=6,r=14):
    d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],radius=r*S,fill=fill)
    line([(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],w)
def laptop(cx,cy,k=1.0):
    rbox(cx-70*k,cy-50*k,cx+70*k,cy+30*k,BP,6); line([(cx-95*k,cy+34*k),(cx+95*k,cy+34*k),(cx+80*k,cy+52*k),(cx-80*k,cy+52*k),(cx-95*k,cy+34*k)],6)
def cloud(cx,cy,k=1.0):
    for dx,dy,r in [(-70,10,45),(-20,-25,55),(40,-10,50),(80,15,40),(0,20,50)]:
        d.ellipse([(cx+(dx-r)*k)*S,(cy+(dy-r)*k)*S,(cx+(dx+r)*k)*S,(cy+(dy+r)*k)*S],fill=BP)
    pts=[(cx+(-110+i*10)*k,cy+(55)*k) for i in range(23)]
def switch(cx,cy,k=1.0):
    rbox(cx-100*k,cy-28*k,cx+100*k,cy+28*k,GP,6)
    for i in range(6): rbox(cx-75*k+i*30*k,cy-10*k,cx-58*k+i*30*k,cy+10*k,(255,255,255),3,3)
def router(cx,cy,k=1.0):
    rbox(cx-80*k,cy-24*k,cx+80*k,cy+24*k,YP,6); line([(cx-50*k,cy-24*k),(cx-62*k,cy-70*k)],6); line([(cx+50*k,cy-24*k),(cx+62*k,cy-70*k)],6)
    for i in range(3): d.ellipse([(cx-30*k+i*30*k-6)*S,(cy-6)*S,(cx-30*k+i*30*k+6)*S,(cy+6)*S],fill=INK)
# diagram (right)
cloud(960,130,1.05); router(960,300,1.1); switch(960,440,1.1)
laptop(800,600,0.95); laptop(1120,600,0.95)
line([(960,200),(960,268)],7,BLUE); line([(960,336),(960,410)],7,BLUE); line([(900,466),(820,545)],7,BLUE); line([(1020,466),(1100,545)],7,BLUE)
# packets
for x,y,t in [(985,375,"2")]:
    rbox(x-22,y-18,x+22,y+18,(255,255,255),4,6)
# text
F=lambda n,s: ImageFont.truetype(f"fonts/{n}",s*S)
def txt(x,y,s,f,c=INK,stroke=0):
    d.text((x*S,y*S),s,font=f,fill=c,stroke_width=stroke*S,stroke_fill=(255,255,255) if stroke else None)
txt(50,60,"COMPUTER",F("CaveatBrush-Regular.ttf",150),INK)
txt(50,200,"NETWORKS",F("CaveatBrush-Regular.ttf",150),INK)
rbox(40,385,610,545,ORANGE,7,22)
txt(70,395,"EXPLAINED",F("CaveatBrush-Regular.ttf",120),(255,255,255))
txt(50,578,"How computers talk to each other",F("PatrickHand-Regular.ttf",50),INK)
rbox(50,650,340,705,GP,5,16); txt(68,653,"Beginner friendly",F("PatrickHand-Regular.ttf",40),INK)
rbox(360,650,610,705,BP,5,16); txt(378,653,"Simple Stacks",F("CaveatBrush-Regular.ttf",40),BLUE)
im=im.resize((W,H),Image.LANCZOS); im.save("Computer_Networks_Explained_Thumbnail.png")
import os; print(os.path.getsize("Computer_Networks_Explained_Thumbnail.png"))
