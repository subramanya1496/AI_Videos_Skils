from scenes_d import *
def b01(t,u):
    text(640,110,"Think first",'b',100,ORANGE,P(t,0.2,1.6))
    chip(60,250,600,360,BLUE_P,u,0.15,12001,"thinking",56,'b'); chip(680,250,1220,360,YEL_P,u,0.3,12002,"typing",56,'b')
    chip(160,450,1120,540,GREEN_P,u,0.6,12003,"good programmers plan more than they type",34,'b'); T(640,600,"the real skill is thinking",u,0.85,'h',34,GRAY)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types","Conditions","Loops","Functions","Collections","Bugs +\ndebugging","Problem\nsolving\n(here)","Go\nlanguage\n(next)"]
    cols=[GREEN_P]*7+[ORANGE_P,BLUE_P]
    for i,s in enumerate(items): box(8+i*140,210,140+i*140,390,cols[i],P(u,0.04+i*0.07,0.12+i*0.07),12010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,480,"video 8: problem solving, the last one",u,0.75,'b',42,ORANGE); T(640,550,"then Go for Beginners",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. thinking before coding","2. four steps for any problem","3. pseudo code","4. what to do when you are stuck","5. project: a number guessing game"],130,130,85,0.05,0.14,BLUE_P,28)
def b04(t,u):
    nrow(u,["understand","plan","build","check"],60,200,280,120,[BLUE_P,GREEN_P,YEL_P,PURPLE_P],0.05,0.12,12020,34)
    chip(160,380,1120,470,WHITE,u,0.6,12024,"building a house: nobody starts with bricks",34,'b'); T(640,570,"programs work the same way",u,0.85,'b',40,ORANGE)
def b05(t,u): flow(u,["1 understand","2 plan","3 code","4 test"],y0=220,h=130,sz=32,st=0.16,gap=50); T(640,450,"if it fails: back to debugging",u,0.8,'b',42,ORANGE); T(640,530,"remember these four",u,0.9,'h',34,GRAY)
def b06(t,u):
    chip(60,140,1220,230,BLUE_P,u,0.05,12030,"step 1: understand the problem",40,'b'); chip(60,280,600,380,WHITE,u,0.3,12031,"say it in your own words",30,'b'); chip(680,280,1220,380,WHITE,u,0.42,12032,"what should it do?",32,'b'); chip(160,450,1120,540,YEL_P,u,0.7,12033,"cannot explain it simply = not ready",34,'b')
def b07(t,u):
    chip(40,150,400,260,BLUE_P,u,0.06,12040,"input\nlist of numbers",30,'b'); arrow((405,205),(470,205),P(u,0.2,0.28),GRAY,4,12041); chip(480,150,800,260,YEL_P,u,0.25,12042,"program",44,'b'); arrow((805,205),(870,205),P(u,0.4,0.48),GRAY,4,12043); chip(880,150,1240,260,GREEN_P,u,0.45,12044,"output\nthe biggest one",30,'b')
    T(640,420,"what goes in? what comes out?",u,0.7,'b',44,ORANGE); T(640,500,"now the problem is clear",u,0.88,'h',36,GRAY)
def b08(t,u):
    cw(u,[("what if the list is empty?",BLUE_P),("what if two numbers are equal?",GREEN_P),("what about negative numbers?",YEL_P)],12050,140,150,1000,90,18,0.08,0.2,34); T(640,500,"ask early, save pain later",u,0.85,'b',42,ORANGE)
def b09(t,u):
    nrow(u,["3","9","4"],200,160,240,120,[BLUE_P,GREEN_P,YEL_P],0.06,0.12,12060,56)
    chip(160,330,1120,420,WHITE,u,0.5,12064,"look at each number, remember the biggest so far",32,'b'); chip(260,470,1020,560,GREEN_P,u,0.75,12065,"that is already the algorithm",38,'b')
def b10(t,u):
    chip(380,130,900,230,RED_P,u,0.05,12070,"big problem",48,'b')
    for i,s in enumerate(["step","step","step","step","step"]): chip(40+i*240,330,250+i*240,420,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,BLUE_P][i],u,0.25+i*0.1,12071+i,s,34,'b'); arrow((640,235),(145+i*240,325),P(u,0.2+i*0.1,0.28+i*0.1),GRAY,3,12080+i)
    T(640,540,"5 small problems are easy",u,0.88,'b',42,ORANGE)
def b11(t,u): flow(u,["bread","butter","filling","close","cut"],y0=220,h=110,sz=30,st=0.13,gap=40); T(640,420,"a recipe = a big task split into small ones",u,0.75,'b',36,ORANGE); T(640,500,"programs are recipes for a computer",u,0.9,'h',34,GRAY)
def b12(t,u):
    chip(60,140,600,240,YEL_P,u,0.05,12090,"pseudo code",48,'b'); chip(680,140,1220,240,WHITE,u,0.2,12091,"fake code",44,'b')
    chip(60,310,600,410,BLUE_P,u,0.4,12092,"plain English steps",34,'b'); chip(680,310,1220,410,RED_P,u,0.5,12093,"the computer cannot run it",30,'b'); chip(160,470,1120,560,GREEN_P,u,0.75,12094,"no brackets or commas to worry about",34,'b')
def b13(t,u): code(t,u,[("set biggest = first number",G),("for each number in the list:",G),("    if number > biggest:",G),("        biggest = number",G),("show biggest",G)],(40,130,740,400),0.06,0.15); chip(800,160,1240,260,BLUE_P,u,0.75,12100,"5 lines, logic done",30,'b'); chip(800,300,1240,400,GREEN_P,u,0.85,12101,"before real code",32,'b')
def b14(t,u):
    chip(540,130,740,200,GREEN_P,u,0.05,12110,"start",34,'b'); arrow((640,205),(640,250),P(u,0.15,0.22),GRAY,4,12111); chip(480,255,800,335,BLUE_P,u,0.2,12112,"get a number",32,'b'); arrow((640,340),(640,385),P(u,0.3,0.36),GRAY,4,12113)
    chip(440,390,840,480,YEL_P,u,0.35,12114,"bigger than biggest?",30,'b'); chip(900,390,1200,480,GREEN_P,u,0.55,12115,"yes: update",32,'b'); arrow((845,435),(895,435),P(u,0.5,0.56),GRAY,4,12116); T(640,570,"drawing it on paper reveals mistakes",u,0.85,'b',36,ORANGE)
def b15(t,u):
    chip(60,140,600,240,RED_P,u,0.05,12120,"a million numbers?",40,'b'); arrow((605,190),(675,190),P(u,0.2,0.28),GRAY,4,12121); chip(680,140,1220,240,GREEN_P,u,0.25,12122,"try three first",40,'b'); chip(60,320,600,420,RED_P,u,0.5,12123,"the whole game?",40,'b'); arrow((605,370),(675,370),P(u,0.6,0.68),GRAY,4,12124); chip(680,320,1220,420,GREEN_P,u,0.65,12125,"build one round",40,'b'); T(640,540,"grow it once the small one works",u,0.88,'b',38,ORANGE)
def b16(t,u):
    for i,(a,b,fc) in enumerate([("again and again","loop",BLUE_P),("choose between options","condition",GREEN_P),("many items","collection",YEL_P),("do it repeatedly","function",PURPLE_P)]):
        y=140+i*105; chip(60,y,600,y+88,WHITE,u,0.06+i*0.18,12130+i,a,34,'b'); arrow((605,y+44),(675,y+44),P(u,0.12+i*0.18,0.2+i*0.18),GRAY,4,12140+i); chip(680,y,1220,y+88,fc,u,0.14+i*0.18,12150+i,b,38,'b')
    T(640,580,"most problems = these pieces, combined",u,0.9,'b',34,ORANGE)
def b17(t,u):
    for i,(s,fc) in enumerate([("variables: remember",BLUE_P),("conditions: decide",GREEN_P),("loops: repeat",YEL_P),("functions: reuse",PURPLE_P),("collections: hold many",BLUE_P),("debugging: fix",GREEN_P)]):
        x=60+(i%2)*600; y=140+(i//2)*120; chip(x,y,x+540,y+100,fc,u,0.05+i*0.12,12160+i,s,32,'b')
    T(640,540,"this whole series was your toolbox",u,0.88,'b',40,ORANGE)
def b18(t,u):
    chip(60,140,1220,230,BLUE_P,u,0.05,12170,"step 3: write the code, a little at a time",38,'b'); chip(60,280,600,380,WHITE,u,0.3,12171,"one small piece",34,'b'); chip(680,280,1220,380,WHITE,u,0.42,12172,"run it, check it",34,'b'); chip(160,450,1120,540,YEL_P,u,0.7,12173,"it broke? it was the last thing you added",34,'b')
def b19(t,u):
    for i in range(4): chip(80+i*270,420-i*80,330+i*270,500-i*80 if False else 500,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],u,0.08+i*0.18,12180+i,f"piece {i+1}\ntest",28,'b') if False else chip(80+i*290,430-i*85,340+i*290,520-i*85,[BLUE_P,GREEN_P,YEL_P,PURPLE_P][i],u,0.08+i*0.18,12180+i,f"piece {i+1} + test",28,'b')
    T(640,570,"never run 50 new lines for the first time",u,0.88,'b',34,ORANGE)
def b20(t,u):
    chip(40,140,620,230,GREEN_P,u,0.05,12190,"the normal case",38,'b'); chip(660,140,1240,230,YEL_P,u,0.2,12191,"edge cases",38,'b')
    cw(u,[("empty list",WHITE),("zero",WHITE),("negative number",WHITE),("huge number",WHITE)],12192,660,260,580,70,12,0.35,0.12,30); chip(40,290,620,400,BLUE_P,u,0.6,12197,"compare with the answer\nyou solved by hand",30,'b')
def b21(t,u): flow(u,["test fails","read error","print values","one change"],y0=200,h=120,sz=30,st=0.16,gap=50); T(640,420,"a failing test is information",u,0.75,'b',42,ORANGE); T(640,500,"it points to where to look",u,0.9,'h',34,GRAY)
def b22(t,u): checklist(u,["re-read the problem","solve a smaller example by hand","explain it to a rubber duck","take a walk","search the error message","ask for help, show what you tried"],110,130,78,0.05,0.12,GREEN_P,28)
def b23(t,u):
    text(640,118,"Project: number guessing game",'b',54,ORANGE,P(u,0.04,0.16))
    chip(60,200,600,300,BLUE_P,u,0.2,12200,"computer picks 1 to 100",32,'b'); chip(680,200,1220,300,GREEN_P,u,0.35,12201,"you guess",36,'b'); chip(60,350,600,450,YEL_P,u,0.5,12202,"too high / too low",36,'b'); chip(680,350,1220,450,PURPLE_P,u,0.65,12203,"repeat until you win",34,'b'); T(640,550,"let us solve it properly",u,0.85,'h',36,GRAY)
def b24(t,u):
    chip(40,140,620,230,BLUE_P,u,0.05,12210,"input: the guesses",36,'b'); chip(660,140,1240,230,GREEN_P,u,0.15,12211,"output: hints + win message",30,'b'); chip(40,290,620,390,WHITE,u,0.4,12212,"what if the player types text?",30,'b'); chip(660,290,1240,390,WHITE,u,0.5,12213,"how many guesses? unlimited, for now",28,'b'); T(640,500,"we will improve it later",u,0.8,'h',36,GRAY)
def b25(t,u): checklist(u,["1. pick a secret number","2. ask for a guess","3. compare guess and secret","4. give a hint","5. repeat until correct","6. say well done + tries"],110,130,78,0.05,0.12,BLUE_P,28)
def b26(t,u): code(t,u,[("secret = random 1 to 100",G),("tries = 0",G),("repeat:",G),("    ask for a guess; tries + 1",G),("    if too high: say so",G),("    if too low: say so",G),("    else: win, stop",G)],(40,125,740,470),0.06,0.1); chip(800,170,1240,270,YEL_P,u,0.8,12220,"still plain English",30,'b')
def b27(t,u): code(t,u,[("import random",G),("secret = random.randint(1, 100)",G),("print(secret)    # just a test",G),("57",W_)],(30,130,760,340),0.06,0.15); chip(820,160,1250,260,BLUE_P,u,0.6,12230,"piece 1: the secret",30,'b'); chip(820,300,1250,400,GREEN_P,u,0.75,12231,"run it: a number!",32,'b')
def b28(t,u): code(t,u,[("guess = int(input(\"your guess: \"))",G),("print(guess)",G)],(30,130,800,290),0.06,0.2); chip(860,150,1250,250,BLUE_P,u,0.5,12240,"piece 2: the guess",30,'b'); chip(860,290,1250,390,YEL_P,u,0.65,12241,"input = text, int = number",24,'b'); T(640,480,"print it back, to check",u,0.85,'h',36,GRAY)
def b29(t,u): code(t,u,[("if guess > secret:",G),("    print(\"too high\")",G),("elif guess < secret:",G),("    print(\"too low\")",G),("else:",G),("    print(\"you got it\")",G)],(30,125,640,430),0.06,0.12); chip(700,160,1250,260,BLUE_P,u,0.75,12250,"piece 3: compare",32,'b'); chip(700,300,1250,400,GREEN_P,u,0.85,12251,"three possible outcomes",28,'b')
def b30(t,u): code(t,u,[("while True:",G),("    guess = int(input(\"> \"))",G),("    ...compare...",G),("    if guess == secret:",G),("        break",G)],(30,130,740,400),0.06,0.12); chip(800,160,1250,260,BLUE_P,u,0.7,12260,"piece 4: the loop",32,'b'); chip(800,300,1250,400,YEL_P,u,0.82,12261,"break leaves the loop",28,'b')
def b31(t,u): code(t,u,[("tries = 0",G),("while True:",G),("    guess = int(input(\"> \"))",G),("    tries += 1",G),("    ...",G),("print(\"you won in\", tries)",G)],(30,125,760,430),0.06,0.11); chip(820,170,1250,270,BLUE_P,u,0.7,12270,"piece 5: count tries",28,'b'); chip(820,310,1250,410,GREEN_P,u,0.82,12271,"a variable that grows",28,'b')
def b32(t,u):
    code(t,u,[("import random",G),("secret = random.randint(1, 100)",G),("tries = 0",G),("while True:",G),("    guess = int(input(\"> \"))",G),("    tries += 1",G),("    if guess > secret: print(\"too high\")",G),("    elif guess < secret: print(\"too low\")",G),("    else:",G),("        print(\"you won in\", tries); break",G)],(30,120,860,520),0.05,0.07)
    chip(900,170,1250,270,YEL_P,u,0.8,12280,"15 lines",36,'b'); chip(900,310,1250,430,GREEN_P,u,0.88,12281,"every piece came from this series",24,'b')
def b33(t,u): code(t,u,[("your guess: 50     too low",W_),("your guess: 75     too high",W_),("your guess: 60     too low",W_),("your guess: 68     too high",W_),("your guess: 64     you got it",G),("you won in 5 guesses!",G)],(60,130,860,420),0.06,0.12); chip(900,170,1240,270,GREEN_P,u,0.8,12290,"a real game!",36,'b')
def b34(t,u): code(t,u,[("your guess: hello",W_),("ValueError: invalid literal for int()",RT)],(40,130,900,290),0.06,0.2); chip(160,380,1120,470,YEL_P,u,0.6,12300,"step 4: test the edges",38,'b'); chip(260,510,1020,590,GREEN_P,u,0.8,12301,"fix: try and except",34,'b')
def b35(t,u): code(t,u,[("try:",G),("    guess = int(input(\"> \"))",G),("except ValueError:",G),("    print(\"please type a number\")",G),("    continue",G)],(30,130,760,400),0.06,0.13); chip(820,160,1250,260,GREEN_P,u,0.75,12310,"no more crash",34,'b'); chip(820,300,1250,400,BLUE_P,u,0.85,12311,"continue = next round",28,'b')
def b36(t,u): cw(u,[("limit to 7 guesses: some tension",BLUE_P),("if tries == 7: show the secret",GREEN_P),("each change tested before the next",YEL_P)],12320,100,150,1080,100,18,0.08,0.2,32); T(640,540,"a project grows in small steps",u,0.85,'b',40,ORANGE)
def b37(t,u): code(t,u,[("def play():",G),("    ...the whole game...",G),("",W_),("play()",G),("again = input(\"play again? \")",G)],(30,130,760,380),0.06,0.14); chip(820,160,1250,260,BLUE_P,u,0.7,12330,"game in a function",30,'b'); chip(820,300,1250,400,GREEN_P,u,0.82,12331,"easy to repeat + fix",30,'b')
def b38(t,u): code(t,u,[("// Go",GREY_T),("secret := rand.Intn(100) + 1",G),("fmt.Scan(&guess)",G),("for {",G),("    if guess > secret { ... }",G),("}",G)],(20,125,780,420),0.06,0.12); chip(830,170,1250,270,BLUE_P,u,0.7,12340,"same steps",34,'b'); chip(830,310,1250,410,GREEN_P,u,0.82,12341,"the plan matters more",26,'b')
def b39(t,u):
    text(640,118,"FizzBuzz, 1 to 15",'b',54,ORANGE,P(u,0.04,0.16))
    for i,(a,b,fc) in enumerate([("multiple of 3","Fizz",BLUE_P),("multiple of 5","Buzz",GREEN_P),("both","FizzBuzz",YEL_P),("otherwise","the number",PURPLE_P)]):
        y=190+i*100; chip(100,y,540,y+84,WHITE,u,0.15+i*0.16,12350+i,a,34,'b'); chip(600,y,1180,y+84,fc,u,0.2+i*0.16,12360+i,b,40,'b')
def b40(t,u): code(t,u,[("for n in range(1, 16):",G),("    if n % 3 == 0 and n % 5 == 0:",G),("        print(\"FizzBuzz\")",G),("    elif n % 3 == 0: print(\"Fizz\")",G),("    elif n % 5 == 0: print(\"Buzz\")",G),("    else: print(n)",G)],(20,125,780,440),0.06,0.11); chip(830,180,1250,280,YEL_P,u,0.75,12370,"check both first",32,'b'); chip(830,320,1250,420,BLUE_P,u,0.85,12371,"order matters",32,'b')
def b41(t,u): cw(u,[("split the problem",BLUE_P),("found a loop",GREEN_P),("found conditions",YEL_P),("percent operator tests divisibility",PURPLE_P),("chose the right order",BLUE_P)],12380,140,130,1000,72,12,0.06,0.13,30); T(640,585,"solving, not memorising",u,0.9,'b',36,ORANGE)
def b42(t,u): code(t,u,[("count = 0",G),("for letter in word:",G),("    if letter in \"aeiou\":",G),("        count += 1",G),("print(count)",G)],(30,130,740,400),0.06,0.13); chip(800,160,1250,260,BLUE_P,u,0.7,12390,"variable + loop",32,'b'); chip(800,300,1250,400,GREEN_P,u,0.82,12391,"+ condition",32,'b')
def b43(t,u): wr(u,[("jump straight into code","10 minutes of planning"),("get lost while typing","go back to the plan")],12400)
def b44(t,u): wr(u,[("attack the whole problem","build the smallest version"),("feels impossible","add features one by one")],12410); T(640,500,"every large program started small",u,0.85,'b',38,ORANGE)
def b45(t,u): wr(u,[("copy code you do not understand","read every line"),("works today, breaks tomorrow","explain it to a friend")],12420)
def b46(t,u): wr(u,[("works on my example, done","try empty, zero, huge"),("hope there are no bugs","go looking for them")],12430)
def b47(t,u): checklist(u,["practice a little every day","solve small problems often","write pseudo code first","test as you build","keep your code simple","read other people's code"],110,130,78,0.05,0.12,GREEN_P,28)
def b48(t,u):
    for i,(a,fc) in enumerate([("tiny exercises: reverse a word, sum a list, palindrome",BLUE_P),("small projects: to do list, calculator, quiz game",GREEN_P),("coding challenge websites",YEL_P)]): chip(60,150+i*130,1220,250+i*130,fc,u,0.08+i*0.22,12440+i,a,30,'b')
    T(640,570,"start tiny, then grow",u,0.88,'b',40,ORANGE)
def b49(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. the four problem solving steps?","2. what is pseudo code?","3. what to do when you are stuck?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,12450+i,s,32,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b50(t,u):
    for i,s in enumerate(["1. understand, plan, code, test","2. plain English plan, before code","3. shrink it, rest, ask for help"]): chip(80,140+i*130,1200,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,12460+i,s,32,'b'); tick(45,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"well done!",u,0.88,'b',44,ORANGE)
def b51(t,u):
    if u<0.5: checklist(u/0.5,["understand the problem first","break it into small steps","write pseudo code","build and test one piece at a time"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"series complete!",v,0.4,'b',48,ORANGE); T(640,520,"next: Go for Beginners",v,0.55,'b',44,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,52)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,5,"Think first"); _h(6,9,"Step 1: understand"); _h(10,17,"Step 2: plan"); _h(18,19,"Step 3: code"); _h(20,22,"Step 4: test"); _h(23,38,"Project: guessing game"); _h(39,42,"More practice"); _h(43,46,"Mistakes"); _h(47,48,"Habits")
