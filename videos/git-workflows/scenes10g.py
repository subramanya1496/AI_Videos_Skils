from neon10g import *
import neon10g
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F10G(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)

def b01(c,t,u):
    hero(c,t,u,"Git",None,GR,150,170); c.text(640,330,typed("Workflows in Depth",P(u,0.25,0.5)),F("inter",54),TX)
    pillrow(c,u,["branching","rebase","hooks","Actions"],450,0.5,0.1,70,16,24)
def b02(c,t,u):
    c.text(640,92,"The Git series",F("inter",38),CY)
    L=[("01  Git basics",DIM),("02  Git workflows in depth   <- here",GR),("next series:  Go for beginners",DIM)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.14,0.2+i*0.14)); y=190+i*110
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+80),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+40,s,F("inter",28),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  branching workflows","2  merge, rebase, interactive rebase","3  cherry-pick, stash, reset, revert, reflog","4  hooks, pull requests, tags","5  GitHub Actions, demo, quiz"],title="What we will cover",size=27,step=0.15)
def b04(c,t,u): cards(c,u,[("commit","a snapshot",CY),("branch","a movable pointer",GR),("remote","shared with the team",YE)],3,y0=150,y1=420,step=0.2,tsize=32,ssize=24,gap=30)
def b05(c,t,u): bul(c,u,["where does new work start?","how does it reach main?","who reviews it?","main must always work"],title="Why a workflow",size=28,step=0.18,mark="tick")
b06=T([("cmd","git switch -c feature/login"),("cmd","git commit -am \"add login form\""),("cmd","git push -u origin feature/login"),("out","open a pull request, review, merge, delete branch",GR)],fs=21)
def b07(c,t,u): cards(c,u,[("small changes","merged into main daily",CY),("short branches","hours, not weeks",GR),("feature flags","hide unfinished work",YE)],3,y0=150,y1=420,step=0.2,tsize=26,ssize=22,gap=30)
def b08(c,t,u): cards(c,u,[("main","releases",GR),("develop","integration",CY),("feature","new work",YE),("release / hotfix","stabilise + fix",MG)],4,y0=150,y1=420,step=0.15,tsize=22,ssize=22,gap=22)
def b09(c,t,u): cards(c,u,[("small team, daily deploys","feature branch\nor trunk-based",GR),("versioned releases","consider gitflow",CY)],2,y0=150,y1=420,step=0.25,tsize=30,ssize=28,gap=60)
def b10(c,t,u): cards(c,u,[("fast-forward","main did not move\nno new commit",GR),("merge commit","both moved\ntwo parents",CY)],2,y0=150,y1=420,step=0.25,tsize=38,ssize=28,gap=60)
def b11(c,t,u): cards(c,u,[("before","feature forked\nfrom old main",DIM),("after rebase","replayed on latest\nmain: new hashes",GR)],2,y0=150,y1=420,step=0.25,tsize=38,ssize=28,gap=60)
b12=T([("cmd","git switch feature/login"),("cmd","git rebase main"),("out","Successfully rebased and updated refs/heads/feature/login",GR),("cmd","git pull --rebase"),("out","no extra merge commits",CY)],fs=20)
def b13(c,t,u): pairs(c,u,[("rebase shared commits","rebase your own work"),("rewrite public history","keep shared history intact")])
def b14(c,t,u): cards(c,u,[("rebase","tidy your own branch\nbefore the PR",CY),("merge","finished work into main\nshared branches",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
b15=F10G("git rebase -i HEAD~4",["pick a1b2c3 add login form","reword d4e5f6 add validaton","squash 1a2b3c wip","fixup 4d5e6f fix typo","","# pick  reword  squash  fixup  drop"],fs=22,col=CY)
def b16(c,t,u): cards(c,u,[("squash","merge into previous\nedit the message",CY),("fixup","merge into previous\ndiscard the message",GR)],2,y0=150,y1=420,step=0.25,tsize=40,ssize=26,gap=60)
b17=T([("out","CONFLICT (content): merge conflict in app.py",RD),("cmd","git add app.py"),("cmd","git rebase --continue"),("out","stuck? git rebase --abort  (back to safety)",YE)],fs=21)
b18=T([("cmd","git log --oneline main"),("out","9f8e7d6 fix payment bug",CY),("cmd","git switch release/1.2"),("cmd","git cherry-pick 9f8e7d6"),("out","copy gets a new hash",GR)],fs=21)
b19=T([("cmd","git stash"),("cmd","git switch other-branch"),("cmd","git stash pop"),("cmd","git stash list"),("out","git stash -u  also saves untracked files",YE)],fs=21)
def b20(c,t,u): cards(c,u,[("--soft","keep changes\nstaged",GR),("--mixed","keep changes\nunstaged (default)",YE),("--hard","discard\neverything",RD)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
def b21(c,t,u): pairs(c,u,[("reset pushed commits","revert: a new commit"),("erasing shared history","safe for shared work")])
b22=T([("cmd","git reflog"),("out","a1b2c3d HEAD@{0}: reset: moving to HEAD~2\n9f8e7d6 HEAD@{1}: commit: add payment",YE),("cmd","git reset --hard 9f8e7d6"),("out","commit is back (kept ~90 days)",GR)],fs=21)
b23=T([("cmd","git push"),("out","! [rejected] non-fast-forward",RD),("cmd","git push --force-with-lease"),("out","refuses if someone else pushed meanwhile",GR)],fs=21)
def b24(c,t,u): cards(c,u,[("pre-commit","before a commit",CY),("commit-msg","check the message",GR),("pre-push","before pushing",YE)],3,y0=150,y1=420,step=0.2,tsize=30,ssize=24,gap=30)
b25=F10G(".git/hooks/pre-commit",["#!/bin/sh","npm run lint || exit 1","npm test   || exit 1","","# chmod +x .git/hooks/pre-commit","# exit 1 = commit blocked"],fs=22,col=GR)
b26=F10G("commit-msg + pre-push",["commit-msg: must start with feat: or fix:","pre-push:   run the test suite","","# emergency skip:","git commit --no-verify"],fs=22,col=YE)
def b27(c,t,u): cards(c,u,[(".git/hooks","not committed\nnot shared",RD),("pre-commit / husky","config lives in\nthe repo",GR),("core.hooksPath","a folder you\ncommit",CY)],3,y0=150,y1=420,step=0.2,tsize=28,ssize=22,gap=30)
def b28(c,t,u): pairs(c,u,[("fixed stuff","fix: login timeout"),("wip","feat: add password reset"),("update","docs: explain setup")])
def b29(c,t,u): bul(c,u,["small + focused","say what changed and why","link the issue","address review comments"],title="A good pull request",size=28,step=0.2,mark="tick")
def b30(c,t,u): bul(c,u,["require a pull request + approval","require status checks to pass","block force pushes","block deleting main"],title="Protect main",size=27,step=0.2,mark="tick")
b31=T([("cmd","git tag -a v1.0.0 -m \"first release\""),("cmd","git push origin v1.0.0"),("out","tags are not pushed automatically",YE),("out","semantic versioning: major.minor.patch",CY)],fs=21)
def b32(c,t,u): cards(c,u,[("push","run the tests",CY),("release","build an image",GR),("main changes","deploy",YE)],3,y0=150,y1=420,step=0.2,tsize=32,ssize=24,gap=30)
b33=F10G(".github/workflows/ci.yml",["name: CI","on: [push]","jobs:","  test:","    runs-on: ubuntu-latest","    steps:","      - uses: actions/checkout@v4","      - run: npm test"],fs=21,col=CY)
def b34(c,t,u): cards(c,u,[("push","every push",CY),("pull_request","every PR",GR),("schedule","cron, nightly",YE),("workflow_dispatch","manual button",MG)],4,y0=150,y1=420,step=0.15,tsize=20,ssize=22,gap=22)
def b35(c,t,u): cards(c,u,[("job","a fresh runner",CY),("parallel","unless you add needs",GR),("steps","run in order",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b36=F10G("using a secret",["- run: ./deploy.sh","  env:","    TOKEN: ${{ secrets.DEPLOY_TOKEN }}","","# stored in repo settings > secrets","# masked in logs","# not given to forked PRs"],fs=21,col=GR)
def b37(c,t,u): pairs(c,u,[("merge with red tests","tests must pass first"),("no required checks","mark the test job required")])
def b38(c,t,u): cards(c,u,[("cache","dependencies",CY),("matrix","several versions\nin parallel",GR),("cancel","old runs on\nnew push",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b39=T([("cmd","git rebase -i HEAD~3"),("out","pick  -> pick\nwip  -> squash\nfix typo  -> squash",YE),("cmd","git log --oneline"),("out","e4f5a6b add login form   (one tidy commit)",GR)],fs=20)
b40=T([("cmd","git reset --hard HEAD~2"),("out","oops: two commits gone",RD),("cmd","git reflog"),("cmd","git reset --hard HEAD@{1}"),("out","commits are back (illustrative)",GR)],fs=20)
b41=T([("cmd","git add .github/workflows/ci.yml"),("cmd","git commit -m \"ci: add test workflow\""),("cmd","git push"),("out","Actions tab: CI #1 running...",YE),("out","green tick: pipeline passed (illustrative)",GR)],fs=20)
b42=T([("out","CONFLICT in 10 files... lost?",RD),("cmd","git rebase --abort"),("out","back to where you started",GR),("out","try merge, or rebase in smaller steps",CY)],fs=22)
b43=T([("cmd","git branch feature/oops"),("cmd","git reset --hard origin/main"),("cmd","git switch feature/oops"),("out","the commit lives on the new branch",GR)],fs=22)
def b44(c,t,u): bul(c,u,["1  revoke + rotate the secret","2  deleting the commit is not enough","3  history is already public","4  history cleanup is optional"],title="Leaked secret",size=27,step=0.2)
def b45(c,t,u): pairs(c,u,[("rebasing shared branches","rebase local work only"),("plain git push --force","--force-with-lease"),("giant pull requests","small + focused")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. The golden rule of rebase?","2. Revert or reset for pushed commits?","3. Why are hooks not shared by default?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  never rebase commits others have","2.  revert: adds a new commit","3.  .git is not part of the repository"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",25),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["pick a simple workflow","rebase yours, merge shared","revert + reflog undo safely","hooks + Actions automate"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Go for beginners",F("inter",32),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon10g.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon10g.BASE); neon10g.SC[sid](c,t,u); chrome(c,sid); return c.out()
