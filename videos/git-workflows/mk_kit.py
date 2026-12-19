import json
T1="Git Workflows in Depth: Rebase, Hooks and GitHub Actions | Simple Stacks"
CH=open('chapters.txt').read().strip(); DUR=open('dur.txt').read().strip()
kit=f"""# Upload Kit: Git Workflows in Depth

## Title options (pick one)
1. {T1}
2. Git Merge vs Rebase, Reset vs Revert, Hooks and GitHub Actions Explained | Simple Stacks
3. Git for Teams: Branching Workflows, Interactive Rebase and CI | Simple Stacks

## Description
Work like a team. In this slow, beginner-friendly Terminal Neon explainer you will learn Git workflows in depth: why teams need a workflow, the feature branch workflow, trunk-based development, gitflow, merge commits vs fast-forward, rebase and the golden rule, git pull --rebase, interactive rebase (reword, squash, fixup, drop), resolving rebase conflicts and --abort, cherry-pick, stash, reset (--soft, --mixed, --hard), revert, the reflog, --force-with-lease, Git hooks (pre-commit, commit-msg, pre-push), sharing hooks with husky, the pre-commit framework or core.hooksPath, commit messages and conventional commits, pull requests, branch protection, tags and semantic versioning, and GitHub Actions (workflow YAML, triggers, jobs, steps, runners, secrets, required checks, caching and matrix builds). Includes three demos, real scenarios (a rebase gone wrong, a commit on the wrong branch, a leaked secret), common mistakes and a quiz. Video 2 of the Simple Stacks Git series.

Search @simplestacks on YouTube for more Linux, Docker, Git and Kubernetes basics.

Chapters:
{CH}

Watch next:
Git Basics for Beginners: [link]
Docker Basics for Beginners: https://youtu.be/QNIXVLPbHRA
Docker Compose for Beginners: https://youtu.be/4oW1aKREdc4
Docker Security and CI/CD for Beginners: [link]
Kubernetes Basics for Beginners: [link]
Bash Scripting for Beginners: https://youtu.be/jIus2DmbTMY
SSH and Remote Servers: https://youtu.be/xiHw0NL2lxI
Linux File Permissions and sudo: https://youtu.be/gRiIKxaOz9M

Next on Simple Stacks: Go for Beginners (coming soon)

## Tags
git workflow, git rebase, git merge vs rebase, git interactive rebase, git cherry-pick, git stash, git reset vs revert, git reflog, git hooks, pre-commit hook, github actions, github actions tutorial, git branching strategies, gitflow, trunk based development, git for beginners, learn git, devops basics, simple stacks, simple stacks git, @simplestacks, tech basics

## Pinned comment
Git series video 2 is live! Which part was new to you: rebase vs merge, the reflog, hooks or GitHub Actions? Tell me below, and what I should cover next. Search @simplestacks for more.

## Playlist
Git for Beginners (Simple Stacks)

## Thumbnail
Git_Workflows_Thumbnail.png (Terminal Neon style)

## Note
Video is {DUR}, under 15 minutes. Illustrative terminal output is labelled in the video; your output will differ. Replace the [link] lines in Watch next with those videos' URLs, and the [link] placeholders in the Shorts SEO file with this video's URL, once scheduled.
"""
open('Upload_Kit_Git_Workflows.md','w').write(kit)
H="#shorts #simplestacks #git #github"
IH="#git #github #devops #techbasics #simplestacks #reels #learntech #softwareengineer #coding"
reels=[("Git Merge vs Rebase: Which One Should You Use?","Reel_1_Git_merge_vs_rebase.mp4","Cover_1_Git_merge_vs_rebase.png","Merge keeps history exactly as it happened, with a merge commit. Rebase replays your commits for a straight line, but rewrites history. Never rebase commits that others already have.","git merge vs rebase, git rebase, git merge, git workflow, git for beginners, simple stacks, tech basics",H,IH),
("How to Undo a Git Commit: Reset vs Revert","Reel_2_Git_undo_commit.mp4","Cover_2_Git_undo_commit.png","Not pushed yet? git reset --soft HEAD~1. Already pushed? git revert HEAD adds a new commit that undoes the old one. Reset for local work, revert for shared work.","git undo commit, git reset vs revert, git reset soft, git revert, git for beginners, simple stacks, tech basics",H,IH),
("Lost a Git Commit? Recover It with the Reflog","Reel_3_Git_reflog_rescue.mp4","Cover_3_Git_reflog_rescue.png","Run git reflog to see everywhere HEAD has been, find your lost commit hash, then git reset --hard <hash>. Commits are kept for about 90 days.","git reflog, recover lost commit, git reset hard, git recovery, git for beginners, simple stacks, tech basics",H,IH)]
s=f"""# Shorts and Reels SEO: Git Workflows in Depth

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
open('Shorts_Reels_SEO_Git_Workflows.md','w').write(s)
