from scenes_f import *
COLS=[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P]
def kv(u,pairs,x0,y0,a,st,sd,w=220,h=80,size=30):
    for i,(k,v) in enumerate(pairs):
        y=y0+i*(h+14); chip(x0,y,x0+w,y+h,BLUE_P,u,a+i*st,sd+i*2,k,size,'m'); chip(x0+w+10,y,x0+2*w+10,y+h,GREEN_P,u,a+0.03+i*st,sd+i*2+1,v,size,'m')
def b01(t,u):
    text(640,110,"Many values",'b',100,ORANGE,P(t,0.2,1.6))
    for i,s in enumerate(["thousands of contacts","hundreds of items","dozens of players"]): chip(40+i*410,250,400+i*410,350,[BLUE_P,GREEN_P,PURPLE_P][i],u,0.15+i*0.2,10000+i,s,28,'b')
    T(640,470,"programs rarely work with just one value",u,0.75,'b',40,INK); T(640,545,"collections keep many values together",u,0.88,'h',36,GRAY)
def b02(t,u):
    items=["What is\nprogramming","Variables\n+ types","Conditions","Loops","Functions","Collections\n(here)","Bugs +\ndebugging","Problem\nsolving","Go\nlanguage"]
    cols=[GREEN_P,GREEN_P,GREEN_P,GREEN_P,GREEN_P,ORANGE_P,BLUE_P,YEL_P,ORANGE_P]
    for i,s in enumerate(items): box(8+i*140,230,140+i*140,370,cols[i],P(u,0.04+i*0.07,0.12+i*0.07),10010+i,s,20,'b',P(u,0.08+i*0.07,0.18+i*0.07),r=1)
    T(640,470,"video 6: collections",u,0.75,'b',44,ORANGE); T(640,540,"then bugs, debugging and more",u,0.88,'h',36,GRAY)
def b03(t,u): checklist(u,["1. why we need collections","2. lists: index, add, remove, loop","3. dictionaries: key and value pairs","4. lists vs dictionaries","5. Python vs Go, mistakes, a quiz"],150,130,85,0.05,0.14,BLUE_P,30)
def b04(t,u):
    code(t,u,[("name1 = \"Asha\"",G),("name2 = \"Ravi\"",G),("name3 = \"Meena\"",G),("name4 = \"Kiran\"",G),("name5 = \"Divya\"   # ...500 more?",G)],(40,130,640,400),0.06,0.12)
    chip(700,150,1240,250,RED_P,u,0.6,10020,"500 students = 500 variables",26,'b'); chip(700,290,1240,390,YEL_P,u,0.72,10021,"you cannot loop over them",28,'b'); T(640,520,"there must be a smarter way",u,0.88,'b',42,ORANGE)
def b05(t,u):
    box(340,125,940,225,GREEN_P,P(u,0.05,0.2),10030,"collection",56,'b',P(u,0.12,0.25),r=14)
    chip(60,300,620,400,BLUE_P,u,0.35,10031,"one variable, many values",32,'b'); chip(660,300,1220,400,YEL_P,u,0.5,10032,"shopping list, phone book",32,'b')
    chip(160,470,600,560,GREEN_P,u,0.7,10033,"list",44,'m'); chip(680,470,1120,560,PURPLE_P,u,0.8,10034,"dictionary",44,'m'); T(640,610,"the two most important kinds",u,0.9,'h',32,GRAY)
def b06(t,u):
    code(t,u,[("names = [\"Asha\", \"Ravi\", \"Meena\"]",G)],(40,130,860,260),0.06,0.2)
    nrow(u,["Asha","Ravi","Meena"],160,360,300,120,[BLUE_P,GREEN_P,YEL_P],0.35,0.1,10040,40)
    chip(900,150,1250,240,YEL_P,u,0.55,10044,"square brackets",30,'b'); T(640,540,"ordered: items keep their order",u,0.85,'b',40,ORANGE)
def b07(t,u):
    cw(u,[("prices = [10, 20, 30]",BLUE_P),("flags = [True, False, True]",GREEN_P),("mixed = [\"Asha\", 25, True]",YEL_P)],10050,60,150,1160,100,20,0.06,0.2,38)
    T(640,520,"possible, but keep the same kind together",u,0.8,'b',38,ORANGE); T(640,590,"it keeps your code predictable",u,0.9,'h',34,GRAY)
def b08(t,u):
    nrow(u,["Asha","Ravi","Meena"],160,200,300,120,[BLUE_P,GREEN_P,YEL_P],0.05,0.12,10060,40)
    for i,s in enumerate(["0","1","2"]): chip(160+i*314+80,350,160+i*314+220,430,ORANGE_P,u,0.4+i*0.12,10064+i,s,48,'b')
    T(640,500,"index = the position number",u,0.7,'b',40,INK); T(640,580,"the first item is index 0, not 1",u,0.88,'b',44,RED)
def b09(t,u):
    chip(60,140,600,240,BLUE_P,u,0.05,10070,"index = steps from the start",32,'b')
    nrow(u,["0 steps","1 step","2 steps"],660,140,180,100,[GREEN_P,YEL_P,PURPLE_P],0.2,0.12,10071,30)
    chip(160,330,1120,430,YEL_P,u,0.6,10075,"first item: zero steps away",38,'b'); T(640,540,"odd at first, you get used to it quickly",u,0.85,'h',36,GRAY)
def b10(t,u):
    code(t,u,[("names[0]     # Asha",G),("names[2]     # Meena",G),("names[-1]    # Meena (the last)",G)],(40,130,700,360),0.06,0.18)
    nrow(u,["Asha","Ravi","Meena"],730,150,160,100,[BLUE_P,GREEN_P,YEL_P],0.5,0.1,10080,30); chip(730,300,1240,390,GREEN_P,u,0.8,10084,"-1 = always the last",32,'b')
def b11(t,u):
    code(t,u,[("names[1] = \"Ravi Kumar\"",G),("print(names)",G),("[\"Asha\", \"Ravi Kumar\", \"Meena\"]",W_)],(40,130,720,350),0.06,0.18)
    chip(780,160,1240,260,GREEN_P,u,0.55,10085,"one item replaced",32,'b'); chip(780,300,1240,400,YEL_P,u,0.7,10086,"mutable = changeable",32,'b')
def b12(t,u):
    code(t,u,[("len(names)       # 3",G),("names[len(names) - 1]   # last",G)],(40,130,760,300),0.06,0.2)
    chip(820,150,1240,250,BLUE_P,u,0.5,10087,"len = how many",34,'b'); chip(160,400,1120,500,RED_P,u,0.7,10088,"last valid index = length - 1",42,'b'); T(640,590,"remember it, avoid the #1 list mistake",u,0.88,'h',34,GRAY)
def b13(t,u):
    code(t,u,[("names.append(\"Kiran\")",G),("# [\"Asha\",\"Ravi\",\"Meena\",\"Kiran\"]",G)],(30,130,800,300),0.06,0.2)
    nrow(u,["Asha","Ravi","Meena","Kiran"],60,380,280,110,[BLUE_P,GREEN_P,YEL_P,ORANGE_P],0.4,0.1,10090,34); T(640,560,"the new item sits at index 3",u,0.88,'b',38,ORANGE)
def b14(t,u):
    code(t,u,[("names.insert(0, \"Divya\")   # first",G),("names.remove(\"Ravi\")       # delete",G),("last = names.pop()        # take the last",G)],(30,130,800,360),0.06,0.15)
    chip(860,150,1250,240,BLUE_P,u,0.5,10095,"insert: at a position",28,'b'); chip(860,270,1250,360,RED_P,u,0.62,10096,"remove: by value",28,'b'); chip(860,390,1250,480,YEL_P,u,0.74,10097,"pop: last, handed back",26,'b')
def b15(t,u):
    code(t,u,[("\"Asha\" in names    # True",G),("\"Zoya\" in names    # False",G),("if name in banned:",G),("    block(name)",G)],(40,130,720,370),0.06,0.14)
    chip(780,160,1240,260,GREEN_P,u,0.6,10098,"in: is it inside?",34,'b'); chip(780,300,1240,400,YEL_P,u,0.75,10099,"pairs with if",36,'b')
def b16(t,u):
    code(t,u,[("sorted([3, 1, 2])   # [1, 2, 3]",G),("sorted(names)       # A to Z",G),("min([3, 1, 2])      # 1",G),("max([3, 1, 2])      # 3",G)],(40,130,740,370),0.06,0.14)
    chip(800,160,1240,260,BLUE_P,u,0.55,10100,"smallest to largest",30,'b'); chip(800,300,1240,400,GREEN_P,u,0.7,10101,"text: alphabetical",30,'b')
def b17(t,u):
    code(t,u,[("for name in names:",G),("    print(name)",G),("Asha",W_),("Ravi",W_),("Meena",W_)],(40,130,640,400),0.06,0.12)
    chip(700,150,1240,250,GREEN_P,u,0.55,10102,"visits every item, in order",28,'b'); chip(700,290,1240,390,YEL_P,u,0.68,10103,"no indexes, no counting",30,'b'); T(640,520,"3 items or 3 million: the same code",u,0.85,'b',36,ORANGE)
def b18(t,u):
    code(t,u,[("prices = [10, 20, 30]",G),("total = 0",G),("for price in prices:",G),("    total += price",G),("print(sum(prices))   # 60",G)],(30,130,720,400),0.06,0.12)
    vb(800,170,"total","60",GREEN_P,u,0.7,10104,280,130,56); chip(780,360,1240,450,YEL_P,u,0.82,10105,"sum() does it in one word",26,'b')
def b19(t,u):
    code(t,u,[("marks = [35, 80, 55, 90]",G),("passed = []",G),("for mark in marks:",G),("    if mark >= 40:",G),("        passed.append(mark)",G)],(30,130,720,420),0.06,0.12)
    chip(780,160,1240,260,BLUE_P,u,0.6,10106,"empty list to start",30,'b'); vb(820,330,"passed","[80, 55, 90]",GREEN_P,u,0.8,10107,420,110,40)
def b20(t,u):
    code(t,u,[("for i, name in enumerate(names):",G),("    print(i + 1, name)",G),("1 Asha",W_),("2 Ravi",W_),("3 Meena",W_)],(30,130,740,400),0.06,0.12)
    chip(800,160,1240,260,GREEN_P,u,0.6,10108,"item + its position",32,'b'); chip(800,300,1240,400,YEL_P,u,0.75,10109,"a numbered leaderboard",28,'b')
def b21(t,u):
    code(t,u,[("names[:2]    # first two",G),("names[1:]    # skip the first",G),("names[1:3]   # index 1 and 2",G)],(40,130,700,330),0.06,0.18)
    nrow(u,["Asha","Ravi","Meena"],730,150,150,100,[BLUE_P,GREEN_P,YEL_P],0.5,0.1,10110,30); chip(740,300,1240,390,YEL_P,u,0.8,10114,"stop is not included",30,'b'); T(640,500,"just like range",u,0.88,'b',40,ORANGE)
def b22(t,u):
    chip(60,140,600,240,BLUE_P,u,0.05,10115,"list: find by position",34,'b'); chip(680,140,1220,240,GREEN_P,u,0.25,10116,"phone number of Asha?",32,'b')
    chip(160,330,1120,430,RED_P,u,0.5,10117,"searching the whole list: slow and clumsy",34,'b'); chip(260,480,1020,570,YEL_P,u,0.75,10118,"a better tool: the dictionary",40,'b')
def b23(t,u):
    kv(u,[("key","value"),("Asha","98"),("Ravi","76")],60,140,0.1,0.15,10120,260,90,38)
    chip(660,140,1220,230,YEL_P,u,0.5,10130,"a pair: key + value",32,'b'); chip(660,260,1220,350,BLUE_P,u,0.62,10131,"word = meaning",32,'b'); chip(660,380,1220,470,GREEN_P,u,0.74,10132,"name = number",32,'b')
def b24(t,u):
    code(t,u,[("phone = {",G),("    \"Asha\": 98,",G),("    \"Ravi\": 76",G),("}",G)],(40,130,640,370),0.06,0.15)
    chip(700,150,1240,240,BLUE_P,u,0.5,10133,"curly braces { }",34,'b'); chip(700,270,1240,360,GREEN_P,u,0.62,10134,"key : value",36,'b'); chip(700,390,1240,480,YEL_P,u,0.74,10135,"each key only once",30,'b')
def b25(t,u):
    code(t,u,[("phone[\"Asha\"]    # 98",G),("phone[\"Ravi\"]    # 76",G)],(40,130,640,300),0.06,0.2)
    chip(700,150,1240,250,GREEN_P,u,0.5,10136,"look up by key",34,'b'); chip(160,380,1120,470,YEL_P,u,0.7,10137,"instant, however big it is",40,'b'); T(640,560,"no loops needed",u,0.88,'b',38,ORANGE)
def b26(t,u):
    code(t,u,[("phone[\"Meena\"] = 55     # adds",G),("phone[\"Asha\"] = 99      # updates",G)],(30,130,740,300),0.06,0.2)
    chip(800,150,1240,250,GREEN_P,u,0.5,10138,"new key: adds",34,'b'); chip(800,290,1240,390,YEL_P,u,0.65,10139,"existing key: updates",30,'b'); T(640,480,"same line does both",u,0.85,'b',40,ORANGE)
def b27(t,u):
    code(t,u,[("del phone[\"Ravi\"]",G),("\"Meena\" in phone       # True",G),("phone.get(\"Zoya\")      # None",G)],(30,130,740,350),0.06,0.15)
    chip(800,150,1240,240,RED_P,u,0.5,10140,"del: remove a pair",32,'b'); chip(800,270,1240,360,BLUE_P,u,0.62,10141,"in: does the key exist?",28,'b'); chip(800,390,1240,480,GREEN_P,u,0.74,10142,"get: no crash if missing",28,'b')
def b28(t,u):
    code(t,u,[("for name, number in phone.items():",G),("    print(name, number)",G),("Asha 98",W_),("Meena 55",W_)],(30,130,760,370),0.06,0.14)
    chip(820,150,1240,240,GREEN_P,u,0.55,10143,"items(): key + value",28,'b'); chip(820,270,1240,360,BLUE_P,u,0.68,10144,"keys(): only keys",30,'b'); chip(820,390,1240,480,YEL_P,u,0.8,10145,"values(): only values",28,'b')
def b29(t,u):
    code(t,u,[("students = [",G),("  {\"name\": \"Asha\", \"marks\": 90},",G),("  {\"name\": \"Ravi\", \"marks\": 75},",G),("]",G)],(20,130,780,370),0.06,0.15)
    chip(830,150,1250,250,BLUE_P,u,0.55,10146,"each student: a dict",28,'b'); chip(830,290,1250,390,GREEN_P,u,0.7,10147,"the class: a list",30,'b'); T(640,480,"this is the shape of JSON data",u,0.88,'b',38,ORANGE)
def b30(t,u):
    code(t,u,[("students[0][\"name\"]    # Asha",G),("",W_),("for s in students:",G),("    print(s[\"name\"], s[\"marks\"])",G)],(30,130,760,370),0.06,0.15)
    chip(820,160,1250,260,BLUE_P,u,0.6,10148,"1. pick by index",32,'b'); chip(820,300,1250,400,GREEN_P,u,0.75,10149,"2. pick the field",32,'b')
def b31(t,u):
    chip(60,130,600,220,BLUE_P,u,0.05,10150,"list",56,'m'); chip(680,130,1220,220,GREEN_P,u,0.2,10151,"dictionary",56,'m')
    for i,(a,b) in enumerate([("order matters","look up by label"),("similar items","phone book"),("names, prices","settings, profiles")]):
        y=270+i*110; chip(60,y,600,y+88,WHITE,u,0.35+i*0.12,10152+i*2,a,32,'b'); chip(680,y,1220,y+88,WHITE,u,0.4+i*0.12,10153+i*2,b,32,'b')
def b32(t,u):
    chip(60,150,600,250,BLUE_P,u,0.05,10160,"tuple",56,'m'); chip(680,150,1220,250,GREEN_P,u,0.2,10161,"set",56,'m')
    chip(60,300,600,400,WHITE,u,0.4,10162,"a list that cannot change",30,'h'); chip(680,300,1220,400,WHITE,u,0.5,10163,"unique items only",32,'h')
    chip(160,470,1120,560,YEL_P,u,0.7,10164,"lists and dicts cover most daily needs",36,'b')
def b33(t,u):
    code(t,u,[("visitors = [\"Asha\",\"Ravi\",\"Asha\",\"Meena\"]",G),("set(visitors)",G),("# {\"Asha\", \"Ravi\", \"Meena\"}",G)],(30,130,860,340),0.06,0.15)
    chip(80,420,1200,510,GREEN_P,u,0.7,10165,"duplicates vanish: count unique visitors",34,'b')
def b34(t,u):
    code(t,u,[("// Go",GREY_T),("names := []string{\"Asha\", \"Ravi\"}",G),("fmt.Println(names[0])   // Asha",G),("fmt.Println(len(names)) // 2",G)],(20,125,780,380),0.06,0.15)
    chip(830,150,1250,240,BLUE_P,u,0.55,10166,"array: fixed size",30,'b'); chip(830,270,1250,360,GREEN_P,u,0.68,10167,"slice: can grow",32,'b'); chip(830,390,1250,480,YEL_P,u,0.8,10168,"use slices",36,'b')
def b35(t,u):
    code(t,u,[("// Go",GREY_T),("names = append(names, \"Kiran\")",G)],(20,130,860,280),0.06,0.2)
    chip(80,360,1200,450,YEL_P,u,0.55,10169,"assign the result back to names",38,'b'); chip(80,480,1200,560,GREEN_P,u,0.75,10170,"length: len(names), like Python",34,'b')
def b36(t,u):
    code(t,u,[("// Go",GREY_T),("phone := map[string]int{}",G),("phone[\"Asha\"] = 98",G),("fmt.Println(phone[\"Asha\"])",G)],(20,125,760,370),0.06,0.15)
    chip(820,160,1250,260,BLUE_P,u,0.55,10171,"map[key]value",34,'b'); chip(820,300,1250,400,GREEN_P,u,0.7,10172,"square brackets, like Python",26,'b')
def b37(t,u):
    code(t,u,[("// Go",GREY_T),("value, ok := phone[\"Asha\"]",G),("if ok {",G),("    // the key exists",G),("}",G)],(20,125,760,400),0.06,0.13)
    chip(820,160,1250,260,YEL_P,u,0.6,10173,"missing key: zero value",30,'b'); chip(820,300,1250,400,GREEN_P,u,0.75,10174,"ok tells you if it exists",26,'b')
def b38(t,u):
    hd=["","Python","Go"]; xs=[(40,300),(320,780),(800,1250)]
    for k,h in enumerate(hd):
        if h: chip(xs[k][0],125,xs[k][1],185,ORANGE_P,u,0.03,10180+k,h,34,'b')
    rows=[("ordered","list","slice"),("pairs","dict","map"),("make","[ ]  { }","[]string{ } map[..]"),("add","append()","append()"),("count","len()","len()")]
    for i,r in enumerate(rows):
        y=205+i*76
        for k in range(3): chip(xs[k][0],y,xs[k][1],y+62,[YEL_P,BLUE_P,GREEN_P][k],u,0.1+i*0.14+k*0.02,10185+i*3+k,r[k],26 if k else 30,'b' if k==0 else 'm')
    T(640,606,"both count from zero",u,0.92,'b',34,ORANGE)
def b39(t,u):
    code(t,u,[("cart = []",G),("cart.append({\"item\": \"pen\", \"price\": 10})",G),("total = 0",G),("for c in cart:",G),("    total += c[\"price\"]",G)],(20,130,860,420),0.06,0.12)
    chip(900,170,1250,270,GREEN_P,u,0.7,10200,"every online shop",28,'b')
def b40(t,u):
    code(t,u,[("counts = {}",G),("for word in words:",G),("    if word in counts:",G),("        counts[word] += 1",G),("    else:",G),("        counts[word] = 1",G)],(30,125,760,470),0.06,0.1)
    chip(820,170,1250,270,BLUE_P,u,0.7,10201,"each word + how often",26,'b'); chip(820,310,1250,410,YEL_P,u,0.8,10202,"where search starts",28,'b')
def b41(t,u):
    cw(u,[("type a name: get the number, instantly",BLUE_P),("add a contact:  phone[name] = number",GREEN_P),("update a number:  same line",YEL_P),("delete a contact:  del phone[name]",PURPLE_P)],10210,60,140,1160,90,16,0.06,0.17,30,'b'); T(640,610,"the core of a contacts app",u,0.9,'b',34,ORANGE)
def b42(t,u):
    code(t,u,[("settings = {",G),("    \"theme\": \"dark\",",G),("    \"font_size\": 16,",G),("    \"language\": \"English\"",G),("}",G)],(30,130,700,420),0.06,0.12)
    chip(760,160,1250,260,BLUE_P,u,0.65,10214,"change one key = new theme",26,'b'); chip(760,300,1250,400,GREEN_P,u,0.78,10215,"every config file looks like this",24,'b')
def b43(t,u):
    code(t,u,[("names = [\"Asha\", \"Ravi\", \"Meena\"]",G),("names[3]",RED_T)],(40,130,800,270),0.06,0.2)
    chip(40,330,1240,420,RED_P,u,0.5,10216,"IndexError: list index out of range",36,'m'); chip(100,470,1180,560,GREEN_P,u,0.75,10217,"last index = len(names) - 1 = 2",38,'b')
def b44(t,u):
    code(t,u,[("phone[\"Zoya\"]",RED_T)],(40,130,700,250),0.06,0.2)
    chip(40,310,1240,400,RED_P,u,0.5,10218,"KeyError: 'Zoya'",40,'m'); chip(60,450,620,540,GREEN_P,u,0.7,10219,"check: \"Zoya\" in phone",28,'m'); chip(660,450,1220,540,YEL_P,u,0.8,10220,"or: phone.get(\"Zoya\")",28,'m')
def b45(t,u):
    wr(u,[("remove items inside the loop","build a new list of what to keep")],10221); T(640,330,"removing while looping skips items",u,0.6,'b',42,ORANGE); T(640,420,"collect what you want to keep",u,0.8,'h',36,GRAY)
def b46(t,u):
    code(t,u,[("b = a             # NOT a copy",RED_T),("b.append(1)        # a changes too!",RED_T),("b = a.copy()      # a real copy",G)],(40,130,780,360),0.06,0.17)
    chip(840,160,1240,260,YEL_P,u,0.6,10222,"both names, same list",30,'b'); chip(840,300,1240,400,GREEN_P,u,0.75,10223,".copy() or a slice",30,'b')
def b47(t,u): checklist(u,["plural names: names, prices","one kind of item per list","clear keys in dictionaries","check before you access","print a collection to see inside"],130,130,85,0.05,0.14,GREEN_P,28)
def b48(t,u):
    for i,(a,b,fc) in enumerate([("music app","a list of songs",BLUE_P),("chat app","a list of messages",GREEN_P),("map app","dictionaries of places",PURPLE_P),("bank","lists of transactions",YEL_P)]):
        x=40+(i%2)*620; y=150+(i//2)*170; chip(x,y,x+560,y+130,fc,u,0.06+i*0.18,10230+i,a+": "+b,28,'b')
    T(640,540,"real programs: lists and dictionaries, passed to functions",u,0.85,'b',32,ORANGE)
def b49(t,u):
    text(640,118,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. index of the first list item?","2. add an item to the end?","3. dictionary instead of a list, when?"]): chip(100,190+i*115,1180,280+i*115,[YEL_P,BLUE_P,GREEN_P][i],u,0.15+i*0.25,10240+i,s,32,'b')
    T(640,590,"answers in the next scene",u,0.88,'h',36,GRAY)
def b50(t,u):
    for i,s in enumerate(["1. zero","2. append","3. look up by a label"]): chip(100,140+i*130,1180,230+i*130,[YEL_P,BLUE_P,GREEN_P][i],u,0.06+i*0.25,10245+i,s,36,'b'); tick(65,185+i*130,P(u,0.12+i*0.25,0.2+i*0.25))
    T(640,580,"now you can organise many values",u,0.88,'b',42,ORANGE)
def b51(t,u):
    if u<0.5: checklist(u/0.5,["list: ordered, from zero","dictionary: key and value","loops walk through both","Go: slices and maps"],100,125,95,0.05,0.2,GREEN_P,30)
    else:
        v=(u-0.5)/0.5; play(640,190,P(v,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",v,0.2,'b',60,INK); T(640,430,"hit the bell",v,0.4,'b',48,ORANGE); T(640,520,"next: bugs and debugging",v,0.55,'b',44,BLUE); T(640,600,"search @simplestacks",v,0.75,'h',34,GRAY)
SC={f"b{i:02d}":globals()[f"b{i:02d}"] for i in range(1,52)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"b{i:02d}"]=s
_h(4,5,"Why collections"); _h(6,16,"Lists"); _h(17,21,"Looping and slicing"); _h(22,30,"Dictionaries"); _h(31,33,"List or dictionary"); _h(34,38,"Python and Go"); _h(39,42,"Real examples"); _h(43,47,"Mistakes and habits")
