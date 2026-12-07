from hdr import *
def a(t,u):
    text(540,200,"What is a\ncertificate?",'b',130,INK,P(t,0.2,1.6)); vbox(120,560,960,1000,YEL_P,P(u,0.3,0.6),90,"ID card\nfor a website",96,P(u,0.5,0.8))
def b(t,u):
    vbox(60,160,1020,860,YEL_P,P(u,0.03,0.2),91,"",10,0); text(540,250,"CERTIFICATE",'b',80,ORANGE,P(u,0.1,0.25))
    for i,s in enumerate(["name: simplestacks.example","public key: 3F:A9:C1...","valid: until Apr 2026","signature: verified"]): text(110,420+i*110,s,'h',56,INK,P(u,0.25+i*0.18,0.38+i*0.18),'l')
    text(540,1000,"site name + public key",'h',58,GRAY,P(u,0.8,0.95))
def c(t,u):
    vbox(60,170,1020,400,GREEN_P,P(u,0.05,0.25),92,"Certificate\nAuthority (CA)",84,P(u,0.15,0.4)); arrow((540,420),(540,560),P(u,0.4,0.55),GRAY,8,93)
    vbox(60,580,1020,780,YEL_P,P(u,0.5,0.7),94,"signed certificate",70,P(u,0.6,0.8)); text(540,930,"like a passport office",'b',72,ORANGE,P(u,0.75,0.95))
def d(t,u):
    vbox(60,170,1020,440,RED_P,P(u,0.05,0.25),95,"Your connection\nis not private",80,P(u,0.15,0.4)); cross(540,620,P(u,0.4,0.6),0)
    text(540,800,"wrong signature",'b',80,RED,P(u,0.55,0.75)); text(540,930,"= browser warning",'b',80,RED,P(u,0.7,0.9)); text(540,1100,"do not click through!",'h',64,GRAY,P(u,0.85,1.0))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
