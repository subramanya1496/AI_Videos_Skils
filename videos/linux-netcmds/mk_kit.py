T1="Linux Networking Commands for Beginners: ip, ping, traceroute, dig, ss and curl Explained"
kit=f"""# Upload Kit: Linux Networking Commands for Beginners

## Title options (pick one)
1. {T1}
2. How to Troubleshoot Network Problems in Linux (ping, dig, ss, curl) | Linux for Beginners
3. Linux Networking Commands: Check IP, DNS, Open Ports and Websites from the Terminal

## Description
When something will not connect, is it your machine, the network, DNS or the server? In this slow, beginner-friendly Terminal Neon explainer you will learn a simple troubleshooting ladder and the Linux commands for each step: ip addr and ip route (addresses, gateway), ping (including why no reply does not always mean down), traceroute and mtr (the path), dig (A, MX, TXT, NS records and asking a specific resolver), host and resolv.conf, ss -tulnp (listening ports, 0.0.0.0 vs 127.0.0.1), lsof, curl (headers, status codes, redirects, POST with JSON, timing), wget, nc port checks, ip neigh, ufw status and a first look at tcpdump. Includes real scenarios (no internet, DNS failure, port already in use, service reachable only locally, slow site), a cheat sheet, a demo and a quiz. No experience needed. Video 10 of the Simple Stacks Linux series.

Chapters:
0:00 Intro
0:47 The troubleshooting ladder
1:20 ip: addresses and routes
2:22 ping and traceroute
4:28 dig and DNS
5:41 ss and open ports
7:06 curl and nc
9:34 Troubleshooting scenarios
11:19 Cheat sheet and demo
12:14 Mistakes, quiz and recap

Watch next:
Linux SSH and Remote Servers for Beginners: https://youtu.be/xiHw0NL2lxI
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Ports and Sockets Explained: https://youtu.be/cOXFChFH7LU
How DNS Works: https://youtu.be/tzNz7PIwywg
IP Address Explained: https://youtu.be/FmP3Poy1p28
TCP vs UDP Explained: https://youtu.be/2ch4PMv2hYQ
DHCP and ARP Explained: https://youtu.be/zqNhrVC_PXE
NAT and Firewalls Explained: https://youtu.be/i0RMrGfehzY

Next in the Linux series: disks, archives and cron (coming soon)

## Tags
linux networking commands, ping command, traceroute, dig command, ss command, curl command, ip command linux, troubleshoot network linux, linux dns lookup, check open ports linux, linux for beginners, simple stacks, tech basics, devops basics

## Pinned comment
Linux series video 10 is live! Which of these commands do you reach for first when something will not connect? Tell me below, and what I should cover next.

## Playlist
Linux for Beginners (Simple Stacks)

## Thumbnail
Linux_Networking_Commands_Thumbnail.png (Terminal Neon style)

## Note
Video is 13:19, under 15 minutes. Illustrative terminal output is labelled in the video. Example addresses are reserved or well-known examples. Replace the [link] placeholders in the Shorts SEO file with this video's URL once it is scheduled.
"""
open('Upload_Kit_Linux_Networking_Commands.md','w').write(kit)
reels=[("Troubleshoot Network Problems with ping","Reel_Linux_ping_troubleshoot.mp4","Cover_Linux_ping_troubleshoot.png","Ping your router first, then 8.8.8.8, then a name. Where it stops is where the fault is. If the IP works but the name fails, DNS is broken. No reply does not always mean down: ICMP may be blocked.","ping command, troubleshoot network linux, dns not working, linux for beginners, simple stacks, tech basics","#shorts #simplestacks #linux #ping","#linux #ping #networking #devops #techbasics #simplestacks #reels #learntech #softwareengineer"),
("Which Port Is Open? ss -tulnp","Reel_Linux_ss_ports.mp4","Cover_Linux_ss_ports.png","sudo ss -tulnp lists listening TCP and UDP ports with the program. 0.0.0.0 means everyone can reach it, 127.0.0.1 means local only. Address already in use? Find the program with ss, then stop it or pick another port.","ss command, check open ports linux, address already in use, linux for beginners, simple stacks, tech basics","#shorts #simplestacks #linux #ss","#linux #ss #ports #devops #techbasics #simplestacks #reels #learntech #softwareengineer"),
("curl in 30 Seconds","Reel_Linux_curl_basics.mp4","Cover_Linux_curl_basics.png","curl -I shows only the headers and status code. -L follows redirects. --max-time stops waiting. -X POST with -H and -d sends JSON. The fastest way to test a web server from the terminal.","curl command, curl examples, curl headers, curl post json, linux for beginners, simple stacks, tech basics","#shorts #simplestacks #linux #curl","#linux #curl #api #devops #techbasics #simplestacks #reels #learntech #softwareengineer")]
s=f"""# Shorts and Reels SEO: Linux Networking Commands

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
open('Shorts_Reels_SEO_Linux_Networking_Commands.md','w').write(s)
