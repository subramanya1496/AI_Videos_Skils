T1="Docker Basics for Beginners: Images, Containers, Volumes, Dockerfile and Compose Explained"
kit=f"""# Upload Kit: Docker Basics for Beginners

## Title options (pick one)
1. {T1}
2. Docker for Beginners: How to Run, Build and Manage Containers (docker run, Dockerfile, Compose)
3. Learn Docker from Zero: Containers vs Images, Ports, Volumes and docker compose

## Description
"It works on my machine" is the oldest problem in software, and Docker fixes it. In this slow, beginner-friendly Terminal Neon explainer you will learn what a container is, containers vs virtual machines, images vs containers, Docker Hub, docker run (detached mode, names, port publishing with -p), docker ps, stop, start, rm, logs, exec, image tags and why latest is risky, environment variables, why container data disappears, volumes, bind mounts, Docker networks and service names, writing a Dockerfile (FROM, WORKDIR, COPY, RUN, CMD), docker build, layers and caching, .dockerignore, pushing to a registry, Docker Compose (compose.yaml, up, down, logs), cleanup with docker system prune, restart policies, resource limits and security basics. Includes real scenarios (port already allocated, container exits, data vanished, cannot connect to the database), a cheat sheet, a demo and a quiz. No experience needed. Video 12 of the Simple Stacks Linux series.

Chapters:
0:00 Intro
0:46 What Docker and containers are
2:09 Running containers
4:22 Images and tags
5:31 Volumes and networks
6:46 Dockerfile and build
9:00 Docker Compose
9:51 Cleanup and safety
10:45 Scenarios
11:51 Cheat sheet and demo
12:45 Mistakes, quiz and recap

Watch next:
Linux Disks, Archives and Cron for Beginners: https://youtu.be/FtHcfC7jZWs
Linux Networking Commands for Beginners: https://youtu.be/XuxHXs12ZNk
Linux SSH and Remote Servers for Beginners: https://youtu.be/xiHw0NL2lxI
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU
REST APIs Explained: https://youtu.be/dEpXTyEA574

Next in the Linux series: Git basics (coming soon)

## Tags
docker for beginners, docker tutorial, docker basics, what is docker, docker run, dockerfile, docker compose, docker volumes, docker images vs containers, docker commands, learn docker, linux for beginners, simple stacks, tech basics, devops basics

## Pinned comment
Linux series video 12 is live! Have you used Docker before, or is this your first time? Tell me below, and what I should cover next. Tell me below, and what I should cover next.

## Playlist
Linux for Beginners (Simple Stacks)

## Thumbnail
Docker_Basics_Thumbnail.png (Terminal Neon style)

## Note
Video is 13:34, under 15 minutes. Illustrative terminal output is labelled in the video. Example paths and sizes are made up. Replace the [link] placeholders in the Shorts SEO file with this video's URL once it is scheduled.
"""
open('Upload_Kit_Docker_Basics.md','w').write(kit)
reels=[("Docker Image vs Container in 30 Seconds","Reel_Docker_image_vs_container.mp4","Cover_Docker_image_vs_container.png","An image is a read-only template that holds your app and its files. A container is a running copy of an image. One image can start many containers. Image = recipe, container = meal.","docker image vs container, what is a docker container, docker for beginners, docker basics, simple stacks, tech basics","#shorts #simplestacks #docker #devops","#docker #devops #containers #techbasics #simplestacks #reels #learntech #softwareengineer #linux"),
("Run a Web Server with One Docker Command","Reel_Docker_run_nginx.mp4","Cover_Docker_run_nginx.png","docker run -d -p 8080:80 nginx starts a web server in the background. -p publishes a port: host port first, then the container port. Check it with docker ps and docker logs, then open localhost:8080.","docker run, docker run nginx, docker port mapping, docker -p, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #nginx","#docker #nginx #devops #techbasics #simplestacks #reels #learntech #softwareengineer #linux"),
("Docker Data Disappeared? Use Volumes","Reel_Docker_volumes.mp4","Cover_Docker_volumes.png","When you remove a container, its files vanish. Mount a volume with -v pgdata:/var/lib/postgresql/data and the data lives outside the container. Remove the container, start a new one with the same volume, and the data is still there.","docker volumes, docker data lost, docker -v, docker postgres volume, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #volumes","#docker #volumes #devops #techbasics #simplestacks #reels #learntech #softwareengineer #linux")]
s=f"""# Shorts and Reels SEO: Docker Basics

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
New tech explainers on Simple Stacks. Subscribe!
{ht}

**Tags:** {tg}

**Pinned comment:** Want the full explanation? Watch "{T1}" on the channel [link]. What should I explain next?

### Instagram Reel
**Caption:**
{ti}. 👇
{d}
Full video on YouTube: Simple Stacks (link in bio).
Follow Simple Stacks for more tech basics.

**Hashtags:** {ih}

**Cover text:** use the Cover PNG as is.
"""
open('Shorts_Reels_SEO_Docker_Basics.md','w').write(s)
