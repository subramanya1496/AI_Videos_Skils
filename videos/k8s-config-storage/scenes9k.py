from neon9k import *
import neon9k
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F9K(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)

def b01(c,t,u):
    hero(c,t,u,"Config",None,CY,130,170); c.text(640,330,typed("+ Storage in Kubernetes",P(u,0.25,0.5)),F("inter",54),TX)
    pillrow(c,u,["ConfigMaps","Secrets","volumes","PVCs"],450,0.5,0.1,70,16,24)
def b02(c,t,u):
    c.text(640,92,"The Kubernetes series",F("inter",38),CY)
    L=[("01  Kubernetes basics",DIM),("02  Deployments + Services",DIM),("03  Config + storage   <- here",GR)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.14,0.2+i*0.14)); y=190+i*110
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+80),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+40,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  ConfigMaps: settings","2  Secrets: sensitive values","3  volumes: sharing files","4  PV, PVC, StorageClass","5  StatefulSets, demo, scenarios, quiz"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): cards(c,u,[("dev","LOG_LEVEL=debug",CY),("staging","LOG_LEVEL=info",YE),("prod","LOG_LEVEL=warn",GR)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
def b05(c,t,u): cards(c,u,[("ConfigMap","plain settings\nkey: value or files",CY),("not for","passwords\nand tokens",RD)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=28,gap=60)
b06=F9K("configmap.yaml",["apiVersion: v1","kind: ConfigMap","metadata:","  name: app-config","data:","  LOG_LEVEL: info","  APP_MODE: production"],fs=24,col=CY)
b07=T([("cmd","kubectl create configmap app-config --from-literal=LOG_LEVEL=info"),("cmd","kubectl create configmap nginx-conf --from-file=nginx.conf"),("out","configmap/nginx-conf created",GR)],fs=18)
b08=F9K("pod.yaml (env)",["envFrom:","  - configMapRef:","      name: app-config","env:","  - name: MODE","    valueFrom:","      configMapKeyRef:","        name: app-config","        key: APP_MODE"],fs=21,col=GR)
b09=F9K("pod.yaml (files)",["volumeMounts:","  - name: cfg","    mountPath: /etc/app","volumes:","  - name: cfg","    configMap:","      name: app-config","# each key becomes a file in /etc/app"],fs=21,col=YE)
def b10(c,t,u): cards(c,u,[("env variables","simple\nfixed at pod start",CY),("mounted files","can update live\napp must reload",GR)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=26,gap=60)
def b11(c,t,u): pairs(c,u,[("env var: edit ConfigMap","restart pods to apply"),("mounted file: edit","updates in ~1 minute")])
b12=F9K("immutable configmap",["kind: ConfigMap","metadata:","  name: app-config-v2","immutable: true","data:","  LOG_LEVEL: info","","# never edited: create v3 instead"],fs=22,col=CY)
def b13(c,t,u): cards(c,u,[("password","db login",CY),("API key","third party",GR),("token","auth",YE),("certificate","TLS",MG)],4,y0=150,y1=420,step=0.15,tsize=26,ssize=22,gap=22)
b14=T([("cmd","kubectl create secret generic db-secret --from-literal=password=S3cret"),("out","secret/db-secret created",GR),("cmd","kubectl get secret db-secret"),("out","NAME        TYPE     DATA\ndb-secret   Opaque   1",CY)],fs=18)
b15=T([("out","password: UzNjcmV0",CY),("cmd","echo UzNjcmV0 | base64 -d"),("out","S3cret",RD),("out","base64 = formatting, NOT encryption",YE)],fs=22)
def b16(c,t,u): bul(c,u,["encryption at rest","RBAC: limit who can read","never commit secrets to Git","secret managers, sealed secrets"],title="Protecting secrets",size=27,step=0.2,mark="tick")
b17=F9K("pod.yaml (secret)",["env:","  - name: DB_PASSWORD","    valueFrom:","      secretKeyRef:","        name: db-secret","        key: password","","# or mount as a volume (read-only, in memory)"],fs=20,col=GR)
def b18(c,t,u): cards(c,u,[("Opaque","any data\n(default)",CY),("dockerconfigjson","registry login\nimagePullSecrets",GR),("tls","cert + key\nfor Ingress",YE)],3,y0=150,y1=420,step=0.2,tsize=26,ssize=24,gap=30)
def b19(c,t,u): pairs(c,u,[("password in a ConfigMap","passwords in a Secret"),("secret YAML in Git","never commit secrets")])
def b20(c,t,u): cards(c,u,[("container","restarts"),("files inside","gone")] and [("container restarts","fresh file system",YE),("data inside","lost",RD)],2,y0=150,y1=420,step=0.25,tsize=36,ssize=28,gap=60)
def b21(c,t,u): cards(c,u,[("volumes","declared under spec",CY),("volumeMounts","under each container",GR),("same name","connects the two",YE)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=22,gap=30)
b22=F9K("pod.yaml",["containers:","  - name: app","    volumeMounts:","      - name: shared","        mountPath: /data","volumes:","  - name: shared","    emptyDir: {}"],fs=24,col=CY)
def b23(c,t,u): cards(c,u,[("emptyDir","starts empty\ndies with the pod",YE),("survives","container restarts\nshared in a pod",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=28,gap=60)
b24=F9K("hostPath (avoid)",["volumes:","  - name: logs","    hostPath:","      path: /var/log","","# tied to one node","# exposes the host: avoid for apps"],fs=24,col=RD)
def b25(c,t,u): cards(c,u,[("emptyDir","temporary",YE),("configMap/secret","inject config",CY),("hostPath","avoid",RD),("PVC","data that survives",GR)],4,y0=150,y1=420,step=0.15,tsize=24,ssize=22,gap=22)
def b26(c,t,u): pairs(c,u,[("pod deleted: data gone","storage outside the pod"),("pod moves to a new node","data follows the pod")])
def b27(c,t,u): cards(c,u,[("PV","a piece of storage\ncloud disk, NFS...",CY),("cluster resource","like a node",GR)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=28,gap=60)
def b28(c,t,u): cards(c,u,[("PVC","request for storage\n10Gi + access mode",GR),("binding","K8s matches\nPVC to a PV",CY)],2,y0=150,y1=420,step=0.25,tsize=44,ssize=28,gap=60)
def b29(c,t,u): cards(c,u,[("PV","the apartment",CY),("PVC","the rental request",GR),("Pod","moves in",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=26,gap=30)
b30=F9K("pvc.yaml",["apiVersion: v1","kind: PersistentVolumeClaim","metadata:","  name: data-pvc","spec:","  accessModes: [ReadWriteOnce]","  resources:","    requests:","      storage: 1Gi"],fs=22,col=GR)
b31=F9K("pod.yaml (PVC)",["containers:","  - name: db","    volumeMounts:","      - name: data","        mountPath: /var/lib/data","volumes:","  - name: data","    persistentVolumeClaim:","      claimName: data-pvc"],fs=21,col=CY)
def b32(c,t,u): cards(c,u,[("RWO","one node\nread + write",GR),("ROX","many nodes\nread only",CY),("RWX","many nodes\nread + write (NFS)",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=24,gap=30)
def b33(c,t,u): cards(c,u,[("Delete","claim deleted:\nvolume + data gone",RD),("Retain","claim deleted:\ndata kept",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=28,gap=60)
def b34(c,t,u): cards(c,u,[("StorageClass","fast-ssd, cheap-disk",CY),("PVC names it","storageClassName",YE),("auto volume","dynamic provisioning",GR)],3,y0=150,y1=420,step=0.2,tsize=28,ssize=22,gap=30)
b35=T([("cmd","kubectl get storageclass"),("out","NAME                 PROVISIONER\nstandard (default)   k8s.io/minikube-hostpath",CY),("out","no class in the PVC = default is used",GR)],fs=19)
def b36(c,t,u): bul(c,u,["no StorageClass, or no default","no PV matches size or mode","storage system not ready","kubectl describe pvc: read events"],title="Why a claim stays Pending",size=26,step=0.2)
def b37(c,t,u): cards(c,u,[("db-0","own name\nown volume",CY),("db-1","own name\nown volume",GR),("db-2","own name\nown volume",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=24,gap=30)
def b38(c,t,u): bul(c,u,["ordered start, stable names","pairs with a headless service","databases, queues, clusters","web apps: use a Deployment"],title="StatefulSet usage",size=27,step=0.2,mark="tick")
b39=T([("cmd","kubectl exec app -- env | grep -E 'LOG|DB'"),("out","LOG_LEVEL=debug\nDB_PASSWORD=S3cret",CY),("out","both values injected (illustrative)",GR)],fs=21)
b40=T([("cmd","kubectl get pvc"),("out","data-pvc   Bound   1Gi   RWO",GR),("cmd","kubectl exec db -- touch /data/hello"),("cmd","kubectl delete pod db"),("cmd","kubectl exec db2 -- ls /data"),("out","hello   (data survived, illustrative)",CY)],fs=19)
b41=T([("cmd","kubectl edit configmap app-config"),("out","mounted file: new value after ~1 minute",GR),("out","env var: still the old value",YE),("cmd","kubectl rollout restart deployment/app"),("out","new pods get the new value",GR)],fs=19)
b42=T([("cmd","kubectl get pods"),("out","app-7d9f   0/1   CreateContainerConfigError",RD),("cmd","kubectl describe pod app-7d9f"),("out","Error: configmap \"app-config\" not found",YE),("out","check the name + namespace",GR)],fs=19)
b43=T([("cmd","kubectl get pvc"),("out","data-pvc   Pending",RD),("cmd","kubectl describe pvc data-pvc"),("out","no storage class found",YE),("out","set a default class or name one",GR)],fs=20)
def b44(c,t,u): bul(c,u,["data written inside the container","restart = clean file system = lost","mount a PVC at the data folder","data now survives restarts"],title="Database lost its data",size=26,step=0.2,mark="tick")
def b45(c,t,u): pairs(c,u,[("password in a ConfigMap","use a Secret"),("secrets committed to Git","keep them out of Git"),("emptyDir for a database","use a PVC")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Why is a Secret not secure by default?","2. PV vs PVC?","3. A PVC is Pending: two causes?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  only base64: use RBAC + encryption","2.  PV = storage, PVC = the request","3.  no StorageClass, no matching PV"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",25),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["ConfigMaps: settings","Secrets: sensitive values","volumes share files","PVCs keep data safe"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Jenkins CI/CD",F("inter",32),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon9k.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon9k.BASE); neon9k.SC[sid](c,t,u); chrome(c,sid); return c.out()
