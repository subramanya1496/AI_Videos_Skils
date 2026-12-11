
S=[
("b01","Users, permissions and sudo","Linux is a multi user system. Many people, and many programs, can use one machine at the same time. Permissions decide who can read, change, or run each file. In this video, you will learn how it all works, slowly."),
("b02","Linux series, video 4","This is video four of the Linux series on Simple Stacks. You should know basic commands, and how to read a file listing. Permissions are the number one reason beginners see, permission denied. After this, you will know why."),
("b03","What we will cover","Our plan. First, users, groups, and the root user. Then s u d o. Then how to read permissions. Then c h m o d, and c h o w n, with symbols and numbers. Finally, good habits, a demo, and a quiz."),
("b04","Why permissions exist","Why do permissions exist? A server may have many users, and many services. One careless user, or one hacked program, could delete everything. Permissions limit the damage, by giving each person, and each program, only the access they need."),
("b05","What is a user?","A user is an identity. Every person, and every service, runs as some user. Each user has a name, and a number called the user I D. Files and processes always belong to a user."),
("b06","whoami and id","Type, who am i, with no spaces, to see your username. Type, i d, to see your user I D, your group, and every group you belong to. These two commands answer the question, who am I, right now?"),
("b07","The root user","One special user is root. Root has user I D zero, and can do anything. It can read every file, change every setting, and delete the entire system. That power is useful, and dangerous, so we use it rarely, and carefully."),
("b08","Regular users and system users","There are two kinds of users. Regular users, like people, usually have I D one thousand or higher, and a home folder. System users run services like web servers, and database servers. They normally cannot log in, and have limited access, on purpose."),
("b09","/etc/passwd","Users are listed in the file, slash e t c slash passwd. Each line has fields, separated by colons. The name, a placeholder for the password, the user I D, the group I D, a description, the home folder, and the shell. Passwords are not stored there."),
("b10","/etc/shadow","The real password hashes live in slash e t c slash shadow. Only root can read that file. Passwords are stored as hashes, not as plain text. Even an administrator cannot see your actual password, only a scrambled version."),
("b11","What is a group?","A group is a set of users. Instead of giving access to each person, you give access to a group, and add people to it. For example, a developers group, can share a project folder. Every user also has a main group."),
("b12","Seeing and managing groups","The command, groups, lists the groups you belong to. Slash e t c slash group, lists all groups. To add a user to a group, an administrator uses, user mod, dash a, capital G, then the group name, then the user."),
("b13","Creating users","To create a user on Ubuntu, use, s u d o, add user, then the name. It creates the home folder, asks for a password, and sets up defaults. The lower level command is, user add, which does less for you."),
("b14","passwd: change a password","To change your own password, type, p a s s w d. To change another user's password, use, s u d o, p a s s w d, then their name. Linux does not show characters as you type a password. That is normal."),
("b15","Deleting users","To remove a user, an administrator uses, s u d o, del user, then the name. Add, dash dash remove dash home, to remove their home folder too. Be careful, because deleting a home folder deletes their files, permanently."),
("b16","What is sudo?","Logging in as root all the time is risky. Instead, we use s u d o, which means, super user do. Put it in front of a command, and that single command runs with root power. Everything else stays safe."),
("b17","Using sudo","Example. Apt update, as a normal user, fails with permission denied. S u d o, apt update, works, after you type your own password. Sudo remembers it for a few minutes. Only users allowed in the sudo group can do this."),
("b18","sudo group and sudoers","On Ubuntu, members of the sudo group may use s u d o. To make a user an administrator, add them to that group. The detailed rules live in slash e t c slash sudoers, which you should only edit with the tool called, v i s u d o."),
("b19","su: switch user","S u, switches to another user. S u, dash, alex, becomes alex, with alex's environment. Type, exit, to go back. Plain s u, with no name, asks for the root password, which is usually disabled. Most people prefer s u d o."),
("b20","sudo habits","Good s u d o habits. Use it only when you really need it. Read the command twice before pressing enter. Never paste a command from a stranger, with s u d o in front. And never run a whole program as root, if a normal user can do the job."),
("b21","Three kinds of access","Now, permissions. Every file has three kinds of access. R, for read. W, for write, meaning change. And x, for execute, meaning run it as a program. Without a letter, that access is missing, and is shown as a dash."),
("b22","Three kinds of people","And every file has three kinds of people. The owner, the user who owns the file. The group, members of the file's group. And others, everyone else. Each of the three has its own read, write, and execute settings."),
("b23","Reading ls -l","Run, l s dash l. A line may start with, dash r w dash r dash dash r dash dash. The first character is the type, dash for a file. Then three letters for the owner, three for the group, and three for others."),
("b24","Decoding an example","Take, r w x r dash x r dash dash. The owner can read, write, and execute. The group can read, and execute. Others can only read. Read it in blocks of three, and it becomes easy."),
("b25","Permissions on folders","On folders, the letters mean something slightly different. Read, means you can list the names inside. Write, means you can create and delete files inside. Execute, means you can enter the folder, with c d. A folder without execute, cannot be entered."),
("b26","Permission denied","When you see, permission denied, one of three things is true. You are not the owner, and others lack that access. Or you are missing a group. Or the folder above is blocking you. Check with, l s dash l, and, i d."),
("b27","chmod: change permissions","C h m o d, changes permissions. It has two styles, symbols, and numbers. Symbols are easier to read. Numbers are shorter to type. Learn both, because you will see both, in tutorials, and on real servers."),
("b28","chmod with symbols","With symbols, say who, then plus or minus, then what. U is user, g is group, o is others. C h m o d, u plus x, script dot s h, lets the owner run the script. C h m o d, o minus r, hides it from others."),
("b29","More symbolic examples","A few more. C h m o d, g plus w, gives the group write access. C h m o d, a plus r, gives everyone read. C h m o d, u equals r w x, sets the owner exactly. A means all three groups at once."),
("b30","chmod with numbers","With numbers, each permission has a value. Read is four. Write is two. Execute is one. Add them up for each person. Read and write is six. Read, write, and execute is seven. Read and execute is five."),
("b31","Reading numbers","Three digits, one each for owner, group, and others. Seven five five, means owner full access, group and others can read and run. Six four four, means owner can read and write, everyone else can only read. These two are very common."),
("b32","Common modes","Common modes to remember. Six four four, for normal files. Seven five five, for scripts and programs. Seven zero zero, for private folders. Six zero zero, for secret keys, like S S H keys. Seven seven seven, means everyone can do anything, which is almost always wrong."),
("b33","Making a script executable","A classic example. You write a script called, backup dot s h. Running it fails with permission denied, because it is not executable. C h m o d, plus x, backup dot s h. Now, dot slash backup dot s h, runs it."),
("b34","chown: change the owner","C h o w n, changes the owner of a file. Only root can do it. S u d o, c h o w n, alex, report dot t x t, gives the file to alex. You can change the group as well, with a colon, alex colon developers."),
("b35","chown -R and chgrp","Add dash capital R, to change a folder and everything inside. S u d o, c h o w n, dash R, alex colon developers, project. And c h g r p, changes only the group, if you want to leave the owner alone."),
("b36","Recursive danger","A warning about dash R. Running c h m o d, or c h o w n, recursively, on the wrong folder, can break a system. Never run it on slash, or on slash e t c, or on slash u s r. Always check the path, before pressing enter."),
("b37","umask: default permissions","When you create a file, who decides its permissions? A setting called umask. It removes permissions from the defaults. A common umask of zero zero two two, gives new files six four four, and new folders seven five five."),
("b38","Special bits, briefly","Three special bits exist. Setuid, runs a program as its owner. Setgid, keeps a shared group. And the sticky bit, used on slash t m p, lets users delete only their own files. As a beginner, just know they exist, and avoid changing them."),
("b39","Shared project folder","A real example. You want developers to share a folder. Create the group, add the people, c h g r p the folder to that group, and c h m o d, g plus w. Now everyone in the group can work in it, and others cannot."),
("b40","Service accounts","Real servers apply the same idea to programs. A web server runs as its own user, like www dash data. If it is hacked, it only has the access of that user, and not of root. This idea is called least privilege."),
("b41","Least privilege","Least privilege is the golden rule. Give every user, and every program, only the access it needs, and nothing more. Fewer permissions mean smaller mistakes, and smaller attacks. Remember it, for security, and for your career in dev ops."),
("b42","Demo: users and groups","Time for a demo. Type, who am i. Then, i d. Then, groups. You see your name, your user I D, and your groups. Then, cat, slash e t c slash passwd, and find your own line. This output is illustrative, and will vary."),
("b43","Demo: permissions","Next, create a script. Touch, run dot s h. Then, l s dash l. It shows, r w dash r dash dash r dash dash. Type, c h m o d, seven five five, run dot s h. Then l s dash l again. Now it shows, r w x r dash x r dash x."),
("b44","Common mistakes","Common mistakes. Using c h m o d seven seven seven, to fix everything. Running s u d o, on commands you do not understand. Using dash R on the wrong folder. Editing slash e t c slash sudoers, without v i s u d o. And sharing your S S H private key."),
("b45","Quiz time, part 1","Quiz time. Question one. Which user I D belongs to root? Question two. What number does c h m o d use for read, write, and execute together? Pause, and think. The answers come in the next scene."),
("b46","Quiz answers and part 2","Answers. One, zero. Two, seven. Question three. Which command changes the owner of a file? C h o w n. And question four. What does s u d o do? It runs one command, with root power."),
("b47","Recap: users and permissions","Let's recap, slowly. Users and groups identify who you are. Root can do anything, so use s u d o carefully. Permissions are r, w, and x, for owner, group, and others. C h m o d changes them, c h o w n changes owners. And always use least privilege."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next in the Linux series, processes and services, p s, top, kill, and system c t l. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, Linux Users, Permissions and sudo for Beginners, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Permission denied?","Seeing, permission denied, in Linux? Here is how permissions work."),
("r1b","r w x","R is read, w is write, x is execute. Every file has them for three groups of people."),
("r1c","Three people","The owner, the group, and everyone else, called others."),
("r1d","Read it","R w x, r dash x, r dash dash. Owner full, group read and run, others read only."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","chmod numbers","Linux permission numbers, in thirty seconds."),
("r2b","The values","Read is four. Write is two. Execute is one. Add them up."),
("r2c","Examples","Seven is everything. Six is read and write. Five is read and execute."),
("r2d","Common modes","Seven five five for scripts. Six four four for files. Never use seven seven seven."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","sudo","What does s u d o mean in Linux?"),
("r3b","Super user do","It means super user do. It runs one command with root power."),
("r3c","Example","Apt update fails as a normal user. S u d o apt update works."),
("r3d","Be careful","Read the command twice. Never paste s u d o commands from strangers."),
("r3e","Full video on Simple Stacks",CTA),
]
out=[dict(id=i,say=s,cap=c) for i,c,s in S+R]
long=[o for o in out if o['id'].startswith('b')]
open('script_text.py','w').write("SCENES = "+repr(long).replace("}, {","},\n {")+"\n")
reels=[o for o in out if o['id'].startswith('r')]
for k in "123":
    rr=[dict(o) for o in reels if o['id'].startswith('r'+k)]
    for o in rr: o['id']=o['id'][2]
    open(f'../reels/r{k}/script_text.py','w').write("SCENES = "+repr(rr).replace("}, {","},\n {")+"\n")
w=sum(len(o['say'].split()) for o in long); print(len(long),w,w/150,"min@150wpm")
