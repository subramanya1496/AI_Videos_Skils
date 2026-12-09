
S=[
("b01","Text tools, pipes and grep","Linux is built around text. Logs, settings, and command output, are all text. In this video, you will learn the tools to search it, sort it, count it, and connect commands together with pipes. Slowly, step by step."),
("b02","Linux series, video 3","This is video three of the Linux series on Simple Stacks. You should know the basic commands from video two. These tools are what turn a beginner into someone who can really work with a server."),
("b03","What we will cover","Our plan. First, counting and sorting text. Then grep, for searching. Then find, for locating files. Then streams, redirection, and pipes. Finally, a few power tools, and a real log analysis demo, and a quiz."),
("b04","Quick recap","A quick recap. Cat prints a file. Echo with a greater than sign, writes to a file. Double greater than, appends. Head and tail show the start and the end. We will build on these now."),
("b05","Our practice file","For practice, imagine a file called, fruits dot t x t. It has one fruit per line, apple, banana, cherry, banana, apple, apple. Small, but enough to show how every tool works. Follow along with your own file."),
("b06","wc: count things","W c, stands for word count. It prints the number of lines, words, and bytes in a file. W c fruits dot t x t, might show six, six, thirty nine. A fast way to measure a file."),
("b07","wc -l: count lines","The most useful option is dash l, which counts only lines. W c dash l, on a log file, tells you how many events it has. Remember it, because we will use it with pipes, very soon."),
("b08","sort: put lines in order","Sort, puts lines in alphabetical order. Sort fruits dot t x t, prints apple, apple, apple, banana, banana, cherry. The original file is not changed. Sort only shows you a sorted version, on the screen."),
("b09","sort options: -r and -n","Add dash r, to reverse the order. Add dash n, to sort numbers by value. Without dash n, ten comes before two, because text sorting compares character by character. For numbers, always use dash n."),
("b10","uniq: remove repeats","Uniq, removes repeated lines, but only when they are next to each other. That is why you sort first. Sort, then uniq, gives apple, banana, cherry. Add dash c, and uniq also counts each one."),
("b11","cut: pick columns","Cut, selects columns. Say a line looks like, alice, comma, admin. Cut dash d comma dash f one, prints alice. Dash d sets the delimiter, and dash f chooses the field number. Great for csv, and for slash e t c slash passwd."),
("b12","tr: swap characters","T r, translates characters. Echo hello, pipe, t r, a dash z, A dash Z, prints HELLO. It changes lowercase to uppercase. T r can also delete characters, with dash d, which is useful for cleaning text."),
("b13","grep: search text","Now the star of this video, grep. Grep searches for a pattern, and prints only the lines that match. Grep error, app dot log, shows every line containing the word error. It is the most used text tool in Linux."),
("b14","grep -i: ignore case","Grep is case sensitive. Error with a capital E, and error in lowercase, are different. Add dash i, to ignore case, and match both. Grep dash i error app dot log, finds all the variations."),
("b15","grep -n: line numbers","Add dash n, and grep shows the line number of each match. Line forty two, line ninety. That helps you jump straight to the place in the file, in an editor, or when you read the context."),
("b16","grep -v: invert","Dash v, inverts the match. It shows the lines that do not contain the pattern. Grep dash v debug app dot log, hides all debug lines, and keeps the rest. Perfect for removing noise."),
("b17","grep -c: count matches","Dash c, counts matching lines, instead of printing them. Grep dash c error app dot log, might print one hundred twenty. A quick health check, how many errors do we have?"),
("b18","grep -r: search folders","Dash r, searches inside a folder, and all its subfolders. Grep dash r, timeout, slash e t c, finds every config file that mentions timeout. It prints the file name, with each match."),
("b19","Patterns: ^ and $","Grep patterns can be smarter. A caret, matches the start of a line. A dollar sign, matches the end. Grep caret error, finds lines starting with error. Grep dot t x t dollar, finds lines ending in dot t x t."),
("b20","grep -A and -B: context","Sometimes you need the lines around a match. Dash A three, shows three lines After. Dash B three, shows three lines Before. In a log, the lines before an error, often explain why it happened."),
("b21","find: locate files","Grep searches inside files. Find, searches for files themselves. Find dot, dash name, quote, star dot log, quote, lists every log file below the current folder. Always quote the pattern, so the shell does not expand it."),
("b22","find options","Find has useful filters. Dash type f, means files only. Dash type d, means directories. Dash size plus one M, means bigger than one megabyte. Dash mtime minus one, means changed in the last day."),
("b23","Three streams","Every command has three streams. Standard input, stdin, is what it reads. Standard output, stdout, is what it prints. Standard error, stderr, is where it prints errors. By default, output and errors both go to your screen."),
("b24","Redirect output: > and >>","A redirect, sends a stream somewhere else. A greater than sign, sends output into a file, replacing it. Double greater than, appends. L s greater than, files dot t x t, saves the listing, instead of showing it."),
("b25","Redirect errors: 2>","Errors are stream number two. Two, greater than, errors dot t x t, saves only the errors. Two, greater than, ampersand one, sends errors to the same place as output. Now you can capture everything in one file."),
("b26","/dev/null: the black hole","Slash dev slash null, is a black hole. Anything you send there disappears. Command, two greater than, slash dev slash null, hides the errors. Useful when a command is noisy, and you only care about the real output."),
("b27","What is a pipe?","Now, the pipe. A vertical bar, connects two commands. The output of the first, becomes the input of the second. It is like a conveyor belt, where each tool does one small job, and passes the result along."),
("b28","First pipe: ls | wc -l","Let's try. L s, pipe, w c dash l. L s lists the files, and w c counts the lines. The result is the number of files in the folder. Two small tools, together, answer a new question."),
("b29","Pipe with grep","Cat app dot log, pipe, grep error, pipe, w c dash l. Read it left to right. Show the log, keep error lines, count them. You can add as many steps as you like, as long as each one reads and writes text."),
("b30","The top counts pattern","A classic pattern. Sort, pipe, uniq dash c, pipe, sort dash n r. First sort, so repeats are together. Uniq dash c counts them. Then sort again, biggest first. This shows the most common lines, in any file."),
("b31","Pipes with head and tail","Add head to see only the top results. Sort, uniq dash c, sort dash n r, pipe, head dash n five, shows the top five. And history, pipe, tail dash n twenty, shows your last twenty commands."),
("b32","tail -f: watch a log live","Tail dash f, follows a file. New lines appear on your screen, as they are written. Tail dash f, slash var slash log slash syslog, is how admins watch a server live. Press control and c, to stop."),
("b33","tee: save and show","Tee, is like a T junction. It writes the input to a file, and also passes it on. Command, pipe, tee, out dot t x t, saves a copy, while you still see the output. Add dash a, to append."),
("b34","xargs: turn lines into arguments","Some commands do not read from a pipe. Xargs, takes lines from the pipe, and passes them as arguments. Find dot dash name, quote star dot t m p, quote, pipe, xargs r m, deletes every temporary file found."),
("b35","Real example: a web log","Let's apply everything. Imagine an access log. Each line has the visitor address, the time, the page, and a status code. We will answer questions about it, using only the tools from this video."),
("b36","Count errors","Question one. How many requests failed? Grep, quote, space five zero zero space, quote, access dot log, pipe, w c dash l. Now you know how many requests ended in a server error, in one line."),
("b37","Top visitors","Question two. Who visits most? Cut dash d, space, dash f one, access dot log, pipe, sort, pipe, uniq dash c, pipe, sort dash n r, pipe, head dash n three. The three busiest addresses, with counts."),
("b38","Most requested pages","Question three. Which pages are popular? Cut the page column with c u t, then sort, uniq dash c, sort dash n r, head. The same pattern, a different column. Once you learn the pattern, you reuse it everywhere."),
("b39","sed: find and replace","Sed, edits text as it flows by. S slash old slash new slash, replaces the first match on each line. Add a g at the end, to replace all of them. Sed s slash cat slash dog slash g, changes every cat to dog."),
("b40","awk: print columns","Awk, splits each line into columns, and lets you print them. Awk, quote, curly brace, print dollar two, curly brace, quote, prints the second column. It is more flexible than cut, because it handles any amount of spaces."),
("b41","Choosing the right tool","How to choose. Grep, to filter lines. Cut or awk, to pick columns. Sort and uniq, to order and count. Sed, to replace. W c, to measure. Find, to locate files. And pipes, to connect them all."),
("b42","Demo: build a pipeline, part 1","Let's build one step by step. Start with, cat fruits dot t x t. Add, pipe, sort. Now equal items are together. Add, pipe, uniq dash c. You see each fruit with its count. Each step is easy to test."),
("b43","Demo: build a pipeline, part 2","Finish it. Add, pipe, sort dash n r. The most common fruit is first. Add, pipe, head dash n one. The answer is apple, three. This output is illustrative, and yours will vary. Build slowly, and test each step."),
("b44","Common mistakes","Common mistakes. Using uniq without sorting first. Forgetting dash n, when sorting numbers. Forgetting quotes around patterns with spaces or stars. Using a single greater than sign, and overwriting your file."),
("b45","Quiz time, part 1","Quiz time. Question one. Which command counts the lines in a file? Question two. Which option makes grep ignore the case? Pause, and think. The answers come in the next scene."),
("b46","Quiz answers and part 2","Answers. One, w c dash l. Two, grep dash i. Question three. Which symbol connects two commands? The pipe. And question four. Which stream carries errors? Standard error, stream number two."),
("b47","Recap: text tools and pipes","Let's recap, slowly. W c counts. Sort and uniq order and count. Cut and awk pick columns. Grep searches. Find locates files. Redirects save output. And pipes connect small tools, into powerful one liners."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next in the Linux series, users, permissions, and s u d o. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, Text Tools, Pipes and grep for Beginners, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","grep","Need to search inside a file? Use grep."),
("r1b","grep basics","Grep error app dot log, shows only the lines with the word error."),
("r1c","Useful options","Dash i ignores case. Dash n shows line numbers. Dash v hides matches."),
("r1d","grep -r","Dash r searches a whole folder, and every file inside it."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","The pipe","The pipe is the most powerful symbol in Linux."),
("r2b","What it does","A vertical bar sends the output of one command, into the next command."),
("r2c","Example","L s, pipe, w c dash l, counts the files in a folder."),
("r2d","Chain tools","Chain as many as you like. Each tool does one small job."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","Top counts trick","Want the most common lines in any file? Use this one liner."),
("r3b","Step one","Sort the file, so equal lines sit together."),
("r3c","Steps two and three","Uniq dash c counts them. Sort dash n r puts the biggest first."),
("r3d","Add head","Add head dash n five, and you get the top five. Works on any log."),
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
