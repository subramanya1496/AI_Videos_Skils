from scenes_t import *
from scenes_h import rows,srv,brw,RED_P
def wr(u,pairs,sd,a=0.06,st=0.26):
    for i,(a_,b_) in enumerate(pairs):
        y=130+i*150; chip(60,y,600,y+100,(255,215,210),u,a+i*st,sd+i,a_,28,'b'); cross(40,y+50,P(u,a+0.04+i*st,a+0.12+i*st),i); arrow((605,y+50),(690,y+50),P(u,a+0.1+i*st,a+0.16+i*st),GRAY,4,sd+10+i); chip(700,y,1240,y+100,GREEN_P,u,a+0.14+i*st,sd+20+i,b_,28,'b')
def flow(u,items,y0=240,h=110,a0=0.06,st=0.17,sz=28,fcs=(BLUE_P,GREEN_P,YEL_P,PURPLE_P),x0=40,x1=1240,gap=60,sd=5000):
    n=len(items); w=(x1-x0-gap*(n-1))/n
    for i,s in enumerate(items):
        xa=x0+i*(w+gap); chip(xa,y0,xa+w,y0+h,fcs[i%len(fcs)],u,a0+i*st,sd+i,s,sz,'b')
        if i<n-1: arrow((xa+w+6,y0+h/2),(xa+w+gap-6,y0+h/2),P(u,a0+i*st+0.1,a0+i*st+0.17),GRAY,4,sd+30+i)
def bugic(cx,cy,p,k=1.0):
    if p<=0: return
    body=ell_pts(cx,cy,34*k,22*k,20); head=ell_pts(cx+40*k,cy,13*k,12*k,14)
    fill(body,GREEN_P,(0,0)); fill(head,GREEN_P,(0,0))
    st=[(wob(body,9001,0.8,closed=True),INK,3.5),(wob(head,9002,0.6,closed=True),INK,3.5)]
    for i,dx in enumerate((-16,0,16)):
        st.append((wob([(cx+dx*k,cy+20*k),(cx+(dx-8)*k,cy+38*k)],9003+i,0.4),INK,3)); st.append((wob([(cx+dx*k,cy-20*k),(cx+(dx-8)*k,cy-38*k)],9006+i,0.4),INK,3))
    st+=[(wob([(cx+48*k,cy-8*k),(cx+66*k,cy-26*k)],9010,0.3),INK,3),(wob([(cx+48*k,cy+8*k),(cx+66*k,cy+26*k)],9011,0.3),INK,3)]
    strokes_draw(st,p)
def ipo(u,top,det,sd=5100):
    cols=[BLUE_P,YEL_P,GREEN_P]; names=["INPUT","PROCESS","OUTPUT"]
    for i in range(3):
        x=60+i*410; box(x,150,x+340,270,cols[i],P(u,0.05+i*0.2,0.15+i*0.2),sd+i,names[i],44,'b',P(u,0.1+i*0.2,0.22+i*0.2),r=16)
        if i<2: arrow((x+346,210),(x+404,210),P(u,0.18+i*0.2,0.26+i*0.2),GRAY,5,sd+10+i)
        chip(x,310,x+340,440,WHITE,u,0.3+i*0.18,sd+20+i,det[i],26,'h')
    T(640,540,top,u,0.85,'b',40,ORANGE)
# ---------- intro
def b01(t,u):
    text(640,110,"Programming",'b',110,ORANGE,P(t,0.2,1.6)); chip(180,220,1100,310,YEL_P,u,0.15,5200,"giving instructions to a computer",44,'b')
    for i,s in enumerate(["apps","websites","games","ATMs"]): chip(60+i*300,400,320+i*300,480,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P][i],u,0.4+i*0.12,5201+i,s,38,'b')
    T(640,560,"all of them started as code",u,0.85,'b',40,INK)
def b02(t,u):
    items=["What is\nprogramming\n(here)","Variables\n+ types","Conditions","Loops","Functions","Collections","Bugs +\ndebugging","Problem\nsolving","Go\nlanguage"]
    for i,s in enumerate(items): box(8+i*140,230,140+i*140,370,[ORANGE_P,BLUE_P,GREEN_P,YEL_P,PURPLE_P,BLUE_P,GREEN_P,YEL_P,ORANGE_P][i],P(u,0.04+i*0.07,0.12+i*0.07),5210+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,470,"concepts that work in every language",u,0.75,'b',40,ORANGE); T(640,540,"then we use them in Go",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. what a computer can and cannot do","2. programs, code, and languages","3. compilers and interpreters","4. your first program: Hello, World","5. building blocks, bugs, how to learn"],150,130,85,0.05,0.14,BLUE_P,30)
# ---------- computers
def b04(t,u):
    lap(230,300,u,0.05,5220,"computer"); chip(480,150,1230,240,GREEN_P,u,0.2,5221,"incredibly fast",40,'b'); chip(480,280,1230,370,RED_P,u,0.4,5222,"cannot guess what you mean",38,'b'); chip(480,410,1230,500,YEL_P,u,0.6,5223,"does exactly what you tell it",38,'b')
    T(640,570,"nothing more, nothing less",u,0.85,'b',38,ORANGE)
def b05(t,u):
    for i,s in enumerate(["1  boil water","2  add tea leaves","3  wait three minutes","4  pour into a cup"]):
        y=135+i*110; chip(80,y,640,y+80,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],u,0.06+i*0.15,5230+i,s,34,'b')
        if i<3: arrow((360,y+84),(360,y+106),P(u,0.12+i*0.15,0.2+i*0.15),GRAY,4,5240+i)
    text(900,250,"= a recipe",'b',60,INK,P(u,0.7,0.82)); text(900,340,"a program is the same,\nbut for a computer",'h',40,ORANGE,P(u,0.8,0.95))
def b06(t,u):
    N(ic_laptop,P(u,0.03,0.1),170,300,5250,"robot",P(u,0.08,0.14))
    if u>0.12: bubble(430,170,"make me tea",YEL_P,ORANGE,34)
    for i,s in enumerate(["which cup?","where is the kettle?","how much water?","how hot?"]): chip(600,130+i*105,1230,215+i*105,RED_P,u,0.3+i*0.14,5251+i,s,32,'b')
    T(640,580,"every step, spelled out exactly",u,0.85,'b',40,ORANGE)
def b07(t,u):
    box(440,140,840,440,YEL_P,P(u,0.05,0.2),5260,None,r=16); text(640,180,"program",'b',44,INK,P(u,0.15,0.3))
    for i,s in enumerate(["step 1","step 2","step 3","step 4..."]): text(640,250+i*52,s,'m',30,INK,P(u,0.25+i*0.1,0.35+i*0.1))
    for i,s in enumerate(["calculator","music player","weather app"]):
        chip(40,160+i*110,340,240+i*110,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.4+i*0.12,5261+i,s,32,'b'); arrow((345,200+i*110),(435,260+i*30),P(u,0.46+i*0.12,0.54+i*0.12),GRAY,4,5270+i)
    T(1040,290,"each one is\njust a long list\nof steps",u,0.8,'b',38,ORANGE)
def b08(t,u):
    tn(t,u,[("# my first instructions",GREY_T),("if raining:",GREEN_T),("    take umbrella",WHITE),("else:",GREEN_T),("    wear sunglasses",WHITE)],(60,130,700,420),0.1,0.12,note=False)
    chip(760,150,1240,240,YEL_P,u,0.5,5280,"code = text",40,'b'); chip(760,280,1240,370,BLUE_P,u,0.62,5281,"in a special language",34,'b'); chip(760,410,1240,500,GREEN_P,u,0.74,5282,"written by programmers",34,'b')
def b09(t,u):
    N(ic_laptop,P(u,0.03,0.1),1010,190,5290,"computer",P(u,0.08,0.14))
    if u>0.1: bubble(300,200,"Please make me tea",YEL_P,ORANGE,34)
    chip(60,330,560,420,BLUE_P,u,0.2,5291,"people use sentences",34,'b'); chip(700,330,1230,420,RED_P,u,0.4,5292,"cannot read sentences",32,'b'); cross(660,375,P(u,0.5,0.6))
    chip(300,470,980,560,GREEN_P,u,0.65,5293,"inside: electricity, on and off",34,'b')
def b10(t,u):
    for i,ch in enumerate("01001000"): text(310+i*95,130,ch,'m',80,[BLUE,ORANGE][int(ch)],P(u,0.04+i*0.04,0.12+i*0.04))
    T(640,210,"binary: on = 1, off = 0",u,0.3,'b',38,INK)
    for i,s in enumerate(["photos","songs","videos","apps"]): chip(60+i*300,300,320+i*300,390,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P][i],u,0.4+i*0.1,5300+i,s,34,'b')
    T(640,480,"everything is stored as zeros and ones",u,0.8,'b',40,ORANGE); T(640,550,"machines love it. humans do not.",u,0.9,'h',34,GRAY)
def b11(t,u):
    chip(40,130,340,220,BLUE_P,u,0.05,5310,"people",40,'b'); chip(940,130,1240,220,GREEN_P,u,0.15,5311,"machines",40,'b'); chip(440,130,840,220,YEL_P,u,0.3,5312,"programming language",34,'b')
    arrow((345,175),(435,175),P(u,0.28,0.35),GRAY,4,5313); arrow((845,175),(935,175),P(u,0.35,0.42),GRAY,4,5314)
    for i,(s,fc) in enumerate([("Python",BLUE_P),("JavaScript",YEL_P),("Java",ORANGE_P),("C",PURPLE_P),("Go",GREEN_P)]): chip(60+i*236,330,260+i*236,420,fc,u,0.5+i*0.09,5315+i,s,34,'b')
    T(640,520,"a bridge between people and machines",u,0.85,'b',40,ORANGE)
def b12(t,u): flow(u,["your code\n(Python, Go...)","translator\n(a program)","machine code\n0101 1100","the computer\nruns it"],y0=230,h=140,sz=28); T(640,470,"we never write binary by hand",u,0.85,'b',40,ORANGE)
def b13(t,u):
    flow(u,["whole\nprogram","compiler","finished\nfile","runs\nvery fast"],y0=160,h=120,sz=30)
    T(640,350,"like translating an entire book, then handing over the copy",u,0.6,'b',34,INK)
    for i,s in enumerate(["Go","C","Rust"]): chip(300+i*240,440,500+i*240,520,[GREEN_P,PURPLE_P,ORANGE_P][i],u,0.72+i*0.08,5320+i,s,36,'b')
def b14(t,u):
    for i,s in enumerate(["line 1","line 2","line 3"]): chip(40,140+i*100,300,220+i*100,BLUE_P,u,0.05+i*0.14,5330+i,s,32,'b'); arrow((305,180+i*100),(450,260),P(u,0.12+i*0.14,0.2+i*0.14),GRAY,4,5335+i)
    box(455,200,800,340,YEL_P,P(u,0.1,0.25),5338,"interpreter",36,'b',P(u,0.2,0.3),r=16); arrow((805,270),(930,270),P(u,0.5,0.58),GRAY,4,5339); chip(935,210,1240,330,GREEN_P,u,0.55,5340,"runs live",36,'b')
    T(640,470,"like a live translator at a meeting",u,0.62,'b',36,INK)
    for i,s in enumerate(["Python","JavaScript"]): chip(380+i*290,520,640+i*290,590,[BLUE_P,YEL_P][i],u,0.78+i*0.08,5341+i,s,32,'b')
def b15(t,u): flow(u,["write\nsource code","compiler or\ninterpreter","machine code\nzeros + ones","the processor\nruns it"],y0=200,h=150,sz=28); T(640,470,"write, translate, run",u,0.85,'b',46,ORANGE)
def b16(t,u):
    for i,(a,b,fc) in enumerate([("CPU","the brain\nfollows instructions",ORANGE_P),("RAM","the desk\nwork happens here",BLUE_P),("Storage","the cupboard\nkeeps your files",GREEN_P)]):
        x=60+i*410; box(x,160,x+340,420,fc,P(u,0.05+i*0.2,0.2+i*0.2),5350+i,None,r=16); text(x+170,230,a,'b',58,INK,P(u,0.15+i*0.2,0.3+i*0.2)); text(x+170,340,b,'h',32,INK,P(u,0.22+i*0.2,0.38+i*0.2))
    T(640,520,"three parts that matter",u,0.85,'b',40,ORANGE)
def b17(t,u):
    for i,(s,fc) in enumerate([("Storage\nthe app is saved",GREEN_P),("RAM\nthe app is copied",BLUE_P),("CPU\nreads the steps",ORANGE_P)]):
        x=40+i*430; chip(x,220,x+350,350,fc,u,0.06+i*0.22,5360+i,s,30,'b')
        if i<2: arrow((x+356,285),(x+424,285),P(u,0.16+i*0.22,0.24+i*0.22),GRAY,5,5365+i)
    T(640,450,"open an app: copy it to memory, then read it step by step",u,0.7,'b',34,INK); T(640,520,"close the app: the desk is cleared",u,0.88,'h',34,GRAY)
def b18(t,u):
    box(50,130,780,540,WHITE,P(u,0.04,0.16),5370,None,r=12); chip(50,130,780,180,(225,225,232),u,0.1,5371,"hello.py - code editor",24,'h')
    for i,(s,c) in enumerate([("# say hello",GRAY),("name = \"Asha\"",BLUE),("print(\"Hello\", name)",GREEN),("",INK)]): text(80,230+i*50,s,'m',28,c,P(u,0.2+i*0.08,0.3+i*0.08),'l')
    for i,s in enumerate(["colours the words","suggests the next word","points out mistakes"]): chip(830,150+i*125,1240,235+i*125,[YEL_P,BLUE_P,GREEN_P][i],u,0.5+i*0.14,5372+i,s,30,'b')
    T(1030,560,"like a word processor, for code",u,0.88,'h',28,GRAY)
def b19(t,u):
    tn(t,u,[("$ ls",GREEN_T),("hello.py   notes.txt",WHITE),("$ python hello.py",GREEN_T),("Hello, World",WHITE)],(150,130,1130,380),0.1,0.18)
    T(640,470,"type commands, instead of clicking buttons",u,0.7,'b',40,ORANGE); T(640,540,"scary at first, but just a faster way",u,0.88,'h',34,GRAY)
def b20(t,u):
    text(640,230,"Hello, World",'b',130,ORANGE,P(t,0.2,1.6)); chip(240,370,1040,460,YEL_P,u,0.4,5380,"your first program",46,'b'); T(640,550,"write, run, see a result",u,0.75,'b',38,INK)
def b21(t,u):
    tn(t,u,[("# hello.py",GREY_T),("print(\"Hello, World\")",GREEN_T)],(60,130,720,300),0.1,0.2,note=False)
    chip(780,140,1240,230,BLUE_P,u,0.4,5390,"print = the command",34,'b'); chip(780,260,1240,350,YEL_P,u,0.55,5391,"quotes = the text",34,'b')
    T(640,430,"one line, and the computer says hello",u,0.8,'b',40,ORANGE)
def b22(t,u):
    tn(t,u,[("package main",GREEN_T),("import \"fmt\"",GREEN_T),("func main() {",GREEN_T),("    fmt.Println(\"Hello, World\")",WHITE),("}",GREEN_T)],(160,130,1120,400),0.1,0.12,note=False)
    T(640,490,"different words, same idea",u,0.75,'b',44,ORANGE); T(640,560,"different languages, same thinking",u,0.9,'h',34,GRAY)
def b23(t,u):
    chip(60,150,360,240,BLUE_P,u,0.05,5400,"1. save the file",32,'b'); arrow((365,195),(450,195),P(u,0.12,0.2),GRAY,4,5401); chip(455,150,755,240,YEL_P,u,0.2,5402,"2. run it",32,'b'); arrow((760,195),(845,195),P(u,0.27,0.35),GRAY,4,5403)
    tn(t,u,[("Hello, World",GREEN_T)],(850,130,1240,260),0.4,0.1,note=False)
    chip(200,360,1080,450,GREEN_P,u,0.6,5404,"you just programmed a computer",42,'b'); T(640,540,"congratulations!",u,0.85,'b',46,ORANGE)
# ---------- patterns
def b24(t,u): ipo(u,"every program follows this pattern",["something goes in","the work happens","a result comes out"])
def b25(t,u): ipo(u,"example: an ATM",["card + PIN","check the balance","cash + new balance"])
def b26(t,u): ipo(u,"example: a search engine",["a few typed words","look through billions\nof pages","a list of results"])
def b27(t,u):
    for i,(s,fc) in enumerate([("Variables",BLUE_P),("Conditions",GREEN_P),("Loops",YEL_P),("Functions",PURPLE_P),("Collections",ORANGE_P)]): box(20+i*250,200,250+i*250,340,fc,P(u,0.05+i*0.12,0.17+i*0.12),5410+i,s,30,'b',P(u,0.1+i*0.12,0.22+i*0.12),r=14)
    T(640,450,"the same in almost every language",u,0.7,'b',40,ORANGE); T(640,520,"learn them once, learn any language",u,0.85,'h',36,GRAY)
def b28(t,u):
    for i,(lab,val,fc) in enumerate([("age","25",BLUE_P),("name","\"Asha\"",GREEN_P)]):
        x=140+i*560; text(x+200,160,lab,'b',50,INK,P(u,0.05+i*0.25,0.15+i*0.25)); box(x,200,x+400,380,fc,P(u,0.1+i*0.25,0.22+i*0.25),5420+i,val,64,'b',P(u,0.18+i*0.25,0.3+i*0.25),r=16)
    T(640,470,"a variable: a labelled box that stores a value",u,0.65,'b',38,ORANGE); T(640,540,"next video: variables and data types",u,0.88,'h',34,GRAY)
def b29(t,u):
    draw_ic(ic_diamond,P(u,0.05,0.2),640,200,150,80,5430,YEL_P); text(640,200,"is it raining?",'b',32,INK,P(u,0.15,0.3))
    arrow((520,240),(300,370),P(u,0.3,0.4),GREEN,5,5431); arrow((760,240),(980,370),P(u,0.4,0.5),RED,5,5432)
    text(380,290,"yes",'b',34,GREEN,P(u,0.35,0.45)); text(900,290,"no",'b',34,RED,P(u,0.45,0.55))
    chip(100,380,520,470,GREEN_P,u,0.5,5433,"take umbrella",36,'b'); chip(760,380,1180,470,YEL_P,u,0.6,5434,"wear sunglasses",36,'b'); T(640,570,"if ... else: the program chooses",u,0.85,'b',40,ORANGE)
def b30(t,u):
    chip(60,140,600,230,RED_P,u,0.05,5440,"say hello (typed 100 times)",32,'b'); cross(40,185,P(u,0.15,0.25))
    chip(700,140,1240,330,GREEN_P,u,0.3,5441,"repeat 100 times:\n    say hello",34,'b'); tick(675,235,P(u,0.4,0.5))
    stroke(wob([(970,340),(1100,400),(970,460),(840,400),(960,342)],5442,1.5),P(u,0.5,0.8),ORANGE,6); T(970,400,"x100",u,0.7,'b',40,ORANGE)
    T(640,560,"computers never get bored",u,0.88,'b',40,INK)
def b31(t,u):
    box(60,150,480,420,YEL_P,P(u,0.05,0.2),5450,None,r=16); text(270,190,"make_tea()",'m',32,INK,P(u,0.15,0.3))
    for i,s in enumerate(["boil water","add tea leaves","wait, pour"]): text(270,250+i*50,s,'h',30,INK,P(u,0.25+i*0.08,0.33+i*0.08))
    for i in range(3): chip(700,150+i*100,1200,230+i*100,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.5+i*0.12,5451+i,"make_tea()",34,'m'); arrow((695,190+i*100),(485,280),P(u,0.55+i*0.12,0.62+i*0.12),GRAY,4,5455+i)
    T(640,500,"write the steps once, use them many times",u,0.85,'b',38,ORANGE)
def b32(t,u):
    box(60,140,600,500,BLUE_P,P(u,0.05,0.2),5460,None,r=14); text(330,180,"shopping list",'b',38,INK,P(u,0.15,0.3))
    for i,s in enumerate(["milk","eggs","bread","rice"]): text(330,250+i*55,"- "+s,'h',32,INK,P(u,0.25+i*0.08,0.33+i*0.08))
    box(680,140,1230,500,GREEN_P,P(u,0.4,0.55),5461,None,r=14); text(955,180,"contact book",'b',38,INK,P(u,0.5,0.62))
    for i,s in enumerate(["Asha: 98450...","Ravi: 98860...","Mina: 97410..."]): text(955,250+i*60,s,'m',26,INK,P(u,0.6+i*0.08,0.68+i*0.08))
    T(640,570,"many related values, kept together",u,0.88,'b',38,ORANGE)
def b33(t,u):
    N(ic_laptop,P(u,0.03,0.1),170,300,5470,"a game",P(u,0.08,0.14))
    for i,(a,b,fc) in enumerate([("your score","variable",BLUE_P),("win or lose","condition",GREEN_P),("every frame","loop",YEL_P),("jump, shoot","function",PURPLE_P)]):
        y=130+i*110; chip(380,y,800,y+85,fc,u,0.2+i*0.15,5471+i,a,32,'b'); arrow((805,y+42),(870,y+42),P(u,0.27+i*0.15,0.33+i*0.15),GRAY,4,5476+i); chip(875,y,1240,y+85,WHITE,u,0.3+i*0.15,5480+i,b,34,'b')
    T(640,600,"small blocks, big results",u,0.88,'b',38,ORANGE)
def b34(t,u):
    chip(180,130,1100,230,YEL_P,u,0.05,5490,"an algorithm: a step-by-step method to solve a problem",32,'b')
    for i,s in enumerate(["a recipe","finding a name in a phone book","directions to a place"]): chip(60+i*410,330,430+i*410,430,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.35+i*0.16,5491+i,s,26,'b')
    T(640,540,"programming = design the algorithm, then write the code",u,0.8,'b',34,ORANGE)
def b35(t,u):
    hs=[110,190,140,250,170]; best=-1; bi=0
    for i,h in enumerate(hs):
        x=120+i*150; pp=P(u,0.04+i*0.06,0.14+i*0.06)
        cur=max(range(i+1),key=lambda k:hs[k]) if u>0.2+i*0.12 else (max(range(i),key=lambda k:hs[k]) if i>0 else -1)
        fc=GREEN_P if (u>0.85 and i==3) else (YEL_P if (u>0.2+i*0.12 and cur==i) else BLUE_P)
        box(x,500-h,x+110,500,fc,pp,5500+i,None,r=8); text(x+55,520,f"person {i+1}",'h',22,GRAY,P(u,0.15,0.25))
    for i,s in enumerate(["1. first person = tallest so far","2. compare with each next person","3. taller? they become the tallest","4. at the end: the answer"]): T(1010,170+i*90,s,u,0.3+i*0.15,'h',26,INK)
    if u>0.85: T(625,205,"tallest!",u,0.85,'b',44,GREEN)
# ---------- bugs
def b36(t,u):
    text(300,170,"1947",'b',110,ORANGE,P(t,0.2,1.4)); bugic(300,360,P(u,0.15,0.3),1.8)
    chip(600,150,1230,250,YEL_P,u,0.3,5510,"a real moth stuck inside a computer",30,'b'); chip(600,290,1230,390,BLUE_P,u,0.5,5511,"taped into the log book",32,'b'); chip(600,430,1230,530,GREEN_P,u,0.7,5512,"\"first actual bug found\"",32,'b')
def b37(t,u):
    box(40,140,620,480,RED_P,P(u,0.05,0.2),5520,None,r=14); text(330,185,"syntax error",'b',44,RED,P(u,0.12,0.25)); text(330,270,"prnt(\"Hello\")",'m',32,INK,P(u,0.25,0.4)); text(330,350,"a spelling mistake:\nthe code will not run",'h',30,INK,P(u,0.4,0.55))
    box(660,140,1240,480,YEL_P,P(u,0.4,0.55),5521,None,r=14); text(950,185,"logic error",'b',44,ORANGE,P(u,0.5,0.62)); text(950,270,"area = length + width",'m',28,INK,P(u,0.6,0.72)); text(950,350,"it runs, but the\nanswer is wrong",'h',30,INK,P(u,0.7,0.85))
    T(640,560,"logic errors are the trickier ones",u,0.9,'h',34,GRAY)
def b38(t,u): checklist(u,["read the error message","note the line number","print values to see what happens","change one thing at a time","every programmer debugs daily"],150,130,85,0.05,0.14,GREEN_P,30)
# ---------- big picture
def b39(t,u):
    for i,s in enumerate(["websites","mobile apps","games","online shops","automation scripts","data + AI","servers + cloud"][:6]): chip(60+(i%3)*410,150+(i//3)*140,420+(i%3)*410,250+(i//3)*140,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P,YEL_P,BLUE_P][i],u,0.05+i*0.1,5530+i,s,34,'b')
    chip(60,440,1240,530,GREEN_P,u,0.7,5537,"and the servers that run the internet",36,'b')
def b40(t,u): rows(u,["Python   ->  data + automation","JavaScript   ->  websites","Swift, Kotlin   ->  phone apps","Go   ->  servers + cloud tools"],140,1140,140,110,88,0.05,0.16,34,(BLUE_P,YEL_P,PURPLE_P,GREEN_P),sd=5540); T(640,590,"the ideas stay the same",u,0.88,'b',38,ORANGE)
def b41(t,u): wr(u,[("you must be a maths genius","basic arithmetic is enough"),("you need a degree","you need practice"),("only for young people","anyone can learn")],5550)
def b42(t,u): checklist(u,["type the code yourself","start with tiny programs","practice a little every day","read error messages calmly","build small projects"],150,130,85,0.05,0.14,YEL_P,30)
def b43(t,u): wr(u,[("copy code, never understand it","understand every line"),("quit after the first error","errors are normal"),("jump between many languages","stick to one, go slowly")],5560)
def b44(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. What is a program?","2. Compiler vs interpreter?","3. Input, process, output?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,5570+i,s,36,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b45(t,u):
    for i,s in enumerate(["1. a list of instructions","2. translate first  vs  translate while running","3. take in, work on it, give a result"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,5580+i,s,32,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25),i)
    T(640,580,"how many did you get right?",u,0.88,'b',42,ORANGE)
def b46(t,u):
    if u<0.5: checklist(u/0.5,["a program = exact instructions","code is written in a language","it is translated for the machine","every program: input, process, output"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: variables and data types",v,0.55,'b',40,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,47)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,8,"Computers and programs"); _h(9,15,"From code to machine"); _h(16,19,"Where code lives and runs"); _h(20,23,"Hello, World"); _h(24,26,"Input, process, output"); _h(27,33,"The building blocks"); _h(34,35,"Algorithms"); _h(36,38,"Bugs"); _h(39,43,"Getting started")
