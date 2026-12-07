from scenes_t import *
from scenes_h import rows,srv,brw,biglock,spy,RED_P,BROWN_P
MC={'GET':BLUE_P,'POST':GREEN_P,'PUT':YEL_P,'PATCH':PURPLE_P,'DELETE':RED_P}
def a01(t,u):
    text(640,100,"REST APIs",'b',110,ORANGE,P(t,0.2,1.4))
    for i,s in enumerate(["weather app","maps app","food delivery app"]):
        y=190+i*100; chip(60,y,380,y+70,[BLUE_P,GREEN_P,YEL_P][i],u,0.1+i*0.12,1600+i,s,32,'b'); arrow((390,y+35),(880,330),P(u,0.3+i*0.1,0.45+i*0.1),GRAY,4,1610+i)
    srv(u,0.4,1000,330,1620,"server"); T(640,540,"how do they ask for data?  with an API",u,0.7,'b',42,ORANGE)
def a02(t,u):
    items=["Networks","IP","DNS","TCP/UDP","Ports","OSI","HTTPS","REST\n(here)"]
    for i,s in enumerate(items): box(20+i*155,230,165+i*155,360,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P,BLUE_P,GREEN_P,YEL_P][i],P(u,0.04+i*0.08,0.12+i*0.08),1630+i,s,22,'b',P(u,0.08+i*0.08,0.18+i*0.08),r=14)
    T(640,490,"we reuse the HTTP conversation to build APIs",u,0.75,'b',38,ORANGE)
def a03(t,u):
    for i,(s,fc) in enumerate([("1. What is an API?",BLUE_P),("2. What REST means: resources and URLs",GREEN_P),("3. HTTP methods and JSON",YEL_P),("4. Status codes, headers, security",ORANGE_P),("5. REST rules and good design",PURPLE_P),("6. A demo and a quiz",BLUE_P)]): chip(200,95+i*88,1080,165+i*88,fc,u,0.04+i*0.13,1640+i,s,32,'b')
# ---------- what is an API
def a04(t,u):
    brw(u,0.04,130,320,1650,"You"); box(480,230,800,380,ORANGE_P,P(u,0.15,0.3),1651,"Waiter\n= the API",36,'b',P(u,0.22,0.38),r=18); srv(u,0.2,1150,320,1652,"Kitchen (server)")
    chip(440,120,840,190,YEL_P,u,0.35,1653,"the menu = what you can ask",28,'b')
    arrow((270,290),(470,290),P(u,0.5,0.6),ORANGE,5,1654); arrow((810,290),(1040,290),P(u,0.58,0.68),ORANGE,5,1655); arrow((1040,350),(810,350),P(u,0.68,0.78),GREEN,5,1656); arrow((470,350),(270,350),P(u,0.75,0.85),GREEN,5,1657)
    T(640,520,"you never walk into the kitchen",u,0.85,'b',42,INK)
def a05(t,u):
    T(640,130,"API = Application Programming Interface",u,0.05,'b',42,INK)
    chip(80,230,560,330,BLUE_P,u,0.2,1660,"if you ask in this exact way",34,'b'); arrow((570,280),(710,280),P(u,0.4,0.5),GRAY,6,1661); chip(720,230,1200,330,GREEN_P,u,0.45,1662,"I answer in this exact way",34,'b')
    T(640,450,"it is a contract",u,0.65,'b',52,ORANGE); T(640,530,"you do not need to know how the kitchen works",u,0.8,'h',34,GRAY)
def a06(t,u):
    brw(u,0.04,140,290,1670,"App (client)"); srv(u,0.08,1140,290,1671,"Weather server")
    arrow((290,240),(990,240),P(u,0.3,0.45),ORANGE,6,1672); T(640,200,"request:  GET /weather?city=Pune",u,0.35,'b',32,ORANGE)
    arrow((990,340),(290,340),P(u,0.55,0.7),GREEN,6,1673); T(640,395,"response:  200 OK  +  JSON",u,0.6,'b',32,GREEN)
    chip(240,490,1040,560,YEL_P,u,0.8,1674,"web API: program talks to program, over HTTP",32,'b')
def a07(t,u):
    text(640,150,"REST",'b',120,ORANGE,P(t,0.2,1.2)); T(640,290,"Representational State Transfer",u,0.1,'b',46,INK)
    chip(120,370,560,450,GREEN_P,u,0.3,1680,"a style: a set of rules",32,'b'); tick(90,410,P(u,0.36,0.44),0)
    chip(720,370,1160,450,RED_P,u,0.5,1681,"not a program",32,'b'); cross(690,410,P(u,0.56,0.64),1)
    chip(720,480,1160,560,RED_P,u,0.65,1682,"not a protocol",32,'b'); cross(690,520,P(u,0.7,0.78),2)
    T(340,520,"RESTful API =\nan API that follows the rules",u,0.8,'h',32,GRAY)
def a08(t,u):
    for i,s in enumerate(["users","products","orders","photos","messages"]):
        r,c=divmod(i,3); x=100+c*370 if r==0 else 280+c*370; y=140+r*160; box(x,y,x+300,y+110,[BLUE_P,GREEN_P,YEL_P,PURPLE_P,ORANGE_P][i],P(u,0.06+i*0.12,0.16+i*0.12),1690+i,s,40,'b',P(u,0.1+i*0.12,0.2+i*0.12),r=16)
    T(640,500,"a resource = a thing your API manages",u,0.7,'b',40,INK); T(640,560,"each resource gets its own address",u,0.85,'b',38,ORANGE)
def a09(t,u):
    for i,(a,b) in enumerate([("/users","all users"),("/users/42","the user with number 42"),("/users/42/orders","the orders of that user")]):
        y=140+i*130; chip(80,y,560,y+90,YEL_P,u,0.06+i*0.26,1700+i,a,34,'m'); arrow((570,y+45),(680,y+45),P(u,0.14+i*0.26,0.2+i*0.26),GRAY,5,1705+i); chip(690,y,1220,y+90,GREEN_P,u,0.18+i*0.26,1710+i,b,30,'b')
def a10(t,u):
    chip(160,140,900,230,RED_P,u,0.06,1720,"/getUsers    (a verb!)",32,'m'); cross(120,185,P(u,0.14,0.22),0)
    chip(160,270,900,360,GREEN_P,u,0.3,1721,"/users    (a noun)",32,'m'); tick(120,315,P(u,0.38,0.46),1)
    chip(160,430,1120,520,YEL_P,u,0.6,1722,"the action comes from the HTTP method",34,'b')
def a11(t,u):
    chip(440,110,840,180,GRAY and WHITE,u,0.04,1730,"/users/42",32,'m')
    for i,m in enumerate(["GET","POST","PUT","PATCH","DELETE"]): box(25+i*248,260,245+i*248,370,MC[m],P(u,0.12+i*0.12,0.22+i*0.12),1731+i,m,46,'b',P(u,0.17+i*0.12,0.27+i*0.12),r=16)
    T(640,490,"same address, different method, different action",u,0.78,'b',40,ORANGE)
def meth(u,m,addr,res,note,res2=None,a=0.1):
    box(60,130,320,230,MC[m],P(u,a,a+0.1),1740,m,52,'b',P(u,a+0.05,a+0.15),r=16); chip(350,130,1220,230,WHITE,u,a+0.1,1741,addr,34,'m')
    arrow((640,238),(640,290),P(u,a+0.25,a+0.35),GRAY,5,1742); chip(60,300,1220,390,GREEN_P,u,a+0.3,1743,res,32,'m')
    if res2: chip(60,410,1220,490,RED_P,u,a+0.5,1744,res2,32,'m')
    T(640,545,note,u,0.8,'b',38,ORANGE)
def a12(t,u): meth(u,'GET',"GET  /users/42","{ \"id\": 42, \"name\": \"Anita\" }","get only reads: nothing changes on the server")
def a13(t,u): meth(u,'POST',"POST  /users     body: { \"name\": \"Ravi\" }","201 Created     { \"id\": 43, \"name\": \"Ravi\" }","the server picks the new number")
def a14(t,u): meth(u,'PUT',"PUT  /users/42     full new details","user 42 is completely replaced","send the whole thing: a missing field is gone")
def a15(t,u): meth(u,'PATCH',"PATCH  /users/42   { \"email\": \"new\" }","only the email changed; all other fields stay","put = full replacement,  patch = small change")
def a16(t,u): meth(u,'DELETE',"DELETE  /users/42","204 No Content     (user 42 removed)","after that, GET /users/42 says: not found",res2="GET /users/42   ->   404 Not Found")
def a17(t,u):
    for i,(a,b,fc) in enumerate([("Create","POST",GREEN_P),("Read","GET",BLUE_P),("Update","PUT / PATCH",YEL_P),("Delete","DELETE",RED_P)]):
        y=130+i*105; chip(200,y,600,y+80,fc,u,0.06+i*0.2,1750+i,a,38,'b'); arrow((610,y+40),(670,y+40),P(u,0.12+i*0.2,0.18+i*0.2),GRAY,5,1755+i); chip(680,y,1080,y+80,fc,u,0.14+i*0.2,1760+i,b,38,'b')
    T(640,570,"CRUD: almost every app does these four things",u,0.88,'h',34,GRAY)
def a18(t,u):
    rows(u,["Safe: does not change data  (GET)","Idempotent: many times = once  (PUT, DELETE)","POST is not: two posts can make two users"],140,1140,140,135,95,0.05,0.28,32,(GREEN_P,BLUE_P,RED_P),[1,1,0],1770)
def a19(t,u):
    tn(t,u,[("{",WHITE),("  \"id\": 43,",WHITE),("  \"name\": \"Ravi\",",WHITE),("  \"email\": \"ravi@example.com\"",WHITE),("}",WHITE)],(260,100,1020,330),0.08,0.14,note=False)
    T(640,420,"JSON = JavaScript Object Notation",u,0.7,'b',40,ORANGE); T(640,490,"names and values, as simple text",u,0.8,'h',34,GRAY); T(640,545,"humans can read it, every language can use it",u,0.9,'h',32,GRAY)
def a20(t,u): rows(u,["1  Method:  POST","2  URL:  /users","3  Headers:  extra information","4  Body:  the data  (optional)"],200,1080,125,110,85,0.05,0.2,34,(GREEN_P,BLUE_P,YEL_P,PURPLE_P),sd=1780)
def a21(t,u):
    tn(t,u,[("POST /users HTTP/1.1                   <- method + URL",WHITE),("Host: api.example.com",WHITE),("Content-Type: application/json     <- header",WHITE),("",WHITE),("{ \"name\": \"Ravi\", \"email\": \"ravi@example.com\" }   <- body",WHITE)],(30,110,1250,340),0.08,0.14,note=False)
    T(640,440,"please create a new user with these details",u,0.8,'b',40,ORANGE)
def a22(t,u): rows(u,["1  Status code:  how did it go?","2  Headers:  extra information","3  Body:  usually JSON"],200,1080,140,125,90,0.05,0.25,34,(GREEN_P,YEL_P,PURPLE_P),sd=1790)
def a23(t,u):
    rows(u,["200   OK","201   Created   (answer to a POST)","204   No Content   (common after DELETE)"],140,900,140,115,85,0.05,0.22,34,(GREEN_P,GREEN_P,GREEN_P),[1,1,1],1800); T(1070,300,"2xx\n= success",u,0.7,'b',46,GREEN)
def a24(t,u):
    rows(u,["400   Bad Request   (your data is wrong)","404   Not Found","409   Conflict   (e.g. duplicate email)"],140,900,140,115,85,0.05,0.22,32,(YEL_P,YEL_P,YEL_P),[0,0,0],1810); T(1070,300,"4xx\n= fix the\nrequest",u,0.7,'b',42,ORANGE)
def a25(t,u):
    box(40,120,620,440,YEL_P,P(u,0.05,0.2),1820,r=18); T(330,170,"401 Unauthorized",u,0.1,'b',40,INK); T(330,270,"\"who are you?\"",u,0.25,'b',44,ORANGE); T(330,360,"please log in",u,0.35,'h',34,GRAY)
    box(660,120,1240,440,RED_P,P(u,0.45,0.6),1821,r=18); T(950,170,"403 Forbidden",u,0.5,'b',40,INK); T(950,270,"\"you may not\"",u,0.6,'b',44,RED); T(950,360,"I know you, but no access",u,0.7,'h',34,GRAY)
    T(640,520,"who are you   vs   you may not",u,0.85,'b',40,INK)
def a26(t,u):
    rows(u,["500   Internal Server Error   (something broke)","503   Service Unavailable   (busy or down)"],100,900,150,130,90,0.06,0.3,32,(RED_P,RED_P),[0,0],1830); T(1070,260,"5xx\n= server\nfailed",u,0.7,'b',40,RED); T(640,500,"the mistake is not yours",u,0.85,'b',44,ORANGE)
def a27(t,u):
    chip(100,130,1180,210,WHITE,u,0.05,1840,"/users?page=2&limit=10",44,'m')
    for i,(s,fc) in enumerate([("?  starts the query",YEL_P),("page=2  page two",BLUE_P),("limit=10  ten per page",GREEN_P)]): chip(60+i*400,300,400+i*400,380,fc,u,0.3+i*0.18,1841+i,s,28,'b')
    T(640,500,"filter, sort, search, or page a list",u,0.85,'b',40,ORANGE)
def a28(t,u):
    box(40,130,620,430,BLUE_P,P(u,0.05,0.2),1850,r=18); T(330,180,"Path",u,0.1,'b',46,BLUE); T(330,270,"/users/42",u,0.2,'m',38,INK); T(330,360,"which resource",u,0.3,'b',38,INK)
    box(660,130,1240,430,GREEN_P,P(u,0.45,0.6),1851,r=18); T(950,180,"Query",u,0.5,'b',46,GREEN); T(950,270,"?sort=name&city=Pune",u,0.6,'m',30,INK); T(950,360,"shape the list",u,0.7,'b',38,INK)
    T(640,520,"path = what,   query = how",u,0.85,'b',44,ORANGE)
def a29(t,u):
    for i,(a,b) in enumerate([("Content-Type: application/json","format of the body"),("Accept: application/json","format I want back"),("Authorization: Bearer abc123","proof of identity")]):
        y=140+i*130; chip(40,y,720,y+90,YEL_P,u,0.06+i*0.26,1860+i,a,30,'m'); arrow((730,y+45),(800,y+45),P(u,0.14+i*0.26,0.2+i*0.26),GRAY,5,1865+i); chip(810,y,1240,y+90,GREEN_P,u,0.18+i*0.26,1870+i,b,30,'b')
def a30(t,u):
    chip(100,140,640,230,YEL_P,u,0.06,1880,"API key: a secret string",32,'b'); chip(680,140,1180,230,BLUE_P,u,0.2,1881,"Token: Bearer ...",32,'b')
    chip(100,290,1180,370,RED_P,u,0.4,1882,"never send them over plain HTTP",34,'b'); cross(70,330,P(u,0.46,0.54),0)
    chip(100,410,1180,490,GREEN_P,u,0.62,1883,"always use HTTPS",34,'b'); tick(70,450,P(u,0.68,0.76),1)
def a31(t,u):
    brw(u,0.04,130,280,1890); srv(u,0.08,1150,280,1891)
    arrow((270,225),(1030,225),P(u,0.25,0.4),ORANGE,5,1892); T(650,190,"request 1  +  token",u,0.3,'b',30,ORANGE)
    arrow((1030,320),(270,320),P(u,0.4,0.55),GREEN,5,1893)
    arrow((270,400),(1030,400),P(u,0.6,0.75),ORANGE,5,1894); T(650,435,"request 2  +  token again",u,0.65,'b',30,ORANGE)
    T(640,540,"the server does not remember you between requests",u,0.82,'b',38,INK)
def a32(t,u):
    brw(u,0.04,120,300,1900,"clients"); box(380,230,620,370,ORANGE_P,P(u,0.12,0.25),1901,"load\nbalancer",32,'b',P(u,0.2,0.32),r=16)
    arrow((260,300),(370,300),P(u,0.2,0.3),GRAY,5,1902)
    for i in range(3): arrow((630,300),(950,150+i*150),P(u,0.3+i*0.08,0.4+i*0.08),GRAY,4,1903+i); srv(u,0.35+i*0.08,1100,150+i*150,1910+i,f"server {i+1}")
    T(640,560,"any server can answer any request: easy to scale",u,0.82,'b',38,ORANGE)
def a33(t,u): checklist(u,["client and server are separate","requests are stateless","responses can be cached","uniform interface: same style everywhere","layers allowed, like proxies"],200,120,95,0.05,0.16,[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P],32)
def a34(t,u):
    brw(u,0.04,130,260,1920); srv(u,0.08,1150,260,1921)
    arrow((270,220),(1030,220),P(u,0.2,0.3),ORANGE,5,1922); T(650,185,"GET /users",u,0.22,'m',28,ORANGE); arrow((1030,300),(270,300),P(u,0.3,0.42),GREEN,5,1923)
    chip(300,380,980,450,YEL_P,u,0.5,1924,"Cache-Control: max-age=3600",30,'m'); chip(300,480,980,550,GREEN_P,u,0.7,1925,"reused for 1 hour: no new request",32,'b'); tick(270,515,P(u,0.76,0.84),0)
def a35(t,u):
    chip(80,150,880,240,BLUE_P,u,0.06,1930,"/v1/users   old apps keep working",32,'m'); chip(80,290,880,380,GREEN_P,u,0.3,1931,"/v2/users   new features",32,'m')
    T(1070,265,"put the version\nin the address",u,0.6,'b',36,ORANGE); T(640,500,"API changes do not break old apps",u,0.8,'b',40,INK)
def a36(t,u):
    tn(t,u,[("{",WHITE),("  \"data\": [ ...10 users... ],",WHITE),("  \"page\": 2,",WHITE),("  \"next\": \"/users?page=3\"",WHITE),("}",WHITE)],(200,110,1080,340),0.08,0.14,note=False)
    T(640,440,"never send a million users at once",u,0.75,'b',42,ORANGE); T(640,510,"a page at a time = pagination",u,0.85,'h',36,GRAY)
def a37(t,u):
    chip(160,140,1120,220,BLUE_P,u,0.06,1940,"limit: 60 requests per minute",36,'b'); chip(160,270,1120,350,RED_P,u,0.35,1941,"request 61  ->  429 Too Many Requests",36,'b'); cross(125,310,P(u,0.42,0.5),0)
    chip(160,400,1120,480,GREEN_P,u,0.62,1942,"wait a little, then try again",36,'b'); tick(125,440,P(u,0.7,0.78),1)
def a38(t,u): checklist(u,["plural nouns:  /users","use the right method","return the right status code","clear error messages","version your API","always HTTPS"],200,110,80,0.04,0.13,[BLUE_P,GREEN_P,YEL_P,ORANGE_P,PURPLE_P],32)
def a39(t,u):
    tn(t,u,[("$ curl https://api.example.com/users/42",GREEN_T),("{\"id\": 42, \"name\": \"Anita\"}",WHITE),("",WHITE),("$ curl -i https://api.example.com/users/42",GREEN_T),("HTTP/1.1 200 OK",WHITE),("Content-Type: application/json",WHITE)],(40,100,1240,400),0.06,0.12)
    T(640,490,"curl sends GET by default.   -i shows status and headers",u,0.85,'b',34,ORANGE)
def a40(t,u):
    tn(t,u,[("$ curl -X POST https://api.example.com/users \\",GREEN_T),("    -H \"Content-Type: application/json\" \\",GREEN_T),("    -d '{\"name\": \"Ravi\"}'",GREEN_T),("HTTP/1.1 201 Created",WHITE),("{\"id\": 43, \"name\": \"Ravi\"}",WHITE)],(40,100,1240,370),0.06,0.14)
    T(640,470,"201 Created: the new user exists",u,0.85,'b',40,ORANGE)
def a41(t,u):
    tn(t,u,[("$ curl -X DELETE https://api.example.com/users/42",GREEN_T),("HTTP/1.1 204 No Content",WHITE),("",WHITE),("$ curl -i https://api.example.com/users/42",GREEN_T),("HTTP/1.1 404 Not Found",WHITE)],(40,100,1240,360),0.06,0.14)
    T(640,460,"tools like Postman and the browser do the same",u,0.85,'b',38,ORANGE)
def a42(t,u):
    brw(u,0.04,130,260,1950,"Weather app"); srv(u,0.08,1150,260,1951,"Weather server")
    arrow((270,220),(1030,220),P(u,0.2,0.35),ORANGE,5,1952); T(650,185,"GET /weather?city=Pune",u,0.25,'m',28,ORANGE)
    arrow((1030,300),(270,300),P(u,0.4,0.55),GREEN,5,1953); T(650,340,"200 OK   { \"temp\": 28, \"sky\": \"sunny\" }",u,0.5,'m',26,GREEN)
    chip(340,450,940,520,YEL_P,u,0.7,1954,"the app reads the JSON and draws the sun",32,'b')
def a43(t,u):
    text(640,128,"Quick quiz: pause and answer!",'b',54,BLUE,P(u,0.04,0.16))
    for i,s in enumerate(["1. Which method creates a new resource?","2. What does status code 404 mean?","3. What does stateless mean?","4. Which header carries your token?"]): chip(100,170+i*105,1180,250+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.12+i*0.2,1960+i,s,34,'b')
def a44(t,u):
    for i,s in enumerate(["1. POST","2. Not Found","3. No memory between requests","4. Authorization"]): chip(130,130+i*105,1150,210+i*105,[YEL_P,BLUE_P,GREEN_P,PURPLE_P][i],u,0.06+i*0.2,1970+i,s,36,'b'); tick(95,170+i*105,P(u,0.12+i*0.2,0.2+i*0.2),i)
    T(640,580,"how many did you get right?",u,0.85,'b',42,ORANGE)
def a45(t,u):
    for i,(a,b) in enumerate([("REST is a protocol","a style, not a protocol"),("REST needs JSON","JSON is common, not required"),("PUT and PATCH are the same","put = replace all, patch = a part")]):
        y=130+i*150; chip(60,y,600,y+100,(255,215,210),u,0.06+i*0.26,1980+i,a,28,'b'); cross(40,y+50,P(u,0.1+i*0.26,0.18+i*0.26),i); arrow((605,y+50),(690,y+50),P(u,0.16+i*0.26,0.22+i*0.26),GRAY,4,1985+i); chip(695,y,1240,y+100,GREEN_P,u,0.2+i*0.26,1990+i,b,28,'b')
def a46(t,u): checklist(u,["API = a contract","REST = a style for web APIs","resources have URLs: nouns","methods = verbs: GET POST PUT PATCH DELETE","JSON carries the data","status codes tell the result","every request is stateless"],200,95,78,0.04,0.12,[BLUE_P,GREEN_P,YEL_P,ORANGE_P],28)
def a47(t,u):
    play(640,190,P(u,0.04,0.2)); T(640,330,"Subscribe to Simple Stacks",u,0.2,'b',60,INK)
    T(640,430,"hit the bell",u,0.4,'b',48,ORANGE); T(640,520,"next: subnetting and CIDR",u,0.55,'b',40,BLUE); T(640,600,"which topic should come after? tell me below",u,0.75,'h',34,GRAY)
SC={f"a{i:02d}":globals()[f"a{i:02d}"] for i in range(1,48)}
HEAD={}
def _h(a,b,s):
    for i in range(a,b+1): HEAD[f"a{i:02d}"]=s
_h(4,6,"What is an API?"); _h(7,10,"What is REST?"); _h(11,18,"HTTP methods"); _h(19,22,"Requests and responses"); _h(23,26,"Status codes"); _h(27,30,"Parameters, headers, security"); _h(31,34,"REST rules"); _h(35,38,"Good API design"); _h(39,42,"Demo"); _h(43,47,"Wrap up")
