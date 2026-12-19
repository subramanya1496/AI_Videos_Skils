from scenes_v import *
G=GREEN_T; W_=WHITE
RED_T=(255,120,120)
def cw(u,rows,sd,x0=60,y0=130,w=1160,rh=90,gap=18,a=0.05,st=0.13,size=32,kind='m'):
    for i,(s,fc) in enumerate(rows): chip(x0,y0+i*(rh+gap),x0+w,y0+i*(rh+gap)+rh,fc,u,a+i*st,sd+i,s,size,kind)
def nrow(u,labels,x0,y,wd,h,fc,a,st,sd,size=40):
    for i,s in enumerate(labels): box(x0+i*(wd+14),y,x0+i*(wd+14)+wd,y+h,fc if not isinstance(fc,list) else fc[i%len(fc)],P(u,a+i*st,a+0.1+i*st),sd+i,s,size,'b',P(u,a+0.04+i*st,a+0.14+i*st),r=10)
def b01(t,u):
    text(640,110,"Repeat",'b',110,ORANGE,P(t,0.2,1.6))
    for i,s in enumerate(["brush teeth","wash dishes","next song"]): chip(60+i*400,250,400+i*400,350,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.15+i*0.2,8000+i,s,36,'b')
    T(640,470,"programs repeat work too, and never get bored",u,0.75,'b',40,INK); T(640,545,"loops: repeat steps, a thousand times, in a blink",u,0.88,'h',34,GRAY)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types","Conditions","Loops\n(here)","Functions","Collections","Bugs +\ndebugging","Problem\nsolving","Go\nlanguage"]
    cols=[GREEN_P,GREEN_P,GREEN_P,ORANGE_P,PURPLE_P,BLUE_P,GREEN_P,YEL_P,ORANGE_P]
    for i,s in enumerate(items): box(8+i*140,230,140+i*140,370,cols[i],P(u,0.04+i*0.07,0.12+i*0.07),8010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,470,"video 4: loops",u,0.75,'b',44,ORANGE); T(640,540,"then functions, collections and more",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. why we need loops","2. the for loop and the while loop","3. infinite loops, break and continue","4. nested loops, and loops in Go","5. mistakes, habits, a quiz"],150,130,85,0.05,0.14,BLUE_P,30)
def b04(t,u):
    code(t,u,[("print(\"hello\")",G),("print(\"hello\")",G),("print(\"hello\")",G),("print(\"hello\")",G),("... 96 more lines",GREY_T)],(60,130,640,420),0.06,0.12)
    chip(700,150,1240,250,RED_P,u,0.6,8020,"boring and slow",34,'b'); chip(700,290,1240,390,YEL_P,u,0.72,8021,"1000 times? 10x more",32,'b'); T(640,520,"there must be a smarter way",u,0.88,'b',42,ORANGE)
def b05(t,u):
    code(t,u,[("for i in range(100):",G),("    print(\"hello\")",G)],(60,130,700,300),0.06,0.2)
    chip(760,150,1240,250,GREEN_P,u,0.5,8022,"write the steps once",32,'b')
    for i,s in enumerate(["100","1,000","1,000,000"]): chip(60+i*400,370,380+i*400,460,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.6+i*0.1,8023+i,s,44,'b')
    T(640,560,"change one number, the same code repeats",u,0.88,'b',38,ORANGE)
def b06(t,u):
    for i,(a,b,fc) in enumerate([("dishes","until the sink is empty",BLUE_P),("stairs","one step at a time",GREEN_P),("playlist","song after song",PURPLE_P),("mailbox","every letter, one by one",YEL_P)]):
        x=40+(i%2)*620; y=150+(i//2)*170; chip(x,y,x+560,y+130,fc,u,0.06+i*0.18,8030+i,a+": "+b,28,'b')
    T(640,540,"anything you repeat, a program can repeat",u,0.85,'b',38,ORANGE)
def b07(t,u):
    box(440,125,840,225,GREEN_P,P(u,0.05,0.2),8040,"for loop",56,'b',P(u,0.12,0.25),r=14)
    chip(60,300,620,400,BLUE_P,u,0.35,8041,"do this 5 times",36,'b'); chip(660,300,1220,400,YEL_P,u,0.5,8042,"for every item in a list",34,'b')
    T(640,520,"you know the count",u,0.7,'b',42,INK); T(640,590,"it stops by itself, when counting is done",u,0.86,'h',34,GRAY)
def b08(t,u):
    code(t,u,[("for i in range(5):",G),("    print(\"hello\")",G)],(40,130,640,300),0.06,0.2)
    for i,(s,fc,y) in enumerate([("for: start the loop",BLUE_P,140),("range(5): how many",GREEN_P,215),("pushed in: repeats",YEL_P,290)]): chip(700,y,1240,y+62,fc,u,0.4+i*0.14,8043+i,s,28,'b')
    nrow(u,["hello"]*5,60,400,210,90,[GREEN_P,BLUE_P],0.6,0.07,8050,32); T(640,570,"prints hello five times",u,0.9,'h',34,GRAY)
def b09(t,u):
    chip(340,125,940,205,WHITE,u,0.04,8060,"range(5)  gives",40,'m')
    nrow(u,["0","1","2","3","4"],110,250,170,130,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P],0.2,0.1,8061,64)
    T(640,450,"not 1 to 5. It stops just before 5",u,0.7,'b',40,INK); T(640,530,"computers count from zero",u,0.85,'b',44,ORANGE)
def b10(t,u):
    code(t,u,[("for i in range(3):",G),("    print(i)",G),("0",W_),("1",W_),("2",W_)],(40,130,600,420),0.06,0.15)
    for k,s in enumerate(["0","1","2"]): vb(680+k*190,170,"i",s,[BLUE_P,GREEN_P,YEL_P][k],u,0.45+k*0.14,8070+k,170,130,56)
    T(900,380,"i = the current round",u,0.8,'h',32,INK); T(900,440,"name it anything",u,0.9,'h',30,GRAY)
def b11(t,u):
    code(t,u,[("for i in range(1, 6):",G),("    print(i)",G)],(60,130,700,300),0.06,0.2)
    nrow(u,["1","2","3","4","5"],110,380,170,120,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P],0.4,0.08,8080,60)
    chip(760,150,1240,250,GREEN_P,u,0.5,8085,"start 1, stop before 6",30,'b'); T(640,560,"counting the way humans do",u,0.9,'h',34,GRAY)
def b12(t,u):
    for i,(a,b,fc) in enumerate([("range(0, 10, 2)","0 2 4 6 8",BLUE_P),("range(5, 0, -1)","5 4 3 2 1",GREEN_P)]):
        y=150+i*160; chip(40,y,620,y+110,WHITE,u,0.06+i*0.3,8090+i,a,40,'m'); arrow((630,y+55),(700,y+55),P(u,0.15+i*0.3,0.25+i*0.3),GRAY,5,8093+i); chip(710,y,1240,y+110,fc,u,0.2+i*0.3,8095+i,b,44,'m')
    T(640,520,"the third number is the step",u,0.8,'b',40,ORANGE); T(640,590,"negative step: count backwards",u,0.9,'h',34,GRAY)
def b13(t,u):
    code(t,u,[("for letter in \"cat\":",G),("    print(letter)",G),("",W_),("for name in [\"Ravi\", \"Asha\"]:",G),("    print(\"Hi\", name)",G)],(30,130,740,400),0.06,0.12)
    nrow(u,["c","a","t"],790,160,130,110,[BLUE_P,GREEN_P,YEL_P],0.5,0.1,8100,60); T(1000,330,"no counting needed",u,0.8,'h',30,INK); T(1000,390,"for each item, do this",u,0.9,'h',30,GRAY)
def b14(t,u):
    code(t,u,[("total = 0",G),("for price in [10, 20, 30]:",G),("    total += price",G)],(40,130,700,330),0.06,0.18)
    for k,s in enumerate(["10","30","60"]): vb(60+k*220,400,"total",s,[BLUE_P,GREEN_P,YEL_P][k],u,0.5+k*0.12,8110+k,190,130,52)
    chip(760,150,1240,250,GREEN_P,u,0.55,8115,"running total",34,'b'); T(1000,430,"the variable remembers",u,0.85,'b',32,ORANGE); T(1000,490,"its value between rounds",u,0.9,'b',32,ORANGE)
def b15(t,u):
    box(440,125,840,225,GREEN_P,P(u,0.05,0.2),8120,"while loop",56,'b',P(u,0.12,0.25),r=14)
    chip(60,300,620,400,BLUE_P,u,0.35,8121,"repeat while condition is True",30,'b'); chip(660,300,1220,400,YEL_P,u,0.5,8122,"checked before every round",30,'b')
    T(640,520,"you do not know how many rounds",u,0.7,'b',42,INK); T(640,590,"it stops when the condition becomes False",u,0.86,'h',34,GRAY)
def b16(t,u):
    code(t,u,[("count = 3",G),("while count > 0:",G),("    print(count)",G),("    count -= 1",G),("3  2  1",W_)],(40,130,640,420),0.06,0.14)
    for k,s in enumerate(["3","2","1","0"]): vb(690+(k%2)*280,150+(k//2)*150,"count",s,[GREEN_P,GREEN_P,GREEN_P,RED_P][k],u,0.45+k*0.12,8130+k,250,120,48)
    T(830,470,"count is 0: False, loop ends",u,0.9,'b',32,ORANGE)
def b17(t,u):
    code(t,u,[("count = 3        # 1 start",G),("while count > 0:   # 2 check",G),("    print(count)",G),("    count -= 1   # 3 update",G)],(40,130,720,380),0.06,0.15)
    for i,(s,fc,y) in enumerate([("1. a start value",BLUE_P,150),("2. a condition",GREEN_P,240),("3. an update",YEL_P,330)]): chip(780,y,1240,y+75,fc,u,0.45+i*0.14,8140+i,s,32,'b')
    T(640,500,"forget the update, and trouble begins",u,0.85,'b',40,RED)
def b18(t,u):
    code(t,u,[("password = \"\"",G),("while password != \"stacks\":",G),("    password = input(\"Password? \")",G),("print(\"Welcome\")",G)],(30,130,860,380),0.06,0.15)
    chip(80,440,1200,530,YEL_P,u,0.7,8143,"1 try or 10 tries? the condition decides",32,'b')
def b19(t,u):
    chip(60,130,600,220,BLUE_P,u,0.05,8144,"for",56,'b'); chip(680,130,1220,220,GREEN_P,u,0.2,8145,"while",56,'b')
    cw(u,[("known count, or a list",BLUE_P)],8146,60,260,540,90,0,0.4,0.3,30,'b'); cw(u,[("until something happens",GREEN_P)],8147,680,260,540,90,0,0.4,0.4,30,'b')
    chip(60,400,600,490,WHITE,u,0.55,8148,"10 rounds: use for",30,'h'); chip(680,400,1220,490,WHITE,u,0.65,8149,"until user types quit: while",28,'h')
    T(640,590,"both can do both, but one fits better",u,0.88,'b',36,ORANGE)
def b20(t,u):
    text(640,130,"Infinite loop",'b',90,RED,P(t,0.2,1.4))
    chip(60,290,620,390,RED_P,u,0.35,8150,"condition never False",36,'b'); chip(660,290,1220,390,YEL_P,u,0.5,8151,"loop never ends",36,'b')
    T(640,510,"the program runs forever, the computer may freeze",u,0.7,'b',34,INK); T(640,580,"every programmer causes one, at least once",u,0.88,'h',34,GRAY)
def b21(t,u):
    code(t,u,[("count = 3",G),("while count > 0:",G),("    print(count)",G),("    # forgot: count -= 1",RED_T)],(40,130,700,360),0.06,0.18)
    chip(760,150,1240,250,RED_P,u,0.5,8152,"count stays 3 forever",32,'b'); chip(60,430,1220,520,WHITE,u,0.7,8153,"3  3  3  3  3  3  3  3  3  3 ...",44,'m')
def b22(t,u):
    box(340,130,640,260,YEL_P,P(u,0.05,0.2),8154,"Ctrl",60,'b',P(u,0.1,0.25),r=14); text(670,195,"+",'b',60,INK,P(u,0.2,0.3)); box(700,130,940,260,YEL_P,P(u,0.15,0.3),8155,"C",60,'b',P(u,0.2,0.35),r=14)
    T(640,330,"stops the running program",u,0.4,'b',40,INK); chip(100,420,1180,530,GREEN_P,u,0.6,8156,"then ask: does anything inside change the condition?",30,'b')
def b23(t,u):
    code(t,u,[("while True:",G),("    cmd = input(\"> \")",G),("    if cmd == \"quit\":",G),("        break",G)],(40,130,640,380),0.06,0.15)
    for i,(s,fc) in enumerate([("web servers wait forever",BLUE_P),("games run until you quit",GREEN_P),("always a way out",YEL_P)]): chip(700,140+i*100,1240,225+i*100,fc,u,0.45+i*0.14,8160+i,s,28,'b')
def b24(t,u):
    code(t,u,[("while True:",G),("    cmd = input(\"> \")",G),("    if cmd == \"quit\":",G),("        break      # exit now",G),("print(\"Bye\")",G)],(30,130,700,430),0.06,0.13)
    chip(760,160,1240,260,RED_P,u,0.6,8165,"break: stop the loop",32,'b'); chip(760,300,1240,400,GREEN_P,u,0.75,8166,"code after the loop runs",28,'b')
def b25(t,u):
    code(t,u,[("for name in names:",G),("    if name == \"Asha\":",G),("        print(\"found\")",G),("        break",G)],(30,130,640,380),0.06,0.15)
    for i,(s,fc) in enumerate([("Ravi",BLUE_P),("Asha: found",GREEN_P),("Meena: skipped",(235,235,235))]): chip(700,140+i*100,1240,225+i*100,fc,u,0.45+i*0.15,8170+i,s,30,'b')
    T(640,520,"you have your answer, so save time",u,0.85,'b',38,ORANGE)
def b26(t,u):
    chip(60,150,600,260,RED_P,u,0.05,8175,"break",60,'m'); chip(680,150,1220,260,YEL_P,u,0.25,8176,"continue",60,'m')
    T(330,340,"stop everything",u,0.4,'b',40,INK); T(950,340,"skip this round only",u,0.5,'b',40,INK)
    chip(60,430,600,520,WHITE,u,0.65,8177,"leave the loop",34,'h'); chip(680,430,1220,520,WHITE,u,0.75,8178,"jump to the next round",32,'h')
def b27(t,u):
    code(t,u,[("for i in range(10):",G),("    if i % 2 == 0:",G),("        continue",G),("    print(i)",G)],(30,130,640,380),0.06,0.15)
    nrow(u,[str(i) for i in range(10)],40,460,104,100,[RED_P,GREEN_P],0.5,0.04,8180,40)
    chip(700,150,1240,250,GREEN_P,u,0.4,8190,"prints 1 3 5 7 9",34,'b'); T(640,610,"even numbers are skipped",u,0.9,'h',32,GRAY)
def b28(t,u):
    code(t,u,[("passed = 0",G),("for mark in marks:",G),("    if mark >= 40:",G),("        passed += 1",G)],(30,130,640,380),0.06,0.15)
    chip(700,150,1240,250,BLUE_P,u,0.5,8191,"the loop repeats",34,'b'); chip(700,280,1240,380,GREEN_P,u,0.62,8192,"the if decides",34,'b'); vb(800,470,"passed","7",YEL_P,u,0.8,8193,300,110,50)
def b29(t,u):
    code(t,u,[("biggest = nums[0]",G),("for n in nums:",G),("    if n > biggest:",G),("        biggest = n",G)],(30,130,640,380),0.06,0.15)
    nrow(u,["4","9","2","7"],700,150,120,100,[BLUE_P,GREEN_P,YEL_P,PURPLE_P],0.5,0.08,8194,48); vb(720,360,"biggest","9",ORANGE_P,u,0.85,8198,300,120,50)
    T(640,560,"every maximum function works like this",u,0.9,'h',32,GRAY)
def b30(t,u):
    code(t,u,[("total = 0",G),("for i in range(1, 101):",G),("    total += i",G),("print(total)    # 5050",G)],(30,130,740,380),0.06,0.15)
    vb(820,170,"total","5050",GREEN_P,u,0.7,8199,330,130,56); T(640,500,"1 + 2 + ... + 100 in four lines",u,0.8,'b',38,ORANGE); T(640,570,"the computer finishes instantly",u,0.9,'h',34,GRAY)
def b31(t,u):
    box(80,130,1200,520,BLUE_P,P(u,0.04,0.2),8200,None,r=20); text(640,160,"outer loop: round 1",'b',36,INK,P(u,0.15,0.3))
    nrow(u,["in 1","in 2","in 3","in 4"],160,230,230,150,GREEN_P,0.35,0.1,8201,40)
    T(640,450,"inner loop runs completely, every outer round",u,0.7,'h',32,INK); T(640,590,"like a clock: minute hand, once per hour step",u,0.9,'b',34,ORANGE)
def b32(t,u):
    code(t,u,[("for row in range(1, 4):",G),("    for col in range(1, 4):",G),("        print(row * col)",G)],(30,130,700,330),0.06,0.18)
    for r in range(3):
        for c in range(3): box(760+c*150,140+r*110,900+c*150,230+r*110,[BLUE_P,GREEN_P,YEL_P][r],P(u,0.45+(r*3+c)*0.04,0.55+(r*3+c)*0.04),8210+r*3+c,str((r+1)*(c+1)),40,'b',P(u,0.5+(r*3+c)*0.04,0.6+(r*3+c)*0.04),r=10)
    T(640,520,"a times table from 3 lines of code",u,0.9,'b',38,ORANGE)
def b33(t,u):
    for r in range(3):
        for c in range(4): box(120+c*130,140+r*110,240+c*130,230+r*110,[BLUE_P,GREEN_P,YEL_P][r],P(u,0.05+(r*4+c)*0.03,0.15+(r*4+c)*0.03),8230+r*4+c,"",30,'b',0,r=10)
    chip(700,170,1240,270,YEL_P,u,0.6,8245,"3 outer x 4 inner",36,'b'); chip(700,310,1240,410,GREEN_P,u,0.7,8246,"= 12 rounds",44,'b')
    T(640,520,"nested loops multiply the work",u,0.85,'b',40,ORANGE); T(640,590,"three levels deep gets slow, use wisely",u,0.92,'h',32,GRAY)
def b34(t,u):
    for i,(s,fc) in enumerate([("spreadsheets: rows + columns",BLUE_P),("game boards",GREEN_P),("photos: a grid of pixels",YEL_P)]): chip(40,140+i*105,700,225+i*105,fc,u,0.05+i*0.15,8250+i,s,30,'b')
    for r in range(4):
        for c in range(6): box(780+c*75,150+r*75,850+c*75,220+r*75,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,RED_P][(r+c)%6],P(u,0.5+(r*6+c)*0.015,0.6+(r*6+c)*0.015),8260+r*6+c,"",20,'b',0,r=6)
    T(640,520,"to brighten a photo: loop every row,",u,0.85,'b',34,INK); T(640,575,"and every column",u,0.9,'b',34,INK)
def b35(t,u):
    chip(60,140,620,250,GREEN_P,u,0.05,8290,"Python: for + while",38,'b'); chip(660,140,1220,250,BLUE_P,u,0.25,8291,"Go: for only",44,'b')
    T(640,350,"Go has no while keyword",u,0.45,'b',44,RED); T(640,440,"for does every job",u,0.62,'b',44,INK); T(640,530,"a smaller language, easier to learn",u,0.8,'h',36,GRAY)
def b36(t,u):
    code(t,u,[("// Go",GREY_T),("for i := 0; i < 5; i++ {",G),("    fmt.Println(\"hello\")",G),("}",G)],(30,130,720,360),0.06,0.15)
    for i,(s,fc,y) in enumerate([("i := 0     start",BLUE_P,150),("i < 5      condition",GREEN_P,235),("i++       update",YEL_P,320)]): chip(780,y,1250,y+70,fc,u,0.45+i*0.14,8300+i,s,26,'m')
    T(640,480,"start, condition, update: one line",u,0.85,'b',38,ORANGE)
def b37(t,u):
    code(t,u,[("// Go",GREY_T),("for count > 0 {",G),("    count--",G),("}",G),("",W_),("for {",G),("    // forever, until break",G),("}",G)],(30,125,700,480),0.06,0.1)
    chip(760,170,1240,270,GREEN_P,u,0.6,8305,"condition only: while",32,'b'); chip(760,320,1240,420,YEL_P,u,0.78,8306,"nothing: forever",34,'b')
def b38(t,u):
    hd=["","Python","Go"]; xs=[(40,300),(320,780),(800,1250)]
    for k,h in enumerate(hd):
        if h: chip(xs[k][0],125,xs[k][1],185,ORANGE_P,u,0.03,8310+k,h,34,'b')
    rows=[("keywords","for, while","for only"),("block","colon + indent","{ braces }"),("count","range(5)","i := 0; i < 5; i++"),("while","while x > 0:","for x > 0 {"),("forever","while True:","for {")]
    for i,r in enumerate(rows):
        y=205+i*76
        for k in range(3): chip(xs[k][0],y,xs[k][1],y+62,[YEL_P,BLUE_P,GREEN_P][k],u,0.1+i*0.14+k*0.02,8320+i*3+k,r[k],28 if k else 30,'b' if k==0 else 'm')
    T(640,606,"same ideas, different spelling",u,0.92,'b',34,ORANGE)
def b39(t,u):
    code(t,u,[("prices = [250, 120, 80]",G),("total = 0",G),("for price in prices:",G),("    total += price",G),("print(total)     # 450",G)],(30,130,740,430),0.06,0.12)
    vb(820,170,"total","450",GREEN_P,u,0.7,8340,330,130,56); T(1000,360,"every cart does this",u,0.85,'h',30,GRAY)
def b40(t,u):
    code(t,u,[("for attempt in range(3):",G),("    pwd = input(\"Password? \")",G),("    if pwd == saved:",G),("        print(\"Welcome\")",G),("        break",G)],(30,130,740,440),0.06,0.12)
    chip(800,160,1240,260,BLUE_P,u,0.6,8341,"a loop + an if + a break",28,'b'); chip(800,300,1240,400,RED_P,u,0.75,8342,"3 failures: locked",32,'b')
def b41(t,u):
    for i,(s,fc) in enumerate([("resize 1000 photos",BLUE_P),("email every customer",GREEN_P),("read every log line",YEL_P),("rename 500 files",PURPLE_P)]):
        x=40+(i%2)*620; y=140+(i//2)*160; chip(x,y,x+560,y+120,fc,u,0.06+i*0.17,8350+i,s,32,'b')
    T(640,510,"by hand: days.  with a loop: seconds",u,0.78,'b',40,INK); T(640,580,"automation is mostly loops",u,0.9,'b',40,ORANGE)
def b42(t,u):
    for i,(s,fc,x) in enumerate([("read keys",BLUE_P,60),("move characters",GREEN_P,460),("draw screen",YEL_P,860)]):
        box(x,170,x+330,290,fc,P(u,0.05+i*0.15,0.2+i*0.15),8360+i,s,32,'b',P(u,0.1+i*0.15,0.25+i*0.15),r=14)
        if i<2: arrow((x+335,230),(x+395,230),P(u,0.2+i*0.15,0.3+i*0.15),GRAY,5,8365+i)
    arrow((1025,300),(1025,370),P(u,0.55,0.65),GRAY,5,8368); arrow((1025,375),(225,375),P(u,0.6,0.75),GRAY,5,8369); arrow((225,375),(225,300),P(u,0.75,0.8),GRAY,5,8370)
    T(640,470,"about 60 times a second",u,0.82,'b',44,ORANGE); T(640,550,"the whole game is one while True loop",u,0.9,'h',34,GRAY)
def b43(t,u):
    chip(40,140,520,230,WHITE,u,0.05,8371,"range(5)",44,'m'); arrow((530,185),(600,185),P(u,0.2,0.3),GRAY,5,8372); nrow(u,["0","1","2","3","4"],620,140,110,90,GREEN_P,0.25,0.07,8373,40)
    chip(60,330,1220,420,RED_P,u,0.65,8378,"not 1 to 5: starts at 0, stops before 5",34,'b'); T(640,520,"test with a small number, count by hand",u,0.85,'b',36,ORANGE)
def b44(t,u):
    code(t,u,[("n = 10",G),("while n > 0:",G),("    print(n)",G),("    # nothing changes n",RED_T)],(40,130,700,360),0.06,0.18)
    chip(760,160,1240,260,RED_P,u,0.5,8379,"never ends",40,'b'); chip(100,450,1180,540,YEL_P,u,0.7,8380,"ask first: what makes this stop?",38,'b')
def b45(t,u):
    code(t,u,[("for n in [1, 2, 3]:",G),("    total += n",G),("    print(total)",G),("1  3  6",W_)],(20,130,620,360),0.06,0.15)
    code(t,u,[("for n in [1, 2, 3]:",G),("    total += n",G),("print(total)",G),("6",W_)],(660,130,1240,360),0.5,0.15)
    chip(20,420,620,510,BLUE_P,u,0.6,8381,"inside: shows every step",30,'b'); chip(660,420,1240,510,GREEN_P,u,0.75,8382,"after: only the answer",30,'b'); T(640,590,"one space, big difference",u,0.9,'b',36,ORANGE)
def b46(t,u):
    chip(40,140,1240,230,RED_P,u,0.05,8383,"SyntaxError: expected ':'",38,'m'); chip(40,270,1240,360,RED_P,u,0.3,8384,"IndentationError: expected an indented block",32,'m')
    chip(100,430,1180,530,GREEN_P,u,0.6,8385,"fix: add the colon, push the lines in",36,'b'); T(640,600,"read the message, it points to the line",u,0.88,'h',32,GRAY)
def b47(t,u): checklist(u,["for: known count.  while: until a change","give every while loop a clear exit","meaningful names: price, not just i","keep loops short, test small numbers","print inside to watch it work"],110,130,85,0.05,0.14,GREEN_P,28)
def b48(t,u):
    for i,(a,b,fc) in enumerate([("music app","song after song",BLUE_P),("map app","checks every road",GREEN_P),("search","scans millions of pages",PURPLE_P),("shop","sums your cart",YEL_P)]):
        x=40+(i%2)*620; y=150+(i//2)*170; chip(x,y,x+560,y+130,fc,u,0.06+i*0.18,8390+i,a+": "+b,28,'b')
    T(640,540,"behind every big task, a small loop repeats a small step",u,0.85,'b',34,ORANGE)
def b49(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. what numbers does range(4) give?","2. unknown number of rounds: which loop?","3. what does break do?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,8400+i,s,32,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b50(t,u):
    for i,s in enumerate(["1. 0, 1, 2, 3","2. a while loop","3. stops the loop at once"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,8405+i,s,36,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"now your programs can repeat work",u,0.88,'b',42,ORANGE)
def b51(t,u):
    if u<0.5: checklist(u/0.5,["a loop repeats steps","for: known count","while: until something changes","break exits, continue skips","Go has only for"],100,125,85,0.05,0.18,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: functions",v,0.55,'b',44,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,52)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,6,"Why loops"); _h(7,14,"The for loop"); _h(15,19,"The while loop"); _h(20,23,"Infinite loops"); _h(24,30,"break, continue, if"); _h(31,34,"Nested loops"); _h(35,38,"Python and Go"); _h(39,42,"Real examples"); _h(43,47,"Mistakes and habits")
