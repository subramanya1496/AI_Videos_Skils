from hdr import *

def bugic(cx,cy,p,k=1.0):
    if p<=0: return
    body=ell_pts(cx,cy,34*k,22*k,20); head=ell_pts(cx+40*k,cy,13*k,12*k,14)
    fill(body,GREEN_P,(0,0)); fill(head,GREEN_P,(0,0))
    st=[(wob(body,9001,0.8,closed=True),INK,3.5*min(k,2)),(wob(head,9002,0.6,closed=True),INK,3.5*min(k,2))]
    for i,dx in enumerate((-16,0,16)):
        st.append((wob([(cx+dx*k,cy+20*k),(cx+(dx-8)*k,cy+38*k)],9003+i,0.4),INK,3*min(k,2))); st.append((wob([(cx+dx*k,cy-20*k),(cx+(dx-8)*k,cy-38*k)],9006+i,0.4),INK,3*min(k,2)))
    st+=[(wob([(cx+48*k,cy-8*k),(cx+66*k,cy-26*k)],9010,0.3),INK,3*min(k,2)),(wob([(cx+48*k,cy+8*k),(cx+66*k,cy+26*k)],9011,0.3),INK,3*min(k,2))]
    strokes_draw(st,p)

def a(t,u):
    text(540,330,"Why are\nmistakes\ncalled bugs?",'b',130,INK,P(t,0.2,1.6)); bugic(500,1150,P(u,0.3,0.6),3.2)
def b(t,u):
    text(540,330,"1947",'b',260,ORANGE,P(t,0.2,1.2)); vbox(60,650,1020,900,YEL_P,P(u,0.3,0.5),81,"a real moth found\ninside a computer",70,P(u,0.4,0.6)); bugic(450,1200,P(u,0.6,0.8),3.2)
def c(t,u):
    vbox(60,200,1020,520,BLUE_P,P(u,0.05,0.25),82,"taped into\nthe log book",84,P(u,0.15,0.35)); vbox(60,640,1020,960,GREEN_P,P(u,0.4,0.6),83,"\"first actual case\nof a bug being found\"",64,P(u,0.5,0.75),'h')
    bugic(450,1180,P(u,0.7,0.9),3.0)
def d(t,u):
    text(540,260,"today",'b',110,ORANGE,P(u,0.02,0.15)); vbox(60,420,1020,700,YEL_P,P(u,0.15,0.35),84,"bug = any mistake\nin code",80,P(u,0.25,0.45)); vbox(60,820,1020,1080,GREEN_P,P(u,0.5,0.7),85,"every programmer\nfixes them daily",72,P(u,0.6,0.85))
def e(t,u): cta4(t,u)
SC={'a':a,'b':b,'c':c,'d':d,'e':e}; HEAD={}
