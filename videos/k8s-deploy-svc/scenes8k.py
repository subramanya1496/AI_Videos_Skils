from neon8k import *
import neon8k
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F8K(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)

def b01(c,t,u):
    hero(c,t,u,"Deep dive",None,CY,120,170); c.text(640,330,typed("Deployments + Services",P(u,0.25,0.5)),F("inter",54),TX)
    pillrow(c,u,["rolling updates","autoscaling","services","ingress"],450,0.5,0.1,70,16,24)
def b02(c,t,u):
    c.text(640,92,"The Kubernetes series",F("inter",38),CY)
    L=[("01  Kubernetes basics",DIM),("02  Deployments + Services in depth   <- here",GR),("03  Config + storage   (next)",DIM)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.14,0.2+i*0.14)); y=190+i*110
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+80),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+40,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  deployment anatomy","2  rolling updates, rollbacks, probes","3  autoscaling with the HPA","4  services, endpoints, ingress","5  debugging, demo, scenarios, quiz"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): cards(c,u,[("pod","runs containers",CY),("deployment","keeps + updates pods",GR),("service","stable address",YE)],3,y0=150,y1=420,step=0.2,tsize=32,ssize=24,gap=30)
def b05(c,t,u): cards(c,u,[("replicas","how many pods",CY),("selector","which pods",GR),("template","the pod blueprint",YE)],3,y0=150,y1=420,step=0.2,tsize=32,ssize=24,gap=30)
def b06(c,t,u): pairs(c,u,[("selector differs from labels","labels match the selector"),("changing the selector later","pick labels carefully")])
def b07(c,t,u): cards(c,u,[("ReplicaSet v1","old version\nscaling down",DIM),("ReplicaSet v2","new version\nscaling up",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=28,gap=60)
def b08(c,t,u): cards(c,u,[("maxSurge","extra pods allowed\nduring the update",CY),("maxUnavailable","pods allowed\nto be missing",YE)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=28,gap=60)
b09=F8K("deployment.yaml (strategy)",["strategy:","  type: RollingUpdate","  rollingUpdate:","    maxSurge: 1","    maxUnavailable: 0","","# always keep every pod serving"],fs=24,col=CY)
def b10(c,t,u):
    c.text(640,92,"4 replicas, surge 1, unavailable 0",F("inter",34),CY)
    for r,(lab,n_old,n_new) in enumerate([("start",4,0),("step 1",4,1),("step 2",3,1),("step 3",3,2),("done",0,4)]):
        p=back(P(u,0.05+r*0.17,0.2+r*0.17)); y=150+r*95
        if p<=0.05: continue
        c.text(110,y+30,lab,F("monor",24),DIM,'lm')
        for i in range(n_old): c.rect((250+i*110,y,340+i*110,y+60),10,PANEL,DIM,2)
        for i in range(n_new): c.rect((250+(n_old+i)*110,y,340+(n_old+i)*110,y+60),10,(14,50,34),GR,2)
def b11(c,t,u): cards(c,u,[("RollingUpdate","gradual, no downtime\n(default)",GR),("Recreate","stop all, then start\nshort downtime",YE)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
b12=T([("cmd","kubectl rollout status deployment/web"),("cmd","kubectl rollout history deployment/web"),("cmd","kubectl rollout undo deployment/web"),("out","record why: annotation change-cause",DIM)],fs=21)
b13=T([("cmd","kubectl rollout undo deployment/web --to-revision=2"),("out","deployment.apps/web rolled back",GR),("out","history limit: revisionHistoryLimit (default 10)",YE)],fs=19)
b14=T([("cmd","kubectl rollout pause deployment/web"),("cmd","kubectl set image deployment/web web=nginx:1.27.1"),("cmd","kubectl set resources deployment/web --limits=memory=256Mi"),("cmd","kubectl rollout resume deployment/web"),("out","one single rollout",GR)],fs=19)
def b15(c,t,u): pairs(c,u,[("scaling replicas","image, env, resources"),("a label outside the template","template changes = rollout")])
def b16(c,t,u): cards(c,u,[("no probe","traffic hits pods\nbefore they are ready",RD),("readiness probe","traffic only after\nthe probe passes",GR)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=26,gap=60)
b17=F8K("deployment.yaml",["spec:","  minReadySeconds: 10","  progressDeadlineSeconds: 600","","# ready for 10s before it counts","# 600s then the rollout is marked failed"],fs=24,col=YE)
b18=T([("cmd","kubectl scale deployment web --replicas=6"),("out","deployment.apps/web scaled",GR),("out","humans cannot watch traffic 24/7",DIM)],fs=21)
def b19(c,t,u): cards(c,u,[("busy","CPU above target\nadd pods",RD),("target","average CPU\n~50%",GR),("idle","CPU below target\nremove pods",CY)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b20=T([("cmd","kubectl autoscale deployment web --cpu-percent=50 \\"),("cmd","  --min=2 --max=10"),("cmd","kubectl get hpa"),("out","NAME  TARGETS  MINPODS  MAXPODS  REPLICAS\nweb   35%/50%  2        10       2",CY)],fs=19)
def b21(c,t,u): bul(c,u,["metrics-server running in the cluster","CPU requests on your pods","percentage is measured against the request","no requests = no autoscaling"],title="HPA requirements",size=26,step=0.2,mark="tick")
b22=F8K("graceful shutdown",["1  Kubernetes sends SIGTERM","2  waits terminationGracePeriodSeconds (30s)","3  then SIGKILL","","handle SIGTERM, finish in-flight requests","optional: preStop hook for a short pause"],fs=20,col=CY)
def b23(c,t,u): cards(c,u,[("selector","app=web",CY),("endpoints","ready pod IPs",GR),("kube-proxy","spreads connections",YE)],3,y0=150,y1=420,step=0.2,tsize=32,ssize=24,gap=30)
b24=T([("cmd","kubectl get endpoints web"),("out","NAME   ENDPOINTS\nweb    10.1.0.5:80,10.1.0.6:80,10.1.0.7:80",GR),("out","empty list = nothing to send traffic to",RD)],fs=21)
def b25(c,t,u): cards(c,u,[("port","service listens",CY),("targetPort","container port",GR),("nodePort","open on every node",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b26=F8K("service.yaml (NodePort)",["spec:","  type: NodePort","  selector: { app: web }","  ports:","    - port: 80","      targetPort: 80","      nodePort: 30080   # 30000-32767","# reach it at <node-ip>:30080"],fs=21,col=YE)
def b27(c,t,u): cards(c,u,[("LoadBalancer","real cloud balancer\npublic address",GR),("cost","one balancer\nper service",YE),("laptop","stays <pending>",DIM)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=24,gap=30)
b28=F8K("headless service",["spec:","  clusterIP: None","  selector: { app: db }","","# no virtual IP","# DNS returns the pod IPs directly","# used by StatefulSets + databases"],fs=22,col=CY)
b29=F8K("externalname",["kind: Service","spec:","  type: ExternalName","  externalName: db.example.com","","# pods call 'db'","# Kubernetes answers with a CNAME"],fs=22,col=GR)
b30=T([("out","web.dev.svc.cluster.local",CY),("out","service.namespace.svc.cluster.local",DIM),("cmd","curl http://web           # same namespace"),("cmd","curl http://web.dev       # other namespace")],fs=20)
def b31(c,t,u): cards(c,u,[("api.example.com","-> api service",CY),("/shop","-> shop service",GR),("/","-> web service",YE)],3,y0=150,y1=420,step=0.2,tsize=26,ssize=26,gap=30)
def b32(c,t,u): cards(c,u,[("Ingress","rules only",DIM),("Controller","does the routing\n(nginx, Traefik...)",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
b33=F8K("ingress.yaml",["kind: Ingress","spec:","  rules:","  - host: shop.example.com","    http:","      paths:","      - path: /api","        pathType: Prefix","        backend: { service: { name: api, port: { number: 80 } } }"],fs=18,col=CY)
b34=F8K("ingress tls",["spec:","  tls:","  - hosts: [shop.example.com]","    secretName: shop-tls","","# secret holds certificate + key","# cert-manager can issue + renew free certs"],fs=22,col=GR)
def b35(c,t,u): cards(c,u,[("host based","one domain per service",CY),("path based","one domain, many paths",GR),("mix both","best match wins",YE)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=22,gap=30)
def b36(c,t,u): cards(c,u,[("default","every pod can reach\nevery pod",RD),("NetworkPolicy","web -> db only\nneeds Calico/Cilium",GR)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=26,gap=60)
def b37(c,t,u): bul(c,u,["kubectl get service: ports","kubectl get endpoints: pods listed?","kubectl get pods --show-labels","test inside: kubectl run + curl"],title="Debug a service",size=26,step=0.2,mark="tick")
def b38(c,t,u): bul(c,u,["selector does not match pod labels","pods not ready (probe failing)","pods in another namespace"],title="Empty endpoints",size=28,step=0.2)
b39=T([("cmd","kubectl set image deployment/web web=nginx:1.27.1"),("cmd","kubectl get pods -w"),("out","web-7d9f-new1   0/1   ContainerCreating\nweb-7d9f-new1   1/1   Running\nweb-5c8d-old1   1/1   Terminating",CY),("out","always 4 pods serving (illustrative)",GR)],fs=19)
b40=T([("cmd","kubectl autoscale deployment web --cpu-percent=50 --min=2 --max=10"),("cmd","kubectl get hpa -w"),("out","web  cpu: 20%/50%  REPLICAS 2\nweb  cpu: 180%/50% REPLICAS 5",YE),("out","stop the load: scales back down later",GR)],fs=17)
b41=T([("cmd","minikube addons enable ingress"),("cmd","kubectl apply -f ingress.yaml"),("cmd","curl http://shop.local/api"),("out","response from the api service",GR),("out","one door, many apps",CY)],fs=21)
b42=T([("cmd","kubectl rollout status deployment/web"),("out","Waiting: 2 of 4 updated replicas are available...",YE),("cmd","kubectl describe pod web-5c8d-new1"),("out","readiness probe failed / bad image / see logs",RD),("out","fix it, or: kubectl rollout undo",GR)],fs=20)
b43=T([("cmd","kubectl get endpoints web"),("out","web   <none>",RD),("out","service selector:  app: web\npod labels:        app: website",YE),("out","fix the label, endpoints appear",GR)],fs=21)
def b44(c,t,u): bul(c,u,["add a readiness probe","maxUnavailable: 0","handle SIGTERM (graceful shutdown)","503 during deploys disappear"],title="503 during deployments",size=27,step=0.2,mark="tick")
def b45(c,t,u): pairs(c,u,[("no readiness probe","probe on every app"),("autoscaling without requests","set CPU requests"),("a LoadBalancer per service","one Ingress for many")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. maxSurge vs maxUnavailable?","2. Why does an HPA need CPU requests?","3. Empty endpoints: two causes?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  extra pods vs missing pods allowed","2.  % is measured against the request","3.  label mismatch, probe failing, namespace"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",25),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["rolling updates + probes","autoscaling follows load","services route to ready pods","ingress: one door, many apps"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Kubernetes config + storage",F("inter",32),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon8k.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon8k.BASE); neon8k.SC[sid](c,t,u); chrome(c,sid); return c.out()
