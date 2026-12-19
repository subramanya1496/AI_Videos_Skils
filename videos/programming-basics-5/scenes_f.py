from scenes_l import *
def b01(t,u):
    text(640,110,"Reuse",'b',110,ORANGE,P(t,0.2,1.6))
    for i,s in enumerate(["press a button","get the result","use it again"]): chip(60+i*400,250,400+i*400,350,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.15+i*0.2,9000+i,s,36,'b')
    T(640,470,"functions package code once, so you can reuse it",u,0.75,'b',38,INK); T(640,545,"like a calculator button",u,0.88,'h',36,GRAY)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types","Conditions","Loops","Functions\n(here)","Collections","Bugs +\ndebugging","Problem\nsolving","Go\nlanguage"]
    cols=[GREEN_P,GREEN_P,GREEN_P,GREEN_P,ORANGE_P,BLUE_P,GREEN_P,YEL_P,ORANGE_P]
    for i,s in enumerate(items): box(8+i*140,230,140+i*140,370,cols[i],P(u,0.04+i*0.07,0.12+i*0.07),9010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,470,"video 5: functions",u,0.75,'b',44,ORANGE); T(640,540,"then collections, bugs and more",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. what a function is, and why","2. parameters: inputs","3. return values: outputs","4. scope and built in functions","5. Python vs Go, mistakes, a quiz"],150,130,85,0.05,0.14,BLUE_P,30)
def b04(t,u):
    code(t,u,[("print(\"Hello, welcome to Shop A\")",G),("...",GREY_T),("print(\"Hello, welcome to Shop A\")",G),("...",GREY_T),("print(\"Hello, welcome to Shop A\")",G)],(30,130,760,400),0.06,0.12)
    chip(820,150,1240,250,RED_P,u,0.6,9020,"same lines, ten places",28,'b'); chip(820,290,1240,390,YEL_P,u,0.72,9021,"name changes: fix ten",28,'b'); T(640,520,"you will probably miss one",u,0.88,'b',42,ORANGE)
def b05(t,u):
    box(440,125,840,225,GREEN_P,P(u,0.05,0.2),9030,"function",56,'b',P(u,0.12,0.25),r=14)
    chip(60,300,620,400,BLUE_P,u,0.35,9031,"a named block of code",34,'b'); chip(660,300,1220,400,YEL_P,u,0.5,9032,"does one job",36,'b')
    T(640,520,"write it once, use the name anywhere",u,0.7,'b',40,INK); T(640,590,"a small machine, or a recipe",u,0.86,'h',34,GRAY)
def b06(t,u):
    for i,(s,fc,x) in enumerate([("name:\npancakes",BLUE_P,60),("ingredients\nin",GREEN_P,370),("steps",YEL_P,680),("result\nout",PURPLE_P,990)]): box(x,170,x+230,310,fc,P(u,0.05+i*0.15,0.2+i*0.15),9040+i,s,28,'b',P(u,0.1+i*0.15,0.25+i*0.15),r=14)
    for i in range(3): arrow((x:=300+i*310,240),(x+65,240),P(u,0.2+i*0.15,0.3+i*0.15),GRAY,5,9045+i)
    T(640,450,"you do not rewrite the recipe each morning",u,0.75,'b',38,INK); T(640,530,"you say: make pancakes",u,0.88,'h',36,GRAY)
def b07(t,u):
    code(t,u,[("def greet():",G),("    print(\"Hello\")",G)],(40,130,660,300),0.06,0.2)
    for i,(s,fc,y) in enumerate([("def: define a function",BLUE_P,140),("greet: its name",GREEN_P,225),("( ) and a colon",YEL_P,310),("pushed in: the body",PURPLE_P,395)]): chip(720,y,1240,y+68,fc,u,0.4+i*0.14,9050+i,s,28,'b')
    T(640,540,"this only saves the recipe",u,0.9,'b',36,ORANGE)
def b08(t,u):
    code(t,u,[("def greet():",G),("    print(\"Hello\")",G),("",W_),("greet()",G),("greet()",G),("greet()",G)],(40,130,620,420),0.06,0.12)
    chip(680,150,1240,250,YEL_P,u,0.5,9054,"call = name + brackets",32,'b')
    for i in range(3): chip(680,290+i*70,1240,350+i*70,GREEN_P,u,0.62+i*0.08,9055+i,"Hello",30,'m')
    T(640,570,"call it 3 times, it runs 3 times",u,0.9,'h',34,GRAY)
def b09(t,u):
    code(t,u,[("def greet():",G),("    print(\"Hello, Shop B\")   # edited once",G)],(30,130,780,300),0.06,0.2)
    chip(840,150,1240,250,GREEN_P,u,0.5,9058,"every call is fixed",30,'b')
    chip(80,400,1200,500,YEL_P,u,0.7,9059,"DRY: don't repeat yourself",44,'b'); T(640,590,"write once, use many times",u,0.88,'h',36,GRAY)
def b10(t,u):
    code(t,u,[("def greet(name):",G),("    print(\"Hello\", name)",G)],(40,130,660,300),0.06,0.2)
    chip(720,150,1240,250,BLUE_P,u,0.45,9060,"name = a parameter",32,'b'); chip(720,290,1240,390,YEL_P,u,0.6,9061,"a blank in a form",32,'b')
    T(640,520,"an input the function needs",u,0.8,'b',40,ORANGE)
def b11(t,u):
    code(t,u,[("greet(\"Asha\")    # Hello Asha",G),("greet(\"Ravi\")    # Hello Ravi",G)],(40,130,700,300),0.06,0.2)
    chip(760,150,1240,250,GREEN_P,u,0.45,9062,"\"Asha\" = an argument",30,'b')
    chip(60,400,600,500,BLUE_P,u,0.6,9063,"parameter: the blank",34,'b'); chip(680,400,1220,500,GREEN_P,u,0.75,9064,"argument: the value",34,'b')
def b12(t,u):
    code(t,u,[("def add(a, b):",G),("    return a + b",G),("",W_),("add(3, 4)     # a=3, b=4",G)],(40,130,700,380),0.06,0.15)
    vb(780,170,"a","3",BLUE_P,u,0.5,9065,200,120,52); vb(1010,170,"b","4",GREEN_P,u,0.6,9066,200,120,52); T(900,400,"order matters",u,0.85,'b',36,ORANGE)
def b13(t,u):
    code(t,u,[("def add(a, b):",G),("    return a + b",G)],(40,130,640,300),0.06,0.2)
    box(700,160,940,260,BLUE_P,P(u,0.4,0.55),9070,"add",40,'b',P(u,0.45,0.6),r=14); arrow((680,210),(700,210),P(u,0.4,0.5),GRAY,4,9071); arrow((950,210),(1050,210),P(u,0.55,0.7),GREEN,6,9072); box(1060,160,1240,260,GREEN_P,P(u,0.6,0.75),9073,"7",56,'b',P(u,0.65,0.8),r=14)
    T(640,420,"return hands the result back",u,0.75,'b',40,INK); T(640,500,"like a vending machine giving a snack",u,0.88,'h',34,GRAY)
def b14(t,u):
    code(t,u,[("total = add(3, 4)",G),("print(total)        # 7",G),("print(total + 10)   # 17",G)],(40,130,700,350),0.06,0.18)
    vb(800,170,"total","7",GREEN_P,u,0.6,9074,260,130,56); T(640,480,"a returned value is a normal value",u,0.8,'b',40,ORANGE); T(640,550,"store it, add to it, compare it",u,0.9,'h',34,GRAY)
def b15(t,u):
    chip(60,140,600,230,BLUE_P,u,0.05,9075,"print",56,'m'); chip(680,140,1220,230,GREEN_P,u,0.25,9076,"return",56,'m')
    chip(60,290,600,390,WHITE,u,0.4,9077,"shows text on screen",32,'h'); chip(680,290,1220,390,WHITE,u,0.5,9078,"gives a value back",32,'h')
    chip(60,440,600,530,WHITE,u,0.6,9079,"for humans",34,'b'); chip(680,440,1220,530,WHITE,u,0.7,9080,"for the program, later",32,'b'); T(640,600,"need the answer? use return",u,0.9,'b',36,ORANGE)
def b16(t,u):
    code(t,u,[("def is_even(n):",G),("    if n % 2 == 0:",G),("        return True",G),("    return False",G),("    print(\"never runs\")",RED_T)],(30,130,640,420),0.06,0.12)
    chip(700,170,1240,270,GREEN_P,u,0.6,9081,"return ends the function",30,'b'); chip(700,310,1240,410,YEL_P,u,0.75,9082,"lines after it never run",28,'b')
def b17(t,u):
    for i,(s,k,fc,x) in enumerate([("input","parameters",BLUE_P,60),("process","steps inside",YEL_P,470),("output","return value",GREEN_P,880)]):
        box(x,170,x+340,320,fc,P(u,0.05+i*0.2,0.2+i*0.2),9090+i,s,48,'b',P(u,0.1+i*0.2,0.25+i*0.2),r=14); T(x+170,370,k,u,0.2+i*0.2,'h',32,INK)
        if i<2: arrow((x+345,245),(x+405,245),P(u,0.2+i*0.2,0.3+i*0.2),GRAY,5,9093+i)
    T(640,520,"input, process, output",u,0.85,'b',46,ORANGE)
def b18(t,u):
    code(t,u,[("def with_tax(price):",G),("    return price * 1.18",G),("",W_),("with_tax(100)    # 118",G)],(40,130,700,380),0.06,0.15)
    chip(760,160,1240,260,GREEN_P,u,0.55,9095,"one formula, all prices",28,'b'); vb(820,330,"result","118",YEL_P,u,0.75,9096,280,110,50)
def b19(t,u):
    code(t,u,[("def is_even(n):",G),("    return n % 2 == 0",G),("",W_),("is_even(4)    # True",G),("is_even(7)    # False",G)],(40,130,700,400),0.06,0.14)
    chip(760,170,1240,270,GREEN_P,u,0.6,9097,"a clear name reads like English",24,'b')
def b20(t,u):
    code(t,u,[("def greet(name, greeting=\"Hello\"):",G),("    print(greeting, name)",G),("",W_),("greet(\"Asha\")              # Hello Asha",G),("greet(\"Asha\", \"Namaste\")   # Namaste Asha",G)],(20,130,860,430),0.06,0.12)
    chip(900,170,1250,270,YEL_P,u,0.6,9098,"default value",30,'b')
def b21(t,u):
    for i,(a,b,fc) in enumerate([("reuse","write once",BLUE_P),("clarity","a name explains",GREEN_P),("testing","check one piece",PURPLE_P),("teamwork","split the work",YEL_P)]):
        x=40+(i%2)*620; y=150+(i//2)*170; chip(x,y,x+560,y+130,fc,u,0.06+i*0.18,9100+i,a+": "+b,32,'b')
    T(640,540,"why programmers love functions",u,0.85,'b',40,ORANGE)
def b22(t,u):
    box(440,125,840,205,YEL_P,P(u,0.04,0.15),9104,"make a pizza",40,'b',P(u,0.08,0.18),r=14)
    for i,s in enumerate(["make_dough()","add_sauce()","add_cheese()","bake()"]): box(60+i*300,290,330+i*300,390,[BLUE_P,GREEN_P,PURPLE_P,ORANGE_P][i],P(u,0.25+i*0.15,0.4+i*0.15),9105+i,s,28,'m',P(u,0.3+i*0.15,0.45+i*0.15),r=12)
    for i in range(4): arrow((640,215),(195+i*300,285),P(u,0.2+i*0.15,0.3+i*0.15),GRAY,3,9110+i)
    T(640,500,"a big program becomes a short list of clear steps",u,0.88,'b',34,ORANGE)
def b23(t,u):
    box(120,140,820,480,BLUE_P,P(u,0.05,0.3),9115,None,r=20); text(470,175,"inside the function",'b',34,INK,P(u,0.15,0.3)); vb(250,290,"note","10",YEL_P,u,0.35,9116,240,130,52)
    chip(880,200,1240,300,RED_P,u,0.55,9117,"outside: can't see it",28,'b'); T(1060,360,"local = private room",u,0.7,'h',30,INK)
    T(640,560,"when the function ends, the note is thrown away",u,0.88,'b',34,ORANGE)
def b24(t,u):
    code(t,u,[("def make_total():",G),("    total = 10",G),("",W_),("make_total()",G),("print(total)",G)],(40,130,640,400),0.06,0.12)
    chip(40,450,1240,540,RED_P,u,0.7,9118,"NameError: name 'total' is not defined",32,'m'); chip(700,170,1240,270,YEL_P,u,0.55,9119,"total was local",32,'b')
def b25(t,u):
    chip(60,150,600,250,BLUE_P,u,0.05,9120,"function A: x = 1",36,'m'); chip(680,150,1220,250,GREEN_P,u,0.2,9121,"function B: x = 2",36,'m')
    chip(160,330,1120,420,YEL_P,u,0.45,9122,"same name, no clash: private rooms",36,'b'); chip(160,470,1120,560,WHITE,u,0.65,9123,"one function can't change another's data",32,'b')
def b26(t,u):
    for i,(s,fc,x) in enumerate([("parameters\nin",BLUE_P,80),("function",YEL_P,490),("return\nout",GREEN_P,900)]): box(x,170,x+300,330,fc,P(u,0.05+i*0.18,0.2+i*0.18),9124+i,s,36,'b',P(u,0.1+i*0.18,0.25+i*0.18),r=14)
    arrow((385,250),(485,250),P(u,0.2,0.3),GRAY,6,9128); arrow((795,250),(895,250),P(u,0.4,0.5),GRAY,6,9129)
    T(640,470,"pass in what you need, return what you make",u,0.75,'b',38,INK); T(640,545,"avoid reaching for outside variables",u,0.9,'h',34,GRAY)
def b27(t,u):
    for i,(a,b,fc) in enumerate([("print()","shows output",BLUE_P),("len()","counts items",GREEN_P),("max()","the biggest",YEL_P),("min()","the smallest",PURPLE_P),("round()","rounds a number",ORANGE_P)]):
        y=130+i*88; chip(60,y,400,y+74,fc,u,0.05+i*0.13,9130+i,a,36,'m'); chip(420,y,1220,y+74,WHITE,u,0.1+i*0.13,9135+i,b,32,'h')
    T(640,600,"someone else wrote them, you just call them",u,0.9,'b',34,ORANGE)
def b28(t,u):
    cw(u,[("len(\"hello\")        ->  5",BLUE_P),("max(3, 9, 4)       ->  9",GREEN_P),("round(3.6)         ->  4",YEL_P)],9140,60,150,1160,100,20,0.06,0.2,40)
    T(640,520,"check what exists before you build your own",u,0.85,'b',38,ORANGE)
def b29(t,u):
    code(t,u,[("def pizza():",G),("    make_dough()",G),("    add_sauce()",G),("    bake()",G)],(40,130,600,350),0.06,0.15)
    for i,s in enumerate(["bigger","small","small"]): box(680+i*0,150+i*0,680,150,WHITE,0,9150+i,None) if False else None
    box(660,140,1240,240,BLUE_P,P(u,0.45,0.6),9145,"pizza() calls the others",32,'b',P(u,0.5,0.65),r=12); box(720,290,1180,370,GREEN_P,P(u,0.6,0.75),9146,"make_dough()",32,'m',P(u,0.65,0.8),r=12); box(780,420,1120,500,YEL_P,P(u,0.72,0.85),9147,"add_sauce()",32,'m',P(u,0.75,0.9),r=12)
    T(340,520,"boxes inside boxes",u,0.9,'h',34,GRAY)
def b30(t,u):
    for i,(s,fc) in enumerate([("1. pizza() starts, pauses at make_dough()",BLUE_P),("2. make_dough() runs, then returns",GREEN_P),("3. pizza() continues where it stopped",YEL_P)]): chip(60,140+i*115,1220,230+i*115,fc,u,0.08+i*0.22,9155+i,s,34,'b')
    T(640,540,"like asking a colleague, and waiting for the answer",u,0.85,'h',36,GRAY)
def b31(t,u):
    code(t,u,[("def add(a, b):",G),("    result = a + b",G),("    return result",G)],(40,130,640,330),0.06,0.18)
    for i,(s,fc,y) in enumerate([("def + name",BLUE_P,140),("( parameters ) :",GREEN_P,220),("pushed in body",YEL_P,300),("return the answer",PURPLE_P,380)]): chip(700,y,1240,y+66,fc,u,0.4+i*0.14,9158+i,s,28,'b')
    T(640,520,"4 spaces, just like if and loops",u,0.9,'h',34,GRAY)
def b32(t,u):
    code(t,u,[("// Go",GREY_T),("func add(a int, b int) int {",G),("    return a + b",G),("}",G)],(30,130,740,360),0.06,0.15)
    for i,(s,fc,y) in enumerate([("func, not def",BLUE_P,140),("types after names",GREEN_P,225),("return type: int",YEL_P,310)]): chip(800,y,1250,y+70,fc,u,0.45+i*0.14,9162+i,s,28,'b')
    T(640,500,"Go is strict: every input and output has a type",u,0.88,'b',34,ORANGE)
def b33(t,u):
    code(t,u,[("// Go",GREY_T),("result, err := divide(10, 2)",G),("if err != nil {",G),("    // handle the problem",G),("}",G)],(30,130,740,400),0.06,0.13)
    chip(800,160,1250,260,GREEN_P,u,0.6,9165,"returns two values",32,'b'); chip(800,300,1250,400,YEL_P,u,0.75,9166,"result + error",34,'b'); T(640,500,"this is how Go reports problems",u,0.9,'h',34,GRAY)
def b34(t,u):
    hd=["","Python","Go"]; xs=[(40,300),(320,780),(800,1250)]
    for k,h in enumerate(hd):
        if h: chip(xs[k][0],125,xs[k][1],185,ORANGE_P,u,0.03,9170+k,h,34,'b')
    rows=[("keyword","def","func"),("types","not needed","required"),("block","colon + indent","{ braces }"),("return","usually one","can be many"),("call","add(3, 4)","add(3, 4)")]
    for i,r in enumerate(rows):
        y=205+i*76
        for k in range(3): chip(xs[k][0],y,xs[k][1],y+62,[YEL_P,BLUE_P,GREEN_P][k],u,0.1+i*0.14+k*0.02,9175+i*3+k,r[k],28 if k else 30,'b' if k==0 else 'm')
    T(640,606,"same idea, different spelling",u,0.92,'b',34,ORANGE)
def b35(t,u):
    code(t,u,[("def area(width, height):",G),("    return width * height",G),("",W_),("area(5, 4)     # 20",G)],(40,130,720,380),0.06,0.15)
    chip(780,160,1240,260,BLUE_P,u,0.55,9190,"maps, games, design tools",28,'b'); vb(840,360,"area","20",GREEN_P,u,0.75,9191,280,110,50)
def b36(t,u):
    code(t,u,[("def is_strong(password):",G),("    return len(password) >= 8",G),("",W_),("is_strong(\"abc\")        # False",G),("is_strong(\"stacks2026\")  # True",G)],(30,130,800,400),0.06,0.13)
    chip(850,170,1250,290,GREEN_P,u,0.65,9192,"every sign up form",28,'b')
def b37(t,u):
    code(t,u,[("def final_price(price, percent):",G),("    discount = price * percent / 100",G),("    return price - discount",G),("",W_),("final_price(200, 10)    # 180",G)],(20,130,860,400),0.06,0.12)
    chip(900,170,1250,290,YEL_P,u,0.65,9193,"one function, every offer",26,'b')
def b38(t,u):
    code(t,u,[("total = 0",G),("for price in cart:",G),("    total += with_tax(price)",G),("print(total)",G)],(40,130,680,370),0.06,0.15)
    chip(740,150,1240,250,BLUE_P,u,0.5,9194,"loop repeats",34,'b'); chip(740,290,1240,390,GREEN_P,u,0.65,9195,"function calculates",32,'b'); T(640,500,"small tools, combined",u,0.85,'b',40,ORANGE)
def b39(t,u):
    code(t,u,[("greet        # no brackets: nothing runs",RED_T),("greet()      # brackets: runs it",G)],(40,130,900,300),0.06,0.25)
    chip(100,380,1180,470,YEL_P,u,0.6,9196,"without brackets it only points to the function",32,'b'); T(640,560,"always write the brackets",u,0.88,'b',40,ORANGE)
def b40(t,u):
    code(t,u,[("def add(a, b):",G),("    a + b          # forgot return",RED_T),("",W_),("print(add(3, 4))",G),("None",W_)],(40,130,720,420),0.06,0.13)
    chip(780,170,1240,270,RED_P,u,0.6,9197,"None = nothing came back",30,'b'); chip(780,310,1240,410,GREEN_P,u,0.75,9198,"check your return",34,'b')
def b41(t,u): errc(u,"add(3)","TypeError: missing 1 required positional argument","count the parameters, match your call",GREEN_P,9200)
def b42(t,u):
    cw(u,[("NameError: local variable used outside",RED_P),("fix: return it, store it outside",GREEN_P),("quiet mistake: one function, many jobs",YEL_P)],9204,60,150,1160,100,20,0.06,0.22,34,'b'); T(640,520,"split big functions into small ones",u,0.85,'b',38,ORANGE)
def b43(t,u): checklist(u,["one job per function","verb names: calculate_total, is_even","keep them short","parameters, not outside variables","test with a small call right away"],130,130,85,0.05,0.14,GREEN_P,28)
def b44(t,u):
    wr(u,[("f(x, y)","calculate_tax(price, rate)")],9210); T(640,330,"a good name saves a comment",u,0.55,'b',44,ORANGE); T(640,420,"code is read more than it is written",u,0.75,'h',36,GRAY); T(640,500,"name for the reader, including future you",u,0.9,'b',34,INK)
def b45(t,u):
    for i,(a,b,fc) in enumerate([("button click","calls a function",BLUE_P),("web request","calls a function",GREEN_P),("phone camera","calls hundreds",PURPLE_P),("a program","functions calling functions",YEL_P)]):
        x=40+(i%2)*620; y=150+(i//2)*170; chip(x,y,x+560,y+130,fc,u,0.06+i*0.18,9215+i,a+": "+b,26,'b')
    T(640,540,"a short main function starts it all",u,0.85,'b',38,ORANGE)
def b46(t,u):
    for i,(s,fc) in enumerate([("send email",BLUE_P),("draw charts",GREEN_P),("talk to a database",PURPLE_P)]): chip(60+i*400,150,380+i*400,250,fc,u,0.1+i*0.15,9220+i,s,30,'b')
    chip(160,330,1120,430,YEL_P,u,0.6,9223,"shared as libraries of functions",36,'b'); T(640,540,"programmers stand on each other's shoulders",u,0.85,'b',36,ORANGE)
def b47(t,u): checklist(u,["define once: def or func","parameters bring data in","do the work inside","return the answer","call it again and again"],150,130,85,0.05,0.14,BLUE_P,30)
def b48(t,u):
    code(t,u,[("def to_fahrenheit(c):",G),("    return c * 9 / 5 + 32",G),("",W_),("to_fahrenheit(0)     # 32",G),("to_fahrenheit(100)   # 212",G)],(40,130,720,400),0.06,0.13)
    chip(780,170,1240,270,GREEN_P,u,0.6,9224,"try it yourself",36,'b'); T(1010,360,"also 37",u,0.8,'h',32,GRAY)
def b49(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. parameter vs argument?","2. what does return do?","3. a variable made inside a function?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,9230+i,s,34,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b50(t,u):
    for i,s in enumerate(["1. blank vs real value","2. hands a value back, ends it","3. usable only inside it"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,9235+i,s,34,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"now your code is reusable",u,0.88,'b',42,ORANGE)
def b51(t,u):
    if u<0.5: checklist(u/0.5,["a function: named, reusable code","parameters in, return out","variables inside stay local","Go: func, with types"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: collections",v,0.55,'b',44,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,52)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,9,"What is a function"); _h(10,12,"Parameters"); _h(13,20,"Return values"); _h(21,22,"Why functions"); _h(23,26,"Scope"); _h(27,30,"Built in and nested"); _h(31,34,"Python and Go"); _h(35,38,"Real examples"); _h(39,44,"Mistakes and habits")
