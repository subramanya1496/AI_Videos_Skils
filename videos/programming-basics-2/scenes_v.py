from scenes_p import *
def vb(x,y,lab,val,fc,u,a,sd,w=240,h=130,vs=48,lc=INK):
    text(x+w/2,y-52,lab,'b',40,lc,P(u,a,a+0.1)); box(x,y,x+w,y+h,fc,P(u,a+0.04,a+0.16),sd,val,vs,'b',P(u,a+0.1,a+0.22),r=14)
def code(t,u,lines,bx=(60,130,700,420),a=0.1,st=0.12): tn(t,u,lines,bx,a,st,note=False)
# ---------- intro
def b01(t,u):
    text(640,110,"Variables",'b',110,ORANGE,P(t,0.2,1.6)); chip(180,220,1100,310,YEL_P,u,0.15,6000,"how programs remember things",44,'b')
    for i,s in enumerate(["your score","your name","your cart","the time"]): chip(60+i*300,400,320+i*300,480,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P][i],u,0.4+i*0.12,6001+i,s,38,'b')
    T(640,560,"and the types of values they hold",u,0.85,'b',40,INK)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types\n(here)","Conditions","Loops","Functions","Collections","Bugs +\ndebugging","Problem\nsolving","Go\nlanguage"]
    for i,s in enumerate(items): box(8+i*140,230,140+i*140,370,[GREEN_P,ORANGE_P,GREEN_P,YEL_P,PURPLE_P,BLUE_P,GREEN_P,YEL_P,ORANGE_P][i],P(u,0.04+i*0.07,0.12+i*0.07),6010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,470,"video 2: variables and data types",u,0.75,'b',40,ORANGE); T(640,540,"then we use them in Go",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. what a variable is","2. create, change and name variables","3. data types: numbers, text, true or false","4. converting between types","5. common mistakes, then a quiz"],150,130,85,0.05,0.14,BLUE_P,30)
# ---------- the idea
def b04(t,u):
    for i,(a,b,fc) in enumerate([("shopping app","remembers your cart",BLUE_P),("game","remembers your score",GREEN_P),("chat app","remembers your name",PURPLE_P)]):
        x=40+i*410; chip(x,170,x+350,330,fc,u,0.06+i*0.2,6020+i,a+"\n"+b,30,'b')
    T(640,450,"without memory, every action starts from zero",u,0.8,'b',38,ORANGE)
def b05(t,u):
    for i,(lab,val,fc) in enumerate([("age","25",BLUE_P),("city","\"Pune\"",GREEN_P)]): vb(140+i*560,230,lab,val,fc,u,0.05+i*0.25,6030+i,400,170,64)
    T(640,500,"a variable: a labelled box",u,0.7,'b',42,ORANGE); T(640,565,"the label is the name, inside sits the value",u,0.85,'h',34,GRAY)
def b06(t,u):
    box(440,230,840,400,BLUE_P,P(u,0.05,0.2),6036,"25",80,'b',P(u,0.12,0.25),r=16); text(640,175,"age",'b',56,INK,P(u,0.05,0.15))
    chip(60,200,380,290,YEL_P,u,0.35,6037,"NAME: how you find it",28,'b'); arrow((385,245),(435,300),P(u,0.4,0.5),GRAY,4,6038)
    chip(900,200,1230,290,GREEN_P,u,0.55,6039,"VALUE: what it holds",28,'b'); arrow((895,245),(845,300),P(u,0.6,0.7),GRAY,4,6040)
    T(640,520,"use the name, get the value",u,0.85,'b',40,ORANGE)
def b07(t,u):
    code(t,u,[("# python",GREY_T),("age = 25",GREEN_T)],(60,130,560,300),0.1,0.2)
    arrow((570,215),(690,215),P(u,0.45,0.55),GRAY,5,6041); vb(700,170,"age","25",BLUE_P,u,0.5,6042,300,150,64)
    T(640,470,"assigning: make a box, put a value in",u,0.75,'b',38,ORANGE)
def b08(t,u):
    text(640,150,"age = 25",'m',90,INK,P(u,0.05,0.2))
    chip(120,290,520,390,BLUE_P,u,0.35,6043,"left: the box",34,'b'); chip(760,290,1160,390,GREEN_P,u,0.5,6044,"right: the value",34,'b')
    chip(240,450,1040,540,YEL_P,u,0.7,6045,"equals here means: put into, not 'is equal to'",32,'b')
def b09(t,u):
    code(t,u,[("age = 25",GREEN_T),("print(age)",GREEN_T),("25",WHITE),("print(age + 1)",GREEN_T),("26",WHITE)],(60,130,640,430),0.08,0.14)
    chip(720,160,1240,250,BLUE_P,u,0.5,6046,"use the name, not the number",30,'b'); chip(720,290,1240,380,GREEN_P,u,0.65,6047,"the value comes along",32,'b')
def b10(t,u):
    for i,(v,fc) in enumerate([("0",BLUE_P),("10",GREEN_P)]):
        vb(150+i*560,230,"score",v,fc,u,0.05+i*0.35,6050+i,300,150,64)
    arrow((470,305),(700,305),P(u,0.4,0.5),ORANGE,6,6052); text(585,260,"later",'b',34,ORANGE,P(u,0.45,0.55))
    T(640,480,"the old value is replaced, the box stays",u,0.75,'b',38,INK); T(640,550,"variable = it can vary",u,0.88,'h',36,GRAY)
def b11(t,u):
    text(640,140,"score = score + 1",'m',72,INK,P(u,0.05,0.2))
    for i,(s,fc) in enumerate([("1. take the current score",BLUE_P),("2. add one",YEL_P),("3. put it back in the same box",GREEN_P)]): chip(160,260+i*100,1120,340+i*100,fc,u,0.3+i*0.18,6055+i,s,34,'b')
    T(640,580,"every game uses this to count points",u,0.88,'h',34,GRAY)
def b12(t,u):
    vb(60,200,"price","50",BLUE_P,u,0.05,6060,240,140,60); vb(400,200,"quantity","3",GREEN_P,u,0.2,6061,240,140,60)
    text(340,270,"x",'b',60,INK,P(u,0.3,0.4)); text(740,270,"=",'b',60,INK,P(u,0.4,0.5)); vb(800,200,"total","150",YEL_P,u,0.45,6062,280,140,60)
    code(t,u,[("total = price * quantity",GREEN_T)],(160,400,1120,500),0.6,0.1); T(640,580,"change the price once, the total follows",u,0.85,'b',36,ORANGE)
def b13(t,u):
    box(120,150,1160,450,BLUE_P,P(u,0.04,0.2),6065,None,r=16); text(640,175,"RAM (memory)",'b',44,INK,P(u,0.1,0.2))
    for i,(lab,v) in enumerate([("age","25"),("city","Pune"),("score","10")]): vb(200+i*320,290,lab,v,WHITE,u,0.25+i*0.15,6066+i,240,110,44)
    T(640,540,"program ends: the boxes vanish",u,0.85,'b',40,ORANGE)
# ---------- naming
def b14(t,u):
    for i,(s,ok) in enumerate([("letters, digits and underscores",1),("no spaces",1),("cannot start with a digit",1),("not a reserved word: if, for, while",1)]):
        y=140+i*110; chip(160,y,1120,y+85,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],u,0.06+i*0.18,6070+i,s,34,'b'); tick(120,y+42,P(u,0.12+i*0.18,0.2+i*0.18))
def b15(t,u): wr(u,[("x   t   d1   tmp2","user_age   total_price")],6075); T(640,330,"names should explain themselves",u,0.6,'b',42,ORANGE); T(640,410,"code is read far more than it is written",u,0.8,'h',34,GRAY)
def b16(t,u):
    chip(60,140,600,230,BLUE_P,u,0.05,6076,"age  and  Age  = two boxes",32,'b'); chip(680,140,1220,230,YEL_P,u,0.2,6077,"case sensitive",36,'b')
    chip(60,310,600,410,GREEN_P,u,0.4,6078,"Python: user_age\n(snake_case)",30,'b'); chip(680,310,1220,410,PURPLE_P,u,0.55,6079,"Go: userAge\n(camelCase)",30,'b')
    T(640,520,"follow the style of your language",u,0.85,'b',40,ORANGE)
def b17(t,u):
    vb(90,230,"PI","3.14159",BLUE_P,u,0.05,6080,330,140,48); vb(480,230,"TAX_RATE","0.18",GREEN_P,u,0.25,6081,330,140,48); vb(870,230,"MAX_TRIES","3",YEL_P,u,0.45,6082,330,140,48)
    T(640,470,"constants: values that never change",u,0.65,'b',40,ORANGE); T(640,540,"capital letters say: do not touch",u,0.85,'h',34,GRAY)
# ---------- types
def b18(t,u):
    for i,(v,k,fc) in enumerate([("25","a number",BLUE_P),("\"Asha\"","text",GREEN_P),("true","yes or no",PURPLE_P)]): box(40+i*410,170,380+i*410,330,fc,P(u,0.05+i*0.2,0.18+i*0.2),6085+i,v,60,'b',P(u,0.1+i*0.2,0.22+i*0.2),r=16); T(210+i*410,380,k,u,0.25+i*0.2,'b',34,INK)
    T(640,500,"every value has a kind: its data type",u,0.75,'b',40,ORANGE)
def b19(t,u):
    chip(60,150,600,240,GREEN_P,u,0.05,6090,"25 + 3   -> makes sense",34,'b'); tick(40,195,P(u,0.12,0.22))
    chip(680,150,1220,240,GREEN_P,u,0.25,6091,"\"Asha\" + \"Rao\"   -> joins",32,'b'); tick(660,195,P(u,0.3,0.4))
    chip(300,340,980,430,RED_P,u,0.5,6092,"\"Asha\" * 7 ... what is that?",34,'b'); cross(270,385,P(u,0.6,0.7))
    T(640,540,"types tell the computer what makes sense",u,0.85,'b',40,ORANGE)
def tyc(u,big,name,ex,fc,note,sd):
    box(60,130,540,420,fc,P(u,0.04,0.2),sd,big,100,'b',P(u,0.12,0.28),r=18); text(300,460,name,'b',54,ORANGE,P(u,0.2,0.32))
    for i,s in enumerate(ex): chip(620,150+i*110,1220,235+i*110,WHITE,u,0.3+i*0.15,sd+1+i,s,32,'m')
    T(640,570,note,u,0.85,'b',38,INK)
def b20(t,u): tyc(u,"25","integer: int",["age = 25","quantity = 3","temperature = -10"],BLUE_P,"whole numbers: use for counting",6095)
def b21(t,u): tyc(u,"3.14","float: decimal",["price = 19.99","body_temp = 36.6","pi = 3.14159"],GREEN_P,"numbers with a point: use for measuring",6100)
def b22(t,u): tyc(u,"\"Hi\"","string: text",["name = \"Asha\"","greeting = \"Hello world\"","phone = \"9845012345\""],YEL_P,"text in quotes, like beads on a thread",6105)
def b23(t,u): tyc(u,"T / F","boolean",["logged_in = True","cart_empty = False","is_raining = True"],PURPLE_P,"only two values: they drive decisions",6110)
def b24(t,u):
    hd=[("Type",ORANGE_P),("Holds",ORANGE_P),("Example",ORANGE_P)]
    xs=[(100,400),(420,800),(820,1180)]
    for k,(h,fc) in enumerate(hd): chip(xs[k][0],125,xs[k][1],185,fc,u,0.03,6190+k,h,30,'b')
    rows_=[("integer","whole numbers","25",BLUE_P),("float","decimal numbers","19.99",GREEN_P),("string","text","\"Asha\"",YEL_P),("boolean","true or false","True",PURPLE_P)]
    for i,r in enumerate(rows_):
        y=210+i*90
        for k in range(3): chip(xs[k][0],y,xs[k][1],y+70,r[3],u,0.12+i*0.16+k*0.03,6195+i*3+k,r[k],32,'b' if k==0 else ('m' if k==2 else 'h'))
    T(640,600,"almost everything is built from these four",u,0.9,'b',36,ORANGE)
def b25(t,u):
    box(80,170,500,380,BLUE_P,P(u,0.05,0.2),6115,"5",120,'b',P(u,0.12,0.25),r=18); text(290,420,"number: can do maths",'b',32,INK,P(u,0.2,0.3))
    box(780,170,1200,380,YEL_P,P(u,0.3,0.45),6116,"\"5\"",120,'b',P(u,0.38,0.5),r=18); text(990,420,"text: just a character",'b',32,INK,P(u,0.45,0.55))
    text(640,270,"=?",'b',80,RED,P(u,0.6,0.75)); T(640,540,"they look alike, but behave differently",u,0.85,'b',38,ORANGE)
def b26(t,u):
    code(t,u,[("5 + 5",GREEN_T),("10",WHITE),("\"5\" + \"5\"",GREEN_T),("55",WHITE)],(60,130,560,400),0.08,0.16)
    chip(640,160,1240,250,BLUE_P,u,0.45,6117,"numbers: added",36,'b'); chip(640,290,1240,380,YEL_P,u,0.62,6118,"text: joined (concatenation)",32,'b')
    T(640,500,"same plus sign, different types, different result",u,0.85,'b',34,ORANGE)
def b27(t,u):
    chip(60,150,600,250,YEL_P,u,0.05,6119,"\"Asha\"  = text",34,'m'); chip(680,150,1220,250,BLUE_P,u,0.25,6120,"Asha  = a variable name",32,'m')
    chip(160,350,1120,440,RED_P,u,0.55,6121,"forgetting quotes: a very common beginner error",34,'b')
def b28(t,u):
    code(t,u,[("word = \"Hello\"",GREEN_T),("len(word)      # 5",WHITE),("word.upper()   # HELLO",WHITE),("first + \" \" + last",WHITE)],(60,130,700,400),0.08,0.15)
    for i,s in enumerate(["length","upper case","join"]): chip(780,150+i*110,1240,235+i*110,[BLUE_P,GREEN_P,YEL_P][i],u,0.5+i*0.13,6122+i,s,36,'b')
def b29(t,u):
    for i,ch in enumerate("Hello"):
        x=240+i*160; box(x,170,x+130,290,[ORANGE_P,BLUE_P,BLUE_P,BLUE_P,BLUE_P][i],P(u,0.05+i*0.06,0.16+i*0.06),6130+i,ch,70,'b',P(u,0.1+i*0.06,0.2+i*0.06),r=10); text(x+65,330,str(i),'m',44,ORANGE,P(u,0.35+i*0.05,0.45+i*0.05))
    T(640,420,"position numbers are called the index",u,0.6,'b',36,INK); T(640,500,"counting starts at zero, not one",u,0.78,'b',44,ORANGE)
def b30(t,u):
    code(t,u,[("0.1 + 0.2",GREEN_T),("0.30000000000000004",WHITE)],(160,140,1120,300),0.08,0.25)
    chip(160,370,1120,460,YEL_P,u,0.55,6135,"decimals are stored in binary: slightly approximate",32,'b'); T(640,550,"for money, programmers are careful",u,0.85,'b',38,ORANGE)
def b31(t,u):
    box(440,150,840,320,GRAY if False else (225,225,232),P(u,0.05,0.2),6136,"nothing\nyet",60,'b',P(u,0.12,0.25),r=16)
    for i,(a,b) in enumerate([("Python","None"),("Go","nil"),("others","null")]): chip(60+i*410,390,380+i*410,470,[BLUE_P,GREEN_P,YEL_P][i],u,0.4+i*0.14,6137+i,a+": "+b,34,'b')
    T(640,570,"not zero, not empty text",u,0.88,'b',38,ORANGE)
def b32(t,u):
    for i,(a,b,fc) in enumerate([("\"25\"","int(\"25\")  ->  25",BLUE_P),("25","str(25)  ->  \"25\"",GREEN_P)]):
        y=150+i*160; chip(60,y,360,y+100,YEL_P,u,0.06+i*0.35,6140+i,a,48,'b'); arrow((365,y+50),(450,y+50),P(u,0.15+i*0.35,0.25+i*0.35),GRAY,5,6142+i); chip(455,y,1240,y+100,fc,u,0.2+i*0.35,6144+i,b,40,'m')
    T(640,540,"type conversion, also called casting",u,0.85,'b',40,ORANGE)
def b33(t,u):
    code(t,u,[("age = input(\"Age? \")   # \"25\"",GREEN_T),("age = int(age)",GREEN_T),("print(age + 1)       # 26",GREEN_T)],(40,130,760,360),0.08,0.18)
    chip(810,160,1240,250,RED_P,u,0.3,6146,"input arrives as text",32,'b'); chip(810,290,1240,380,GREEN_P,u,0.6,6147,"convert, then do maths",32,'b'); T(640,500,"always check what type you really have",u,0.85,'h',34,GRAY)
def b34(t,u):
    code(t,u,[("type(25)      # int",GREEN_T),("type(\"Asha\")  # str",GREEN_T),("type(19.99)   # float",GREEN_T),("type(True)    # bool",GREEN_T)],(100,130,760,420),0.08,0.14)
    chip(820,230,1240,330,YEL_P,u,0.6,6148,"strange result?\ncheck the type",30,'b')
def b35(t,u):
    box(40,140,620,440,BLUE_P,P(u,0.05,0.2),6149,None,r=16); text(330,185,"Python: dynamic",'b',44,INK,P(u,0.12,0.25)); text(330,280,"the box accepts anything,\nthe type belongs to the value",'h',30,INK,P(u,0.25,0.4)); text(330,380,"x = 5, later x = \"hi\"",'m',28,GRAY,P(u,0.4,0.5))
    box(660,140,1240,440,GREEN_P,P(u,0.45,0.6),6150,None,r=16); text(950,185,"Go: static",'b',44,INK,P(u,0.52,0.65)); text(950,280,"you declare the type,\nthe box accepts only that",'h',30,INK,P(u,0.65,0.8)); text(950,380,"stricter, catches mistakes early",'h',28,GRAY,P(u,0.8,0.9))
def b36(t,u):
    code(t,u,[("# Python",GREY_T),("age = 25",GREEN_T)],(40,130,620,290),0.08,0.2)
    code(t,u,[("// Go",GREY_T),("var age int = 25",GREEN_T),("age := 25    // short form",GREEN_T)],(660,130,1250,340),0.4,0.15)
    T(640,470,"different style, same idea",u,0.8,'b',44,ORANGE)
def b37(t,u):
    code(t,u,[("name = input(\"Name? \")",GREEN_T),("Name? Asha",WHITE),("print(\"Hello\", name)",GREEN_T),("Hello Asha",WHITE)],(40,130,720,420),0.08,0.15)
    vb(850,200,"name","\"Asha\"",GREEN_P,u,0.35,6151,300,130,44); T(640,520,"input, process, output: variables hold the data",u,0.85,'b',34,ORANGE)
def b38(t,u):
    code(t,u,[("price = 200",GREEN_T),("quantity = 3",GREEN_T),("total = price * quantity",GREEN_T),("print(total)",GREEN_T),("600",WHITE)],(60,130,660,440),0.08,0.13)
    chip(720,160,1240,250,BLUE_P,u,0.5,6152,"4 variables, 1 tiny program",30,'b'); chip(720,290,1240,380,GREEN_P,u,0.65,6153,"change a value, run again",32,'b')
def b39(t,u):
    vb(100,200,"a","red",RED_P,u,0.05,6154,220,110,44); vb(400,200,"b","blue",BLUE_P,u,0.15,6155,220,110,44); vb(700,200,"temp","",WHITE,u,0.3,6156,220,110,44)
    for i,s in enumerate(["1. temp = a   (save red)","2. a = b   (a is blue)","3. b = temp   (b is red)"]): chip(300,380+i*70,980,440+i*70,[YEL_P,BLUE_P,GREEN_P][i],u,0.5+i*0.14,6157+i,s,28,'m')
def errc(u,code_s,err,tip,fc,sd):
    chip(80,140,1200,230,WHITE,u,0.05,sd,code_s,40,'m'); chip(80,290,1200,390,RED_P,u,0.35,sd+1,err,32,'m'); chip(160,450,1120,540,fc,u,0.65,sd+2,tip,36,'b')
def b40(t,u): errc(u,"print(score)","NameError: name 'score' is not defined","create it first, then use it",GREEN_P,6160)
def b41(t,u):
    code(t,u,[("user_age = 25",GREEN_T),("print(user_ag)",GREEN_T),("NameError: 'user_ag' is not defined",(255,120,120))],(60,130,800,360),0.08,0.2)
    chip(850,170,1240,260,YEL_P,u,0.5,6163,"editors underline it",30,'b'); chip(850,300,1240,390,GREEN_P,u,0.65,6164,"use autocomplete",30,'b')
def b42(t,u): errc(u,"\"Age: \" + 25","TypeError: can only join text with text","convert first: \"Age: \" + str(25)",GREEN_P,6165)
def b43(t,u): checklist(u,["pick clear names","use the right type for the job","create variables near where you use them","one variable, one meaning","constants in CAPITAL LETTERS"],150,130,85,0.05,0.14,GREEN_P,30)
def b44(t,u):
    for i,(a,b,fc) in enumerate([("a game","score, lives, level",BLUE_P),("a shop","price, stock, cart",GREEN_P),("a weather app","temperature, city, humidity",PURPLE_P)]):
        x=40+i*410; chip(x,170,x+350,330,fc,u,0.06+i*0.2,6170+i,a+"\n"+b,28,'b')
    T(640,450,"every app = named values, being updated",u,0.8,'b',40,ORANGE)
def b45(t,u): wr(u,[("a variable is a hidden mystery","just a labelled box"),("memorise many types","four basic types cover most")],6175)
def b46(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. What is a variable?","2. Name the four basic types","3. What is \"5\" + \"5\" ?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,6180+i,s,36,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b47(t,u):
    for i,s in enumerate(["1. a named box that stores a value","2. integer, float, string, boolean","3. \"55\"  (text is joined, not added)"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,6185+i,s,32,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"how many did you get right?",u,0.88,'b',42,ORANGE)
def b48(t,u):
    if u<0.5: checklist(u/0.5,["a variable = a named box in memory","assign with =, change any time","four types: int, float, string, boolean","convert types when needed"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: operators and conditions",v,0.55,'b',40,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,49)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,13,"Variables"); _h(14,17,"Naming"); _h(18,24,"Data types"); _h(25,30,"Text and numbers"); _h(31,34,"Nothing and converting"); _h(35,38,"Python and Go"); _h(39,39,"A puzzle"); _h(40,43,"Mistakes and habits"); _h(44,45,"Big picture")
