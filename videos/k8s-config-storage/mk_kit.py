import json
T1="Kubernetes Config and Storage: ConfigMaps, Secrets, Volumes and PVCs | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Kubernetes Config and Storage

## Title options (pick one)
1. {T1}
2. Kubernetes ConfigMaps, Secrets, Volumes and PVCs for Beginners | Simple Stacks
3. Kubernetes Config and Storage: ConfigMap, Secret, PV, PVC, StorageClass | Simple Stacks

## Description
Your app needs settings, passwords and a place to keep data. In this slow, beginner-friendly Terminal Neon explainer you will learn Kubernetes config and storage: why config is kept out of the image, ConfigMaps (YAML, --from-literal, --from-file), using them as environment variables or mounted files, why env vars need a restart, immutable ConfigMaps, Secrets (types Opaque, dockerconfigjson and tls), why base64 is not encryption, encryption at rest, RBAC and keeping secrets out of Git, volumes and volumeMounts, emptyDir, hostPath, PersistentVolumes (PV), PersistentVolumeClaims (PVC), the renting analogy, access modes (RWO, ROX, RWX), reclaim policy, StorageClasses and dynamic provisioning, why a claim stays Pending, and StatefulSets with volume claim templates. Includes three demos, real scenarios (config map not found, pending claim, database lost its data), common mistakes and a quiz. Video 3 of the Simple Stacks Kubernetes series.

Search @simplestacks on YouTube for more Linux, Docker, Git and Kubernetes basics.

Chapters:
{CH}

Watch next:
Kubernetes Basics for Beginners: [link]
Kubernetes Deployments and Services in Depth: [link]
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Docker Networks and Volumes in Depth: [link]
Docker Security and CI/CD for Beginners: [link]
Linux File Permissions and sudo: https://youtu.be/gRiIKxaOz9M
Git Basics for Beginners: [link]

Next on Simple Stacks: Jenkins CI/CD for Beginners (coming soon)

## Tags
kubernetes configmap, kubernetes secret, kubernetes persistent volume, kubernetes pvc, kubernetes storageclass, kubernetes volumes, kubernetes statefulset, kubernetes base64 secret, kubectl create configmap, kubernetes for beginners, learn kubernetes, k8s, devops basics, simple stacks, simple stacks kubernetes, @simplestacks, tech basics

## Pinned comment
Kubernetes series video 3 is live! Which part was new to you: ConfigMaps vs Secrets, base64 not being encryption, or PV vs PVC? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Kubernetes for Beginners (Simple Stacks)

## Thumbnail
Kubernetes_Config_Storage_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output is labelled in the video; your output will differ. Replace the [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Kubernetes_Config_Storage.md','w').write(kit)
H="#shorts #simplestacks #kubernetes #k8s"
IH="#kubernetes #k8s #devops #techbasics #simplestacks #reels #learntech #softwareengineer #cloudnative"
reels=[("ConfigMap vs Secret in Kubernetes: Which One to Use?","Reel_1_K8s_config_vs_secret.mp4","Cover_1_K8s_config_vs_secret.png","A ConfigMap holds plain settings like log level. A Secret holds passwords and API keys. Never put passwords in a ConfigMap, and never commit secrets to Git.","kubernetes configmap vs secret, kubernetes configmap, kubernetes secret, kubernetes config, kubernetes for beginners, simple stacks, tech basics",H,IH),
("Kubernetes Pod Data Disappears? Use a PVC","Reel_2_K8s_pvc_data.mp4","Cover_2_K8s_pvc_data.png","Delete a pod and the files inside it are gone. Create a PersistentVolumeClaim and mount it in the pod, and the data survives. A new pod can use the same claim.","kubernetes pvc, persistent volume claim, kubernetes persistent storage, kubernetes volumes, kubernetes for beginners, simple stacks, tech basics",H,IH),
("Kubernetes Secrets Are NOT Encrypted (Base64 Explained)","Reel_3_K8s_secrets_base64.mp4","Cover_3_K8s_secrets_base64.png","Kubernetes secrets are only base64 encoded, and anyone with access can decode them in one command. Protect them with RBAC, encryption at rest, and keep them out of Git.","kubernetes secrets base64, kubernetes secret encryption, kubernetes security, kubernetes rbac, kubernetes for beginners, simple stacks, tech basics",H,IH)]
s=f"""# Shorts and Reels SEO: Kubernetes Config and Storage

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
open('Shorts_Reels_SEO_Kubernetes_Config_Storage.md','w').write(s)
