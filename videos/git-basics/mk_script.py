S=[
("b01","Git basics for beginners","Every developer uses Git, and most beginners find it confusing. It does not have to be. In this video, you will learn Git from zero. Save points, branches, merging, GitHub, and how to undo mistakes safely."),
("b02","Where Git fits","This is video one of the Git series on Simple Stacks. Earlier videos covered Linux, and Docker. Git is the foundation under all of it. Every pipeline we built starts with a Git push. Next up after this, Kubernetes."),
("b03","What we will cover","Our plan. What version control is. Then the three areas of Git, and your first commits. Then branches and merging. Then remotes and GitHub. Then undoing things, a demo, common problems, and a quiz."),
("b04","What is version control","Version control records the history of your files. Think of save points in a game. Every commit is a snapshot you can return to. You see what changed, when, and who changed it. Nothing is lost, even if you delete a file."),
("b05","Git versus GitHub","Git is the tool. It runs on your computer, and works offline. GitHub is a website that hosts Git repositories, so teams can share code. GitLab and Bitbucket do the same job. Git is the engine, GitHub is the garage."),
("b06","Install and set up","Check your install with, git dash dash version. Then tell Git who you are. Git config, global, user dot name, and user dot email. Also set the default branch name to main. You do this only once per computer."),
("b07","The three areas","Git has three areas. The working directory is where you edit files. The staging area is where you choose what goes into the next snapshot. The repository is the saved history. Files move from left to right."),
("b08","Create a repository","Make a folder, and run, git init. Git creates a hidden folder, called dot git. That folder is the entire history. Delete it, and the project is no longer a repository. Never edit its insides by hand."),
("b09","Check the status","Git status is the command you will use most. It shows which files are new, which are changed, and which are staged. When you feel lost, run git status. It even suggests the next command to use."),
("b10","Stage your changes","Git add, with a file name, moves that change into the staging area. Git add, dot, stages everything in the folder. Staging lets you build a clean commit, with only the changes that belong together."),
("b11","Make a commit","Git commit, dash m, and a message, saves the snapshot. Each commit gets a unique I D, called a hash, like a one b two c three. The hash identifies that exact state of the project, forever."),
("b12","Good commit messages","Write messages for your future self. Short, in the present tense, like, add login form. Say what changed, and why. Avoid messages like, fix, or stuff. Small commits, with clear messages, make history easy to read."),
("b13","Read the history","Git log shows every commit, with author, date, and message. Add, dash dash oneline, for a compact view. Add, dash dash graph, to see branches drawn as lines. Press q to leave the log."),
("b14","See what changed","Git diff shows changes you have not staged yet. Git diff, dash dash staged, shows what will go into the next commit. Plus signs are added lines, minus signs are removed lines. Always review before you commit."),
("b15","Ignore files","Some files should never be tracked. Passwords, dot env files, node modules, build output, and logs. List them in a file called dot gitignore. One pattern per line. Git then ignores them completely."),
("b16","Discard changes","You edited a file and want it back as it was at the last commit. Use, git restore, and the file name. Be careful. Changes that were never committed cannot be recovered. This one is permanent."),
("b17","Unstage a file","You staged a file by mistake. Use, git restore, dash dash staged, and the file name. The file leaves the staging area, but your edits stay in the working directory. Nothing is lost."),
("b18","Fix the last commit","Typo in the last message, or a forgotten file? Stage the file, then run, git commit, dash dash amend. It replaces the last commit. Only do this before you push, because it rewrites history."),
("b19","What is a branch","A branch is a separate line of work. You can try a new feature, without touching the stable code. The main branch stays safe. When the feature works, you merge it back. Branches in Git are cheap and fast."),
("b20","Create and switch","Git switch, dash c, and a name, creates a branch and moves to it. Git branch lists your branches. Git switch main, goes back. Commits you make now belong only to the current branch."),
("b21","Merge branches","To bring a feature into main, first switch to main. Then run, git merge, and the feature branch name. Git combines the history. Often it is a simple merge, with no problems at all."),
("b22","Merge conflicts","A conflict happens when two branches change the same line. Git cannot decide, so it stops, and asks you. This sounds scary, but it is normal. Conflicts are just Git asking for a human decision."),
("b23","Resolve a conflict","Open the file. You see markers. Less than signs, then your version, then equals signs, then the other version, then greater than signs. Edit the file to the final text. Delete the markers. Then git add, and git commit."),
("b24","Merge or rebase","Rebase is another way to combine work. It replays your commits on top of the latest main, giving a straight history. Merge keeps the true history. Beginners should start with merge. Never rebase commits that others already use."),
("b25","What is a remote","A remote is a copy of your repository on another computer, usually on GitHub. By default it is called origin. Git remote, dash v, lists your remotes. Your local repository and the remote are independent copies."),
("b26","Clone a repository","Git clone, and a U R L, downloads the whole repository, with all of its history. It also sets up origin for you. This is how you start working on an existing project, or one of your own from another machine."),
("b27","Push your work","Git push sends your local commits to the remote. The first time on a new branch, use, git push, dash u, origin, and the branch name. It links the two, so later a plain git push is enough."),
("b28","Pull and fetch","Git fetch downloads new commits, but does not change your files. Git pull fetches, and then merges. Pull before you start working, and before you push. It keeps you in sync with your team."),
("b29","Connect to GitHub","GitHub needs to know it is you. Use an S S H key, or a personal access token. Create a key with, ssh dash keygen, and add the public key to your GitHub settings. Never share the private key."),
("b30","Pull requests","A pull request asks the team to merge your branch. You push your branch, then open a pull request on GitHub. Teammates review the code, and comment. After approval, it is merged into main."),
("b31","Team workflow","A common workflow. Update main. Create a feature branch. Make small commits. Push, and open a pull request. Review, fix, merge, and delete the branch. Repeat. Never commit straight to main in a shared project."),
("b32","Undo with revert","Git revert, and a commit hash, creates a new commit that cancels an old one. History stays intact, so it is safe for shared branches. When a bad change is already pushed, revert is the right tool."),
("b33","Undo with reset","Git reset moves the branch pointer back. Soft keeps your changes staged. Mixed, the default, keeps them unstaged. Hard throws them away. Use reset only on commits you have not pushed. Hard reset is dangerous."),
("b34","The safety net","Did you lose a commit? Git reflog shows everywhere your head has been, for about ninety days. Find the hash, and run, git reset, dash dash hard, or git switch with that hash. Git rarely loses committed work."),
("b35","Stash your work","You are halfway through a change, and need to switch branches. Git stash saves your unfinished work, and cleans the folder. Later, git stash pop brings it back. A quick shelf for work in progress."),
("b36","Tags and releases","A tag is a permanent label on a commit, like a version number. Git tag, v one point zero point zero. Push tags with, git push, origin, and the tag name. Releases and deployments often use tags."),
("b37","Find who changed what","Git blame, with a file name, shows who last changed each line. Git log, dash p, shows the actual changes in each commit. Git show, and a hash, shows one commit. Use them to understand why code looks the way it does."),
("b38","How Git stores data","Git stores snapshots, not file differences. Each commit points to its parent, forming a chain. A branch is only a small label pointing at one commit. That is why creating a branch is instant, and cheap."),
("b39","Demo: first repo","Demo time. Create a folder, git init, add a file, git add, git commit. Then git log, dash dash oneline. One commit, with a hash and a message. Output is illustrative, your hashes will differ."),
("b40","Demo: branch and merge","Next, git switch, dash c, feature. Edit, add, and commit. Switch back to main, and run, git merge feature. The log graph now shows both lines of work joined together."),
("b41","Demo: push to GitHub","Create an empty repository on GitHub. Copy its U R L. Run, git remote add origin, and the U R L. Then, git push, dash u, origin, main. Refresh the page, and your code is online."),
("b42","Scenario: wrong branch","Scenario. You committed on main, but it belongs on a feature branch. Create the branch with, git branch feature, at the current commit. Then reset main back with, git reset, dash dash hard, origin slash main. Nothing is lost."),
("b43","Scenario: push rejected","Scenario. Your push is rejected, saying the remote has new commits. A teammate pushed first. Run, git pull, resolve any conflict, then push again. Do not force push on a shared branch."),
("b44","Scenario: secret committed","Scenario. You committed a password. Revoke it immediately, because it is already exposed. Removing the file in a new commit is not enough, since history keeps it. Rotate the secret first, then clean the history."),
("b45","Common mistakes","Common mistakes. Huge commits with unrelated changes. Messages like, fix. Committing secrets. Working directly on main. Force pushing shared branches. Forgetting to pull. And using hard reset without checking status."),
("b46","Quiz time","Quiz time. Question one. What are the three areas of Git? Question two. What is the difference between fetch and pull? Question three. Which is safer for a pushed commit, revert or reset? Pause, and think."),
("b47","Quiz answers","Answers. One, working directory, staging area, and repository. Two, fetch only downloads, while pull downloads and merges. Three, revert, because it adds a new commit and keeps history intact."),
("b48","Recap and subscribe","Let's recap. Small commits, clear messages. Branch for every feature. Pull before you push. Revert shared mistakes. Please like, and subscribe to Simple Stacks. Next, Kubernetes basics, where all of this comes together."),
]
CTA="Want the full story, in detail? Watch my video, Git Basics for Beginners, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Undo a commit","Committed something by mistake? Here is how to undo it."),
("r1b","Not pushed yet","Git reset, dash dash soft, head tilde one. Your changes stay staged."),
("r1c","Already pushed","Use git revert, and the commit hash. It adds a new commit that cancels the old one."),
("r1d","Rule","Reset for local commits. Revert for shared ones."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Branch in 30 seconds","Try ideas without breaking main."),
("r2b","Create","Git switch, dash c, feature. Then edit and commit."),
("r2c","Merge","Switch to main, and run git merge feature."),
("r2d","Safe","Main stayed clean the whole time."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Never commit secrets","Passwords and keys do not belong in Git."),
("r3b","Use gitignore","Add dot env to your dot gitignore file."),
("r3c","Too late","History keeps it. Revoke the secret, then rotate it."),
("r3d","Remember","Deleting the file is not enough."),
("r3e","Full video on Simple Stacks",CTA),
]
out=[dict(id=i,say=s,cap=c) for i,c,s in S+R]
long=[o for o in out if o['id'].startswith('b')]
open('script_text.py','w').write("SCENES = "+repr(long).replace("}, {","},\n {")+"\n")
reels=[o for o in out if o['id'].startswith('r')]
import os
for k in "123":
    rr=[dict(o) for o in reels if o['id'].startswith('r'+k)]
    for o in rr: o['id']=o['id'][2]
    os.makedirs(f'../reels/r{k}',exist_ok=True)
    open(f'../reels/r{k}/script_text.py','w').write("SCENES = "+repr(rr).replace("}, {","},\n {")+"\n")
w=sum(len(o['say'].split()) for o in long); print(len(long),w,w/150,"min@150wpm")
