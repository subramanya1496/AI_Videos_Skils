T1="Linux Disks, Archives and Cron for Beginners: df, du, tar, rsync and crontab Explained"
kit=f"""# Upload Kit: Linux Disks, Archives and Cron for Beginners

## Title options (pick one)
1. {T1}
2. Linux Disk Full? Check Space, Make Backups with tar and Schedule Jobs with cron
3. Linux Backups and Cron for Beginners: tar, zip, rsync, crontab and logrotate

## Description
The disk is full, you need a backup, and a job must run every night. In this slow, beginner-friendly Terminal Neon explainer you will learn df -h and du (and how to find the space hog), find for big files, inodes, lsblk and blkid, file systems, mounting and umounting, fstab with UUIDs and a safe mount -a test, tar (create, list, extract, gzip), zip and unzip, gzip and zcat, rsync backups, a dated backup script, the 3-2-1 rule, and cron: crontab -e, the five time fields, examples, special symbols, the PATH trap, logging output, system cron folders, checking the cron log, at and systemd timers, and logrotate. Includes real scenarios (disk full, nightly backup, cron did not run, restoring a file), a demo and a quiz. No experience needed. Video 11 of the Simple Stacks Linux series.

Chapters:
0:00 Intro
0:41 Checking disk space
2:03 Disks and mounts
4:01 Archives with tar and zip
5:58 Backups
6:50 Cron basics
8:06 Cron traps and logs
10:08 Scenarios
11:37 Cheat sheet and demo
12:30 Mistakes, quiz and recap

Watch next:
Linux Networking Commands for Beginners: https://youtu.be/XuxHXs12ZNk
Linux SSH and Remote Servers for Beginners: https://youtu.be/xiHw0NL2lxI
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux Processes and Services for Beginners: https://youtu.be/X56PxCx1FTo
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Linux Package Management with apt for Beginners: https://youtu.be/EPo_h5E5ghU
Essential Linux Commands for Beginners: https://youtu.be/v2x2Y7VCt5c
Linux Basics and the File System Explained: https://youtu.be/a7_8o-aswbk

Next in the Linux series: Docker basics (coming soon)

## Tags
linux disk space, df command, du command, tar command, tar gz, linux backup, rsync backup, cron job, crontab, crontab examples, linux fstab, mount linux, logrotate, linux for beginners, simple stacks, tech basics, devops basics

## Pinned comment
Linux series video 11 is live! Do you back up your Linux machine automatically yet, or is it still on your to-do list? Tell me below, and what I should cover next.

## Playlist
Linux for Beginners (Simple Stacks)

## Thumbnail
Linux_Disks_Archives_and_Cron_Thumbnail.png (Terminal Neon style)

## Note
Video is 13:18, under 15 minutes. Illustrative terminal output is labelled in the video. Example paths and sizes are made up. Replace the [link] placeholders in the Shorts SEO file with this video's URL once it is scheduled.
"""
open('Upload_Kit_Linux_Disks_Archives_and_Cron.md','w').write(kit)
reels=[("Disk Full? Find the Space Hog (df and du)","Reel_Linux_disk_full.mp4","Cover_Linux_disk_full.png","No space left on device? Run df -h and check the use percent. Then sudo du -h -d 1 /var | sort -rh shows the biggest folder first. Go inside and repeat. Usually it is logs: clean safely and set up logrotate.","df command, du command, linux disk full, no space left on device, linux for beginners, simple stacks, tech basics","#shorts #simplestacks #linux #df","#linux #df #du #devops #techbasics #simplestacks #reels #learntech #softwareengineer"),
("tar in 30 Seconds: Create, List, Extract","Reel_Linux_tar_archives.mp4","Cover_Linux_tar_archives.png","tar czvf backup.tar.gz dir creates a compressed archive. tar tzf lists it without extracting. tar xzf extracts it, and -C chooses the destination folder.","tar command, tar gz, tar extract, linux archive, linux for beginners, simple stacks, tech basics","#shorts #simplestacks #linux #tar","#linux #tar #backup #devops #techbasics #simplestacks #reels #learntech #softwareengineer"),
("Schedule a Job with cron: 0 2 * * *","Reel_Linux_cron_schedule.mp4","Cover_Linux_cron_schedule.png","Run crontab -e and add a line: five time fields, then the command. 0 2 * * * means 2 AM every day. Cron has a tiny PATH, so use full paths and redirect output to a log file.","cron job, crontab, crontab examples, linux cron, linux for beginners, simple stacks, tech basics","#shorts #simplestacks #linux #cron","#linux #cron #crontab #devops #techbasics #simplestacks #reels #learntech #softwareengineer")]
s=f"""# Shorts and Reels SEO: Linux Disks, Archives and Cron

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
open('Shorts_Reels_SEO_Linux_Disks_Archives_and_Cron.md','w').write(s)
