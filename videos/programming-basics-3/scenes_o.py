from scenes_v import *
G=GREEN_T; W_=WHITE
RED_T=(255,120,120)
def cw(u,rows,sd,x0=60,y0=130,w=1160,rh=90,gap=18,a=0.05,st=0.13,size=32,kind='m'):
    for i,(s,fc) in enumerate(rows): chip(x0,y0+i*(rh+gap),x0+w,y0+i*(rh+gap)+rh,fc,u,a+i*st,sd+i,s,size,kind)
def b01(t,u):
    text(640,110,"Decisions",'b',110,ORANGE,P(t,0.2,1.6))
    for i,s in enumerate(["dim the screen?","did you win?","password right?"]): chip(60+i*400,250,400+i*400,350,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.15+i*0.2,7000+i,s,36,'b')
    T(640,470,"programs decide all day long",u,0.75,'b',44,INK); T(640,545,"operators and conditions are the tools",u,0.88,'h',36,GRAY)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types","Conditions\n(here)","Loops","Functions","Collections","Bugs +\ndebugging","Problem\nsolving","Go\nlanguage"]
    cols=[GREEN_P,GREEN_P,ORANGE_P,YEL_P,PURPLE_P,BLUE_P,GREEN_P,YEL_P,ORANGE_P]
    for i,s in enumerate(items): box(8+i*140,230,140+i*140,370,cols[i],P(u,0.04+i*0.07,0.12+i*0.07),7010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,470,"video 3: operators and conditions",u,0.75,'b',40,ORANGE); T(640,540,"then loops, functions and more",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. arithmetic operators","2. comparison operators: true or false","3. and, or, not","4. if, elif and else","5. Python vs Go, mistakes, a quiz"],150,130,85,0.05,0.14,BLUE_P,30)
def b04(t,u):
    text(640,200,"5  +  3",'m',150,INK,P(u,0.05,0.25))
    for x,s,fc in [(330,"operand",BLUE_P),(640,"operator",ORANGE_P),(950,"operand",BLUE_P)]: chip(x-130,360,x+130,440,fc,u,0.35+(x-330)/1500,7020+x//10,s,34,'b')
    T(640,540,"an operator is a symbol that does something with values",u,0.85,'h',34,INK)
def b05(t,u):
    for i,(s,fc) in enumerate([("+   add:   5 + 3 = 8",BLUE_P),("-   subtract:   5 - 3 = 2",GREEN_P),("*   multiply:   5 * 3 = 15",YEL_P),("/   divide:   6 / 3 = 2",PURPLE_P)]): chip(160,130+i*110,1120,210+i*110,fc,u,0.06+i*0.16,7030+i,s,36,'m')
    T(640,590,"computers use * for times, because x is a name",u,0.85,'h',32,GRAY)
def b06(t,u):
    code(t,u,[("price = 200",G),("quantity = 3",G),("total = price * quantity     # 600",G),("discount = total / 10         # 60",G),("final = total - discount       # 540",G)],(40,130,800,440),0.06,0.12)
    vb(900,230,"final","540",GREEN_P,u,0.6,7040,280,130,56); T(640,540,"variables and operators working together",u,0.85,'b',36,ORANGE)
def b07(t,u):
    chip(60,150,620,250,BLUE_P,u,0.05,7041,"17 // 5  =  3",44,'m'); chip(660,150,1220,250,GREEN_P,u,0.2,7042,"17 % 5  =  2",44,'m')
    chip(60,290,620,380,WHITE,u,0.4,7043,"whole part of the division",30,'h'); chip(660,290,1220,380,WHITE,u,0.5,7044,"the remainder",30,'h')
    for i in range(17): box(60+(i%9)*60+ (0 if i<15 else 0),440+(i//9)*60,100+(i%9)*60,480+(i//9)*60,[BLUE_P,GREEN_P,YEL_P][(i//5)%3] if i<15 else RED_P,P(u,0.6+i*0.015,0.7+i*0.015),7045+i,None,r=8)
    T(900,520,"5 fit 3 times, 2 left over",u,0.9,'h',30,INK)
def b08(t,u):
    code(t,u,[("8 % 2    # 0  -> even",G),("7 % 2    # 1  -> odd",G),("(8 + 5) % 12   # 1 o'clock",G)],(60,130,760,330),0.06,0.18)
    chip(820,150,1240,250,YEL_P,u,0.5,7070,"even or odd check",32,'b'); chip(820,290,1240,390,GREEN_P,u,0.65,7071,"clocks and cycles",32,'b'); T(640,500,"the remainder is surprisingly useful",u,0.85,'b',38,ORANGE)
def b09(t,u):
    for i in range(3): box(100+i*180,170,250+i*180,290,BLUE_P,P(u,0.05+i*0.1,0.15+i*0.1),7075+i,"2",64,'b',P(u,0.1+i*0.1,0.2+i*0.1),r=14)
    text(790,230,"= 8",'b',90,ORANGE,P(u,0.5,0.7)); chip(100,370,700,460,WHITE,u,0.6,7080,"2 ** 3  means  2 x 2 x 2",36,'m'); T(640,560,"Go has no power operator: it uses a maths function",u,0.85,'h',32,GRAY)
def b10(t,u):
    code(t,u,[("2 + 3 * 4       # 14",G),("(2 + 3) * 4     # 20",G)],(100,140,1180,300),0.06,0.25)
    chip(160,380,1120,470,YEL_P,u,0.55,7081,"multiplication goes first",34,'b'); chip(160,500,1120,590,GREEN_P,u,0.7,7082,"unsure? add brackets",34,'b')
def b11(t,u):
    code(t,u,[("score = 0",G),("score += 10     # score = score + 10",G),("score -= 3      # score = score - 3",G),("score *= 2      # score = score * 2",G)],(60,130,820,400),0.06,0.15)
    chip(880,130,1240,220,GREEN_P,u,0.6,7083,"shorter to write",32,'b'); vb(900,340,"score","14",BLUE_P,u,0.75,7084,260,120,52)
def b12(t,u):
    for i,(a,b,fc) in enumerate([("5 + 3","8   (numbers add)",BLUE_P),("\"a\" + \"b\"","\"ab\"   (text joins)",GREEN_P),("\"ha\" * 3","\"hahaha\"   (text repeats)",YEL_P)]):
        y=150+i*140; chip(60,y,460,y+100,WHITE,u,0.06+i*0.2,7090+i,a,42,'m'); arrow((470,y+50),(550,y+50),P(u,0.12+i*0.2,0.2+i*0.2),GRAY,5,7093+i); chip(560,y,1220,y+100,fc,u,0.15+i*0.2,7096+i,b,34,'m')
    T(640,590,"same operator, the type decides the action",u,0.88,'b',36,ORANGE)
def b13(t,u):
    chip(60,150,620,250,BLUE_P,u,0.05,7100,"5 > 3   ->   True",46,'m'); chip(660,150,1220,250,RED_P,u,0.25,7101,"2 == 10   ->   False",44,'m')
    T(640,380,"a comparison asks a question",u,0.5,'b',44,INK); T(640,450,"the answer is always a boolean",u,0.65,'b',44,ORANGE); T(640,540,"True or False",u,0.8,'b',60,GREEN)
def b14(t,u):
    rows=[("==","equal to"),("!=","not equal to"),(">","greater than"),("<","less than"),(">=","greater or equal"),("<=","less or equal")]
    for i,(s,m) in enumerate(rows):
        x=60+(i%2)*600; y=140+(i//2)*150; chip(x,y,x+160,y+110,ORANGE_P,u,0.06+i*0.1,7102+i,s,56,'m'); chip(x+170,y,x+560,y+110,[BLUE_P,GREEN_P,YEL_P][i//2],u,0.1+i*0.1,7110+i,m,34,'b')
def b15(t,u):
    chip(60,150,620,260,BLUE_P,u,0.05,7120,"age = 18",56,'m'); chip(660,150,1220,260,GREEN_P,u,0.3,7121,"age == 18",56,'m')
    T(340,320,"assigns: puts 18 in the box",u,0.2,'h',32,INK); T(940,320,"compares: is it 18?",u,0.45,'h',32,INK)
    chip(160,430,1120,530,RED_P,u,0.7,7122,"mixing them up: the #1 beginner mistake",36,'b')
def b16(t,u):
    cw(u,[("\"Asha\" == \"Asha\"      ->  True",GREEN_P),("\"Asha\" == \"asha\"      ->  False  (case matters)",RED_P),("\"apple\" < \"banana\"    ->  True  (alphabetical)",YEL_P)],7125,60,160,1160,100,20,0.06,0.2,32)
def b17(t,u):
    code(t,u,[("age = 20",G),("age >= 18             # True",G),("balance = 50",G),("price = 80",G),("balance > price       # False",G)],(60,130,780,440),0.06,0.13)
    chip(840,200,1240,300,GREEN_P,u,0.6,7130,"answers are values too",30,'b')
def b18(t,u):
    code(t,u,[("age = 20",G),("is_adult = age >= 18",G),("print(is_adult)",G),("True",W_)],(60,130,760,370),0.06,0.15)
    vb(880,200,"is_adult","True",PURPLE_P,u,0.5,7131,300,130,50); T(640,520,"name booleans with is_ or has_",u,0.8,'b',38,ORANGE); T(640,590,"code then reads like English",u,0.9,'h',32,GRAY)
def b19(t,u):
    for i,(s,k,fc) in enumerate([("and","both true",BLUE_P),("or","at least one true",GREEN_P),("not","flips the answer",YEL_P)]):
        chip(60+i*400,170,380+i*400,290,fc,u,0.08+i*0.2,7132+i,s,72,'b'); T(220+i*400,350,k,u,0.2+i*0.2,'h',32,INK)
    T(640,520,"they combine true and false answers",u,0.8,'b',40,ORANGE)
def b20(t,u):
    chip(60,150,540,250,GREEN_P,u,0.05,7140,"has ticket: True",38,'b'); chip(740,150,1220,250,GREEN_P,u,0.2,7141,"has seat: True",38,'b'); text(640,200,"and",'b',60,ORANGE,P(u,0.3,0.4))
    arrow((640,280),(640,360),P(u,0.45,0.55),GRAY,6,7142); chip(340,380,940,490,GREEN_P,u,0.55,7143,"ENTER: True",56,'b'); T(640,570,"ticket but no seat: no.  seat but no ticket: no.",u,0.8,'h',32,GRAY)
def b21(t,u):
    chip(60,150,540,250,RED_P,u,0.05,7144,"has card: False",38,'b'); chip(740,150,1220,250,GREEN_P,u,0.2,7145,"has cash: True",38,'b'); text(640,200,"or",'b',60,ORANGE,P(u,0.3,0.4))
    arrow((640,280),(640,360),P(u,0.45,0.55),GRAY,6,7146); chip(340,380,940,490,GREEN_P,u,0.55,7147,"CAN PAY: True",56,'b'); T(640,570,"only when neither works, you cannot pay",u,0.8,'h',32,GRAY)
def b22(t,u):
    chip(40,170,520,280,GREEN_P,u,0.05,7148,"is_raining = True",34,'m'); arrow((530,225),(630,225),P(u,0.3,0.4),ORANGE,6,7149); text(580,170,"not",'b',44,ORANGE,P(u,0.3,0.4)); chip(640,170,1250,280,RED_P,u,0.4,7150,"not is_raining = False",32,'m')
    T(640,420,"not flips true to false, and false to true",u,0.65,'b',38,INK); T(640,500,"useful: is the user NOT logged in?",u,0.85,'h',34,GRAY)
def b23(t,u):
    code(t,u,[("age = 20",G),("has_ticket = True",G),("age >= 18 and has_ticket   # True",G),("has_ticket = False",G),("age >= 18 and has_ticket   # False",G)],(60,130,820,440),0.06,0.13)
    chip(880,200,1240,300,GREEN_P,u,0.5,7151,"both true: door opens",28,'b'); chip(880,360,1240,460,RED_P,u,0.75,7152,"one false: stays shut",28,'b')
def b24(t,u):
    hs=["A","B","A and B","A or B"]; xs=[(100,330),(350,580),(600,900),(920,1180)]
    for k,h in enumerate(hs): chip(xs[k][0],125,xs[k][1],185,ORANGE_P,u,0.03,7153+k,h,32,'b')
    rows=[("T","T","T","T"),("T","F","F","T"),("F","T","F","T"),("F","F","F","F")]
    for i,r in enumerate(rows):
        y=205+i*85
        for k in range(4): chip(xs[k][0],y,xs[k][1],y+68,GREEN_P if r[k]=="T" else RED_P,u,0.1+i*0.16+k*0.02,7160+i*4+k,r[k],34,'b')
    T(640,590,"and: both true.   or: not both false.",u,0.9,'b',34,ORANGE)
def b25(t,u):
    chip(60,150,620,250,RED_P,u,0.05,7180,"A or B and C: unclear",30,'m'); chip(660,150,1220,250,GREEN_P,u,0.25,7181,"A or (B and C): clear",30,'m')
    chip(160,340,1120,430,YEL_P,u,0.5,7182,"most languages check and before or",34,'b'); chip(160,470,1120,560,BLUE_P,u,0.7,7183,"in doubt, use brackets",36,'b')
def b26(t,u):
    box(440,130,840,250,YEL_P,P(u,0.05,0.2),7184,"condition?",50,'b',P(u,0.12,0.25),r=14)
    arrow((520,255),(300,350),P(u,0.3,0.4),GREEN,6,7185); arrow((760,255),(980,350),P(u,0.4,0.5),RED,6,7186)
    chip(100,360,500,470,GREEN_P,u,0.4,7187,"True: run the code",32,'b'); chip(780,360,1180,470,RED_P,u,0.5,7188,"False: skip it",32,'b')
    T(640,560,"a condition is any question with a true or false answer",u,0.85,'h',32,INK)
def b27(t,u):
    code(t,u,[("is_raining = True",G),("if is_raining:",G),("    print(\"Take an umbrella\")",G),("Take an umbrella",W_)],(60,130,720,400),0.06,0.16)
    chip(780,160,1240,260,GREEN_P,u,0.55,7189,"True: message shows",32,'b'); chip(780,300,1240,400,RED_P,u,0.7,7190,"False: nothing happens",30,'b')
def b28(t,u):
    code(t,u,[("if age >= 18:",G),("    print(\"Adult\")",G)],(60,130,700,330),0.06,0.2)
    for i,(s,fc,y) in enumerate([("the word if",BLUE_P,150),("the condition",GREEN_P,230),("a colon :",YEL_P,310),("pushed in: runs if True",PURPLE_P,390)]): chip(780,y,1240,y+70,fc,u,0.4+i*0.14,7191+i,s,28,'b')
def b29(t,u):
    code(t,u,[("if age >= 18:",G),("    print(\"Adult\")      # inside",G),("    print(\"Welcome\")    # inside",G),("print(\"Done\")           # always",G)],(40,130,800,400),0.06,0.14)
    chip(860,170,1240,270,GREEN_P,u,0.5,7196,"pushed in = belongs to the if",28,'b'); chip(860,310,1240,410,YEL_P,u,0.68,7197,"4 spaces, every time",32,'b'); T(640,520,"in Python, indentation is the structure",u,0.85,'b',38,ORANGE)
def b30(t,u):
    code(t,u,[("if is_raining:",G),("    print(\"Take an umbrella\")",G),("else:",G),("    print(\"Wear sunglasses\")",G)],(60,130,720,400),0.06,0.14)
    chip(780,170,1240,270,GREEN_P,u,0.55,7198,"exactly one block runs",32,'b'); chip(780,310,1240,410,RED_P,u,0.7,7199,"never both, never none",32,'b')
def b31(t,u):
    code(t,u,[("age = 10",G),("if age < 12:",G),("    price = 50",G),("else:",G),("    price = 100",G),("print(price)      # 50",G)],(60,130,720,460),0.06,0.12)
    vb(850,230,"price","50",GREEN_P,u,0.65,7200,300,130,56); T(990,440,"change age to 30: 100",u,0.85,'h',30,GRAY)
def b32(t,u):
    code(t,u,[("if marks > 90:",G),("    grade = \"A\"",G),("elif marks > 75:",G),("    grade = \"B\"",G),("elif marks > 60:",G),("    grade = \"C\"",G),("else:",G),("    grade = \"D\"",G)],(60,125,640,480),0.06,0.1)
    chip(700,200,1240,300,YEL_P,u,0.6,7201,"elif = else if",34,'b'); chip(700,340,1240,440,GREEN_P,u,0.75,7202,"as many as you need",32,'b')
def b33(t,u):
    vb(60,180,"marks","80",BLUE_P,u,0.05,7203,200,120,52)
    for i,(s,fc) in enumerate([("above 90?   No",RED_P),("above 75?   Yes!   grade B",GREEN_P),("rest of the chain: skipped",GRAY_P if 'GRAY_P' in globals() else (235,235,235))]): chip(340,140+i*120,1220,230+i*120,fc,u,0.2+i*0.22,7204+i,s,36,'b')
    T(640,540,"top to bottom, stop at the first True",u,0.85,'b',40,ORANGE)
def b34(t,u): wr(u,[("check marks > 60 first: 80 gets C","check > 90 first: 80 gets B")],7210); T(640,330,"strictest first, most general last",u,0.6,'b',44,ORANGE); T(640,410,"the first True condition wins",u,0.8,'h',34,GRAY)
def b35(t,u):
    box(520,115,760,175,GREEN_P,P(u,0.04,0.12),7211,"Start",32,'b',P(u,0.06,0.14),r=24)
    arrow((640,180),(640,230),P(u,0.14,0.2),GRAY,4,7212); box(470,235,810,325,YEL_P,P(u,0.18,0.28),7213,"age >= 18 ?",36,'b',P(u,0.2,0.3),r=10)
    arrow((520,330),(330,400),P(u,0.3,0.4),GREEN,4,7214); text(380,350,"yes",'b',30,GREEN,P(u,0.32,0.4)); arrow((760,330),(950,400),P(u,0.4,0.5),RED,4,7215); text(900,350,"no",'b',30,RED,P(u,0.42,0.5))
    box(130,405,520,490,GREEN_P,P(u,0.45,0.55),7216,"print Adult",34,'b',P(u,0.48,0.58),r=10); box(760,405,1150,490,BLUE_P,P(u,0.5,0.6),7217,"print Child",34,'b',P(u,0.53,0.63),r=10)
    arrow((330,495),(560,555),P(u,0.65,0.75),GRAY,4,7218); arrow((950,495),(720,555),P(u,0.68,0.78),GRAY,4,7219); box(520,550,760,610,GREEN_P,P(u,0.75,0.85),7220,"Done",32,'b',P(u,0.78,0.88),r=24)
def b36(t,u):
    code(t,u,[("if logged_in:",G),("    if is_admin:",G),("        print(\"Admin panel\")",G)],(60,130,720,350),0.06,0.18)
    chip(780,160,1240,260,BLUE_P,u,0.5,7221,"an if inside an if = nesting",28,'b'); chip(780,300,1240,400,YEL_P,u,0.65,7222,"inner check runs only if outer is True",24,'b')
def b37(t,u):
    code(t,u,[("if logged_in and is_admin:",G),("    print(\"Admin panel\")",G)],(60,130,720,300),0.06,0.2)
    chip(780,150,1240,250,GREEN_P,u,0.5,7223,"one line, one level",34,'b'); T(640,420,"simple code has fewer places for bugs to hide",u,0.75,'b',38,ORANGE)
def b38(t,u):
    code(t,u,[("// Go",GREY_T),("if age >= 18 {",G),("    fmt.Println(\"Adult\")",G),("} else if age >= 12 {",G),("    fmt.Println(\"Teen\")",G),("} else {",G),("    fmt.Println(\"Child\")",G),("}",G)],(40,125,700,480),0.06,0.1)
    chip(760,170,1240,270,GREEN_P,u,0.6,7224,"no colon, no brackets",32,'b'); chip(760,310,1240,410,BLUE_P,u,0.75,7225,"curly braces { }",34,'b')
def b39(t,u):
    hd=["","Python","Go"]; xs=[(60,380),(400,820),(840,1240)]
    for k,h in enumerate(hd):
        if h: chip(xs[k][0],125,xs[k][1],185,ORANGE_P,u,0.03,7226+k,h,34,'b')
    rows=[("block","colon + indent","{ braces }"),("and","and","&&"),("or","or","||"),("not","not","!"),("else if","elif","else if")]
    for i,r in enumerate(rows):
        y=205+i*76
        for k in range(3): chip(xs[k][0],y,xs[k][1],y+62,[YEL_P,BLUE_P,GREEN_P][k],u,0.1+i*0.14+k*0.02,7230+i*3+k,r[k],32,'b' if k==0 else 'm')
    T(640,606,"same logic, different spelling",u,0.9,'b',34,ORANGE)
def b40(t,u):
    code(t,u,[("// Go",GREY_T),("switch day {",G),("case \"Sat\", \"Sun\":",G),("    fmt.Println(\"Weekend\")",G),("default:",G),("    fmt.Println(\"Weekday\")",G),("}",G)],(40,125,700,440),0.06,0.12)
    chip(760,170,1240,270,GREEN_P,u,0.6,7250,"one value, many cases",32,'b'); chip(760,310,1240,410,PURPLE_P,u,0.75,7251,"Python: match",34,'b')
def b41(t,u):
    code(t,u,[("if user == saved_user and pwd == saved_pwd:",G),("    print(\"Welcome\")",G),("else:",G),("    print(\"Wrong details\")",G)],(30,130,900,380),0.06,0.15)
    chip(80,430,1200,520,YEL_P,u,0.65,7252,"two comparisons joined with and, inside one if",32,'b')
def b42(t,u):
    code(t,u,[("if amount <= balance:",G),("    balance = balance - amount",G),("    print(\"Take your cash\")",G),("else:",G),("    print(\"Not enough balance\")",G)],(40,130,800,430),0.06,0.13)
    chip(860,190,1240,300,GREEN_P,u,0.6,7253,"a comparison guards an action",28,'b')
def b43(t,u):
    code(t,u,[("if light == \"red\":",G),("    print(\"Stop\")",G),("elif light == \"yellow\":",G),("    print(\"Slow down\")",G),("else:",G),("    print(\"Go\")",G)],(40,130,700,470),0.06,0.12)
    for i,(c,fc) in enumerate([("red",RED_P),("yellow",YEL_P),("green",GREEN_P)]): box(900,170+i*130,1060,270+i*130,fc,P(u,0.5+i*0.12,0.6+i*0.12),7254+i,c,30,'b',P(u,0.55+i*0.12,0.65+i*0.12),r=40)
def b44(t,u): errc(u,"if age = 18:","SyntaxError: invalid syntax. Maybe you meant '=='?","use == to compare",GREEN_P,7260)
def b45(t,u): errc(u,"if age >= 18","SyntaxError: expected ':'","add the colon, indent the next line",GREEN_P,7264)
def b46(t,u):
    chip(80,140,1200,230,WHITE,u,0.05,7268,"if age < 12 and age > 60:",40,'m'); chip(80,290,1200,380,RED_P,u,0.3,7269,"never True: nobody is both",34,'b'); chip(80,440,1200,530,GREEN_P,u,0.55,7270,"you meant:  age < 12 or age > 60",36,'m')
    T(640,600,"test with real values, including the edges",u,0.85,'h',32,GRAY)
def b47(t,u): checklist(u,["name booleans is_ or has_","keep conditions short","brackets when mixing and with or","strictest check first","avoid deep nesting; test edge values"],130,130,85,0.05,0.14,GREEN_P,30)
def b48(t,u):
    for i,(a,b,fc) in enumerate([("a game","is health zero?",BLUE_P),("a shop","is it in stock?",GREEN_P),("a bank","enough balance?",PURPLE_P),("a phone","battery low?",YEL_P)]):
        x=40+(i%2)*620; y=150+(i//2)*170; chip(x,y,x+560,y+130,fc,u,0.06+i*0.18,7272+i,a+": "+b,34,'b')
    T(640,540,"every smart behaviour starts with a simple if",u,0.85,'b',38,ORANGE)
def b49(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. one = vs two ==, what differs?","2. True and False gives?","3. which keyword adds a third choice?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,7280+i,s,34,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b50(t,u):
    for i,s in enumerate(["1. = assigns,  == compares","2. False  (and needs both True)","3. elif  (else if in Go)"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,7285+i,s,34,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"now your programs can decide",u,0.88,'b',42,ORANGE)
def b51(t,u):
    if u<0.5: checklist(u/0.5,["operators work on values","comparisons give True or False","and, or, not combine answers","if, elif, else choose what runs"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: loops",v,0.55,'b',44,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,52)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,12,"Arithmetic operators"); _h(13,18,"Comparison operators"); _h(19,25,"and, or, not"); _h(26,29,"The if statement"); _h(30,34,"else and elif"); _h(35,37,"Flow and nesting"); _h(38,40,"Python and Go"); _h(41,43,"Real examples"); _h(44,47,"Mistakes and habits")
