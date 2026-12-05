from common_r import *
def a(t,u):
    text(540,330,"Your phone has\na secret address",'b',104,INK,P(t,0.2,1.8))
    bigic(ic_laptop,P(u,0.3,0.45),540,730,2.3,1)
    tag(540,880,"203.0.113.10",P(u,0.42,0.55),BLUE,60,'m')
    tag(540,1000,"IP address",P(u,0.5,0.65),ORANGE,130)
    tag(540,1110,"in one minute",P(u,0.82,1.0),GRAY,60,'h')
def b(t,u):
    bigic(ic_house,P(u,0.02,0.15),540,420,2.1,2); tag(540,580,"12 Park Street",P(u,0.12,0.3),INK,64); tag(540,640,"street address",P(u,0.28,0.38),ORANGE,52,'h')
    tag(540,760,"same job",P(u,0.36,0.46),GREEN,90)
    bigic(ic_laptop,P(u,0.42,0.55),540,960,2.1,3); tag(540,1070,"203.0.113.10",P(u,0.54,0.68),INK,64); tag(540,1128,"IP address",P(u,0.66,0.76),BLUE,52,'h')
def c(t,u):
    tag(540,130,"a packet",P(u,0.04,0.2),ORANGE,100)
    bigic(ic_envelope,P(u,0.1,0.3),540,430,4,860,0.0) if False else draw_ic(ic_envelope,P(u,0.1,0.3),540,430,4,880,380)
    text(130,505,"FROM:  198.51.100.7",'h',58,INK,P(u,0.5,0.62),'l'); text(130,580,"TO:       203.0.113.10",'h',58,INK,P(u,0.74,0.86),'l')
    text(540,780,"source = where it came from",'h',52,ORANGE,P(u,0.55,0.7)); text(540,870,"destination = where it is going",'h',52,BLUE,P(u,0.76,0.95))
def d(t,u):
    tag(540,260,"IPv4 address",P(u,0.02,0.14),BLUE,84)
    for i,v in enumerate(["192","168","1","15"]):
        x=60+i*250; a_=0.16+i*0.1; pb=P(u,a_,a_+0.06)
        box(x,380,x+210,570,BLUE_P if i%2==0 else GREEN_P,pb,10+i,r=22)
        if pb>=1: text(x+105,475,v,'b',100,INK,P(u,a_+0.05,a_+0.1))
        if i<3: text(x+230,545,".",'b',100,INK,P(u,a_+0.06,a_+0.1))
    tag(540,760,"each number:",P(u,0.58,0.68),GRAY,60,'h'); tag(540,900,"0 to 255",P(u,0.62,0.8),ORANGE,150)
def e(t,u):
    draw_ic(ic_cloud,P(u,0.6,0.72),540,280,5,230,92); tag(540,280,"Internet",P(u,0.7,0.8),BLUE,70)
    bigic(ic_router,P(u,0.42,0.55),540,610,2.2,6); tag(540,740,"ONE public IP",P(u,0.55,0.7),GREEN,64); tag(540,800,"203.0.113.10",P(u,0.6,0.72),GREEN,54,'h')
    for i,(x,ip) in enumerate([(190,"192.168.1.10"),(540,"192.168.1.11"),(890,"192.168.1.12")]):
        a_=0.04+i*0.1; stroke(wob([(540,830),(x,915)],30+i,1.5),P(u,a_+0.1,a_+0.2),GRAY,4)
        bigic(ic_laptop,P(u,a_,a_+0.1),x,990,1.5,40+i); tag(x,1070,ip,P(u,a_+0.08,a_+0.18),ORANGE,38,'h')
    tag(540,1130,"private addresses",P(u,0.3,0.4),ORANGE,56,'h')
SC={'a':a,'b':b,'c':c,'d':d,'e':e,'f':cta}; HEAD={}
