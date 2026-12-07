from nr_common import *
GREY_T=(160,170,190); GREEN_T=(120,230,150)
NAMES={7:"Application",6:"Presentation",5:"Session",4:"Transport",3:"Network",2:"Data Link",1:"Physical"}
LC={7:(255,214,214),6:(255,229,200),5:(255,243,196),4:(205,238,215),3:(205,225,250),2:(225,215,240),1:(232,232,232)}
def cta4(t,u):
    play(540,250,P(u,0.02,0.14))
    vbox(60,420,1020,640,YEL_P,P(u,0.15,0.25),910,"FULL VIDEO",100,P(u,0.25,0.45))
    text(540,745,"OSI Model Explained",'b',72,INK,P(u,0.42,0.6))
    vbox(60,830,1020,1020,BLUE_P,P(u,0.55,0.63),911,"on my YouTube channel",58,P(u,0.62,0.78))
    vbox(60,1080,1020,1260,GREEN_P,P(u,0.7,0.77),912,"Simple Stacks: follow!",70,P(u,0.77,0.9))
def layer(u,L,y,a,sd,h=125,x0=60,x1=1020,size=64,txt=None):
    vbox(x0,y,x1,y+h,LC[L],P(u,a,a+0.08),sd,txt or f"{L}  {NAMES[L]}",size,P(u,a+0.04,a+0.12))
