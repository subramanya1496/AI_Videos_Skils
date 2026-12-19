import json
T1="Git Basics for Beginners: Commits, Branches, Merge, GitHub and Undo Mistakes | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Git Basics for Beginners

## Title options (pick one)
1. {T1}
2. Learn Git and GitHub from Scratch: Add, Commit, Branch, Merge, Push | Simple Stacks
3. Git Explained for Beginners: Branches, Merge Conflicts, Revert and Reset | Simple Stacks

## Description
Git is the tool every developer uses, and it is easier than it looks. In this slow, beginner-friendly Terminal Neon explainer you will learn Git from zero: what version control is, Git vs GitHub, install and git config, the three areas (working directory, staging area, repository), git init, status, add and commit, writing good commit messages, git log and diff, .gitignore, git restore and amend, branches with git switch, merging and merge conflicts, merge vs rebase, remotes and origin, clone, push, fetch vs pull, SSH keys for GitHub, pull requests and a team workflow, git revert vs reset, reflog, stash, tags, blame, and how Git stores data. Includes three demos, real scenarios (committed to the wrong branch, push rejected, secret committed), common mistakes and a quiz. Video 1 of the Simple Stacks Git series.

Search @simplestacks on YouTube for more Linux, Docker and networking basics.

Chapters:
{CH}

Watch next:
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Dockerfile Best Practices and Multi-Stage Builds: https://youtu.be/wrU4IpNKwEI
Docker Security and CI/CD for Beginners: [link]
Linux Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
Linux SSH and Remote Servers: https://youtu.be/xiHw0NL2lxI
Linux Users, Permissions and sudo for Beginners: https://youtu.be/gRiIKxaOz9M
Linux Basics and the File System: https://youtu.be/a7_8o-aswbk

Next on Simple Stacks: Kubernetes basics (coming soon)

## Tags
git basics, git for beginners, learn git, git tutorial, git and github, git commit, git branch, git merge, git merge conflict, git revert vs reset, git pull request, git stash, github for beginners, devops basics, simple stacks, simple stacks git, @simplestacks, tech basics

## Pinned comment
Git series video 1 is live! Which part clicked for you: the three areas, branches, merge conflicts or revert vs reset? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Git for Beginners (Simple Stacks)

## Thumbnail
Git_Basics_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output and image sizes are labelled in the video; your numbers will differ. Replace the Docker Security and CI/CD [link] line in Watch next with that video's URL, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Git_Basics.md','w').write(kit)
H="#shorts #simplestacks #git #github"
IH="#git #github #devops #techbasics #simplestacks #reels #learntech #softwareengineer #coding"
reels=[("How to Undo a Git Commit: Reset vs Revert in 30 Seconds","Reel_1_Git_undo_commit.mp4","Cover_1_Git_undo_commit.png","Not pushed yet? git reset --soft HEAD~1 keeps your changes staged. Already pushed? git revert <hash> adds a new commit that cancels the old one. Reset for local commits, revert for shared ones.","git undo commit, git reset soft, git revert, git reset vs revert, git for beginners, simple stacks, tech basics",H,IH),
("Git Branches in 30 Seconds: Try Ideas Without Breaking Main","Reel_2_Git_branch.mp4","Cover_2_Git_branch.png","Create a branch with git switch -c feature, edit and commit, then switch to main and run git merge feature. Main stayed clean the whole time.","git branch, git switch, git merge, git branches explained, git for beginners, simple stacks, tech basics",H,IH),
("Never Commit Secrets to Git: .gitignore and What to Do if You Did","Reel_3_Git_secrets.mp4","Cover_3_Git_secrets.png","Passwords and keys do not belong in Git. Put .env in your .gitignore. If it is already committed, history keeps it, so revoke and rotate the secret. Deleting the file is not enough.","git secrets, gitignore, git committed password, git security, git for beginners, simple stacks, tech basics",H,IH)]
s=f"""# Shorts and Reels SEO: Git Basics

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
open('Shorts_Reels_SEO_Git_Basics.md','w').write(s)
