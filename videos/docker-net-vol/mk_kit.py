import json
T1="Docker Networks and Volumes for Beginners: Custom Networks, Ports, Bind Mounts and Backups | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Docker Networks and Volumes in Depth

## Title options (pick one)
1. {T1}
2. Docker Networking and Volumes Explained: Containers Talking and Data That Survives | Simple Stacks
3. Docker Volumes vs Bind Mounts and Custom Networks for Beginners | Simple Stacks

## Description
Containers are isolated, which is great until they need to talk to each other or keep their data. In this slow, beginner-friendly Terminal Neon explainer you will learn Docker networking and volumes from the ground up: the bridge, host and none networks, container IP addresses, publishing ports with -p and binding to 127.0.0.1, why the default bridge has no name lookup, user-defined networks with built-in DNS, Compose networks and service names, isolating frontend and backend networks, internal networks, the localhost trap, host.docker.internal, and network troubleshooting with docker exec, ping, nslookup and curl. Then volumes: why container data disappears, named volumes, bind mounts, tmpfs, -v vs --mount, read-only mounts, anonymous volumes, a Postgres example, permission fixes, backing up and restoring a volume with tar, sharing volumes, Compose volumes, compose down -v, cleanup and volume drivers. Includes a network demo, a volume demo, a full Compose example, real scenarios (cannot connect by name, data vanished, port already allocated, permission denied), common mistakes and a quiz. Watch Docker Basics and Docker Compose first if you are new. Video 4 of the Simple Stacks Docker series.

Search @simplestacks on YouTube for more Linux, Docker and networking basics.

Chapters:
{CH}

Watch next:
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Dockerfile Best Practices and Multi-Stage Builds: https://youtu.be/wrU4IpNKwEI
Linux Disks, Archives and Cron for Beginners: https://youtu.be/FtHcfC7jZWs
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Package Management: https://youtu.be/EPo_h5E5ghU
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU

Next in the Docker series: Docker security and CI/CD (coming soon)

## Tags
docker networking, docker networks tutorial, docker volumes, docker volumes vs bind mounts, docker bridge network, docker compose networks, docker -p 127.0.0.1, docker backup volume, docker for beginners, learn docker, linux for beginners, simple stacks, simple stacks docker, @simplestacks, tech basics, devops basics

## Pinned comment
Docker series video 4 is live! Which one was new to you: custom networks, binding to 127.0.0.1, named volumes or backups? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Docker for Beginners (Simple Stacks)

## Thumbnail
Docker_Networks_Volumes_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output and image sizes are labelled in the video; your numbers will differ. Replace the Docker Basics and Docker Compose [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Docker_Networks_Volumes.md','w').write(kit)
reels=[("Docker Containers Can't Find Each Other? Use a Custom Network","Reel_1_Docker_network_names.mp4","Cover_1_Docker_network_names.png","The default bridge network has no name lookup, only IP addresses that change. Create your own network with docker network create appnet, put both containers on it, and ping db works. Connect to the service name, never localhost.","docker custom network, docker network create, docker container name resolution, docker bridge network, docker dns, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #networking","#docker #dockernetworking #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers"),
("Docker Volumes: Keep Your Data After the Container Is Gone","Reel_2_Docker_volumes.mp4","Cover_2_Docker_volumes.png","A container's own storage is deleted with it. Mount a named volume, remove the container, start a new one on the same volume and your data is still there.","docker volumes, docker named volume, docker data persistence, docker database volume, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #volumes","#docker #dockervolumes #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers"),
("Docker -p Exposes Your Port to Everyone: Bind to 127.0.0.1","Reel_3_Docker_port_localhost.mp4","Cover_3_Docker_port_localhost.png","-p 5432:5432 listens on every network interface, so your database may be open to everyone. Write -p 127.0.0.1:5432:5432 so only your own machine can connect, and publish only what you need.","docker publish port, docker -p 127.0.0.1, docker security beginners, docker expose database, docker for beginners, simple stacks, tech basics","#shorts #simplestacks #docker #security","#docker #dockersecurity #devops #techbasics #simplestacks #reels #learntech #softwareengineer #containers")]
s=f"""# Shorts and Reels SEO: Docker Networks and Volumes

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
open('Shorts_Reels_SEO_Docker_Networks_Volumes.md','w').write(s)
