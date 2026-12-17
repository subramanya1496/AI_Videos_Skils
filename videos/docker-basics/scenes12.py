from neon12 import *
import neon12
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F12(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def pairs2(c,u):
    rows=[("addresses + routes","ip"),("reachability","ping"),("DNS","dig"),("ports","ss"),("the application","curl")]
    for i,(a,b) in enumerate(rows):
        p=back(P(u,0.05+i*0.15,0.2+i*0.15)); y=110+i*92
        if p<=0.05: continue
        col=[CY,GR,YE,MG,PU][i]; c.rect((120,y,1160,y+74),14,PANEL,col+(200,),2)
        if p>0.85: c.text(160,y+37,a,F("inter",28),TX,'lm'); c.text(1120,y+37,b,F("mono",32),col,'rm')
def b01(c,t,u):
    hero(c,t,u,"docker",None,CY,200,190); c.text(640,350,typed("images · containers · volumes · compose",P(u,0.25,0.5)),F("inter",36),TX)
    pillrow(c,u,["run","build","volumes","compose"],450,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands","11  Disks, archives, cron","12  Docker basics"]
    for i,s in enumerate(L):
        col=GR if i==9 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)),2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX,'lm')
def b03(c,t,u): bul(c,u,["1  what a container is","2  images and docker run","3  ports and volumes","4  Dockerfile and build","5  Docker Compose and cleanup"],title="What we will cover",step=0.15)
def b04(c,t,u): pairs(c,u,[("works on my machine only","works everywhere"),("different versions + libs","app + environment packed")])
def b05(c,t,u): cards(c,u,[("isolated","own files,\nnetwork, processes",CY),("shared kernel","uses the\nhost's kernel",GR),("fast","starts in\nunder a second",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=24,gap=30)
def b06(c,t,u):
    for i,(ti,col,x,ls) in enumerate([("Virtual machine",RD,320,["app","libs","guest OS + kernel","hypervisor"]),("Container",GR,960,["app","libs","container engine","host OS + kernel"])]):
        p=back(P(u,0.05+i*0.25,0.3+i*0.25)); 
        if p<=0.05: continue
        c.text(x,110,ti,F("inter",34),col)
        for j,l in enumerate(ls):
            y=170+j*95; c.rect((x-230,y,x+230,y+78),12,PANEL,col+(200,),2); (c.text(x,y+39,l,F("inter",26),TX) if p>0.85 else None)
def b07(c,t,u): cards(c,u,[("image","read-only template\n= the recipe",CY),("container","running copy\n= the meal",GR)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=28,gap=60)
def b08(c,t,u): cards(c,u,[("nginx","web server",CY),("python","language",GR),("node","language",YE),("postgres","database",MG)],4,y0=150,y1=420,step=0.14,tsize=36,ssize=26,gap=18)
b09=T([("cmd","docker --version"),("out","Docker version 27.x   (illustrative)",DIM),("cmd","docker run hello-world"),("out","Hello from Docker!\nThis message shows that your installation works.",GR)],fs=22)
b10=T([("cmd","docker run nginx"),("out","Unable to find image 'nginx:latest' locally\nPulling from library/nginx ...",YE),("out","nginx: ready for start up",CY),("out","Ctrl+c   stops it",DIM)],fs=22)
b11=T([("cmd","docker run -d --name web nginx"),("out","9f3c2a7b1d4e...   (container ID)",CY),("out","-d  detached (background)\n--name  choose a name",YE)],fs=22)
def b12(c,t,u):
    for i,(s,sub,col,x) in enumerate([("host","port 8080",CY,230),("container","port 80",GR,1050)]):
        p=back(P(u,0.05+i*0.2,0.25+i*0.2))
        if p>0.05: c.glowrect((x-190,200,x+190,360),20,col,12,0.3); c.rect((x-190,200,x+190,360),20,PANEL,col,3); (c.text(x,255,s,F("inter",34),col) if p>0.85 else None); (c.text(x,315,sub,F("mono",30),TX) if p>0.85 else None)
    if u>0.5: c.line([(430,280),(430+180*eo(P(u,0.5,0.8)),280)],YE,5); c.line([(850-180*eo(P(u,0.5,0.8)),280),(850,280)],YE,5)
    if u>0.75: c.text(640,440,"docker run -d -p 8080:80 nginx",F("mono",34),YE)
    if u>0.85: c.text(640,520,"host port first, then container port",F("inter",28),DIM)
b13=T([("cmd","docker ps"),("out","CONTAINER ID  IMAGE  STATUS      PORTS                  NAMES\n9f3c2a7b1d4e  nginx  Up 2 min    0.0.0.0:8080->80/tcp   web",CY),("cmd","docker ps -a"),("out","-a  also shows stopped containers",YE)],fs=19)
b14=T([("cmd","docker stop web"),("cmd","docker start web"),("cmd","docker rm -f web"),("out","removing a container keeps the image",YE)],fs=24)
b15=T([("cmd","docker logs web"),("cmd","docker logs -f web"),("cmd","docker logs --tail 50 web"),("out","-f follow live   --tail last N lines",YE)],fs=24)
b16=T([("cmd","docker exec -it web bash"),("out","(you are now inside the container)",CY),("cmd","ls /etc/nginx","root@9f3c:/# "),("cmd","exit","root@9f3c:/# "),("out","-i interactive  -t terminal",YE)],fs=22)
b17=T([("cmd","docker images"),("out","REPOSITORY  TAG     IMAGE ID      SIZE\nnginx       1.25    a1b2c3d4e5f6  190MB\npython      3.12    f6e5d4c3b2a1  1.0GB",CY),("out","(illustrative output)",DIM)],fs=21)
def b18(c,t,u): pairs(c,u,[("python:latest","python:3.12-slim"),("changes over time","pinned and small")])
b19=T([("cmd","docker pull python:3.12-slim"),("cmd","docker rmi python:3.12-slim"),("out","refused if a container still uses it",YE),("out","stop and remove that container first",GR)],fs=23)
b20=T([("cmd","docker run -d -e POSTGRES_PASSWORD=secret postgres:16"),("out","-e sets an environment variable",YE),("out","never bake passwords into images",RD)],fs=20)
def b21(c,t,u): pairs(c,u,[("docker rm db: files gone","volume keeps the data"),("database data lost","mount a volume")])
b22=T([("cmd","docker volume create pgdata"),("cmd","docker run -d -v pgdata:/var/lib/postgresql/data postgres:16"),("out","remove the container: data stays in the volume",GR)],fs=19)
b23=T([("cmd","docker run -d -v $PWD:/app -p 5000:5000 myapp"),("out","your folder  ↔  /app in the container",CY),("out","edit code locally, container sees it at once",YE)],fs=21)
b24=T([("cmd","docker network create mynet"),("cmd","docker run -d --network mynet --name db postgres:16"),("cmd","docker run -d --network mynet --name app myapp"),("out","app connects to host name:  db",GR)],fs=19)
def b25(c,t,u): bul(c,u,["a text file named Dockerfile","step by step instructions","docker builds an image from it","your recipe, in code"],title="Why a Dockerfile?",size=29,step=0.2,mark="tick")
def b26(c,t,u): cards(c,u,[("FROM","base image",CY),("WORKDIR","folder",GR),("COPY","add files",YE),("RUN","build step",MG),("EXPOSE","port note",PU),("CMD","start command",OR)],3,y0=130,y1=540,step=0.12,tsize=38,ssize=26,gap=24)
b27=F12("Dockerfile",["FROM python:3.12-slim","WORKDIR /app","COPY requirements.txt .","RUN pip install -r requirements.txt","COPY . .","CMD [\"python\", \"app.py\"]"],fs=26,col=GR)
b28=T([("cmd","docker build -t myapp:1.0 ."),("out","[1/5] FROM python:3.12-slim\n[2/5] WORKDIR /app\n[3/5] COPY requirements.txt .\n...  Successfully built",CY),("out","the dot = use the current folder",YE)],fs=21)
b29=T([("cmd","docker run -d -p 5000:5000 myapp:1.0"),("cmd","docker ps"),("out","myapp:1.0   Up 5 seconds   0.0.0.0:5000->5000",CY),("out","same image, same result on any machine",GR)],fs=22)
def b30(c,t,u): bul(c,u,["each instruction = one layer","unchanged layers come from cache","copy requirements first","install, then copy the code"],title="Layers and cache",size=29,step=0.2,mark="tick")
b31=F12(".dockerignore",[".git","node_modules","*.log",".env","__pycache__"],fs=30,col=YE)
b32=T([("cmd","docker login"),("cmd","docker tag myapp:1.0 youruser/myapp:1.0"),("cmd","docker push youruser/myapp:1.0"),("out","anyone can now: docker pull youruser/myapp:1.0",GR)],fs=21)
def b33(c,t,u): cards(c,u,[("web app","",CY),("database","",GR),("cache","",YE),("one file","docker compose up",MG)],4,y0=170,y1=420,step=0.15,tsize=34,ssize=24,gap=18)
b34=F12("compose.yaml",["services:","  web:","    build: .","    ports:","      - \"5000:5000\"","  db:","    image: postgres:16","    volumes:","      - pgdata:/var/lib/postgresql/data","volumes:","  pgdata:"],fs=21,col=CY)
b35=T([("cmd","docker compose up -d"),("cmd","docker compose ps"),("cmd","docker compose logs"),("cmd","docker compose down"),("out","down -v also deletes volumes: careful",RD)],fs=23)
b36=T([("cmd","docker system df"),("out","Images 12.3GB   Containers 1.1GB   Volumes 4.0GB",CY),("cmd","docker system prune"),("out","removes stopped containers + unused data\nvolumes only with --volumes",YE)],fs=21)
def b37(c,t,u): cards(c,u,[("--restart","unless-stopped",CY),("--memory","512m",GR),("--cpus","1.5",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=34,gap=30)
def b38(c,t,u): bul(c,u,["official images, pinned tags","do not run as root: USER","no secrets in the Dockerfile","small images, keep them updated"],title="Security basics",size=28,step=0.2,mark="tick")
b39=T([("out","Bind for 0.0.0.0:8080 failed: port is already allocated",RD),("cmd","sudo ss -tlnp | grep 8080"),("cmd","docker run -d -p 8081:80 nginx"),("out","use another host port",GR)],fs=20)
b40=T([("cmd","docker ps -a"),("out","myapp   Exited (1) 3 seconds ago",RD),("cmd","docker logs myapp"),("out","logs tell the story",YE)],fs=23)
def b41(c,t,u): pairs(c,u,[("db data in container","db data in a volume"),("never tested","remove, recreate, check")])
def b42(c,t,u): pairs(c,u,[("host: localhost","host: db (service name)"),("= the container itself","reaches the other container")])
b43=T([("out","docker run       start\ndocker ps        list\ndocker logs      output\ndocker exec -it  shell",CY),("out","docker build -t   image\ndocker compose up -d\ndocker system prune",GR)],fs=24)
b44=T([("cmd","docker run -d -p 8080:80 --name web nginx"),("cmd","docker ps"),("cmd","curl localhost:8080"),("out","<h1>Welcome to nginx!</h1>   (illustrative)",CY),("cmd","docker logs web")],fs=20)
b45=T([("cmd","docker stop web"),("cmd","docker rm web"),("cmd","docker ps -a"),("out","(nothing)",DIM),("cmd","docker images"),("out","nginx  latest   still here",CY)],fs=23)
def b46(c,t,u): pairs(c,u,[("tag: latest in prod","pin a version"),("forgot -p","publish the port"),("data without a volume","use -v")])
def b47(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Image vs container?","2. Which flag publishes a port?","3. How to keep database data?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b48(c,t,u):
    for i,s in enumerate(["1.  template  vs  running copy","2.  -p","3.  a volume"]):
        p=back(P(u,0.03+i*0.1,0.13+i*0.1)); y=80+i*85
        if p>0.05: col=[YE,GR,MG][i]; c.rect((250,y,1030,y+66),14,PANEL,col,2); check(c,285,y+33,col,0.8,4); (c.text(330,y+33,s,F("mono",26),TX,'lm') if p>0.85 else None)
    pp=back(P(u,0.35,0.5))
    if pp>0.05: c.glowrect((640-100*pp,350,640+100*pp,430),18,RD,10,0.5); c.rect((640-100*pp,350,640+100*pp,430),18,RD); c.poly([(615,368),(615,412),(660,390)],(255,255,255))
    c.glow(640,490,"Subscribe to Simple Stacks",F("inter",50*back(P(u,0.5,0.65))),CY,blur=10)
    if u>0.75: c.text(640,570,"next: Git basics",F("inter",34),YE)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon12.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon12.BASE); neon12.SC[sid](c,t,u); chrome(c,sid); return c.out()
