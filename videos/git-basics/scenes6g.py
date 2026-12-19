from neon6g import *
import neon6g
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F6D(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)

def b01(c,t,u):
    hero(c,t,u,"Git",None,GR,200,170); c.text(640,350,typed("save points for code",P(u,0.25,0.5)),F("inter",50),TX)
    pillrow(c,u,["commit","branch","merge","push"],450,0.5,0.1,70,16,26)
def b02(c,t,u):
    c.text(640,92,"The Simple Stacks path",F("inter",38),CY)
    L=[("Linux for beginners",DIM),("Docker for beginners",DIM),("Git basics   <- you are here",GR),("Kubernetes basics   (next)",DIM)]
    for i,(s,col) in enumerate(L):
        p=back(P(u,0.05+i*0.14,0.2+i*0.14)); y=170+i*105
        if p<=0.05: continue
        ww=900*p; c.rect((190,y,190+ww,y+78),12,PANEL,col+(200,) if col==GR else BORD,2)
        if p>0.85: c.text(220,y+39,s,F("inter",30),TX if col==GR else DIM,'lm')
def b03(c,t,u): bul(c,u,["1  what version control is","2  the three areas + first commits","3  branches and merging","4  remotes, GitHub, pull requests","5  undoing mistakes, demo and quiz"],title="What we will cover",size=28,step=0.15)
def b04(c,t,u): cards(c,u,[("commit","a snapshot\nof your project",GR),("history","every change\nwho + when",CY),("restore","go back to\nany save point",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
def b05(c,t,u): cards(c,u,[("Git","the tool\nruns on your computer",GR),("GitHub","website that hosts\nGit repositories",CY)],2,y0=150,y1=420,step=0.25,tsize=48,ssize=26,gap=60)
b06=T([("cmd","git --version"),("out","git version 2.43.0   (illustrative)",DIM),("cmd","git config --global user.name \"Your Name\""),("cmd","git config --global user.email you@example.com"),("cmd","git config --global init.defaultBranch main")],fs=21)
def b07(c,t,u): cards(c,u,[("working dir","edit files here",CY),("staging","choose what\nto save",YE),("repository","saved history\n(commits)",GR)],3,y0=150,y1=440,step=0.25,tsize=32,ssize=24,gap=40)
b08=T([("cmd","mkdir myproject && cd myproject"),("cmd","git init"),("out","Initialized empty Git repository in .git/",GR),("cmd","ls -a"),("out",".  ..  .git",CY)],fs=22)
b09=T([("cmd","git status"),("out","On branch main\nChanges not staged for commit:",DIM),("out","        modified:   app.py",YE),("out","Untracked files:\n        notes.txt",RD)],fs=22)
b10=T([("cmd","git add app.py"),("cmd","git add ."),("cmd","git status"),("out","Changes to be committed:",DIM),("out","        modified:   app.py",GR)],fs=22)
b11=T([("cmd","git commit -m \"add login form\""),("out","[main 3f2a9c1] add login form",GR),("out"," 1 file changed, 12 insertions(+)",DIM),("out","3f2a9c1 = the commit hash (illustrative)",YE)],fs=22)
def b12(c,t,u): pairs(c,u,[("\"fix\"   \"stuff\"   \"update\"","\"add login form\""),("one huge commit","small focused commits")])
b13=T([("cmd","git log --oneline --graph"),("out","* 9b1d7e2 add logout button\n* 3f2a9c1 add login form\n* a10c4f8 first commit",CY),("out","press q to leave the log",DIM)],fs=22)
b14=T([("cmd","git diff"),("out","--- a/app.py\n+++ b/app.py",DIM),("out","-print(\"hello\")",RD),("out","+print(\"hello, world\")",GR),("cmd","git diff --staged")],fs=22)
b15=F6D(".gitignore",[".env","node_modules/","*.log","dist/","__pycache__/","","# secrets and build output","# never go into Git"],fs=24,col=YE)
b16=T([("cmd","git restore app.py"),("out","app.py is back to the last commit",GR),("out","careful: uncommitted edits are gone for good",RD)],fs=22)
b17=T([("cmd","git restore --staged app.py"),("out","file leaves the staging area",GR),("out","your edits stay in the folder",CY)],fs=22)
b18=T([("cmd","git add forgotten.py"),("cmd","git commit --amend -m \"add login form\""),("out","last commit replaced (rewrites history)",YE),("out","only before you push!",RD)],fs=21)
def b19(c,t,u): cards(c,u,[("main","stable code",GR),("feature","new work,\nsafe to break",CY)],2,y0=150,y1=420,step=0.25,tsize=48,ssize=28,gap=60)
b20=T([("cmd","git switch -c feature/login"),("out","Switched to a new branch 'feature/login'",GR),("cmd","git branch"),("out","* feature/login\n  main",CY),("cmd","git switch main")],fs=22)
b21=T([("cmd","git switch main"),("cmd","git merge feature/login"),("out","Updating 3f2a9c1..9b1d7e2\nFast-forward",GR),("out"," app.py | 12 ++++++++++++",DIM)],fs=22)
def b22(c,t,u): cards(c,u,[("branch A","changes line 5",CY),("branch B","also changes line 5",YE),("conflict","Git asks you",RD)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=24,gap=30)
b23=F6D("app.py (conflict)",["<<<<<<< HEAD","title = \"Welcome\"","=======","title = \"Hello there\"",">>>>>>> feature/login","","# keep one, delete the markers,","# then: git add + git commit"],fs=22,col=YE)
def b24(c,t,u): cards(c,u,[("merge","keeps true history\nbeginner friendly",GR),("rebase","straight history\nrewrites commits",YE)],2,y0=150,y1=420,step=0.25,tsize=48,ssize=26,gap=60)
b25=T([("cmd","git remote -v"),("out","origin  https://github.com/me/myproject.git (fetch)\norigin  https://github.com/me/myproject.git (push)",CY),("out","origin = the default name for the remote",DIM)],fs=20)
b26=T([("cmd","git clone https://github.com/me/myproject.git"),("out","Cloning into 'myproject'...",DIM),("out","the whole history comes with it",GR),("cmd","cd myproject")],fs=19)
b27=T([("cmd","git push -u origin feature/login"),("out","branch 'feature/login' set up to track origin",GR),("cmd","git push"),("out","later pushes: just git push",DIM)],fs=21)
def b28(c,t,u): cards(c,u,[("fetch","download only\nfiles unchanged",CY),("pull","fetch + merge\nfiles updated",GR)],2,y0=150,y1=420,step=0.25,tsize=48,ssize=26,gap=60)
b29=T([("cmd","ssh-keygen -t ed25519 -C \"you@example.com\""),("cmd","cat ~/.ssh/id_ed25519.pub"),("out","paste the PUBLIC key into GitHub settings",GR),("out","never share the private key",RD)],fs=19)
def b30(c,t,u): cards(c,u,[("push","your branch",CY),("open PR","on GitHub",YE),("review","team comments",MG),("merge","into main",GR)],4,y0=170,y1=400,step=0.15,tsize=32,ssize=24,gap=20)
def b31(c,t,u): bul(c,u,["git pull on main","git switch -c feature","small commits","push + pull request","review, merge, delete branch"],title="Team workflow",size=27,step=0.15,mark="tick")
b32=T([("cmd","git revert 3f2a9c1"),("out","[main c4d8e21] Revert \"add login form\"",GR),("out","a NEW commit cancels the old one",CY),("out","safe for shared branches",GR)],fs=22)
b33=T([("cmd","git reset --soft HEAD~1"),("out","commit undone, changes stay staged",GR),("cmd","git reset HEAD~1"),("out","mixed: changes stay, unstaged",YE),("cmd","git reset --hard HEAD~1"),("out","hard: changes thrown away!",RD)],fs=21)
b34=T([("cmd","git reflog"),("out","9b1d7e2 HEAD@{0}: reset: moving to HEAD~1\n3f2a9c1 HEAD@{1}: commit: add login form",CY),("cmd","git switch -c rescue 3f2a9c1"),("out","committed work is rarely lost",GR)],fs=19)
b35=T([("cmd","git stash"),("out","Saved working directory and index state",GR),("cmd","git switch main"),("cmd","git switch feature/login && git stash pop"),("out","your unfinished work is back",CY)],fs=20)
b36=T([("cmd","git tag v1.0.0"),("cmd","git push origin v1.0.0"),("cmd","git tag"),("out","v1.0.0",YE),("out","a permanent label on one commit",DIM)],fs=22)
b37=T([("cmd","git blame app.py"),("out","3f2a9c1 (Asha 2026-12-01) title = \"Hello\"",CY),("cmd","git log -p -1"),("cmd","git show 3f2a9c1")],fs=21)
def b38(c,t,u):
    c.text(640,92,"A branch is just a label",F("inter",38),CY)
    xs=[200,420,640,860]
    for i,x in enumerate(xs):
        p=back(P(u,0.05+i*0.12,0.2+i*0.12))
        if p>0.05:
            c.circle(x,300,34*p,GR); 
            if i>0: c.line([(xs[i-1]+34,300),(x-34,300)],DIM,4)
            if p>0.8: c.text(x,300,["a1","3f","9b","c4"][i],F("mono",24),(8,12,20))
    if u>0.6:
        c.rect((780,430,940,490),12,PANEL,YE,2); c.text(860,460,"main",F("mono",30),YE); c.line([(860,430),(860,340)],YE,4)
    if u>0.8: c.text(640,580,"commits point to parents - snapshots, not diffs",F("inter",28),TX)
b39=T([("cmd","git init && echo 'hello' > app.py"),("cmd","git add app.py && git commit -m \"first commit\""),("cmd","git log --oneline"),("out","a10c4f8 first commit   (illustrative)",GR)],fs=20)
b40=T([("cmd","git switch -c feature && echo 'more' >> app.py"),("cmd","git commit -am \"add feature\""),("cmd","git switch main && git merge feature"),("cmd","git log --oneline --graph"),("out","* 9b1d7e2 add feature\n* a10c4f8 first commit",CY)],fs=19)
b41=T([("cmd","git remote add origin git@github.com:me/demo.git"),("cmd","git push -u origin main"),("out","To github.com:me/demo.git\n * [new branch]  main -> main",GR),("out","refresh GitHub: the code is online",YE)],fs=19)
b42=T([("cmd","git branch feature"),("out","new branch keeps your commits",GR),("cmd","git reset --hard origin/main"),("out","main is back to the remote state",CY),("cmd","git switch feature")],fs=22)
b43=T([("out","! [rejected]  main -> main (fetch first)",RD),("cmd","git pull"),("out","fix any conflict, then commit",YE),("cmd","git push"),("out","never force push a shared branch",RD)],fs=21)
b44=T([("out","password committed to Git!",RD),("out","1  revoke / rotate it NOW",YE),("out","2  clean the history afterwards",YE),("out","a new commit does not erase history",DIM)],fs=24)
def b45(c,t,u): pairs(c,u,[("huge unrelated commits","small focused commits"),("committing secrets",".gitignore + secret store"),("working on main","a branch per feature")])
def b46(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. The three areas of Git?","2. fetch versus pull?","3. revert or reset for a pushed commit?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",30),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b47(c,t,u):
    for i,s in enumerate(["1.  working dir, staging, repository","2.  fetch downloads, pull also merges","3.  revert (keeps history)"]):
        p=back(P(u,0.05+i*0.2,0.2+i*0.2)); y=140+i*120
        if p>0.05: col=[YE,GR,MG][i]; c.rect((100,y,1180,y+90),14,PANEL,col,2); check(c,145,y+45,col,0.9,4); (c.text(200,y+45,s,F("mono",26),TX,'lm') if p>0.85 else None)
def b48(c,t,u):
    bul(c,u,["small commits, clear messages","a branch for every feature","pull before you push","revert shared mistakes"],title="Recap",size=27,step=0.1,y0=150,mark="tick") if u<0.4 else None
    if u>=0.4:
        pp=back(P(u,0.4,0.55))
        if pp>0.05: c.glowrect((640-100*pp,120,640+100*pp,200),18,RD,10,0.5); c.rect((640-100*pp,120,640+100*pp,200),18,RD); c.poly([(615,138),(615,182),(660,160)],(255,255,255))
        c.glow(640,300,"Subscribe to Simple Stacks",F("inter",54*back(P(u,0.5,0.65))),CY,blur=10)
        if u>0.75: c.text(640,420,"next: Kubernetes basics",F("inter",34),YE)
        if u>0.85: c.text(640,490,"search @simplestacks",F("inter",30),DIM)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon6g.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon6g.BASE); neon6g.SC[sid](c,t,u); chrome(c,sid); return c.out()
