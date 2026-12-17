T1="Docker Compose for Beginners: Services, Volumes, Networks, Health Checks and Commands Explained"
kit=f"""# Upload Kit: Docker Compose for Beginners

## Title options (pick one)
1. {T1}
2. How to Use Docker Compose: Run a Web App, Database and Redis with One Command
3. Docker Compose Tutorial for Beginners: compose.yaml, depends_on, healthcheck and docker compose up

## Description
Real apps are never one container. In this slow, beginner-friendly Terminal Neon explainer you will learn Docker Compose from the ground up: why Compose exists, the compose.yaml file and YAML rules, services with image or build, ports vs expose, environment variables and the .env file, adding a database, Compose networking and service names, volumes and bind mounts for development, depends_on and why it is not enough, health checks with condition service_healthy, restart policies, the daily commands (up, down, ps, logs, exec, run --rm, build, pull, stop, restart), scaling, profiles, override files, project names, resource limits and docker compose config. Includes a full web + Postgres + Redis example, real scenarios (port conflict, database not ready, empty variable, change not applied, orphan containers), security habits, a cheat sheet, a demo and a quiz. Watch Docker Basics first if you are new. Video 2 of the Simple Stacks Docker series.

Chapters:
0:00 Intro
0:46 Why Compose
1:19 The compose file
3:21 Database, networks and volumes
4:34 Start order and health checks
5:29 Daily commands
8:24 Full example
9:30 Troubleshooting
10:59 Production and security
11:52 Demo
12:43 Mistakes, quiz and recap

Watch next:
Docker Basics for Beginners: [link]
Linux Disks, Archives and Cron for Beginners: https://youtu.be/FtHcfC7jZWs
Linux Networking Commands for Beginners: https://youtu.be/XuxHXs12ZNk
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU
REST APIs Explained: https://youtu.be/dEpXTyEA574
Linux Basics and the File System Explained: https://youtu.be/a7_8o-aswbk

Next in the Docker series: Dockerfile best practices and multi-stage builds (coming soon)

## Tags
docker compose, docker compose tutorial, docker compose for beginners, compose.yaml, docker compose up, depends_on healthcheck, docker compose volumes, docker compose env file, docker compose commands, learn docker, linux for beginners, simple stacks, tech basics, devops basics

## Pinned comment
Docker series video 2 is live! Do you already use Docker Compose for your projects, or is this new to you? Tell me below, and what I should cover next.

## Playlist
Docker for Beginners (Simple Stacks)

## Thumbnail
Docker_Compose_Thumbnail.png (Terminal Neon style)

## Note
Video is 13:53, under 15 minutes. Illustrative terminal output is labelled in the video. Example paths and sizes are made up. Replace the Docker Basics [link] in Watch next with that video's URL, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Docker_Compose.md','w').write(kit)
reels=[("Docker Compose: One Command for Every Service","Reel_Docker_compose_one_command.mp4","Cover_Docker_compose_one_command.png","Describe your web app, database and cache in one compose.yaml. Then docker compose up -d creates the network, the volumes and all the containers. Commit the file to Git and your whole team gets the same setup.","docker compose, docker compose up, compose.yaml, docker compose tutorial, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #compose","#docker #dockercompose #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers"),
("Docker Compose: Database Not Ready? Use healthcheck","Reel_Docker_healthcheck.mp4","Cover_Docker_healthcheck.png","depends_on only waits for the container to start, not for the database inside. Add a healthcheck with pg_isready, an interval and retries, then use depends_on with condition: service_healthy.","docker compose healthcheck, depends_on, service_healthy, postgres pg_isready, docker compose database not ready, simple stacks, tech basics","#shorts #simplestacks #docker #healthcheck","#docker #dockercompose #postgres #devops #techbasics #simplestacks #reels #learntech #softwareengineer"),
("5 Docker Compose Commands You Use Every Day","Reel_Docker_compose_commands.mp4","Cover_Docker_compose_commands.png","up -d starts everything and down stops and removes it. ps shows the state, logs -f follows the output. exec opens a shell in a service. config validates your file before you start.","docker compose commands, docker compose logs, docker compose exec, docker compose down, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #compose","#docker #dockercompose #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers")]
s=f"""# Shorts and Reels SEO: Docker Compose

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
open('Shorts_Reels_SEO_Docker_Compose.md','w').write(s)
