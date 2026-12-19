from neon4d import *
import neon4d
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F4D(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def b01(c,t,u):
    hero(c,t,u,"Networks",None,CY,130,170); c.text(640,330,typed("+ Volumes",P(u,0.25,0.45)),F("mono",84),GR)
    pillrow(c,u,["connect","persist","isolate","back up"],450,0.5,0.1,70,16,26)
def b02(c,t,u):
    c.text(640,92,"The Docker series",F("inter",38),CY)
    L=[("01  Docker basics",DIM),("02  Docker Compose",DIM),("03  Dockerfile best practices",DIM),("04  Networks + volumes",GR),("05  Docker security + CI",DIM)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12)); y=150+i*88
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+68),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+34,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  how container networking works","2  ports and custom networks","3  network troubleshooting","4  volumes, bind mounts, backups","5  demo, scenarios and quiz"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): cards(c,u,[("private network","every container\nhas its own",CY),("private files","gone when the\ncontainer is removed",RD)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
def b05(c,t,u): cards(c,u,[("bridge","default\nnormal containers",GR),("host","shares the\nmachine network",YE),("none","no network\nat all",DIM)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=24,gap=30)
b06=T([("cmd","docker run -d --name web nginx"),("cmd","docker inspect -f '{{.NetworkSettings.IPAddress}}' web"),("out","172.17.0.2     (private address, illustrative)",CY),("out","reaches the internet through the host",GR)],fs=21)
b07=F4D("docker run",["docker run -p 8080:80 nginx","","       host port ---> container port","       8080     --->  80","","# host first, container second"],fs=24,col=CY)
b08=F4D("docker run",["docker run -p 5432:5432 postgres","# listens on EVERY interface","","docker run -p 127.0.0.1:5432:5432 postgres","# only your own machine"],fs=24,col=YE)
def b09(c,t,u): pairs(c,u,[("ping 172.17.0.3 (changes)","ping db (name never changes)")])
def b10(c,t,u): cards(c,u,[("default bridge","IP addresses only",DIM),("your own network","names + built-in DNS",GR)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=28,gap=60)
b11=T([("cmd","docker network create appnet"),("cmd","docker run -d --network appnet --name db postgres"),("cmd","docker run -d --network appnet --name web nginx"),("out","both containers now share appnet",GR)],fs=20)
b12=T([("cmd","docker exec web ping -c 2 db"),("out","PING db (172.18.0.2): 56 data bytes\n64 bytes from 172.18.0.2: seq=0 ttl=64\n(illustrative output)",CY),("out","Docker DNS resolved the name db",GR)],fs=21)
b13=F4D("compose.yaml",["services:","  web:","    environment:","      DB_HOST: db      # the service name","  db:","    image: postgres:16","# one network per project, created for you"],fs=22,col=GR)
b14=F4D("compose.yaml",["services:","  proxy: { networks: [frontend] }","  api:   { networks: [frontend, backend] }","  db:    { networks: [backend] }","networks:","  frontend:","  backend:"],fs=22,col=CY)
b15=T([("cmd","docker network create --internal private"),("out","containers on it: talk to each other",GR),("out","no route to the internet",YE)],fs=24)
def b16(c,t,u): cards(c,u,[("host","no isolation\nno -p needed\nmainly Linux",YE),("none","loopback only\nfor offline jobs",DIM)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
b17=T([("cmd","docker network ls"),("cmd","docker network inspect appnet"),("cmd","docker network connect appnet web"),("cmd","docker network disconnect appnet web"),("cmd","docker network rm appnet")],fs=21)
def b18(c,t,u): pairs(c,u,[("DB_HOST=localhost","DB_HOST=db")])
b19=T([("out","Docker Desktop:  host.docker.internal",CY),("cmd","docker run --add-host=host.docker.internal:host-gateway myapp"),("out","Linux: the add-host flag maps the name",GR)],fs=19)
b20=T([("cmd","docker ps"),("cmd","docker network inspect appnet"),("cmd","docker exec web nslookup db"),("cmd","docker exec web curl -s http://api:3000"),("cmd","docker logs web")],fs=21)
def b21(c,t,u): cards(c,u,[("container layer","thin, writable\ndeleted with the container",RD),("volume","stored outside\nsurvives",GR)],2,y0=150,y1=420,step=0.25,tsize=38,ssize=26,gap=60)
def b22(c,t,u): cards(c,u,[("volume","managed by Docker\nbest for data",GR),("bind mount","your own folder\ngreat for dev",CY),("tmpfs","memory only\ngone on stop",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=24,gap=30)
b23=T([("cmd","docker volume create mydata"),("cmd","docker run -v mydata:/data alpine sh"),("out","everything written in /data is stored\nin the volume, not the container layer",GR)],fs=22)
b24=T([("cmd","docker volume inspect mydata"),("out","\"Mountpoint\": \"/var/lib/docker/volumes/\n                mydata/_data\"   (Linux, illustrative)",CY),("out","treat it as Docker-managed storage",YE)],fs=21)
b25=T([("cmd","docker rm -f app"),("cmd","docker volume ls"),("out","local     mydata      <- still here",GR),("cmd","docker run -v mydata:/data alpine ls /data"),("out","your files are back",CY)],fs=21)
b26=F4D("docker run",["docker run -v $PWD:/app node:20-slim","","# edit code on your machine,","# the container sees it instantly","# tied to your folder layout"],fs=24,col=CY)
b27=F4D("two syntaxes",["-v mydata:/data","","--mount type=volume,source=mydata,target=/data","","# --mount: clearer, errors on a missing folder","# -v: short, creates the folder quietly"],fs=22,col=YE)
b28=F4D("read-only",["docker run -v $PWD/nginx.conf:/etc/nginx/nginx.conf:ro nginx","","# container can read the file","# but cannot change it","# least write access needed"],fs=22,col=GR)
b29=F4D("tmpfs",["docker run --tmpfs /scratch alpine","","# stored in memory only","# never written to disk","# gone when the container stops"],fs=24,col=MG)
def b30(c,t,u): pairs(c,u,[("anonymous: random name","named: mydata")])
b31=F4D("compose.yaml",["services:","  db:","    image: postgres:16","    volumes:","      - pgdata:/var/lib/postgresql/data","volumes:","  pgdata:"],fs=24,col=CY)
b32=T([("out","Error: permission denied",RD),("cmd","sudo chown -R 1000:1000 ./data"),("out","or set the user:  --user 1000:1000",YE),("out","SELinux hosts: add :z to the mount",GR)],fs=22)
b33=T([("cmd","docker run --rm -v mydata:/data -v $PWD:/backup \\"),("cmd","  alpine tar czf /backup/backup.tgz -C /data ."),("out","backup.tgz now sits in your folder",GR),("out","test your restores too",YE)],fs=19)
b34=T([("cmd","docker volume create newdata"),("cmd","docker run --rm -v newdata:/data -v $PWD:/backup \\"),("cmd","  alpine tar xzf /backup/backup.tgz -C /data"),("out","start the database on newdata",GR)],fs=19)
def b35(c,t,u): cards(c,u,[("writer","app A\nwrites files",YE),("shared volume","one volume",GR),("reader","app B\nmounts :ro",CY)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b36=F4D("compose.yaml",["services:","  db:","    volumes:","      - pgdata:/var/lib/postgresql/data","volumes:","  pgdata:     # created once, reused"],fs=24,col=GR)
b37=T([("cmd","docker compose down      # keeps volumes"),("cmd","docker compose down -v   # DELETES volumes"),("cmd","docker volume ls"),("cmd","docker system df"),("cmd","docker volume prune   # check first!")],fs=20)
def b38(c,t,u): cards(c,u,[("local","default\nenough to start",GR),("NFS","network storage",CY),("cloud disk","via volume drivers",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=24,gap=30)
b39=T([("cmd","docker exec web ping -c 1 db"),("out","64 bytes from 172.18.0.2   (appnet)",GR),("cmd","docker exec old-web ping -c 1 db"),("out","ping: bad address 'db'   (default bridge)",RD),("out","illustrative output",DIM)],fs=21)
b40=T([("cmd","docker run --rm -v demo:/data alpine sh -c 'echo hi > /data/a.txt'"),("cmd","docker run --rm -v demo:/data alpine cat /data/a.txt"),("out","hi          <- the file survived",GR)],fs=19)
b41=F4D("compose.yaml",["services:","  web: { build: ., ports: [\"127.0.0.1:8080:80\"], networks: [back] }","  db:","    image: postgres:16","    volumes: [pgdata:/var/lib/postgresql/data]","    networks: [back]","volumes: { pgdata: {} }","networks: { back: {} }"],fs=19,col=CY)
def b42(c,t,u): bul(c,u,["is the host name localhost?","use the service name","same user-defined network?","docker network inspect"],title="Cannot connect by name",size=28,step=0.2,mark="tick")
def b43(c,t,u): bul(c,u,["was there a volume at all?","did you run compose down -v?","anonymous volume, new name?","use named volumes"],title="Data vanished",size=28,step=0.2,mark="tick")
b44=T([("out","port is already allocated",RD),("out","-> change the LEFT (host) number",YE),("out","permission denied on a mount",RD),("out","-> check owner, user and :ro",YE)],fs=24)
def b45(c,t,u): pairs(c,u,[("localhost between containers","use the service name"),("database port open to all","bind to 127.0.0.1"),("no volume for the database","named volume for data")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Why a custom network?","2. What does -p 8080:80 mean?","3. What does down -v do?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  name-based DNS between containers","2.  host 8080 -> container port 80","3.  deletes the volumes and your data"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",26),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["custom networks: talk by name","publish only the ports you need","named volumes for important data","back up, and test restores"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Docker security and CI",F("inter",34),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon4d.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon4d.BASE); neon4d.SC[sid](c,t,u); chrome(c,sid); return c.out()
