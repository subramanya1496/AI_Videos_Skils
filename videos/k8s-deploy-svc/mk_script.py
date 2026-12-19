S=[
("b01","Deployments and Services in depth","You know pods, deployments, and services. Now let's go deeper. In this video, you will learn how rolling updates really work, how to scale automatically, how services route traffic, and how ingress exposes your apps."),
("b02","Kubernetes series, video 2","This is video two of the Kubernetes series on Simple Stacks. Video one covered the basics. If pods, deployments, or services are new to you, watch that first. Next video, we cover config and storage."),
("b03","What we will cover","Our plan. Deployment anatomy. Then rolling updates, rollbacks, and probes. Then scaling, with the horizontal pod autoscaler. Then service types and endpoints. Then ingress. Then debugging, a demo, three scenarios, and a quiz."),
("b04","Quick recap","A quick recap. A pod runs containers. A deployment keeps a set of identical pods running, and updates them. A service gives those pods one stable name and address. Everything today builds on these three ideas."),
("b05","Deployment anatomy","A deployment has three key parts. Replicas, how many pods you want. A selector, which pods belong to it. And a template, the pod blueprint. Change the template, and Kubernetes rolls out a new version."),
("b06","Selectors must match","The selector must match the labels in the pod template. If they differ, the deployment is rejected. Also, the selector cannot be changed after creation. Choose labels carefully, like app, and the app name."),
("b07","Replica sets","Each version of your template gets its own replica set. Update the image, and Kubernetes creates a new replica set, and slowly scales it up, while scaling the old one down. Old replica sets are kept, which makes rollbacks possible."),
("b08","Rolling update strategy","The default strategy is rolling update. Two settings control it. Max surge, how many extra pods may exist during the update. And max unavailable, how many pods may be missing. Both can be a number, or a percentage."),
("b09","Strategy YAML","Under spec, add strategy, type rolling update. Then rolling update, max surge one, max unavailable zero. This tells Kubernetes, always keep every pod serving, and add one new pod at a time. Safe, but a little slower."),
("b10","Rolling update example","Say four replicas, surge one, unavailable zero. Kubernetes starts a fifth pod, with the new version. When it is ready, it stops one old pod. Then repeats. At every moment, at least four pods serve traffic."),
("b11","Recreate strategy","The other strategy is recreate. It stops all old pods first, then starts the new ones. There is downtime, but it is useful when two versions must never run together, for example, during a database schema change."),
("b12","Rollout commands","Kubectl rollout status shows progress, and waits for it to finish. Kubectl rollout history lists revisions. Kubectl rollout undo goes back one version. Use annotation, kubernetes dot io slash change dash cause, to record why."),
("b13","Roll back to a revision","You can go to a specific version. Kubectl rollout undo, deployment web, dash dash to dash revision, two. Remember, history is limited by revision history limit, which defaults to ten. Old replica sets beyond that are deleted."),
("b14","Pause and resume","Want to make several changes, and roll them out together? Kubectl rollout pause stops new rollouts. Make your edits. Then kubectl rollout resume, and one single rollout happens. It is handy for canary style checks."),
("b15","What triggers a rollout","Only changes to the pod template trigger a rollout. Image, environment variables, resources, and labels in the template. Changing replicas does not. Scaling is instant, and creates no new replica set."),
("b16","Probes and rollouts","Readiness probes make rolling updates safe. A new pod receives traffic only after its readiness probe passes. Without one, Kubernetes thinks the pod is ready the moment it starts, and users may see errors."),
("b17","Rollout timing","Min ready seconds says, a pod must stay ready this long, before it counts as available. Progress deadline seconds, default six hundred, marks the rollout as failed, if it takes too long. Use both, for safer releases."),
("b18","Manual scaling","Scaling by hand is easy. Kubectl scale deployment web, dash dash replicas, six. But humans cannot watch traffic around the clock. For changing load, let Kubernetes scale for you."),
("b19","Autoscaling idea","The horizontal pod autoscaler, or H P A, adds and removes pods automatically. It watches a metric, usually C P U, and compares it to your target. Busy pods above the target, add replicas. Idle pods, remove replicas."),
("b20","Create an HPA","Kubectl autoscale deployment web, dash dash cpu dash percent equals fifty, dash dash min two, dash dash max ten. Kubernetes keeps average C P U near fifty percent, always between two and ten pods. Check with, kubectl get H P A."),
("b21","HPA requirements","Two things are needed. A metrics server running in the cluster, which provides usage data. And C P U requests on your pods, because the percentage is measured against the request. No requests, no autoscaling."),
("b22","Graceful shutdown","When a pod stops, Kubernetes sends a term signal, and waits for the grace period, thirty seconds by default, before killing it. Handle the signal in your app, and finish in flight requests. A pre stop hook can add a short pause."),
("b23","How services route","A service has a selector. Kubernetes finds all ready pods with matching labels, and lists their addresses as endpoints. Kube proxy on each node then spreads connections across those endpoints. Not ready pods are left out."),
("b24","Check endpoints","Kubectl get endpoints, web, shows the pod addresses behind a service. If the list is empty, the service has no pods to send traffic to. This one command explains many, why can I not reach my app, problems."),
("b25","Three ports","Confusing, but important. Port is what the service listens on. Target port is the port inside the pod container. Node port is the port opened on every node, only for the node port type. Traffic flows through all three."),
("b26","NodePort in detail","A node port service opens the same port on every node, in the range thirty thousand, to thirty two thousand seven hundred sixty seven. Reach it at, node I P, colon, the port. It is fine for testing, but not elegant for production."),
("b27","LoadBalancer in detail","On a cloud, type load balancer asks the provider to create a real load balancer, with a public address. It is simple, but each service gets its own balancer, and its own cost. On a laptop, it stays pending."),
("b28","Headless services","Set cluster I P to none, and you get a headless service. It has no virtual address. D N S returns the pod addresses directly. Databases and stateful sets use this, when clients need to talk to specific pods."),
("b29","ExternalName","An external name service maps a service name to an outside D N S name, like, db dot example dot com. Pods call the short name, and Kubernetes returns a C name. It lets you move a dependency, later, without changing code."),
("b30","Service DNS names","The full name of a service is, service, dot, namespace, dot, svc, dot, cluster, dot local. Inside the same namespace, the short name works. From another namespace, use service dot namespace. Never hard code pod I P addresses."),
("b31","Why ingress","A load balancer per service gets costly. Ingress gives one entry point, for http and https traffic. Rules route by host name, or by path. api dot example dot com goes to one service, and slash shop goes to another."),
("b32","Ingress controller","An ingress object is only a set of rules. An ingress controller, running in the cluster, reads the rules, and does the routing. Nginx ingress, Traefik, and cloud controllers are common. Without a controller, ingress does nothing."),
("b33","Ingress YAML","Kind ingress. Under spec, rules, host, shop dot example dot com. Then http paths. Path slash api, path type prefix, backend service name api, port eighty. Path slash, goes to the web service. Apply it, and traffic is routed."),
("b34","TLS with ingress","For https, add a tls section, with the host, and a secret name. The secret holds the certificate, and private key. Cert manager can request and renew free certificates, from Let's Encrypt, automatically. No more manual renewals."),
("b35","Host and path routing","Two styles. Host based, each service has its own domain name. Path based, one domain, with different paths. You can mix both. The ingress controller picks the best matching rule, then forwards to the right service."),
("b36","Network policies","By default, every pod can talk to every pod. Network policies restrict that. For example, only the web pods may reach the database pods. They need a network plugin that supports them, like Calico or Cilium."),
("b37","Debug a service","A debug order for services. One, kubectl get service, confirm the ports. Two, kubectl get endpoints, are pods listed? Three, kubectl get pods dash dash show labels. Four, test from inside, with kubectl run, and curl."),
("b38","No endpoints","Empty endpoints usually mean one of three things. The selector does not match the pod labels. The pods are not ready, so a probe fails. Or the pods are in another namespace. Fix the label, or the probe, and endpoints appear."),
("b39","Demo: rolling update","Demo. A deployment with four replicas, surge one, unavailable zero. Set the new image. Watch with kubectl get pods, dash w. A new pod starts, becomes ready, then an old one stops. Always four serving. Output is illustrative."),
("b40","Demo: autoscaling","Create the H P A, target fifty percent. Generate load with a busybox loop. Kubectl get H P A dash w shows C P U rising, and replicas going from two, to five. Stop the load, and after a few minutes, it scales back down."),
("b41","Demo: ingress","Enable the ingress controller. On minikube, minikube addons enable ingress. Apply the ingress file. Add the host name to your hosts file. Then curl, shop dot local, slash api, reaches the api service. One door, many apps."),
("b42","Scenario: stuck rollout","Scenario. The rollout hangs at, two of four updated. New pods never become ready. Describe the new pod, and check the readiness probe, the image, and the logs. Fix it, or run rollout undo. The old pods kept serving the whole time."),
("b43","Scenario: no endpoints","Scenario. The service exists, but connection refused. Endpoints are empty. The service selector says app, web, but the pods are labelled, app, website. Fix the label, and endpoints appear within seconds."),
("b44","Scenario: errors on deploy","Scenario. Users get five oh three errors during every deployment. There is no readiness probe, so traffic reaches pods that are not ready. Add a readiness probe, set max unavailable to zero, and handle graceful shutdown."),
("b45","Common mistakes","Common mistakes. No readiness probe. Selector and labels that differ. Autoscaling without C P U requests. A load balancer for every service. Latest image tag, so rollbacks mean nothing. And ignoring revision history."),
("b46","Quiz time","Quiz time. Question one. What do max surge and max unavailable control? Question two. Why does an H P A need C P U requests? Question three. Empty endpoints on a service. Name two possible causes. Pause, and think."),
("b47","Quiz answers","Answers. One, how many extra pods, and how many missing pods, are allowed during a rolling update. Two, the percentage is measured against the request. Three, a label mismatch, failing readiness probes, or a wrong namespace."),
("b48","Recap and subscribe","Let's recap. Rolling updates, with probes, release safely. Autoscaling follows the load. Services route to ready pods. Ingress is one entry point for many apps. Please like, and subscribe to Simple Stacks. Next, Kubernetes config and storage."),
]
CTA="Want the full story, in detail? Watch my video, Kubernetes Deployments and Services in Depth, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Zero downtime","How rolling updates avoid downtime."),
("r1b","Max surge","Max surge lets Kubernetes add extra pods during an update."),
("r1c","Max unavailable","Max unavailable zero means every old pod keeps serving, until a new one is ready."),
("r1d","Add a probe","Always add a readiness probe too."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Autoscaling","Let Kubernetes scale your app for you."),
("r2b","Create an HPA","Kubectl autoscale deployment web, cpu percent fifty, min two, max ten."),
("r2c","Needs","It needs the metrics server, and C P U requests on your pods."),
("r2d","Result","More traffic, more pods. Less traffic, fewer pods."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","No endpoints","Service not working? Check the endpoints."),
("r3b","The command","Kubectl get endpoints, and the service name."),
("r3c","Empty list","The selector does not match the pod labels."),
("r3d","Fix","Match the labels. Check pod readiness. Check the namespace."),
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
