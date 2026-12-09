
S=[
("b01","Linux basics, made easy","Linux runs most of the internet. Servers, the cloud, phones, even your router. If you want to work in tech, you need to know it. Today, you will learn what Linux is, and how its folders are organised. Slowly, step by step."),
("b02","Linux series, video 1","This is the first video in our Linux series on Simple Stacks. No experience is needed. By the end of the series, you will be comfortable with the terminal, files, permissions, processes, scripts, and remote servers."),
("b03","What we will cover","Here is our plan. First, what Linux is, and why people use it. Then distributions, and the terminal. Then the file system, folder by folder. After that, paths, hidden files, a demo, and a quiz."),
("b04","What is Linux?","Linux is an operating system, like Windows, or macOS. More exactly, Linux is the kernel, the core of the system. It talks to the hardware, and decides which program gets the processor, the memory, and the disk."),
("b05","The layers","Think of layers. At the bottom, the hardware. Above it, the kernel. Above that, the shell, where you type commands. And on top, your programs. You give a command, the shell passes it to the kernel, and the kernel uses the hardware."),
("b06","A short history","In nineteen ninety one, a student called Linus Torvalds, shared a small kernel for free. People around the world helped to improve it. Today, thousands of developers and companies maintain Linux, together."),
("b07","Open source","Linux is open source. Anyone can read the code, change it, and share it. That means it is free to use, and it can be adapted for anything, from a tiny device, to the biggest supercomputers."),
("b08","Where Linux runs","Where do you find Linux? On most web servers. In every major cloud. Inside Android phones. In routers, smart T Vs, and cars. And on all of the top supercomputers. You probably use Linux every day, without knowing."),
("b09","Why developers love it","Developers and DevOps engineers love Linux for good reasons. It is stable, secure, and fast. It is free. And almost every tool for servers, containers, and automation, is built for it. If you use Docker, or Kubernetes, you use Linux."),
("b10","What is a distribution?","Linux itself is only the kernel. A distribution, or distro, packages the kernel with tools, a package manager, and often a desktop. Think of the kernel as an engine, and distros as different cars built around it."),
("b11","Popular distros","Some popular distros. Ubuntu, and Debian, friendly and widely used. Fedora, and Red Hat, common in companies. Arch, for people who like to build everything themselves. And Alpine, tiny, and popular in containers."),
("b12","Which one should you pick?","For a beginner, pick Ubuntu. It has the biggest community, the most tutorials, and works well on laptops, servers, and in the cloud. The commands in this series work on almost every distro, anyway."),
("b13","Terminal and shell","Now, the terminal. The terminal is the window where you type. The shell is the program inside, that reads your commands. The most common shell is called bash. People often say terminal, or shell, or bash, to mean the same thing."),
("b14","Why use the terminal?","Why type commands, when we have a mouse? Because commands are fast, and can be repeated, and automated, in scripts. And on a server, there is usually no desktop at all. The terminal is all you have."),
("b15","Reading the prompt","Look at the prompt. It might say, subbu at linux, colon, tilde, dollar. That is your username, your computer name, your current folder, and the dollar sign, which means, I am ready. Tilde is short for your home folder."),
("b16","Anatomy of a command","A command has up to three parts. The command name, like l s. Options, which change how it works, like dash l. And arguments, what it works on, like a folder name. Together, l s, dash l, slash home."),
("b17","Three habits that help","Three habits that save time. Press tab, to auto complete names. Press the up arrow, to bring back old commands. And type m a n, then a command name, to read its manual. Use them, from day one."),
("b18","Three commands to start","Three commands to start. P w d, prints your current folder. L s, lists what is inside. And c d, changes folder. We will learn many more later, but these three let you move around, and look."),
("b19","Special folder shortcuts","Some shortcuts. A single dot means, this folder. Two dots mean, the parent folder, one level up. Tilde means, your home folder. And a single slash, means the very top, the root."),
("b20","Everything is a file","Here is the big idea of Linux. Everything is a file. Documents, folders, your keyboard, your disk, even running programs, all appear as files, in one big tree. That makes Linux simple, and consistent."),
("b21","One tree, one root","Windows has separate drives, like C, and D. Linux has one single tree. Everything, including other disks, and U S B sticks, is attached somewhere in this tree. The top is the root, written as a slash."),
("b22","The main folders","Under the root, there are standard folders. Home, e t c, var, b i n, u s r, t m p, dev, proc, and a few more. The names are short, and a bit strange. But once you know them, you can find almost anything."),
("b23","/home","Slash home, is where users keep personal files. Each user gets a folder, like slash home, slash subbu. Your documents, downloads, and settings live here. This is the place you will work in most of the time."),
("b24","/root","Slash root, is the home folder of the root user, the administrator. Do not confuse it with the slash root of the tree. One is the top of everything. The other is the private folder of the super user."),
("b25","/etc","Slash e t c, holds configuration files. Network settings, user accounts, and the settings of services like S S H, and nginx, all live here. They are mostly plain text files, which you can read, and edit."),
("b26","/var","Slash var, holds variable data, files that change while the system runs. The most important is slash var slash log, where logs are kept. When something breaks, looking at the logs is usually the first step."),
("b27","/bin and /sbin","Slash b i n, holds essential programs, like l s, c p, and cat. Slash s b i n, holds system tools, usually for administrators. On modern systems, these are often links to slash u s r slash b i n."),
("b28","/usr","Slash u s r, holds most of the installed software, and its libraries, and documentation. It is not the user's folder, despite the name. It stands for Unix System Resources. Programs you install, usually end up here."),
("b29","/tmp","Slash t m p, is for temporary files. Programs drop short lived files here, and the system cleans it, often when you reboot. Never keep anything important in slash t m p."),
("b30","/dev","Slash dev, holds device files. Your disk may appear as slash dev slash s d a. Your terminal appears here too. This is the everything is a file idea, in action. Even hardware is shown as a file."),
("b31","/proc and /sys","Slash proc, and slash sys, are special. They are not real files on disk. They are a window into the running kernel. For example, slash proc slash c p u info, shows details about your processor, live."),
("b32","/boot","Slash boot, holds the files needed to start the computer. This includes the kernel itself, and the boot loader. As a beginner, you rarely touch it. Deleting things here can stop your system from starting."),
("b33","/opt, /mnt and /media","Slash opt, is for optional, third party software. Slash mnt, is where you manually attach disks. And slash media, is where U S B sticks and C Ds usually appear, when you plug them in."),
("b34","/lib","Slash lib, holds shared libraries, code that many programs use. Programs need them to run. Like the others, it is looked after by the system, so beginners should leave it alone, and focus on the folders before."),
("b35","Absolute paths","Now, paths. A path is the address of a file. An absolute path starts from the root, with a slash. For example, slash home, slash subbu, slash notes dot t x t. It works from anywhere, because it starts at the top."),
("b36","Relative paths","A relative path starts from where you are now. If you are in slash home, slash subbu, then, notes dot t x t, means the same file. Two dots, slash, means go up one level, then continue from there."),
("b37","Using . and .. and ~","Let's practise. From slash home slash subbu, c d, two dots, goes to slash home. C d, tilde, always returns to your home folder. And c d, single dash, jumps back to the folder you were in before."),
("b38","Hidden files","In Linux, a file whose name starts with a dot is hidden. For example, dot b a s h r c, your shell settings. L s does not show them. Use, l s, dash a, to show all files, including hidden ones."),
("b39","Case and spaces","Two rules. Linux is case sensitive. Notes dot t x t, and notes with a capital N, are two different files. And there are no drive letters. Also, avoid spaces in names, use dashes, or underscores instead."),
("b40","Demo: look around","Time for a demo. Type, c d, slash. Then l s. You see the main folders, bin, boot, dev, e t c, home, tmp, usr, var. The tree we just learned, is real. This output is illustrative, and it will vary on your system."),
("b41","Demo: visit /etc","Now, c d, slash e t c. Then, p w d, prints slash e t c. Run, l s, and you see configuration files, like hosts, and passwd. You can read them with, cat, slash e t c, slash hosts."),
("b42","Demo: hidden files","Go home with, c d, tilde. Run, l s, then run, l s, dash l a. The second shows hidden files, with sizes, owners, and dates. Notice dot b a s h r c. We will learn what all these columns mean, soon."),
("b43","Common mistakes","Some common mistakes. Forgetting that Linux is case sensitive. Putting spaces in file names. Editing files in slash e t c without a backup. And confusing slash root, the administrator's folder, with slash, the root of the tree."),
("b44","Quiz time, part 1","Quiz time. Question one. Which folder holds configuration files? Pause, and think. Question two. Which command shows your current folder? Answers in the next scene."),
("b45","Quiz answers and part 2","Answers. One, slash e t c. Two, p w d. Question three. Which folder is best for temporary files? Slash t m p. And question four. What does a path starting with a slash mean? An absolute path, from the root."),
("b46","Myths","A few myths. Linux is not only for experts, beginners use it every day. Linux is not only the terminal, many distros have friendly desktops. And Linux is not just for servers, it also runs on laptops, and phones."),
("b47","Recap: Linux basics","Let's recap, slowly. Linux is a kernel, packaged into distros. The shell reads your commands. Everything is a file, in one tree, starting at the root. Know slash home, e t c, var, b i n, and t m p. And remember absolute, and relative paths."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next up in the Linux series, essential commands, to create, copy, move, and delete files. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, Linux Basics and the File System Explained, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","What is Linux?","What is Linux, and why does almost every server run it?"),
("r1b","The kernel","Linux is a kernel, the core that talks to the hardware, and decides which program gets the processor and memory."),
("r1c","Distros","A distro packages the kernel with tools. Ubuntu, Debian, Fedora, Arch. For beginners, start with Ubuntu."),
("r1d","Everywhere","It runs web servers, the cloud, Android phones, and routers. Developers use it every day."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","Linux folders","Linux has one tree, starting at the root, a single slash. Let's meet the key folders."),
("r2b","/home and /etc","Slash home, holds your personal files. Slash e t c, holds configuration."),
("r2c","/var and /tmp","Slash var, holds logs and changing data. Slash t m p, holds temporary files."),
("r2d","/bin and /dev","Slash b i n, holds essential commands. Slash dev, shows devices as files."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Absolute vs relative path","What is the difference between an absolute, and a relative path in Linux?"),
("r3b","Absolute","An absolute path starts with a slash, from the root. It works from anywhere."),
("r3c","Relative","A relative path starts from where you are now. Two dots mean, go up one level."),
("r3d","Shortcuts","Tilde is your home folder. Single dot is here. Remember, Linux is case sensitive."),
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
