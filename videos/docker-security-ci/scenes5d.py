from neon5d import *
import neon5d
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F5D(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def b01(c,t,u):
    hero(c,t,u,"Security",None,RD,130,170); c.text(640,330,typed("+ CI/CD",P(u,0.25,0.45)),F("mono",84),GR)
    pillrow(c,u,["scan","harden","secrets","pipeline"],450,0.5,0.1,70,16,26)
def b02(c,t,u):
    c.text(640,92,"The Docker series",F("inter",38),CY)
    L=[("01  Docker basics",DIM),("02  Docker Compose",DIM),("03  Dockerfile best practices",DIM),("04  Networks + volumes",DIM),("05  Docker security + CI/CD",GR)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12)); y=150+i*88
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+68),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+34,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  how isolation really works","2  trusted, scanned, small images","3  locking down containers + secrets","4  CI/CD: GitHub Actions + Jenkins","5  demo, scenarios and quiz"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): cards(c,u,[("virtual machine","own kernel\nheavier",DIM),("container","shares the\nhost kernel",YE)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
def b05(c,t,u): cards(c,u,[("official","trusted source\nmaintained",GR),("verified publisher","checked vendor",CY),("random user image","unknown code",RD)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=24,gap=30)
b06=F5D("Dockerfile",["FROM node:20-slim","# the tag can move","","FROM node:20-slim@sha256:3f9c...e1a2","# digest: same bytes every time"],fs=24,col=CY)
def b07(c,t,u): cards(c,u,[("slim / distroless","fewer packages",GR),("multi-stage","no compilers in prod",CY),("fewer tools","less attack surface",YE)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=24,gap=30)
b08=T([("cmd","docker scout cves myapp:1.2"),("cmd","trivy image myapp:1.2"),("out","CRITICAL: 1   HIGH: 4   (illustrative)",YE),("out","fix: rebuild on an updated base image",GR)],fs=22)
b09=F5D("run as non-root",["RUN useradd -m app","USER app","","docker run --user 1000:1000 myapp","","# root inside = worse breakout"],fs=24,col=GR)
b10=T([("cmd","docker run --read-only --tmpfs /tmp myapp"),("out","no writes to the container filesystem",GR),("out","scratch space only in /tmp (memory)",YE)],fs=22)
b11=T([("cmd","docker run --cap-drop ALL \\"),("cmd","  --cap-add NET_BIND_SERVICE myapp"),("out","drop everything, add back what you need",GR)],fs=22)
b12=F5D("docker run",["--security-opt no-new-privileges:true","","# blocks gaining extra rights","# (for example setuid programs)","# costs nothing"],fs=24,col=CY)
def b13(c,t,u): pairs(c,u,[("--privileged","--device /dev/ttyUSB0")])
b14=F5D("docker.sock",["-v /var/run/docker.sock:/var/run/docker.sock","","# whoever controls this socket","# controls Docker = root on the host","# avoid it"],fs=24,col=RD)
b15=T([("cmd","docker run --memory 512m --cpus 1 \\"),("cmd","  --pids-limit 200 myapp"),("out","a leak or fork bomb cannot take the host down",GR)],fs=22)
def b16(c,t,u): pairs(c,u,[("password in Dockerfile","secret mounted as a file"),("password in plain ENV","kept out of Git")])
b17=F5D("compose.yaml",["services:","  db:","    image: postgres:16","    environment:","      POSTGRES_PASSWORD_FILE: /run/secrets/db_pass","    secrets: [db_pass]","secrets:","  db_pass:","    file: ./db_pass.txt     # not in Git"],fs=20,col=CY)
b18=T([("out","-p 127.0.0.1:5432:5432   private services",GR),("out","internal network for databases",CY),("out","never open DB ports to the internet",RD)],fs=22)
def b19(c,t,u): bul(c,u,["rebuild images regularly","update Docker itself","remove old images","automate it: CI/CD"],title="Keep things updated",size=28,step=0.2,mark="tick")
def b20(c,t,u): cards(c,u,[("normal Docker","daemon runs as root",DIM),("rootless Docker","daemon runs as you",GR)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=28,gap=60)
b21=T([("cmd","cosign sign myorg/myapp:1.2"),("cmd","cosign verify myorg/myapp:1.2"),("out","proves the image came from your pipeline",GR),("out","and was not changed",CY)],fs=22)
b22=F5D("hardened docker run",["docker run -d --name app \\","  --read-only --tmpfs /tmp \\","  --cap-drop ALL \\","  --security-opt no-new-privileges:true \\","  --user 1000:1000 --memory 512m \\","  -p 127.0.0.1:8080:8080 myapp:1.2"],fs=20,col=GR)
b23=F5D("compose.yaml",["services:","  app:","    image: myapp:1.2","    user: \"1000:1000\"","    read_only: true","    cap_drop: [ALL]","    security_opt: [\"no-new-privileges:true\"]","    mem_limit: 512m"],fs=20,col=CY)
def b24(c,t,u): bul(c,u,["trusted, pinned, small image","scanned, non-root","read-only, minimal capabilities","no secrets, limited ports + resources","updated often"],title="Security checklist",size=26,step=0.15,mark="tick")
def b25(c,t,u): cards(c,u,[("CI","build + test\nevery change",CY),("CD","ship passing builds\nautomatically",GR)],2,y0=150,y1=420,step=0.25,tsize=60,ssize=28,gap=60)
def b26(c,t,u): cards(c,u,[("test","run tests",CY),("build","image",GR),("scan","CVEs",YE),("push","registry",MG),("deploy","server",OR)],5,y0=170,y1=400,step=0.12,tsize=28,ssize=22,gap=14)
def b27(c,t,u): bul(c,u,["same Dockerfile, same image","tests run in a clean container","no 'works on my machine'","the image tested = the image shipped"],title="Why Docker in CI",size=27,step=0.2,mark="tick")
b28=T([("cmd","docker login ghcr.io -u myuser"),("cmd","docker tag myapp ghcr.io/myuser/myapp:1.2"),("cmd","docker push ghcr.io/myuser/myapp:1.2"),("out","use access tokens, not passwords",YE)],fs=21)
b29=T([("cmd","SHA=$(git rev-parse --short HEAD)"),("cmd","docker tag myapp registry/myapp:$SHA"),("cmd","docker tag myapp registry/myapp:1.2.0"),("out","unique tag = exact version = easy rollback",GR)],fs=21)
b30=F5D(".github/workflows/build.yml",["on: push","jobs:","  build:","    runs-on: ubuntu-latest","    steps:","      - uses: actions/checkout@v4","      - uses: docker/login-action@v3   # uses secrets","      - uses: docker/build-push-action@v6","        with: { push: true, tags: me/app:${{ github.sha }} }"],fs=18,col=CY)
b31=F5D("Jenkinsfile",["pipeline {","  agent any","  stages {","    stage('Build') { steps { sh 'docker build -t app:$GIT_COMMIT .' } }","    stage('Test')  { steps { sh 'docker run --rm app:$GIT_COMMIT npm test' } }","    stage('Push')  { steps { /* withCredentials(...) */ sh 'docker push ...' } }","  }","}"],fs=17,col=YE)
def b32(c,t,u): pairs(c,u,[("token written in the pipeline file","token in the secret store"),("echo $TOKEN in logs","least privilege, rotated")])
b33=F5D("buildx",["docker buildx build \\","  --cache-from type=gha \\","  --cache-to type=gha,mode=max \\","  -t myapp:ci .","","# layers kept between CI runs"],fs=22,col=GR)
b34=T([("cmd","docker run --rm myapp:ci npm test"),("cmd","docker compose up -d db"),("cmd","docker compose run --rm app npm run test:integration"),("cmd","docker compose down -v")],fs=20)
b35=T([("cmd","trivy image --severity CRITICAL --exit-code 1 myapp:ci"),("out","exit code 1  ->  pipeline FAILS",RD),("out","nothing risky reaches the registry",GR)],fs=19)
b36=T([("cmd","docker buildx build --platform linux/amd64,linux/arm64 \\"),("cmd","  -t me/app:1.2 --push ."),("out","one tag works on Intel and ARM",GR)],fs=19)
b37=T([("cmd","docker compose pull"),("cmd","docker compose up -d"),("out","only changed containers are replaced",GR),("out","rollback: set the old tag, run again",YE)],fs=22)
def b38(c,t,u): bul(c,u,["health checks mark a container ready","keep the last few image tags","redeploy an older tag if needed","unique tags make rollbacks fast"],title="Rollbacks and health",size=27,step=0.2,mark="tick")
b39=T([("cmd","docker run --rm --read-only --cap-drop ALL --user 1000:1000 alpine sh -c 'touch /x'"),("out","touch: /x: Read-only file system",GR),("out","exactly what we wanted (illustrative)",DIM)],fs=17)
b40=T([("cmd","docker build -t myapp:ci ."),("cmd","trivy image myapp:ci"),("cmd","docker tag myapp:ci ghcr.io/me/myapp:$SHA"),("cmd","docker push ghcr.io/me/myapp:$SHA"),("out","the tag is now in the registry",GR)],fs=20)
def b41(c,t,u): cards(c,u,[("test","passed",GR),("build","passed",GR),("scan","passed",GR),("push","passed",GR)],4,y0=170,y1=400,step=0.15,tsize=34,ssize=28,gap=20); (c.text(640,500,"green check: image ready  |  red cross: nothing ships",F("inter",28),YE) if u>0.7 else None)
def b42(c,t,u): bul(c,u,["check Dockerfile layer order","use build cache in CI","smaller context: .dockerignore","run tests in parallel"],title="Slow pipeline",size=28,step=0.2,mark="tick")
def b43(c,t,u): bul(c,u,["server reused a cached latest","tag with the commit SHA","pull explicitly","deploy that exact tag"],title="Old code running",size=28,step=0.2,mark="tick")
b44=T([("out","token committed to Git!",RD),("out","1  revoke it NOW",YE),("out","2  create a new one",YE),("out","3  clean history + image layers",YE),("out","deleting the file is not enough",DIM)],fs=24)
def b45(c,t,u): pairs(c,u,[("running as root","--user 1000:1000"),("mounting docker.sock","avoid it, or a proxy"),("only the latest tag","commit SHA tags")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Why is docker.sock dangerous?","2. Why tag with the commit SHA?","3. What does --cap-drop ALL do?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  controls Docker = root on the host","2.  exact version + easy rollback","3.  removes extra Linux privileges"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",26),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["trust + scan images","non-root, minimal rights","no secrets in images","automate build, test, scan, push"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Git basics",F("inter",34),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon5d.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon5d.BASE); neon5d.SC[sid](c,t,u); chrome(c,sid); return c.out()
