import json
T1="Kubernetes Deployments and Services in Depth: Rolling Updates, HPA, Ingress | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Kubernetes Deployments and Services in Depth

## Title options (pick one)
1. {T1}
2. Kubernetes Rolling Updates, Autoscaling, Services and Ingress Explained | Simple Stacks
3. Kubernetes Deep Dive: Deployments, HPA, Service Types and Ingress | Simple Stacks

## Description
Go beyond the basics. In this slow, beginner-friendly Terminal Neon explainer you will learn how Kubernetes Deployments and Services really work: deployment anatomy (replicas, selector, template), ReplicaSets, RollingUpdate with maxSurge and maxUnavailable, the Recreate strategy, rollout status, history, undo and --to-revision, pause and resume, what triggers a rollout, readiness probes, minReadySeconds and progressDeadlineSeconds, manual scaling, the Horizontal Pod Autoscaler (HPA) with metrics-server and CPU requests, graceful shutdown and SIGTERM, how Services use selectors and endpoints, port vs targetPort vs nodePort, NodePort, LoadBalancer, headless services, ExternalName, service DNS names, Ingress and ingress controllers, host and path routing, TLS with cert-manager, network policies, and a service debugging workflow. Includes three demos, real scenarios (stuck rollout, no endpoints, 503 errors during deploys), common mistakes and a quiz. Video 2 of the Simple Stacks Kubernetes series.

Search @simplestacks on YouTube for more Linux, Docker, Git and Kubernetes basics.

Chapters:
{CH}

Watch next:
Kubernetes Basics for Beginners: [link]
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Dockerfile Best Practices and Multi-Stage Builds: https://youtu.be/wrU4IpNKwEI
Docker Security and CI/CD for Beginners: [link]
Git Basics for Beginners: [link]
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU
NAT and Firewalls Explained: https://youtu.be/i0RMrGfehzY

Next on Simple Stacks: Kubernetes Config and Storage (coming soon)

## Tags
kubernetes deployment, kubernetes rolling update, kubernetes hpa, kubernetes autoscaling, kubernetes service types, kubernetes ingress, kubernetes nodeport loadbalancer, kubernetes endpoints, kubernetes readiness probe, kubectl rollout undo, kubernetes for beginners, learn kubernetes, k8s, devops basics, simple stacks, simple stacks kubernetes, @simplestacks, tech basics

## Pinned comment
Kubernetes series video 2 is live! Which part was new to you: maxSurge and maxUnavailable, the HPA, empty endpoints or ingress? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Kubernetes for Beginners (Simple Stacks)

## Thumbnail
Kubernetes_Deployments_Services_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output and image sizes are labelled in the video; your numbers will differ. Replace the Kubernetes Basics, Docker Security and CI/CD and Git Basics [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Kubernetes_Deployments_Services.md','w').write(kit)
H="#shorts #simplestacks #kubernetes #k8s"
IH="#kubernetes #k8s #devops #techbasics #simplestacks #reels #learntech #softwareengineer #cloudnative"
reels=[("Kubernetes Rolling Updates with Zero Downtime (maxSurge and maxUnavailable)","Reel_1_K8s_zero_downtime.mp4","Cover_1_K8s_zero_downtime.png","maxSurge lets Kubernetes add extra pods during an update. maxUnavailable: 0 keeps every old pod serving until a new one is ready. Always add a readiness probe too.","kubernetes rolling update, maxsurge maxunavailable, kubernetes zero downtime, kubernetes deployment, kubernetes for beginners, simple stacks, tech basics",H,IH),
("Kubernetes Autoscaling in 30 Seconds: the HPA","Reel_2_K8s_autoscaling_hpa.mp4","Cover_2_K8s_autoscaling_hpa.png","kubectl autoscale deployment web --cpu-percent=50 --min=2 --max=10. It needs the metrics server and CPU requests on your pods. More traffic means more pods, less traffic means fewer.","kubernetes hpa, horizontal pod autoscaler, kubectl autoscale, kubernetes autoscaling, kubernetes for beginners, simple stacks, tech basics",H,IH),
("Kubernetes Service Not Working? Check the Endpoints","Reel_3_K8s_no_endpoints.mp4","Cover_3_K8s_no_endpoints.png","kubectl get endpoints web. If the list is empty, the service selector does not match the pod labels, the pods are not ready, or they are in another namespace.","kubernetes service not working, kubernetes endpoints, kubectl get endpoints, kubernetes debugging, kubernetes for beginners, simple stacks, tech basics",H,IH)]
s=f"""# Shorts and Reels SEO: Kubernetes Deployments and Services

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
open('Shorts_Reels_SEO_Kubernetes_Deployments_Services.md','w').write(s)
