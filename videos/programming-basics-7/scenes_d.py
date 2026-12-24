from scenes_c import *
RT=RED_T
def b01(t,u):
    text(640,110,"Bugs happen",'b',100,ORANGE,P(t,0.2,1.6)); bugic(640,330,P(u,0.2,0.5),1.6)
    chip(160,470,1120,560,YEL_P,u,0.6,11001,"every programmer writes bugs",44,'b'); T(640,595,"it is the normal job",u,0.85,'h',34,GRAY)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types","Conditions","Loops","Functions","Collections","Bugs +\ndebugging\n(here)","Problem\nsolving","Go\nlanguage"]
    cols=[GREEN_P]*6+[ORANGE_P,BLUE_P,YEL_P]
    for i,s in enumerate(items): box(8+i*140,210,140+i*140,390,cols[i] if i<8 else ORANGE_P if False else (YEL_P if i==8 else cols[i]),P(u,0.04+i*0.07,0.12+i*0.07),11010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,480,"video 7: errors and debugging",u,0.75,'b',44,ORANGE); T(640,550,"then problem solving, then Go",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. what a bug is","2. three kinds of errors","3. how to read an error message","4. print debugging and a step by step method","5. common errors, Go errors, a quiz"],110,130,85,0.05,0.14,BLUE_P,28)
def b04(t,u):
    bugic(240,330,P(u,0.1,0.4),1.5)
    chip(480,160,1240,260,BLUE_P,u,0.4,11020,"bug = a mistake in a program",34,'b'); chip(480,300,1240,400,GREEN_P,u,0.55,11021,"debugging = finding + fixing it",32,'b'); chip(480,440,1240,540,YEL_P,u,0.7,11022,"first bug: a real moth!",34,'b')
def b05(t,u):
    chip(60,140,600,240,YEL_P,u,0.06,11030,"what you meant",36,'b'); chip(680,140,1220,240,RED_P,u,0.22,11031,"what you wrote",36,'b')
    chip(160,330,1120,430,WHITE,u,0.45,11032,"the computer follows your words exactly",36,'b'); chip(160,480,1120,570,GREEN_P,u,0.7,11033,"missing bracket, wrong number, forgotten case",30,'b')
def b06(t,u):
    for i,(a,b,fc) in enumerate([("syntax","breaks the rules",BLUE_P),("runtime","crashes while running",YEL_P),("logic","wrong answer",PURPLE_P)]):
        x=40+i*410; chip(x,160,x+370,300,fc,u,0.08+i*0.2,11040+i,a,56,'b'); chip(x,330,x+370,430,WHITE,u,0.14+i*0.2,11044+i,b,28,'h')
    T(640,540,"three kinds, three different clues",u,0.85,'b',40,ORANGE)
def b07(t,u):
    chip(60,140,600,230,BLUE_P,u,0.05,11050,"syntax error",40,'b'); chip(680,140,1220,230,WHITE,u,0.15,11051,"grammar mistake",34,'h')
    cw(u,[("missing colon",YEL_P),("missing bracket",GREEN_P),("missing quote",PURPLE_P)],11052,200,290,880,80,16,0.3,0.15,34)
    T(640,600,"program will not start: easiest to fix",u,0.85,'b',36,ORANGE)
def b08(t,u): code(t,u,[("print(\"hello\"",RT),("SyntaxError: '(' was never closed",RT),("print(\"hello\")",G)],(60,130,860,340),0.06,0.2); chip(900,160,1240,260,YEL_P,u,0.55,11060,"check this line",30,'b'); chip(900,300,1240,400,GREEN_P,u,0.7,11061,"and the line above",30,'b')
def b09(t,u):
    chip(60,140,600,230,YEL_P,u,0.05,11070,"runtime error",40,'b'); chip(680,140,1220,230,WHITE,u,0.15,11071,"crash while running",32,'h')
    cw(u,[("divide by zero",RED_P),("list item that is not there",BLUE_P),("variable never created",GREEN_P)],11072,160,290,960,80,16,0.3,0.15,32); T(640,600,"the program stops with a message",u,0.85,'b',36,ORANGE)
def b10(t,u): errc(u,"print(10 / 0)","ZeroDivisionError: division by zero","valid code, crashed only when it ran",YEL_P,11080)
def b11(t,u):
    chip(60,140,600,230,PURPLE_P,u,0.05,11090,"logic error",40,'b'); chip(680,140,1220,230,WHITE,u,0.15,11091,"wrong answer, no crash",30,'h')
    chip(160,300,1120,390,WHITE,u,0.35,11092,"you wanted the average, forgot to divide",32,'b'); chip(160,430,1120,520,RED_P,u,0.6,11093,"the computer cannot warn you",36,'b'); T(640,600,"it does not know what you wanted",u,0.85,'h',34,GRAY)
def b12(t,u):
    code(t,u,[("print(10 + 20 / 2)    # 20.0",RT),("print((10 + 20) / 2)  # 15.0",G)],(40,130,780,290),0.06,0.2)
    chip(840,150,1240,250,RED_P,u,0.5,11100,"division goes first",32,'b'); chip(840,290,1240,390,GREEN_P,u,0.65,11101,"brackets fix it",34,'b'); T(640,480,"no error, just a wrong answer",u,0.85,'b',40,ORANGE)
def b13(t,u):
    for i,(a,b,fc) in enumerate([("syntax","stops before it starts",BLUE_P),("runtime","stops while it runs",YEL_P),("logic","never stops, wrong result",PURPLE_P)]):
        y=140+i*130; chip(60,y,400,y+100,fc,u,0.06+i*0.2,11110+i,a,44,'b'); chip(440,y,1240,y+100,WHITE,u,0.12+i*0.2,11114+i,b,34,'b')
    T(640,570,"less message = more detective work",u,0.88,'b',38,ORANGE)
def b14(t,u):
    wr(u,[("panic and close it","read it slowly"),("ignore the message","it is a clue")],11120); T(640,480,"bottom line first",u,0.75,'b',46,ORANGE); T(640,560,"what went wrong, and where",u,0.88,'h',36,GRAY)
def b15(t,u):
    code(t,u,[("Traceback (most recent call last):",GREY_T),("  File \"app.py\", line 7, in <module>",GREEN_T),("    print(total)",GREEN_T),("NameError: name 'total' is not defined",RT)],(40,130,860,400),0.06,0.15)
    chip(900,150,1240,250,BLUE_P,u,0.7,11130,"steps taken",30,'b'); chip(900,300,1240,400,RED_P,u,0.8,11131,"last line = the error",26,'b')
def b16(t,u):
    for i,(a,b,fc) in enumerate([("line 7","WHERE it happened",BLUE_P),("NameError","WHAT kind of error",YEL_P),("'total' not defined","WHY",GREEN_P)]):
        y=140+i*130; chip(60,y,560,y+100,fc,u,0.06+i*0.2,11140+i,a,32,'m'); chip(600,y,1240,y+100,WHITE,u,0.12+i*0.2,11144+i,b,34,'b')
    T(640,570,"three facts are usually enough",u,0.88,'b',40,ORANGE)
def b17(t,u): errc(u,"print(totl)","NameError: name 'totl' is not defined","a typo, or used before created",GREEN_P,11150)
def b18(t,u): errc(u,"\"5\" + 3","TypeError: can only concatenate str","convert: int(\"5\") + 3",GREEN_P,11160)
def b19(t,u):
    chip(60,140,600,230,RED_P,u,0.05,11170,"IndexError",44,'m'); chip(680,140,1220,230,RED_P,u,0.2,11171,"KeyError",44,'m')
    chip(60,290,600,400,WHITE,u,0.4,11172,"list index out of range\nlast index = length - 1",28,'b'); chip(680,290,1220,400,WHITE,u,0.5,11173,"missing dictionary key\ncheck with in, or get",28,'b'); T(640,520,"the two collection errors",u,0.85,'h',36,GRAY)
def b20(t,u): errc(u,"int(\"hello\")","ValueError: invalid literal for int()","right type, wrong value: check input",GREEN_P,11180)
def b21(t,u):
    code(t,u,[("if age > 18:",G),("print(\"adult\")",RT),("IndentationError: expected an indented block",RT)],(40,130,800,330),0.06,0.18)
    chip(850,150,1240,250,YEL_P,u,0.55,11190,"spaces group code",30,'b'); chip(850,290,1240,390,GREEN_P,u,0.7,11191,"no tabs + spaces mix",28,'b')
def b22(t,u):
    code(t,u,[("def add(a, b):",G),("    a + b          # no return!",RT),("x = add(1, 2)       # x is None",G)],(40,130,800,320),0.06,0.18)
    chip(850,150,1240,250,RED_P,u,0.55,11200,"AttributeError on None",26,'b'); chip(850,290,1240,390,GREEN_P,u,0.7,11201,"check what you return",28,'b')
def b23(t,u):
    chip(60,140,1220,230,WHITE,u,0.05,11210,"copy the error message, then search it",36,'b'); chip(60,280,600,380,BLUE_P,u,0.3,11211,"thousands saw it before",30,'b'); chip(680,280,1220,380,GREEN_P,u,0.45,11212,"drop your own names",30,'b'); chip(160,440,1120,530,YEL_P,u,0.7,11213,"reading answers is a real skill",36,'b')
def b24(t,u):
    code(t,u,[("print(\"total is\", total)",G),("total is 0",W_)],(40,130,700,290),0.06,0.2)
    chip(760,150,1240,250,BLUE_P,u,0.5,11220,"print the value",34,'b'); chip(760,290,1240,390,GREEN_P,u,0.65,11221,"add a label",34,'b'); T(640,480,"see what it really is",u,0.85,'b',44,ORANGE)
def b25(t,u):
    code(t,u,[("def add_tax(price, rate):",G),("    print(\"price\", price)",G),("    print(\"rate\", rate)",G),("    return price * rate",G),("price 100",W_),("rate 0",W_)],(30,125,760,430),0.06,0.1)
    chip(820,170,1250,270,RED_P,u,0.75,11230,"rate is 0: found it!",30,'b'); chip(820,310,1250,410,GREEN_P,u,0.85,11231,"never passed in",30,'b')
def b26(t,u):
    for i,(a,fc) in enumerate([("before and after the suspect line",BLUE_P),("inside loops: watch values change",GREEN_P),("at the start of functions: the inputs",YEL_P)]): chip(100,140+i*115,1180,230+i*115,fc,u,0.06+i*0.22,11240+i,a,34,'b')
    T(640,520,"follow the data",u,0.8,'b',46,ORANGE); T(640,590,"find the first place it goes wrong",u,0.9,'h',34,GRAY)
def b27(t,u): wr(u,[("debug prints left behind","remove them when done"),("prints show private data","real apps use logging")],11250)
def b28(t,u): flow(u,["1 reproduce","2 read error","3 find the spot","4 one change","5 test again"],y0=220,h=130,sz=24,st=0.14,gap=40); T(640,470,"calm steps beat panic",u,0.85,'b',46,ORANGE)
def b29(t,u):
    chip(60,140,1220,230,BLUE_P,u,0.05,11260,"step 1: make it happen every time",38,'b'); chip(60,280,600,380,WHITE,u,0.3,11261,"find the exact input",30,'b'); chip(680,280,1220,380,WHITE,u,0.45,11262,"write down the steps",30,'b'); chip(160,450,1120,540,YEL_P,u,0.7,11263,"cannot repeat it = cannot know it is fixed",30,'b')
def b30(t,u):
    nrow(u,["code","code","code","code"],160,200,240,120,[BLUE_P,GREEN_P,YEL_P,PURPLE_P],0.05,0.1,11270,32)
    chip(160,380,600,470,RED_P,u,0.5,11275,"comment out half",30,'b'); chip(680,380,1120,470,GREEN_P,u,0.62,11276,"bug still there?",30,'b'); T(640,570,"each test halves the search",u,0.85,'b',40,ORANGE)
def b31(t,u): wr(u,[("change five things at once","one change, then test"),("works, but why?","you know what fixed it")],11280)
def b32(t,u):
    chip(60,150,500,310,YEL_P,u,0.06,11290,"rubber duck",44,'b'); arrow((505,230),(630,230),P(u,0.2,0.3),GRAY,4,11291); chip(640,150,1220,310,BLUE_P,u,0.3,11292,"explain your code\nline by line, out loud",32,'b')
    chip(160,400,1120,500,GREEN_P,u,0.65,11293,"you hear the wrong line yourself",38,'b')
def b33(t,u):
    chip(60,150,600,260,RED_P,u,0.06,11300,"stuck for an hour",38,'b'); arrow((605,205),(680,205),P(u,0.2,0.3),GRAY,4,11301); chip(690,150,1230,260,GREEN_P,u,0.3,11302,"walk, water, rest",38,'b'); chip(160,360,1120,460,YEL_P,u,0.6,11303,"found in 5 minutes after a break",38,'b')
def b34(t,u):
    chip(60,140,1220,230,BLUE_P,u,0.05,11310,"a debugger: pause the program, look inside",36,'b'); chip(60,280,600,380,GREEN_P,u,0.3,11311,"see every variable",32,'b'); chip(680,280,1220,380,YEL_P,u,0.42,11312,"step one line at a time",32,'b'); chip(160,440,1120,530,WHITE,u,0.65,11313,"built into editors like VS Code",34,'b')
def b35(t,u):
    code(t,u,[("1  total = 0",G),("2  for p in prices:",G),("3      total += p      <- breakpoint",ORANGE if False else GREEN_T),("4  print(total)",G)],(40,130,760,360),0.06,0.15)
    chip(820,150,1240,250,RED_P,u,0.55,11320,"stop sign on a line",30,'b'); chip(820,290,1240,390,GREEN_P,u,0.7,11321,"like pausing a movie",30,'b')
def b36(t,u):
    chip(60,140,600,240,BLUE_P,u,0.05,11330,"catch bugs early",40,'b'); chip(680,140,1220,240,GREEN_P,u,0.2,11331,"testing",48,'b'); chip(160,320,1120,420,WHITE,u,0.45,11332,"a test = code that checks your code",36,'b'); chip(160,470,1120,560,YEL_P,u,0.7,11333,"known input, expected answer",36,'b')
def b37(t,u):
    code(t,u,[("def add(a, b):",G),("    return a + b",G),("",W_),("assert add(2, 3) == 5",G)],(40,130,700,360),0.06,0.15)
    chip(760,150,1240,250,GREEN_P,u,0.6,11340,"correct: silence",34,'b'); chip(760,290,1240,390,RED_P,u,0.72,11341,"wrong: fails at once",32,'b'); T(640,500,"a safety net",u,0.88,'b',44,ORANGE)
def b38(t,u):
    cw(u,[("empty list",BLUE_P),("zero and negatives",GREEN_P),("very big numbers",YEL_P),("text instead of a number",PURPLE_P)],11350,200,140,880,80,16,0.06,0.15,34); T(640,560,"most bugs hide at the edges",u,0.88,'b',40,ORANGE)
def b39(t,u):
    chip(60,140,600,230,BLUE_P,u,0.05,11360,"try: risky code",36,'m'); chip(680,140,1220,230,GREEN_P,u,0.2,11361,"except: if it fails",36,'m'); chip(160,300,1120,390,WHITE,u,0.4,11362,"instead of crashing, the program survives",34,'b'); chip(160,440,1120,530,YEL_P,u,0.65,11363,"a friendly message beats an ugly crash",34,'b')
def b40(t,u):
    code(t,u,[("try:",G),("    n = int(input())",G),("except ValueError:",G),("    print(\"please enter a number\")",G)],(30,130,760,350),0.06,0.15)
    chip(820,160,1250,260,YEL_P,u,0.6,11370,"catch the specific error",28,'b'); chip(820,300,1250,400,RED_P,u,0.75,11371,"not everything",32,'b')
def b41(t,u):
    code(t,u,[("// Go",GREY_T),("v, err := strconv.Atoi(\"x\")",G),("if err != nil {",G),("    // handle it",G),("}",G)],(20,125,760,400),0.06,0.13)
    chip(820,160,1250,260,BLUE_P,u,0.6,11380,"no try / except",30,'b'); chip(820,300,1250,400,GREEN_P,u,0.75,11381,"error is a 2nd value",30,'b')
def b42(t,u):
    chip(60,140,1220,230,BLUE_P,u,0.05,11390,"Go makes errors explicit",40,'b'); chip(60,280,600,380,YEL_P,u,0.3,11391,"you cannot forget to look",30,'b'); chip(680,280,1220,380,GREEN_P,u,0.45,11392,"if err != nil",36,'m'); T(640,480,"you will see it thousands of times",u,0.8,'h',36,GRAY)
def b43(t,u):
    chip(40,130,640,210,BLUE_P,u,0.04,11400,"Python",44,'b'); chip(660,130,1240,210,GREEN_P,u,0.1,11401,"Go",44,'b')
    for i,(a,b) in enumerate([("raises an error","returns an error"),("try / except","if err != nil"),("crashes if uncaught","you decide")]):
        y=250+i*110; chip(40,y,640,y+88,WHITE,u,0.25+i*0.15,11402+i*2,a,32,'b'); chip(660,y,1240,y+88,WHITE,u,0.3+i*0.15,11403+i*2,b,32,'b')
def b44(t,u):
    code(t,u,[("ValueError: line 42",RT),("age = int(\"\")",G),("if age_text != \"\":",G),("    age = int(age_text)",G)],(30,130,760,360),0.06,0.15)
    chip(820,160,1250,260,BLUE_P,u,0.6,11420,"reproduce + read",32,'b'); chip(820,300,1250,400,GREEN_P,u,0.75,11421,"one fix, test again",30,'b')
def b45(t,u):
    code(t,u,[("percent = 50",RT),("price - price * percent",RT),("percent = 50 / 100",G)],(30,130,740,330),0.06,0.18)
    chip(800,160,1250,260,YEL_P,u,0.55,11430,"no crash, wrong price",28,'b'); chip(800,300,1250,400,GREEN_P,u,0.7,11431,"prints showed 50, not 0.5",26,'b')
def b46(t,u):
    cw(u,[("not reading the message",RED_P),("changing many things at once",YEL_P),("assuming where the bug is",BLUE_P),("blaming the computer",PURPLE_P),("deleting the error unseen",GREEN_P)],11440,140,130,1000,78,12,0.06,0.13,32)
def b47(t,u): checklist(u,["write small pieces, test often","use clear names","read the whole error message","use version control: undo a change","ask for help, after you try"],130,130,85,0.05,0.14,GREEN_P,28)
def b48(t,u):
    text(640,118,"A good question shows:",'b',50,BLUE,P(u,0.04,0.16))
    for i,(s,fc) in enumerate([("the full error message",YEL_P),("your code",BLUE_P),("what you expected",GREEN_P),("what really happened",PURPLE_P)]): chip(240,190+i*95,1040,270+i*95,fc,u,0.15+i*0.17,11450+i,s,34,'b')
    T(640,592,"everyone asks for help",u,0.9,'h',34,GRAY)
def b49(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. which error stops it before it starts?","2. which gives a wrong answer, no crash?","3. which traceback line has the error type?"]): chip(80,190+i*115,1200,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,11460+i,s,30,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b50(t,u):
    for i,s in enumerate(["1. syntax error","2. logic error","3. the last line"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,11470+i,s,36,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"bugs are normal, you have a method",u,0.88,'b',40,ORANGE)
def b51(t,u):
    if u<0.5: checklist(u/0.5,["3 kinds: syntax, runtime, logic","read the message: line, type, why","print to see the values","one change at a time"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: problem solving",v,0.55,'b',44,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,52)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,5,"What is a bug"); _h(6,13,"Three kinds of errors"); _h(14,23,"Reading errors"); _h(24,27,"Print debugging"); _h(28,35,"A method"); _h(36,40,"Tests and try/except"); _h(41,43,"Python and Go"); _h(44,45,"Real examples"); _h(46,48,"Mistakes and habits")
