from neon3d import *
import neon3d
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F3D(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def b01(c,t,u):
    hero(c,t,u,"Dockerfile",None,CY,130,190); c.text(640,340,typed("small, fast, safe images",P(u,0.25,0.5)),F("inter",36),TX)
    pillrow(c,u,["layers","cache","multi-stage","non-root"],450,0.5,0.1,70,16,26)
def b02(c,t,u):
    c.text(640,92,"The Docker series",F("inter",38),CY)
    L=[("01  Docker basics",DIM),("02  Docker Compose",DIM),("03  Dockerfile best practices",GR),("04  Networks + volumes deep dive",DIM),("05  Docker security + CI",DIM)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12)); y=150+i*88
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+68),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+34,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  Dockerfile recap","2  layers and the build cache","3  smaller, safer images","4  secrets and non-root users","5  multi-stage builds + troubleshooting"],title="What we will cover",size=28,step=0.15)
b04=F3D("Dockerfile",["FROM node:20-slim","WORKDIR /app","COPY . .","RUN npm install","CMD [\"node\", \"server.js\"]"],fs=28,col=CY)
b05=T([("cmd","docker build -t myapp:1 ."),("out","the dot = build context (folder Docker can see)",YE),("cmd","docker run -p 3000:3000 myapp:1"),("out","every tip here improves this cycle",GR)],fs=22)
def b06(c,t,u): cards(c,u,[("layer 1","FROM base",CY),("layer 2","COPY + RUN",GR),("layer 3","your code",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=28,gap=30)
def b07(c,t,u): cards(c,u,[("changes rarely","put at the TOP",GR),("changes often","put at the BOTTOM",YE)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=28,gap=60)
b08=F3D("Dockerfile",["COPY package*.json ./","RUN npm ci","COPY . .","","# code change -> npm ci layer is cached"],fs=26,col=GR)
b09=F3D(".dockerignore",["node_modules","*.log",".git",".env","","# smaller context, faster build,","# no secrets in the image"],fs=26,col=YE)
def b10(c,t,u): pairs(c,u,[("FROM node","FROM node:20-slim")])
def b11(c,t,u): cards(c,u,[("full","big, many tools",DIM),("slim","small, safe default",GR),("alpine","tiny, musl libc",YE),("distroless","app only, no shell",CY)],4,y0=150,y1=420,step=0.14,tsize=30,ssize=22,gap=18)
def b12(c,t,u): bul(c,u,["alpine uses musl, not glibc","some packages need extra steps","beginners: start with slim","try alpine later, test well"],title="Alpine caution",size=28,step=0.2,mark="tick")
b13=F3D("Dockerfile",["RUN curl -o big.tgz https://example.com/big.tgz","RUN rm big.tgz     # file still in layer 1!","","RUN curl -o big.tgz https://example.com/big.tgz \\","    && tar xzf big.tgz && rm big.tgz"],fs=20,col=CY)
b14=F3D("Dockerfile",["RUN apt-get update \\","  && apt-get install -y --no-install-recommends curl \\","  && rm -rf /var/lib/apt/lists/*","","# one RUN, one small layer"],fs=22,col=GR)
def b15(c,t,u): cards(c,u,[("COPY","copies files\nsimple, predictable",GR),("ADD","unpacks tar, fetches URLs\nsurprising",YE)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=26,gap=60)
def b16(c,t,u): pairs(c,u,[("RUN cd /app","WORKDIR /app")])
b17=F3D("Dockerfile",["ENTRYPOINT [\"python\", \"app.py\"]","CMD [\"--port\", \"8000\"]","","# ENTRYPOINT = the program","# CMD = default arguments"],fs=26,col=CY)
def b18(c,t,u): pairs(c,u,[("CMD node server.js","CMD [\"node\",\"server.js\"]")])
def b19(c,t,u): cards(c,u,[("ARG","build time only\nversion numbers",CY),("ENV","stays in the image\napp settings",GR),("NEVER","passwords in either",RD)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=24,gap=30)
b20=F3D("Dockerfile",["EXPOSE 3000","","# documents the port,","# does not publish it","# publish with: docker run -p 3000:3000"],fs=26,col=YE)
b21=F3D("Dockerfile",["RUN useradd -m app","USER app","CMD [\"node\", \"server.js\"]","","# root is a bad default"],fs=26,col=GR)
b22=F3D("Dockerfile",["HEALTHCHECK --interval=30s --timeout=3s \\","  CMD curl -f http://localhost:3000/ || exit 1"],fs=22,col=CY)
b23=F3D("Dockerfile",["LABEL maintainer=\"you@example.com\"","LABEL org.opencontainers.image.source=\\","  \"https://github.com/you/myapp\"","LABEL version=\"1.2\""],fs=22,col=MG)
def b24(c,t,u): bul(c,u,["COPY .env ."," -> readable in every layer","deleting it later does not help","pass secrets at run time instead"],title="No secrets in images",size=28,step=0.2)
b25=F3D("Dockerfile",["RUN --mount=type=secret,id=token \\","  TOKEN=$(cat /run/secrets/token) npm ci","","# secret exists for this step only,","# never saved in a layer"],fs=22,col=YE)
def b26(c,t,u): cards(c,u,[("to BUILD","compiler, tools\nsource code",YE),("to RUN","only the finished\nprogram",GR)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=28,gap=60)
def b27(c,t,u): cards(c,u,[("stage 1","build the app",YE),("stage 2","copy the result",GR),("thrown away","tools + layers",DIM)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=26,gap=30)
b28=F3D("Dockerfile",["FROM golang:1.22 AS builder","WORKDIR /src","COPY . .","RUN go build -o /app .","","FROM scratch","COPY --from=builder /app /app","CMD [\"/app\"]"],fs=22,col=CY)
b29=F3D("Dockerfile",["FROM node:20 AS build","FROM node:20-slim AS runtime","","COPY --from=build /app/dist ./dist","COPY --from=nginx:1 /etc/nginx/nginx.conf .","","# copy from a stage OR another image"],fs=20,col=GR)
b30=F3D("Dockerfile",["FROM node:20 AS build","COPY . .","RUN npm ci && npm run build","","FROM node:20-slim","COPY --from=build /app/dist ./dist","COPY --from=build /app/package*.json ./","RUN npm ci --omit=dev"],fs=20,col=YE)
b31=T([("cmd","docker build --target build -t myapp:dev ."),("out","stops after the stage named build",CY),("cmd","docker build -t myapp:1 ."),("out","no target: builds the last stage",GR)],fs=21)
def b32(c,t,u): cards(c,u,[("scratch","empty image\nstatic binaries",CY),("distroless","certs, no shell\nno package manager",GR),("slim","small, has a shell\neasy to debug",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=24,gap=30)
def b33(c,t,u): cards(c,u,[("single stage","compilers included\nhundreds of MB",RD),("multi stage","slim final stage\nfar smaller",GR)],2,y0=130,y1=420,step=0.3,tsize=42,ssize=28,gap=60); c.text(640,500,"(illustrative: your sizes will differ)",F("interm",26),DIM)
b34=F3D("Dockerfile",["RUN --mount=type=cache,target=/root/.cache/pip \\","    pip install -r requirements.txt","","# downloads are reused between builds"],fs=21,col=CY)
b35=T([("cmd","docker history myapp:1"),("out","IMAGE     CREATED BY             SIZE\nabc123    CMD [\"node\"...         0B\ndef456    RUN npm install        180MB\n...",CY),("out","find the big layer, find the instruction",YE)],fs=21)
b36=T([("cmd","docker build -t myapp:2 -f Dockerfile.dev ."),("cmd","docker build --no-cache -t myapp:2 ."),("cmd","docker build --progress=plain ."),("out","-t tag   -f file   --no-cache   --progress",YE)],fs=21)
b37=T([("cmd","docker tag myapp:1.2 myapp:1"),("cmd","docker tag myapp:1.2 myapp:latest"),("out","deploy a specific tag, so you can roll back",GR)],fs=24)
b38=T([("cmd","docker scout cves myapp:1.2"),("cmd","trivy image myapp:1.2"),("out","known issues in the base image + packages",YE),("out","rebuild often on updated bases",GR)],fs=22)
b39=F3D("Dockerfile (weak)",["FROM node","COPY . .","RUN npm install","CMD node server.js","","# no tag, root user, no cache order,","# no .dockerignore"],fs=24,col=RD)
b40=T([("out","FROM node:20-slim\nCOPY package*.json ./\nRUN npm ci\nCOPY . .\nUSER node",GR),("cmd","docker build -t myapp:2 ."),("out","=> CACHED [3/5] RUN npm ci",CY)],fs=21)
b41=T([("cmd","docker build -t myapp:slim ."),("cmd","docker image ls myapp"),("out","TAG      SIZE\n1        1.1GB\nslim     160MB   (illustrative)",CY),("cmd","docker run -p 3000:3000 myapp:slim"),("out","app works the same",GR)],fs=21)
def b42(c,t,u): bul(c,u,["code change reinstalls everything","copy order is wrong","COPY package*.json first","check .dockerignore too"],title="Slow rebuilds",size=28,step=0.2,mark="tick")
def b43(c,t,u): bul(c,u,["docker history: find big layers","switch to a slim base","multi-stage: drop build tools","clean caches, add .dockerignore"],title="Image too big",size=27,step=0.2,mark="tick")
b44=T([("out","Error: EACCES: permission denied",RD),("out","COPY --chown=app:app . .",CY),("out","files were copied as root",YE),("out","check folders the app writes to",GR)],fs=22)
def b45(c,t,u): pairs(c,u,[("FROM node:latest","pin a version tag"),("COPY . . before install","copy dependency file first"),("secrets inside the image","pass them at run time")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Why copy package.json first?","2. What does COPY --from do?","3. Why avoid the latest tag?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  keeps the install layer cached","2.  copies files from an earlier stage","3.  it changes without warning"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",26),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["order layers for the cache","pin small base images","no secrets, non-root user","multi-stage: ship only what you need"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: networks and volumes",F("inter",34),YE)
        if u>0.85: c.text(640,490,"in depth",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon3d.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon3d.BASE); neon3d.SC[sid](c,t,u); chrome(c,sid); return c.out()
