import json
T1="Dockerfile Best Practices and Multi-Stage Builds for Beginners | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Dockerfile Best Practices and Multi-Stage Builds

## Title options (pick one)
1. {T1}
2. Dockerfile Best Practices: Smaller, Faster, Safer Docker Images (Multi-Stage Builds Explained)
3. Docker Multi-Stage Builds for Beginners: Layer Caching, .dockerignore and USER non-root

## Description
Your Docker image decides how fast you build, how fast you deploy and how safe you are. In this slow, beginner-friendly Terminal Neon explainer you will learn Dockerfile best practices from the ground up: layers and the build cache, instruction order, copying dependency files first, .dockerignore, pinning base image tags, slim vs alpine vs distroless, combining RUN commands, apt-get best practice, COPY vs ADD, WORKDIR, CMD vs ENTRYPOINT and exec form, ARG vs ENV, EXPOSE, running as a non-root USER, HEALTHCHECK, LABEL, keeping secrets out of images and BuildKit secret and cache mounts. Then multi-stage builds with Go and Node examples, naming stages, COPY --from, --target, scratch and distroless, size comparison, docker history, build flags, tagging and image scanning. Includes a bad vs improved Dockerfile demo, real scenarios (slow rebuilds, huge image, permission denied), common mistakes and a quiz. Watch Docker Basics and Docker Compose first if you are new. Video 3 of the Simple Stacks Docker series.

Search @simplestacks on YouTube for more Linux, Docker and networking basics.

Chapters:
{CH}

Watch next:
Docker Basics for Beginners: [link]
Docker Compose for Beginners: [link]
Linux Disks, Archives and Cron for Beginners: https://youtu.be/FtHcfC7jZWs
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Package Management: https://youtu.be/EPo_h5E5ghU
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU

Next in the Docker series: Docker networks and volumes in depth (coming soon)

## Tags
dockerfile best practices, dockerfile tutorial, docker multi stage build, docker multi-stage builds for beginners, docker layer caching, dockerignore, docker image size, dockerfile for beginners, docker non root user, docker build secrets, learn docker, linux for beginners, simple stacks, simple stacks docker, @simplestacks, tech basics, devops basics

## Pinned comment
Docker series video 3 is live! Which Dockerfile habit was new to you: layer order, .dockerignore, multi-stage builds or the non-root user? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Docker for Beginners (Simple Stacks)

## Thumbnail
Dockerfile_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output and image sizes are labelled in the video; your numbers will differ. Replace the Docker Basics and Docker Compose [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Dockerfile_Best_Practices.md','w').write(kit)
reels=[("Dockerfile Tip: Stop Slow Docker Builds with Layer Caching","Reel_Docker_layer_cache.mp4","Cover_Docker_layer_cache.png","Docker rebuilds every layer after the first change. Copy package.json first, run npm ci, then copy the rest of your code. Now a code change reuses the cached install layer and rebuilds take seconds.","dockerfile layer cache, docker build slow, docker layer caching, npm ci docker, dockerfile tips, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #dockerfile","#docker #dockerfile #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers"),
("Docker Multi-Stage Builds: Smaller Images in 60 Seconds","Reel_Docker_multistage.mp4","Cover_Docker_multistage.png","Compilers and build tools are needed to build your app, not to run it. Build in stage one, then COPY --from=builder only the result into a small final stage. Everything else is thrown away.","docker multi stage build, dockerfile copy from, smaller docker image, docker scratch, docker image size, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #multistage","#docker #dockerfile #multistagebuild #devops #techbasics #simplestacks #reels #learntech #softwareengineer"),
("5 Dockerfile Habits for Smaller, Safer Images","Reel_Dockerfile_habits.mp4","Cover_Dockerfile_habits.png","Pin your base image tag, choose a slim base and never use latest. Add a .dockerignore for node_modules, .git and .env. Create a user and switch to it so your app does not run as root.","dockerfile best practices, dockerignore, docker non root user, docker pin image version, docker slim image, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #dockerfile","#docker #dockerfile #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers")]
s=f"""# Shorts and Reels SEO: Dockerfile Best Practices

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
open('Shorts_Reels_SEO_Dockerfile_Best_Practices.md','w').write(s)
