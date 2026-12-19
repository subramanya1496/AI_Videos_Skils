from neon7k import *
import neon7k
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F7K(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)

def b01(c,t,u):
    hero(c,t,u,"K8s",None,CY,200,170); c.text(640,350,typed("containers at scale",P(u,0.25,0.5)),F("inter",50),TX)
    pillrow(c,u,["pods","deployments","services","config"],450,0.5,0.1,70,16,26)
def b02(c,t,u):
    c.text(640,92,"The Simple Stacks path",F("inter",38),CY)
    L=[("Linux for beginners",DIM),("Docker for beginners",DIM),("Git basics",DIM),("Kubernetes basics   <- you are here",GR)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.14,0.2+i*0.14)); y=170+i*105
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+78),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+39,s,F("inter",30),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  why Kubernetes + architecture","2  pods and deployments","3  services, namespaces, config, secrets","4  probes, resource limits","5  demo, troubleshooting and quiz"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): cards(c,u,[("crash at night","who restarts it?",RD),("traffic doubles","who scales it?",YE),("new version","who updates it?",CY)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=24,gap=30)
def b05(c,t,u): cards(c,u,[("schedule","pick a node",CY),("self-heal","restart failures",GR),("scale","up and down",YE),("update","roll out + back",MG)],4,y0=160,y1=420,step=0.15,tsize=30,ssize=22,gap=20)
def b06(c,t,u): cards(c,u,[("control plane","the brain\ndecides",CY),("worker nodes","run your\ncontainers",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=28,gap=60)
def b07(c,t,u): cards(c,u,[("API server","front door",CY),("etcd","stores state",YE),("scheduler","picks a node",GR),("controllers","match your wishes",MG)],4,y0=160,y1=420,step=0.15,tsize=28,ssize=22,gap=20)
def b08(c,t,u): cards(c,u,[("kubelet","starts containers",CY),("runtime","containerd runs them",GR),("kube-proxy","service networking",YE)],3,y0=150,y1=420,step=0.2,tsize=32,ssize=22,gap=30)
b09=T([("cmd","kubectl version --client"),("out","Client Version: v1.31.0   (illustrative)",DIM),("cmd","minikube start"),("out","local cluster: minikube, kind or Docker Desktop",GR)],fs=22)
b10=T([("cmd","kubectl cluster-info"),("cmd","kubectl get nodes"),("out","NAME       STATUS   ROLES           AGE\nminikube   Ready    control-plane   5m",CY),("out","pattern: kubectl <verb> <resource>",YE)],fs=21)
def b11(c,t,u): cards(c,u,[("pod","smallest unit\n1+ containers",CY),("shares","one IP address\nand storage",GR)],2,y0=150,y1=420,step=0.25,tsize=48,ssize=28,gap=60)
b12=F7K("pod.yaml",["apiVersion: v1","kind: Pod","metadata:","  name: web","spec:","  containers:","    - name: web","      image: nginx:1.27"],fs=22,col=CY)
b13=T([("cmd","kubectl apply -f pod.yaml"),("out","pod/web created",GR),("cmd","kubectl get pods"),("out","NAME   READY   STATUS    RESTARTS\nweb    1/1     Running   0",CY),("cmd","kubectl describe pod web")],fs=21)
b14=T([("cmd","kubectl logs web"),("cmd","kubectl logs -f web"),("cmd","kubectl exec -it web -- sh"),("out","/ #   (a shell inside the container)",GR)],fs=22)
def b15(c,t,u): pairs(c,u,[("bare pod for a real app","use a Deployment"),("relying on a pod IP","use a Service name")])
def b16(c,t,u): cards(c,u,[("Deployment","wants 3 copies",CY),("ReplicaSet","keeps exactly 3",GR),("Pods","3 running",YE)],3,y0=150,y1=420,step=0.25,tsize=32,ssize=24,gap=40)
b17=F7K("deployment.yaml",["apiVersion: apps/v1","kind: Deployment","metadata: { name: web }","spec:","  replicas: 3","  selector:","    matchLabels: { app: web }","  template:","    metadata:","      labels: { app: web }","    spec:","      containers:","        - { name: web, image: nginx:1.27 }"],fs=18,col=CY)
b18=T([("cmd","kubectl apply -f deployment.yaml"),("cmd","kubectl get deployments"),("out","NAME   READY   UP-TO-DATE   AVAILABLE\nweb    3/3     3            3",CY),("cmd","kubectl scale deployment web --replicas=5")],fs=20)
b19=T([("cmd","kubectl delete pod web-7d9f-abcde"),("out","pod deleted",YE),("cmd","kubectl get pods"),("out","a new pod is already starting",GR),("out","self-healing at work",CY)],fs=22)
b20=T([("cmd","kubectl set image deployment/web web=nginx:1.27.1"),("cmd","kubectl rollout status deployment/web"),("out","pods replaced gradually, old ones keep serving",GR),("out","no downtime",CY)],fs=20)
b21=T([("cmd","kubectl rollout undo deployment/web"),("cmd","kubectl rollout history deployment/web"),("out","REVISION  CHANGE-CAUSE\n1         <none>\n2         <none>",DIM),("out","back to the previous version",GR)],fs=21)
b22=T([("cmd","kubectl get pods -l app=web"),("out","labels: app=web, env=prod",CY),("out","selectors find objects by labels",YE),("out","deployments + services use them",GR)],fs=22)
def b23(c,t,u): cards(c,u,[("pods","IPs change\ncome and go",RD),("service","stable name\nstable IP",GR)],2,y0=150,y1=420,step=0.25,tsize=48,ssize=28,gap=60)
b24=F7K("service.yaml",["apiVersion: v1","kind: Service","metadata: { name: web }","spec:","  selector: { app: web }","  ports:","    - port: 80","      targetPort: 80"],fs=22,col=CY)
def b25(c,t,u): cards(c,u,[("ClusterIP","inside the cluster\n(default)",CY),("NodePort","port on every node",YE),("LoadBalancer","public cloud address",GR)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=22,gap=30)
b26=T([("cmd","kubectl port-forward service/web 8080:80"),("out","Forwarding from 127.0.0.1:8080 -> 80",GR),("out","open http://localhost:8080",CY),("out","production: LoadBalancer or Ingress",YE)],fs=20)
b27=T([("cmd","kubectl exec -it web-7d9f-abcde -- sh"),("cmd","curl http://web"),("cmd","curl http://web.dev"),("out","service name = DNS name inside the cluster",GR)],fs=22)
b28=T([("cmd","kubectl create namespace dev"),("cmd","kubectl get pods -n dev"),("cmd","kubectl get pods --all-namespaces"),("out","dev, staging, prod: virtual sections",CY)],fs=22)
b29=F7K("configmap.yaml",["apiVersion: v1","kind: ConfigMap","metadata: { name: app-config }","data:","  LOG_LEVEL: info","  FEATURE_X: \"on\"","","# change config without rebuilding the image"],fs=22,col=YE)
def b30(c,t,u): pairs(c,u,[("secret = encrypted (myth)","base64 only, not encryption"),("everyone can read secrets","restrict + encrypt at rest")])
b31=F7K("pod env",["env:","  - name: LOG_LEVEL","    valueFrom:","      configMapKeyRef:","        name: app-config","        key: LOG_LEVEL","# or secretKeyRef for secrets"],fs=22,col=CY)
b32=F7K("resources",["resources:","  requests:","    cpu: 100m","    memory: 128Mi","  limits:","    cpu: 500m","    memory: 256Mi","# over the memory limit = killed"],fs=22,col=GR)
def b33(c,t,u): cards(c,u,[("liveness","alive?\nfail = restart",RD),("readiness","ready for traffic?\nfail = removed",GR)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=26,gap=60)
def b34(c,t,u): bul(c,u,["containers lose data on restart","volumes keep data","PersistentVolumeClaim asks for disk","databases need this (later video)"],title="Storage preview",size=27,step=0.2)
def b35(c,t,u): cards(c,u,[("/api","service A",CY),("/app","service B",GR),("ingress","one entry point",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
def b36(c,t,u): cards(c,u,[("apiVersion","which API",CY),("kind","what object",GR),("metadata","name + labels",YE),("spec","desired state",MG)],4,y0=160,y1=420,step=0.15,tsize=28,ssize=22,gap=20)
def b37(c,t,u): cards(c,u,[("imperative","kubectl create\nyou give orders",DIM),("declarative","kubectl apply -f\nkeep files in Git",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
def b38(c,t,u): bul(c,u,["kubectl get pods: status","kubectl describe pod: events","kubectl logs: app output","kubectl exec: look inside"],title="Debug order",size=27,step=0.2,mark="tick")
b39=T([("cmd","kubectl apply -f deployment.yaml"),("out","deployment.apps/web created",GR),("cmd","kubectl get pods"),("out","web-7d9f-4xk2p   1/1   Running\nweb-7d9f-8mq7z   1/1   Running\nweb-7d9f-t5c9w   1/1   Running",CY)],fs=20)
b40=T([("cmd","kubectl apply -f service.yaml"),("cmd","kubectl port-forward service/web 8080:80"),("out","browser: Welcome to nginx!",GR),("cmd","kubectl scale deployment web --replicas=5")],fs=20)
b41=T([("cmd","kubectl set image deployment/web web=nginx:1.27.1"),("cmd","kubectl rollout status deployment/web"),("out","deployment \"web\" successfully rolled out",GR),("cmd","kubectl rollout undo deployment/web")],fs=19)
b42=T([("out","web-5f7c   0/1   CrashLoopBackOff   5",RD),("cmd","kubectl logs web-5f7c --previous"),("out","read the last crash, then fix:",YE),("out","wrong command / missing env var / bug",DIM)],fs=21)
b43=T([("out","web-5f7c   0/1   ImagePullBackOff",RD),("cmd","kubectl describe pod web-5f7c"),("out","check: image name + tag, registry access",YE),("out","private registry: imagePullSecret",CY)],fs=21)
b44=T([("out","web-5f7c   0/1   Pending",YE),("cmd","kubectl describe pod web-5f7c"),("out","0/3 nodes: Insufficient memory",RD),("out","fix: lower requests, add nodes, fix the claim",GR)],fs=21)
def b45(c,t,u): pairs(c,u,[("bare pods","Deployments"),("image :latest","pinned image tags"),("no requests, no probes","requests, limits, probes")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Deployment vs a bare pod?","2. Why a Service in front of pods?","3. Liveness vs readiness?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  self-healing, scaling, rolling updates","2.  stable name + load balancing","3.  restart vs remove from traffic"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",26),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["pods run containers","deployments keep them running","services give stable access","ConfigMaps + Secrets hold settings"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Deployments + Services in depth",F("inter",32),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon7k.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon7k.BASE); neon7k.SC[sid](c,t,u); chrome(c,sid); return c.out()
