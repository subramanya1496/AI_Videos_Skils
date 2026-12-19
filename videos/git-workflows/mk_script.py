S=[
("b01","Git workflows in depth","You know the basics of Git. Now let's work like a team. In this video, you will learn branching workflows, merge versus rebase, how to undo mistakes safely, git hooks, and GitHub Actions. The skills real teams use every day."),
("b02","Git series, video 2","This is video two of the Git series on Simple Stacks. Video one covered Git basics. If commits and branches are new, watch that first. After this one, we start a new series, Go for beginners."),
("b03","What we will cover","Our plan. Branching workflows. Merge versus rebase, and interactive rebase. Then cherry pick, stash, reset, revert, and the reflog. Then hooks, pull requests, and tags. Then GitHub Actions. Finally, a demo, three scenarios, and a quiz."),
("b04","Quick recap","A quick recap. A commit is a snapshot. A branch is a movable pointer to a commit. Merging joins branches. Remote repositories, like GitHub, let a team share work. Everything today builds on these ideas."),
("b05","Why a workflow","Git does not tell you how to work. A team needs rules. Where does new work start? How does it reach main? Who reviews it? A clear workflow means fewer conflicts, safer releases, and a main branch that always works."),
("b06","Feature branch workflow","The most common workflow. Main always stays stable. For each task, create a feature branch. Commit there, push it, and open a pull request. After review, merge it into main, and delete the branch. Simple, and it works."),
("b07","Trunk-based development","Some teams go faster. Everyone merges small changes into main, at least daily. Branches live for hours, not weeks. Unfinished features hide behind feature flags. It needs good automated tests, but it reduces painful, big merges."),
("b08","Gitflow","Gitflow uses more branches. Main for releases, develop for integration, plus feature, release, and hotfix branches. It suits scheduled releases, like mobile apps. For web apps that deploy daily, it is usually too heavy."),
("b09","Choosing a workflow","How to choose. Small team, or continuous deployment? Use feature branches, or trunk based. Versioned releases, with long support? Consider gitflow. Whatever you pick, write it down, and keep branches short lived."),
("b10","Merge commits","A merge joins two branches. If main has not moved, Git just fast forwards, with no new commit. If both moved, Git creates a merge commit, with two parents. History stays true, but can look busy."),
("b11","What is rebase","Rebase takes your commits, and replays them on top of another branch. Your feature branch looks like it started from the latest main. History becomes a straight line. But the commits get new hashes, because they are rewritten."),
("b12","Rebase in action","Switch to your feature branch. Run git rebase main. Git replays your commits, one by one, on top of main. Or use git pull dash dash rebase, to update a branch without creating extra merge commits."),
("b13","The golden rule","The golden rule of rebase. Never rebase commits that others already have. Rebasing rewrites history. If teammates based work on the old commits, you will cause confusion, and conflicts. Rebase your own local, unshared work only."),
("b14","Merge or rebase","So which one? Rebase to tidy your own branch, before opening a pull request. Merge to bring finished work into main, especially on shared branches. Many teams use both. Consistency matters more than the choice."),
("b15","Interactive rebase","Interactive rebase cleans up history. Run git rebase dash i, head tilde four. Git opens a list of your last four commits. You can reorder them, reword messages, squash several into one, or drop a commit entirely."),
("b16","Squash and fixup","Two keywords you will use often. Squash merges a commit into the previous one, and lets you edit the message. Fixup does the same, but throws away the message. Perfect for those, oops, typo, commits."),
("b17","Rebase conflicts","During a rebase, conflicts can happen. Git stops, and shows the files. Edit them, remove the markers, then git add. Continue with git rebase dash dash continue. If it gets messy, git rebase dash dash abort takes you back, safely."),
("b18","Cherry-pick","Cherry pick copies one commit, onto your current branch. Run git cherry dash pick, and the commit hash. It is great for a hotfix, that must go to a release branch, without merging everything else. The copy gets a new hash."),
("b19","Stash","You are mid work, but must switch branches. Git stash saves your changes, and cleans your working folder. Later, git stash pop brings them back. Git stash list shows all stashes. Add dash u, to include untracked files."),
("b20","Reset","Git reset moves a branch to an earlier commit. Three modes. Soft keeps your changes staged. Mixed, the default, keeps them, but unstaged. Hard throws changes away completely. Use hard with great care."),
("b21","Revert","Git revert is the safe undo. It does not erase history. It creates a new commit, that reverses an earlier one. Use revert for commits already pushed and shared. Use reset only for local, unpushed work."),
("b22","Reflog","Think you lost a commit? Git reflog is your safety net. It records every place HEAD has been, for about ninety days. Find the commit, then git reset dash dash hard, or git checkout, to bring it back. Almost nothing is truly lost."),
("b23","Force push safely","After a rebase, a normal push is rejected. You must force. But plain force can overwrite a teammate's work. Use git push dash dash force dash with dash lease instead. It refuses, if someone else pushed in the meantime."),
("b24","Git hooks","Hooks are scripts that Git runs automatically, at certain moments. Before a commit, after a commit, before a push. They live in the dot git, slash hooks folder. If a hook exits with an error, the action is stopped."),
("b25","pre-commit hook","A pre commit hook runs before each commit. Use it to run a linter, a formatter, or quick tests. Make the file executable. If it fails, the commit is blocked, and you fix the problem first. Bad code never enters history."),
("b26","commit-msg and pre-push","Two more hooks. Commit message checks your message format. For example, it must start with feat, or fix. Pre push runs before pushing, usually your test suite. Skip hooks in an emergency with dash dash no dash verify."),
("b27","Sharing hooks","The dot git folder is not committed, so hooks are not shared. Teams use tools instead. The pre commit framework, or husky, keeps hook settings in the repository. Or set core dot hooks path, to a folder you commit."),
("b28","Commit messages","Write messages for humans. A short summary line, in the imperative. Add fix login timeout, not fixed stuff. Then a blank line, and the why. Many teams follow conventional commits, with prefixes like feat, fix, and docs."),
("b29","Pull requests","A pull request asks the team to review your branch. Keep it small and focused. Describe what changed, and why. Link the issue. Reviewers comment, you push fixes, and when approved, it merges. Small pull requests get reviewed faster."),
("b30","Branch protection","Protect your main branch. Require pull requests, and at least one approval. Require status checks, like tests, to pass. Block force pushes, and deletions. Now nobody, even by accident, can break main."),
("b31","Tags and releases","Tags mark release points. Git tag dash a, v one point zero point zero, dash m, with a message. Tags are not pushed automatically. Run git push origin, and the tag name. Use semantic versioning, major, minor, patch."),
("b32","What is GitHub Actions","GitHub Actions runs automation, when something happens in your repository. Run tests on every push. Build a Docker image on every release. Deploy when main changes. It is continuous integration, built into GitHub."),
("b33","Workflow YAML","Workflows are YAML files, in dot github, slash workflows. Name the workflow. On, push. Then jobs. A job has runs on, ubuntu latest, and steps. Steps can use ready made actions, or run shell commands."),
("b34","Triggers","The on section sets the triggers. Push, for every push. Pull request, for every PR. Schedule, with a cron expression, for nightly jobs. Workflow dispatch, for a manual run button. You can filter by branch, or by path."),
("b35","Jobs and steps","A workflow has jobs. Each job runs on a fresh machine, called a runner. Jobs run in parallel, unless you set needs. Inside a job, steps run in order. The first step is usually actions slash checkout, to get your code."),
("b36","Secrets in Actions","Never write passwords in workflow files. Store them in the repository settings, under secrets. Use them as, dollar, double curly braces, secrets dot name. GitHub hides them in logs. They are not given to pull requests from forks."),
("b37","Required checks","Connect Actions to branch protection. Mark the test job as required. Now a pull request cannot merge, until the tests pass. The green tick, or red cross, appears right on the pull request."),
("b38","Speed up CI","Slow pipelines hurt. Cache dependencies, so they are not downloaded every time. Use a matrix, to test several versions, in parallel. Cancel old runs, when a new push arrives. Keep each job focused, and fast."),
("b39","Demo: clean up with rebase","Demo. Three messy commits, wip, fix typo, more fixes. Run git rebase dash i, head tilde three. Change two to squash. Write one clear message. Git log now shows a single tidy commit. Output is illustrative."),
("b40","Demo: reflog rescue","Demo. You run git reset dash dash hard, and lose two commits. Panic? No. Git reflog lists them. Find the hash. Run git reset dash dash hard, head at, two. The commits are back, safe and sound."),
("b41","Demo: first workflow","Demo. Create dot github, workflows, ci dot yml. On push. Checkout, then run npm test. Commit and push. Open the Actions tab, and watch the job run. A green tick means the pipeline passed."),
("b42","Scenario: rebase gone wrong","Scenario. A rebase hits ten conflicts, and you are lost. Do not panic. Run git rebase dash dash abort. You are back where you started. Then try again, with a merge, or rebase in smaller steps."),
("b43","Scenario: wrong branch","Scenario. You committed on main, instead of a feature branch. Create the branch, right there. Then move main back, with git reset dash dash hard, origin slash main. Your commit lives on the new branch."),
("b44","Scenario: leaked secret","Scenario. A password was pushed to GitHub. First, revoke and rotate the secret. Deleting the commit is not enough, because the history is public. Rewriting history is optional cleanup. Rotation is the real fix."),
("b45","Common mistakes","Common mistakes. Rebasing shared branches. Using plain force push. Giant pull requests. Long lived branches. Messages like, fix. Committing secrets. And skipping branch protection."),
("b46","Quiz time","Quiz time. Question one. What is the golden rule of rebase? Question two. When should you use revert, instead of reset? Question three. Why are git hooks not shared with the team by default? Pause, and think."),
("b47","Quiz answers","Answers. One, never rebase commits that others already have. Two, for commits already pushed and shared, because revert adds a new commit. Three, the dot git folder is not part of the repository."),
("b48","Recap and subscribe","Let's recap. Pick a simple workflow. Rebase your own branches, merge shared ones. Undo safely, with revert and reflog. Automate with hooks, and GitHub Actions. Please like, and subscribe to Simple Stacks. Next, Go for beginners."),
]
CTA="Want the full story, in detail? Watch my video, Git Workflows in Depth, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Merge vs rebase","Git merge, or git rebase? Which one should you use?"),
("r1b","Merge","Merge keeps history exactly as it happened, with a merge commit."),
("r1c","Rebase","Rebase replays your commits on top, for a straight line. But it rewrites history."),
("r1d","Rule","Never rebase commits that others already have."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Undo a commit","How to undo a commit in Git."),
("r2b","Not pushed yet","Not pushed yet? Git reset, soft, head tilde one."),
("r2c","Already pushed","Already pushed? Git revert. It adds a new commit that undoes the old one."),
("r2d","Remember","Reset for local work. Revert for shared work."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Lost a commit?","Lost a commit in Git? Do not panic."),
("r3b","The command","Run git reflog. It lists everywhere HEAD has been."),
("r3c","Find it","Find your lost commit in the list, and copy its hash."),
("r3d","Restore","Git reset, hard, and the hash. Your commit is back."),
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
