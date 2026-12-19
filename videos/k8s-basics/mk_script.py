S=[
("b01","Kubernetes basics for beginners","Running one container is easy. Running hundreds, across many machines, is hard. Kubernetes solves that. In this video, you will learn Kubernetes from zero. Pods, deployments, services, config, and how to fix common errors."),
("b02","Where Kubernetes fits","This is video one of the Kubernetes series on Simple Stacks. Earlier videos covered Linux, Docker, and Git. You build the image with Docker, store the code in Git, and Kubernetes runs it, at scale. Watch the Docker videos first, if you are new."),
("b03","What we will cover","Our plan. Why Kubernetes exists. Then its architecture. Then pods, and deployments. Then services, namespaces, config, and secrets. Then health checks, and resource limits. Finally a demo, three troubleshooting scenarios, and a quiz."),
("b04","Why Kubernetes","Docker runs containers on one machine. But what if a container crashes at night? What if traffic doubles? What if you need to update without downtime? Doing this by hand does not scale. Kubernetes, or K eight S, automates it."),
("b05","What Kubernetes does","Kubernetes schedules containers onto machines. It restarts failed ones, which is self healing. It scales up and down. It rolls out updates gradually, and rolls back if needed. You describe the state you want, and Kubernetes makes it so."),
("b06","The cluster","A Kubernetes cluster has two parts. The control plane is the brain, and makes decisions. The worker nodes are the machines that actually run your containers. You talk to the control plane, and it directs the nodes."),
("b07","The control plane","Inside the control plane. The A P I server is the front door, and everything talks to it. Etcd is the database that stores the cluster state. The scheduler picks a node for each new pod. Controllers keep reality matching your wishes."),
("b08","Worker nodes","Each worker node runs three things. The kubelet is an agent that starts the containers the control plane asks for. A container runtime, like containerd, runs them. And kube proxy handles the networking rules, for services."),
("b09","Tools you need","You need kubectl, the command line client. And a local cluster to practice. Minikube, kind, and Docker Desktop all give you a small cluster on your laptop. Install one, then check, kubectl, version."),
("b10","First kubectl commands","Kubectl cluster dash info shows the cluster is alive. Kubectl get nodes lists the machines. Kubectl get pods lists your pods. The pattern is always the same. Kubectl, a verb, then a resource. Get, describe, apply, delete."),
("b11","What is a pod","A pod is the smallest thing Kubernetes runs. It wraps one or more containers that share a network address and storage. Most pods hold a single container. Think of a pod as one running instance of your app."),
("b12","Pod YAML","Kubernetes uses YAML files. This one has api version, kind pod, metadata with a name, and a spec. The spec lists containers. Each has a name and an image, like nginx. Indentation matters in YAML, so use spaces, not tabs."),
("b13","Create a pod","Save the file, then run, kubectl apply, dash f, pod dot yaml. Kubectl get pods shows its status, going from pending, to running. Kubectl describe pod, and the name, shows details, and the events at the bottom. Events explain most problems."),
("b14","Logs and exec","Kubectl logs, and the pod name, prints the container output. Add dash f to follow it live. Kubectl exec, dash it, the pod name, dash dash, sh, opens a shell inside. These two commands are your main debugging tools."),
("b15","Pods are disposable","Pods are temporary. If a pod dies, or its node fails, it is gone, and gets a new name, and a new I P address. You should not create bare pods for real apps. Instead, you ask a controller to manage them."),
("b16","Deployments","A deployment is that controller. You say, I want three copies of this pod. The deployment creates a replica set, and the replica set keeps exactly three pods running. Deployments also handle updates and rollbacks."),
("b17","Deployment YAML","The kind is deployment. Under spec, replicas is three. The selector says which pods belong to it, using labels. The template is the pod definition, with a label, like app, web, and a container. The labels must match."),
("b18","Apply and scale","Apply the file, and three pods appear. Kubectl get deployments shows ready, three of three. To change the count, run, kubectl scale deployment web, dash dash replicas, five. Or edit the file, and apply again. Both work."),
("b19","Self healing","Delete a pod by hand, with kubectl delete pod. A new one appears within seconds. The deployment noticed that only two pods existed, instead of three, and created another. That is self healing, working for you."),
("b20","Rolling updates","To release a new version, change the image. Kubectl set image, deployment web, web equals nginx colon one point twenty seven. Kubernetes replaces pods gradually. Some old pods keep serving traffic, while new ones start. No downtime."),
("b21","Rollbacks","Something broke after the update? Kubectl rollout undo, deployment web, goes back to the previous version. Kubectl rollout status shows progress. Kubectl rollout history lists revisions. Fast rollbacks make releases much less scary."),
("b22","Labels and selectors","Labels are key value tags on objects, like app equals web, or env equals prod. Selectors find objects by their labels. Deployments, and services, use them to find pods. Try, kubectl get pods, dash l, app equals web."),
("b23","Why services","Pods come and go, and their I P addresses change. How does another app reach them? A service gives a stable name, and a stable I P address, in front of a group of pods. It also spreads traffic across them."),
("b24","Service YAML","The kind is service. The selector says app, web, so it targets those pods. Under ports, port eighty is the service port, and target port is the container port. Apply it, and kubectl get service shows its cluster I P."),
("b25","Service types","There are three main types. Cluster I P, the default, is reachable only inside the cluster. Node port opens a port on every node. Load balancer asks the cloud for an external load balancer, with a public address."),
("b26","Reach your app","On a laptop, the quick way is port forward. Kubectl port dash forward, service slash web, eight zero eight zero, colon, eighty. Then open localhost, port eight thousand eighty. In production, you use a load balancer or an ingress."),
("b27","Service discovery","Inside the cluster, pods reach a service by name. A service called web in the default namespace is available at, web. Other namespaces use, web dot, namespace. Cluster D N S makes names work, so you never hard code I P addresses."),
("b28","Namespaces","Namespaces split a cluster into virtual sections, like dev, staging, and prod. Names only need to be unique inside a namespace. Kubectl get pods, dash n, dev, lists one namespace. Dash dash all dash namespaces shows everything."),
("b29","ConfigMaps","Keep configuration out of your image. A config map stores plain settings, like a log level, or a feature flag. You create it from a file, or from literals. Change the config, without rebuilding the container image."),
("b30","Secrets","A secret stores sensitive values, like passwords, and A P I keys. Be careful. By default secrets are only base sixty four encoded, which is not encryption. Limit who can read them, and enable encryption at rest in real clusters."),
("b31","Use config in pods","Pods use config in two ways. As environment variables, with, value from, config map key ref, or secret key ref. Or as files, mounted as a volume. Mounted files can update, while a pod runs. Environment variables cannot."),
("b32","Requests and limits","Always set resources. Requests tell the scheduler how much C P U and memory a pod needs. Limits are the maximum it may use. Go over the memory limit, and the container is killed. Without requests, scheduling is guesswork."),
("b33","Health probes","Probes tell Kubernetes about health. The liveness probe asks, are you alive? If it fails, the container restarts. The readiness probe asks, are you ready for traffic? If it fails, the pod is removed from the service, until it recovers."),
("b34","Storage preview","Containers lose data when they restart. For storage, Kubernetes uses volumes. A persistent volume claim asks for disk space, and the cluster provides it. Databases need this. We will cover storage in a later video."),
("b35","Ingress preview","A load balancer per service gets expensive. An ingress is a single entry point for http traffic, with rules, like, slash api goes to one service, and slash app goes to another. An ingress controller, like nginx, does the work."),
("b36","YAML structure","Every Kubernetes object has four top level parts. Api version, kind, metadata, and spec. Metadata has the name, and labels. Spec describes the desired state. Learn this skeleton, and every manifest becomes readable."),
("b37","Declarative style","Kubectl create, and run, are imperative. You give orders. Kubectl apply, with a file, is declarative. You state the goal, and keep the file in Git. Teams prefer declarative, because history, review, and rollback come for free."),
("b38","Debug workflow","A simple debug order. Kubectl get pods, to see status. Kubectl describe pod, to read the events. Kubectl logs, to read the app output. Then kubectl exec, to look inside. Following this order solves most problems."),
("b39","Demo: first deployment","Demo time. Save the deployment file, and run kubectl apply. Then kubectl get pods. Three pods, status running. Then kubectl get deployments, three of three ready. A running app, in a few commands. Output is illustrative."),
("b40","Demo: expose and scale","Now create the service, and apply it. Port forward to it, and open the browser. You see the nginx welcome page. Then scale to five replicas, and watch two more pods appear. Traffic spreads across all five."),
("b41","Demo: update and rollback","Update the image to a new version. Watch the rollout status, as pods are replaced one by one. Then pretend it is broken, and run rollout undo. The old version returns, and users barely notice."),
("b42","Scenario: CrashLoopBackOff","Scenario. A pod shows crash loop back off. The container starts, then exits, again and again. Run kubectl logs, with dash dash previous, to see why. Common causes are a wrong command, a missing environment variable, or a bug."),
("b43","Scenario: ImagePullBackOff","Scenario. Image pull back off. Kubernetes cannot download the image. Check the image name and tag for typos. Check the registry is reachable. For private registries, create an image pull secret. Describe pod shows the exact error."),
("b44","Scenario: Pending","Scenario. A pod stays pending. The scheduler cannot place it. Describe pod says why, often not enough C P U or memory, or a volume that cannot attach. Lower the requests, add nodes, or fix the claim."),
("b45","Common mistakes","Common mistakes. Bare pods instead of deployments. Using the latest image tag. No resource requests or limits. No probes. Secrets committed to Git. Editing live objects by hand instead of changing the file. And ignoring events."),
("b46","Quiz time","Quiz time. Question one. What does a deployment give you, that a bare pod does not? Question two. Why use a service in front of pods? Question three. What is the difference between liveness and readiness? Pause, and think."),
("b47","Quiz answers","Answers. One, self healing, scaling, and rolling updates. Two, a stable name and address, plus load balancing, while pods change. Three, liveness restarts a broken container, and readiness removes a pod from traffic, until it is ready."),
("b48","Recap and subscribe","Let's recap. Pods run containers. Deployments keep them running, and update them. Services give stable access. Config map and secrets hold settings. Please like, and subscribe to Simple Stacks. Next, Kubernetes deployments and services, in depth."),
]
CTA="Want the full story, in detail? Watch my video, Kubernetes Basics for Beginners, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Pod vs Deployment","Should you create a bare pod? Almost never."),
("r1b","Pod","A pod dies, and it is gone. No one brings it back."),
("r1c","Deployment","A deployment keeps the right number of pods running, and rolls out updates."),
("r1d","Rule","Use deployments for real apps."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","kubectl basics","Five commands you will use every day."),
("r2b","See things","Kubectl get pods. Kubectl describe pod."),
("r2c","Debug","Kubectl logs. Kubectl exec, dash it."),
("r2d","Change things","Kubectl apply, dash f, file dot yaml."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Service types","How do you reach your pods?"),
("r3b","ClusterIP","Cluster I P, only inside the cluster. The default."),
("r3c","NodePort","Node port, opens a port on every node."),
("r3d","LoadBalancer","Load balancer, gets a public address from the cloud."),
("r3e","Full video on Simple Stacks",CTA),
]
out=[dict(id=i,say=s,cap=c) for i,c,s in S+R]
long=[o for o in out if o['id'].startswith('b')]
open('script_text.py','w').write("SCENES = "+repr(long).replace("}, {","},\n {")+"\n")
reels=[o for o in out if o['id'].startswith('r')]
import os
for k in "123":
    rr=[dict(o) for o in reels if o['id'].startswith('r'+k)]
    for o in rr: o['id']=o['id'][2]
    os.makedirs(f'../reels/r{k}',exist_ok=True)
    open(f'../reels/r{k}/script_text.py','w').write("SCENES = "+repr(rr).replace("}, {","},\n {")+"\n")
w=sum(len(o['say'].split()) for o in long); print(len(long),w,w/150,"min@150wpm")
