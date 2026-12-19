import json
T1="Kubernetes Basics for Beginners: Pods, Deployments, Services and kubectl | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Kubernetes Basics for Beginners

## Title options (pick one)
1. {T1}
2. Learn Kubernetes from Scratch: Pods, Deployments, Services and kubectl | Simple Stacks
3. Kubernetes Explained for Beginners: Architecture, Rolling Updates and Debugging | Simple Stacks

## Description
Running one container is easy; running hundreds across many machines is hard. Kubernetes (K8s) automates it. In this slow, beginner-friendly Terminal Neon explainer you will learn Kubernetes from zero: why it exists, the cluster architecture (control plane, API server, etcd, scheduler, controllers, kubelet, kube-proxy), kubectl and local clusters (minikube, kind), pods and pod YAML, logs and exec, why bare pods are a bad idea, Deployments and ReplicaSets, scaling, self-healing, rolling updates and rollbacks, labels and selectors, Services (ClusterIP, NodePort, LoadBalancer), port-forward, service discovery with DNS, namespaces, ConfigMaps, Secrets, requests and limits, liveness and readiness probes, a storage and Ingress preview, YAML structure, declarative vs imperative, and a debug workflow. Includes three demos, real troubleshooting scenarios (CrashLoopBackOff, ImagePullBackOff, Pending), common mistakes and a quiz. Video 1 of the Simple Stacks Kubernetes series.

Search @simplestacks on YouTube for more Linux, Docker, Git and networking basics.

Chapters:
{CH}

Watch next:
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Dockerfile Best Practices and Multi-Stage Builds: https://youtu.be/wrU4IpNKwEI
Docker Security and CI/CD for Beginners: [link]
Git Basics for Beginners: [link]
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU

Next on Simple Stacks: Kubernetes Deployments and Services in depth (coming soon)

## Tags
kubernetes basics, kubernetes for beginners, learn kubernetes, kubernetes tutorial, k8s, kubectl, kubernetes pods, kubernetes deployment, kubernetes service, kubernetes configmap, kubernetes secrets, kubernetes crashloopbackoff, devops basics, simple stacks, simple stacks kubernetes, @simplestacks, tech basics

## Pinned comment
Kubernetes series video 1 is live! Which part clicked for you: pods vs deployments, services, probes or the troubleshooting scenarios? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Kubernetes for Beginners (Simple Stacks)

## Thumbnail
Kubernetes_Basics_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output and image sizes are labelled in the video; your numbers will differ. Replace the Docker Security and CI/CD and Git Basics [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Kubernetes_Basics.md','w').write(kit)
H="#shorts #simplestacks #kubernetes #k8s"
IH="#kubernetes #k8s #devops #techbasics #simplestacks #reels #learntech #softwareengineer #cloudnative"
reels=[("Kubernetes Pod vs Deployment: Which One Should You Use?","Reel_1_K8s_pod_vs_deployment.mp4","Cover_1_K8s_pod_vs_deployment.png","A bare pod that dies is gone for good. A Deployment keeps the right number of pods running, rolls out updates and rolls back. For real apps, use Deployments.","kubernetes pod vs deployment, kubernetes deployment, kubernetes pods, k8s basics, kubernetes for beginners, simple stacks, tech basics",H,IH),
("5 kubectl Commands You Will Use Every Day","Reel_2_K8s_kubectl_basics.mp4","Cover_2_K8s_kubectl_basics.png","kubectl get pods, kubectl describe pod, kubectl logs, kubectl exec -it and kubectl apply -f. The five commands that cover most daily Kubernetes work.","kubectl commands, kubectl basics, kubectl get pods, kubectl logs, kubectl apply, kubernetes for beginners, simple stacks, tech basics",H,IH),
("Kubernetes Service Types in 30 Seconds: ClusterIP, NodePort, LoadBalancer","Reel_3_K8s_service_types.mp4","Cover_3_K8s_service_types.png","ClusterIP is reachable only inside the cluster (the default). NodePort opens a port on every node. LoadBalancer gets a public address from your cloud provider.","kubernetes service types, clusterip nodeport loadbalancer, kubernetes service, k8s basics, kubernetes for beginners, simple stacks, tech basics",H,IH)]
s=f"""# Shorts and Reels SEO: Kubernetes Basics

Full video this links to: **{T1}** (Simple Stacks)

## How to post
- **YouTube Shorts:** upload the Reel .mp4, paste the title and description below, set the cover with the matching *Cover* PNG if your app offers it. Add the full video link as a related video once it is live.
- **Instagram Reels:** upload the same .mp4, tap *Edit cover > Add from gallery*, choose the matching *Cover* PNG (text sits inside the centre 4:5 area). Paste the caption and hashtags.
- Best time (India audience): test 7 to 9 PM IST against 11:11 AM. One Reel per day.
- Add the full video link in the first line of the pinned comment once the long video is live.
"""
for i,(ti,mp,cv,d,tg,ht,ih) in enumerate(reels,1):
    s+=f"""
---
## Reel {i}: {ti}
Files: `{mp}`  |  Cover: `{cv}`

### YouTube Shorts
**Title:** {ti} #shorts

**Description:**
{d}
Watch the full video: {T1} [link]
New tech explainers on Simple Stacks. (@simplestacks). Subscribe!
{ht}

**Tags:** {tg}

**Pinned comment:** Want the full explanation? Watch "{T1}" on the channel [link]. What should I explain next?

### Instagram Reel
**Caption:**
{ti}. 👇
{d}
Full video on YouTube: Simple Stacks (link in bio).
Follow Simple Stacks (@simplestacks) for more tech basics.

**Hashtags:** {ih}

**Cover text:** use the Cover PNG as is.
"""
open('Shorts_Reels_SEO_Kubernetes_Basics.md','w').write(s)
