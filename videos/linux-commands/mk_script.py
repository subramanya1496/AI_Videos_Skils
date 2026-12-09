
S=[
("b01","Essential Linux commands","You know what Linux is, and how its folders are organised. Now let's actually use it. In this video, you will learn the essential commands, to look around, create, copy, move, and delete files. Slowly, one command at a time."),
("b02","Linux series, video 2","This is video two of the Linux series on Simple Stacks. If you missed video one, watch it first, it explains the file system. Every command here is safe to practise, and I will warn you about the dangerous one."),
("b03","What we will cover","Our plan. First, listing and moving around. Then creating files and folders. Then viewing files, copying, moving, and renaming. Then deleting, safely. After that, wildcards, getting help, a mini project, and a quiz."),
("b04","Quick recap: where am I?","A quick recap. P w d, prints where you are. C d, changes folder. Tilde is your home, two dots go up one level. Always check where you are, before you run a command that changes files."),
("b05","ls: list files","L s, lists what is inside a folder. Type l s alone, to see the current folder. Type l s, then a path, like l s slash e t c, to look inside another folder, without going there."),
("b06","ls -l: the long view","Add dash l, for the long view. You see permissions, the owner, the size, the date, and the name, one file per line. This is the view you will use most, when you want details about files."),
("b07","ls -a and ls -h","Add dash a, to show hidden files, the ones starting with a dot. Add dash h, for human readable sizes, like one point five K, instead of raw bytes. You can combine them, l s dash l a h."),
("b08","Reading the long listing","Look at one line. The first letter says what it is, dash for a file, d for a directory. Then permissions, owner, group, size, date, and name. We will study permissions properly in a later video."),
("b09","cd: moving around","C d, changes directory. C d documents, goes into documents. C d two dots, goes up. C d tilde, goes home. And c d alone, also goes home. If a name has spaces, put quotes around it."),
("b10","mkdir: make a folder","M k d i r, makes a directory. Type, m k d i r projects, and a new folder called projects appears. You can make several at once, m k d i r a b c, creates three folders in one command."),
("b11","mkdir -p: nested folders","What if you want projects, slash web, slash css? Without help, Linux says, no such file or directory. Add dash p, and it creates every missing parent folder, along the way. It is also safe to repeat."),
("b12","touch: create an empty file","Touch, creates an empty file. Type, touch notes dot t x t, and the file exists. If the file already exists, touch only updates its timestamp. It never erases anything."),
("b13","Building a structure","Let's combine. M k d i r dash p, projects slash web. Then c d projects slash web. Then touch index dot h t m l, style dot c s s. In three commands, you built a small project, from the terminal."),
("b14","Naming rules that save you","Good names matter. Use lowercase. Use dashes or underscores, never spaces. Keep extensions like dot t x t. Remember, Linux is case sensitive, so Notes and notes, are different files, and that causes confusion."),
("b15","tree: see the structure","The tree command, draws folders as a tree, so you can see the structure at a glance. It may not be installed by default. On Ubuntu, you can install it, with s u d o a p t install tree. Then type tree."),
("b16","cat: show a file","Cat, prints the whole content of a file on the screen. Type, cat notes dot t x t. It is perfect for small files. For big files, it floods your screen, so use a pager instead, which is next."),
("b17","echo and > : write to a file","Echo, prints text. Add a greater than sign, and the text goes into a file instead. Echo hello, greater than, notes dot t x t, writes hello. Be careful, one greater than sign replaces the whole file."),
("b18",">> : append to a file","Two greater than signs, append. Echo second line, double greater than, notes dot t x t, adds a new line at the end, and keeps the old content. Remember, single replaces, double adds."),
("b19","less: read long files","Less, opens a long file one screen at a time. Press space for the next page, the arrow keys to scroll, slash to search, and q to quit. Try, less slash e t c slash services, on a real system."),
("b20","head and tail","Head, shows the first ten lines of a file. Tail, shows the last ten. Add dash n, and a number, to choose how many. Tail is great for logs, because the newest lines are at the bottom."),
("b21","cp: copy a file","C p, copies. The pattern is, c p, source, destination. C p notes dot t x t backup dot t x t, makes a copy. The original stays. You can also copy into a folder, c p notes dot t x t, backups slash."),
("b22","cp -r: copy a folder","To copy a folder, you need dash r, for recursive. It copies the folder, and everything inside. C p dash r projects projects backup. Without dash r, Linux refuses, and says, omitting directory."),
("b23","Copy safely","Copy has a danger. If the destination file already exists, c p overwrites it, silently. Add dash i, for interactive, and Linux asks before replacing. It is a small habit that can save your work."),
("b24","Copy patterns","Some patterns. Copy one file to a new name. Copy several files into a folder, the last item is always the destination. Copy a folder with dash r. And before editing a system file, make a dot b a k backup."),
("b25","mv: move a file","M v, moves. M v notes dot t x t, documents slash, moves the file into documents. Unlike copy, the original is gone from its old place. Nothing is duplicated, it simply lives somewhere else now."),
("b25b","mv: rename","On Linux, rename is also m v. M v old dot t x t new dot t x t, renames the file, in the same folder. Moving and renaming are the same action, change the path, or change the name, or both."),
("b26","mv for folders","M v works on folders without any extra option. M v projects work, renames the folder. M v work slash tmp slash, moves it. No dash r is needed. And like copy, dash i asks before overwriting."),
("b27","Copy or move?","A simple way to choose. Copy, when you want two versions. Move, when you want the same file in a new place, or a new name. If you are unsure, copy first, and delete the old one later."),
("b28","rm: remove a file","R m, removes a file. R m notes dot t x t. Here is the important part. There is no recycle bin in the terminal. When you remove a file with r m, it is gone. So think before you press enter."),
("b29","rm -i: ask first","Add dash i, and r m asks, before every deletion. Type y for yes, or n for no. Use it while you are learning. Many people also add a short alias for it, in their shell settings."),
("b30","rm -r: remove a folder","To remove a folder with files in it, use r m dash r. It deletes the folder, and everything inside, recursively. R m dash r old projects. Check with l s first, to be sure it is the right folder."),
("b31","rmdir: only empty folders","R m d i r, removes a folder, only when it is empty. If the folder has anything inside, it refuses. That makes it a safe choice, when you only want to clean up empty folders."),
("b32","The dangerous one","The most dangerous command is r m dash r f, on the wrong path. The f means force, no questions asked. R m dash r f, slash, would try to delete the whole system. Never run it, and never copy it from a stranger."),
("b33","Safe deleting habits","Habits for safe deleting. Run l s on the path first. Use dash i when learning. Never use r m dash r f with a path you typed in a hurry. And on important servers, move files to a temporary folder first, then delete later."),
("b34","Wildcards: the star","A wildcard, stands for many names. The star matches anything. L s star dot t x t, lists every text file. R m star dot l o g, removes every log file. The shell expands the star, before the command even runs."),
("b35","Wildcards: ? and []","A question mark matches exactly one character. File question mark dot t x t, matches file1 and file2, but not file10. Square brackets match a set. File one to three in brackets, matches file1, file2, and file3."),
("b36","Wildcard safety","Wildcards are powerful, so be careful with them. Always run l s with the same pattern first, to see which files match. If l s shows the right list, then replace l s with r m. That one habit prevents most accidents."),
("b37","Quotes and spaces","What about names with spaces? Put the name in quotes. M k d i r, quote, my folder, quote, makes one folder called my folder. Without quotes, Linux creates two folders, my, and folder. Avoiding spaces is still the best habit."),
("b38","man: the manual","M a n, shows the manual for a command. Type, m a n l s, and read the options. Use the arrow keys to scroll, slash to search, and q to quit. Almost every command has a manual page."),
("b39","--help and type","Many commands also accept, dash dash help, for a quick summary. L s dash dash help, prints it. Also try, type, or which, plus a command name, to see where the command lives on your system."),
("b40","Terminal speed tricks","Some tricks to move faster. Press tab to complete names. Press the up arrow for the last command. Type history, to see old commands. Press control and c, to stop a running command. And clear, cleans the screen."),
("b41","Mini project: plan","Let's build a mini project. We will create a folder structure for a website, add files, copy a backup, rename a file, and clean up. Only the commands from this video. Follow along on your own computer."),
("b42","Mini project: build","Step one, m k d i r dash p, site slash css, site slash images. Step two, touch site slash index dot h t m l. Step three, echo, hello, greater than, site slash index dot h t m l. Then, tree site, to check the result."),
("b43","Mini project: copy, rename, clean","Step four, c p dash r site site backup. Step five, m v site slash index dot h t m l, site slash home dot h t m l. Step six, r m dash r site backup, to clean up. You just used ten commands, in a few minutes."),
("b44","Common mistakes","Common mistakes. Using a single greater than sign, and overwriting a file. Forgetting dash r, when copying or removing a folder. Running r m with a wildcard, without checking with l s first. And typing spaces in names."),
("b45","Quiz time, part 1","Quiz time. Question one. Which command creates an empty file? Question two. Which command creates nested folders in one go? Pause, and think. The answers come in the next scene."),
("b46","Quiz answers and part 2","Answers. One, touch. Two, m k d i r dash p. Question three. How do you rename a file? With m v. And question four. Which option lets c p copy a folder? Dash r, recursive."),
("b47","Recap: essential commands","Let's recap, slowly. L s lists. M k d i r makes folders. Touch makes files. C p copies, m v moves and renames, r m removes, with care. Wildcards match many files. And m a n, always helps."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next in the Linux series, text tools and pipes, grep, and redirection. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, Essential Linux Commands for Beginners, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Linux commands","These Linux commands, will cover ninety percent of your daily work."),
("r1b","ls","L s lists files. Add dash l for details, and dash a for hidden files."),
("r1c","mkdir and touch","M k d i r makes a folder. Touch makes an empty file. Add dash p, for nested folders."),
("r1d","cp and mv","C p copies. M v moves, and also renames. Use dash r to copy a folder."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","rm warning","Warning. There is no recycle bin in the Linux terminal."),
("r2b","rm","R m deletes a file forever. Add dash i, and Linux asks before every delete."),
("r2c","rm -r","R m dash r, deletes a folder and everything inside. Check with l s first."),
("r2d","Never run","Never run r m dash r f on the root. It can wipe the whole system."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Wildcards","Wildcards, let you match many files with one command."),
("r3b","The star","Star dot t x t, matches every text file. L s star dot l o g, lists all logs."),
("r3c","Question mark","A question mark matches exactly one character. File question mark, matches file1, file2."),
("r3d","Safety trick","Run l s first, with the same pattern. If the list is right, swap in r m."),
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
