from neon2d import *
import neon2d
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F2D(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def pairs2(c,u):
    rows=[("addresses + routes","ip"),("reachability","ping"),("DNS","dig"),("ports","ss"),("the application","curl")]
    for i,(a,b) in enumerate(rows):
        p=back(P(u,0.05+i*0.15,0.2+i*0.15)); y=110+i*92
        if p<=0.05: continue
        col=[CY,GR,YE,MG,PU][i]; c.rect((120,y,1160,y+74),14,PANEL,col+(200,),2)
        if p>0.85: c.text(160,y+37,a,F("inter",28),TX,'lm'); c.text(1120,y+37,b,F("mono",32),col,'rm')
def b01(c,t,u):
    hero(c,t,u,"compose",None,CY,170,190); c.text(640,340,typed("many containers, one file, one command",P(u,0.25,0.5)),F("inter",36),TX)
    pillrow(c,u,["services","networks","volumes","health"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Docker series",F("inter",38),CY)
    L=[("01  Docker basics",DIM),("02  Docker Compose",GR),("03  Dockerfile best practices",DIM),("04  Networks + volumes deep dive",DIM),("05  Docker security + CI",DIM)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12)); y=150+i*88
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+68),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+34,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  why Compose exists","2  the compose file, service by service","3  networks, volumes, env files","4  start order and health checks","5  daily commands + troubleshooting"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): bul(c,u,["docker run ... web   (ports, env, volumes)","docker run ... db    (volume, password)","docker run ... cache (network)","run in order, remember it all"],title="Three apps by hand",mono=True,size=22,step=0.2)
def b05(c,t,u): cards(c,u,[("one file","describes every\nservice",CY),("one command","docker compose\nup",GR),("one setup","same for the\nwhole team",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=26,gap=30)
b06=F2D("compose.yaml",["services:","  web:","    ...","  db:","    ...","volumes:","  pgdata:","networks:","  back:"],fs=24,col=CY)
def b07(c,t,u): bul(c,u,["2 spaces, never tabs","a dash starts a list item","colon: key and value","one wrong space breaks the file"],title="YAML rules",size=30,step=0.2,mark="tick")
b08=F2D("compose.yaml",["services:","  web:","    image: nginx","    ports:","      - \"8080:80\"","","# docker compose up"],fs=26,col=GR)
b09=F2D("compose.yaml",["services:","  web:","    build: .","","  # or, more control:","    build:","      context: ./app","      dockerfile: Dockerfile.dev"],fs=24,col=CY)
def b10(c,t,u): cards(c,u,[("ports","published to the host\nopen it on localhost",CY),("expose","only a note\nfor other containers",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
b11=F2D("compose.yaml",["    environment:","      APP_MODE: dev","      DB_HOST: db","      API_KEY: ${API_KEY}","","# ${API_KEY} comes from your shell or .env"],fs=24,col=YE)
b12=F2D(".env",["POSTGRES_PASSWORD=change-me","API_KEY=abc123","","# next to compose.yaml","# never commit real secrets"],fs=26,col=YE)
b13=F2D("compose.yaml",["  db:","    image: postgres:16","    environment:","      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}","","# web connects to host:  db"],fs=24,col=GR)
def b14(c,t,u):
    for i,(s,x,col) in enumerate([("web",200,CY),("db",640,GR),("cache",1080,YE)]):
        p=back(P(u,0.05+i*0.15,0.25+i*0.15))
        if p>0.05: c.glowrect((x-130,230,x+130,330),18,col,10,0.3); c.rect((x-130,230,x+130,330),18,PANEL,col,3); (c.text(x,280,s,F("inter",34),col) if p>0.85 else None)
    if u>0.5:
        c.rect((60,170,1220,390),24,(0,0,0,0),CY+(120,),2); c.text(640,195,"default network:  reach each other by service name",F("interm",24),CY)
    if u>0.7: c.text(640,470,"front network  +  back network  =  hide the database",F("inter",32),YE)
b15=F2D("compose.yaml",["  db:","    volumes:","      - pgdata:/var/lib/postgresql/data","","volumes:","  pgdata:","","# data survives down + up"],fs=24,col=CY)
b16=F2D("compose.yaml",["  web:","    build: .","    volumes:","      - ./src:/app","","# edit on your laptop,","# the container sees it instantly"],fs=24,col=GR)
def b17(c,t,u): cards(c,u,[("depends_on","waits for the\ncontainer to START",CY),("but the db process","may not be ready\nweb can still fail",RD)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=26,gap=60)
b18=F2D("compose.yaml",["  db:","    healthcheck:","      test: [\"CMD\",\"pg_isready\",\"-U\",\"postgres\"]","      interval: 5s","      retries: 5","  web:","    depends_on:","      db:","        condition: service_healthy"],fs=20,col=YE)
def b19(c,t,u): cards(c,u,[("no","never restart",DIM),("on-failure","only after errors",YE),("unless-stopped","after crash + reboot",GR),("always","always restart",CY)],4,y0=150,y1=420,step=0.14,tsize=28,ssize=22,gap=18)
b20=T([("cmd","docker compose up -d"),("out","Network app_default  Created\nContainer app-db-1   Started\nContainer app-web-1  Started",CY),("cmd","docker compose down"),("out","down -v also deletes volumes!",RD)],fs=22)
b21=T([("cmd","docker compose ps"),("out","NAME        SERVICE  STATUS        PORTS\napp-web-1   web      running       0.0.0.0:8080->80\napp-db-1    db       running (healthy)",CY),("cmd","docker compose logs -f web"),("out","(illustrative output)",DIM)],fs=20)
b22=T([("cmd","docker compose exec web bash"),("cmd","exit","root@web:/# "),("cmd","docker compose run --rm web pytest"),("out","one-off container: migrations, tests, scripts",YE)],fs=21)
b23=T([("cmd","docker compose build"),("cmd","docker compose up -d --build"),("cmd","docker compose pull"),("out","only changed services are recreated",GR)],fs=24)
b24=T([("cmd","docker compose stop"),("cmd","docker compose start"),("cmd","docker compose restart web"),("out","stop keeps containers, down removes them",YE)],fs=24)
b25=T([("cmd","docker compose up -d --scale web=3"),("out","app-web-1  app-web-2  app-web-3",CY),("out","do not publish one fixed host port",YE),("out","put a load balancer in front",GR)],fs=22)
b26=F2D("compose.yaml",["  adminer:","    image: adminer","    profiles: [\"debug\"]","    ports: [\"8081:8080\"]","","# docker compose --profile debug up"],fs=24,col=MG)
def b27(c,t,u): cards(c,u,[("compose.yaml","base settings",CY),("compose.override.yaml","developer extras\n(auto merged)",GR),("-f file1 -f file2","choose files",YE)],3,y0=150,y1=420,step=0.2,tsize=28,ssize=24,gap=30)
b28=T([("cmd","docker compose -p shop up -d"),("out","shop-web-1   shop-db-1",CY),("out","same folder, two stacks:\ndifferent project names",YE)],fs=24)
b29=F2D("compose.yaml",["  web:","    deploy:","      resources:","        limits:","          memory: 512M","          cpus: \"1.0\""],fs=26,col=YE)
def b30(c,t,u): cards(c,u,[("web","built from\nDockerfile",CY),("db","postgres:16\nvolume + health",GR),("cache","redis:7\nimage only",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=26,gap=30)
b31=T([("cmd","docker compose up -d --build"),("cmd","docker compose ps"),("out","web    running\ndb     running (healthy)\ncache  running",CY),("cmd","curl localhost:8000"),("out","app answers   (illustrative)",GR)],fs=21)
def b32(c,t,u): bul(c,u,["add data in the app","docker compose down","docker compose up -d","data is still there"],title="Prove the volume works",size=30,step=0.2,mark="tick")
b33=T([("cmd","docker compose config"),("out","services:\n  web:\n    environment:\n      API_KEY: abc123   (filled in)",CY),("out","reports YAML errors, shows final values",YE)],fs=22)
b34=T([("out","Bind for 0.0.0.0:8080 failed: port is already allocated",RD),("cmd","sudo ss -tlnp | grep 8080"),("cmd","# change the left side:  \"8081:80\""),("out","host port : container port",YE)],fs=20)
def b35(c,t,u): bul(c,u,["web crashes: cannot connect to db","db was still starting","add a healthcheck to db","depends_on: service_healthy"],title="Database not ready",size=28,step=0.2,mark="tick")
def b36(c,t,u): bul(c,u,["check .env name and location","docker compose config shows the value","shell variables override .env","fix the source, then recreate"],title="A variable is empty",size=27,step=0.2,mark="tick")
b37=T([("out","edited the Dockerfile, but nothing changed",YE),("cmd","docker compose up -d --build"),("cmd","docker compose build --no-cache"),("out","compose had reused the old image",GR)],fs=22)
b38=T([("out","Found orphan containers for this project",YE),("cmd","docker compose down --remove-orphans"),("cmd","docker system prune"),("out","read the warning first",RD)],fs=22)
def b39(c,t,u): cards(c,u,[("Compose","dev, testing,\none server",GR),("Kubernetes","big multi-server\nsystems",CY)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=28,gap=60)
def b40(c,t,u): bul(c,u,["secrets in .env, outside Git","pin image versions","publish only needed ports","separate networks, hide the db","update images regularly"],title="Security habits",size=27,step=0.16,mark="tick")
b41=T([("out","up -d      start\ndown       stop + remove\nps         status\nlogs -f    output",CY),("out","exec       a shell\nbuild      rebuild\nconfig     validate\nrun --rm   one-off job",GR)],fs=24)
b42=T([("cmd","docker compose up -d"),("cmd","docker compose ps"),("out","web  running    db  running",CY),("cmd","curl localhost:8080"),("out","<h1>It works!</h1>   (illustrative output)",GR)],fs=22)
b43=T([("cmd","docker compose logs --tail 10"),("cmd","docker compose exec db psql -U postgres"),("cmd","docker volume ls"),("out","local   app_pgdata",CY)],fs=22)
b44=T([("cmd","docker compose down"),("out","containers + network removed",CY),("cmd","docker volume ls"),("out","app_pgdata   still there",GR),("out","down -v only when you want to delete the data",RD)],fs=22)
def b45(c,t,u): pairs(c,u,[("tabs in the YAML","two spaces"),("localhost between services","use the service name"),("db without a volume","declare a volume")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. What does down -v delete?","2. How does web reach the database?","3. Which key waits for a healthy service?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  the volumes + their data","2.  by service name:  db","3.  depends_on + service_healthy"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",28),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["one file, all services","up starts, down stops","volumes, env files, health checks"],title="Recap",size=28,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Dockerfile best practices",F("inter",34),YE)
        if u>0.85: c.text(640,490,"and multi-stage builds",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon2d.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon2d.BASE); neon2d.SC[sid](c,t,u); chrome(c,sid); return c.out()
