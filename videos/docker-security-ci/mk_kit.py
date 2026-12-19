import json
T1="Docker Security and CI/CD for Beginners: Harden Containers, Scan Images, GitHub Actions and Jenkins | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Docker Security and CI/CD

## Title options (pick one)
1. {T1}
2. Docker Security Best Practices and a CI/CD Pipeline for Beginners | Simple Stacks
3. Secure Docker Containers: Non-Root, Read-Only, Secrets, Trivy and Pipelines | Simple Stacks

## Description
A careless container can open a door to your whole machine, and a manual release process is slow and risky. In this slow, beginner-friendly Terminal Neon explainer you will learn Docker security and CI/CD from the ground up: why containers are not virtual machines, trusting images, pinning versions and digests, small images, scanning with Docker Scout and Trivy, running as non-root, --read-only, --cap-drop ALL, no-new-privileges, why to avoid --privileged and the Docker socket, resource limits, secrets as files and Compose secrets, network exposure, rootless Docker, image signing with cosign, a hardened docker run and Compose file and a security checklist. Then CI/CD: pipeline stages, registries and docker login/push, tagging with the commit SHA, a GitHub Actions workflow, a Jenkins pipeline, CI secrets, build cache with Buildx, testing in containers, security gates that fail the build, multi-architecture images, deploying with docker compose pull and up -d, rollbacks and health checks. Includes demos, real scenarios (slow pipeline, old code running, leaked secret), common mistakes and a quiz. Watch the earlier Docker videos first if you are new. Video 5 of the Simple Stacks Docker series.

Search @simplestacks on YouTube for more Linux, Docker and networking basics.

Chapters:
{CH}

Watch next:
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Dockerfile Best Practices and Multi-Stage Builds: https://youtu.be/wrU4IpNKwEI
Docker Networks and Volumes in Depth: [link]
Linux Disks, Archives and Cron for Beginners: https://youtu.be/FtHcfC7jZWs
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Package Management: https://youtu.be/EPo_h5E5ghU
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU

Next on Simple Stacks: Git basics (coming soon)

## Tags
docker security, docker security best practices, docker ci cd, docker github actions, docker jenkins pipeline, docker trivy scan, docker non root user, docker read only container, docker secrets, docker for beginners, learn docker, simple stacks, simple stacks docker, @simplestacks, tech basics, devops basics

## Pinned comment
Docker series video 5 is live, the last one in the series! Which one was new to you: cap-drop, read-only containers, secrets or the CI/CD pipeline? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Docker for Beginners (Simple Stacks)

## Thumbnail
Docker_Security_CICD_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output and image sizes are labelled in the video; your numbers will differ. Replace the Docker Basics and Docker Compose [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Docker_Security_CICD.md','w').write(kit)
reels=[("Never Mount docker.sock in a Container (Here Is Why)","Reel_1_Docker_socket_danger.mp4","Cover_1_Docker_socket_danger.png","/var/run/docker.sock controls the Docker daemon. Whoever controls that socket can start containers as root on your host. Avoid mounting it, or use a restricted proxy, and never in production.","docker.sock, docker socket security, docker security beginners, docker root access, docker privileged, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #security","#docker #dockersecurity #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers"),
("Harden Docker Containers: Read-Only, Cap-Drop and Non-Root","Reel_2_Docker_harden.mp4","Cover_2_Docker_harden.png","Run containers with fewer powers: --read-only, --cap-drop ALL, --security-opt no-new-privileges:true, --user 1000:1000 and a memory limit. A hacked app can then do much less damage.","docker harden container, docker cap-drop all, docker read only, docker no-new-privileges, docker non root user, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #security","#docker #dockersecurity #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers"),
("Stop Using the Docker latest Tag: Tag with the Commit SHA","Reel_3_Docker_tag_commit_sha.mp4","Cover_3_Docker_tag_commit_sha.png","The latest tag moves, so you never know what is running. Tag every build with the git commit SHA, deploy that exact tag, and rolling back means deploying the old one.","docker latest tag, docker image tag commit sha, docker tagging strategy, docker ci cd, docker rollback, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #cicd","#docker #cicd #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers")]
s=f"""# Shorts and Reels SEO: Docker Security and CI/CD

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
open('Shorts_Reels_SEO_Docker_Security_CICD.md','w').write(s)
