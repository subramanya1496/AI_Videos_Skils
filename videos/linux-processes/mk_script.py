
S=[
("b01","Processes and services","Every program running on Linux is a process. Your web server, your database, even your terminal. In this video, you will learn to see processes, control them, stop them, and manage background services. Slowly, step by step."),
("b02","Linux series, video 5","This is video five of the Linux series on Simple Stacks. You should know basic commands, pipes, and permissions. These skills are what you use, when a server is slow, or an application stops responding."),
("b03","What we will cover","Our plan. First, what a process is. Then p s, and top, to watch them. Then background jobs. Then signals, and the kill command. Then services with system c t l, and logs with journal c t l. Finally, a demo, and a quiz."),
("b04","What is a process?","A program is a file on disk, waiting. A process is that program, running in memory. Open the same program twice, and you get two processes. Each one has its own memory, and its own number."),
("b05","The process ID","Every process gets a number, called the P I D, the process I D. You use the P I D to point at one process, when you want to inspect it, or stop it. Numbers are assigned in order, as processes start."),
("b06","Parents and children","Processes have families. When one process starts another, the first is the parent, and the new one is the child. The very first process, with P I D one, starts everything else. On modern systems, it is called system d."),
("b07","ps: list processes","P s, shows processes. By itself, it shows only the ones in your terminal. That is usually just bash, and p s itself. Useful, but small. To see the whole system, we need some options."),
("b08","ps aux","P s, space, a u x, shows every process, from every user. Columns include the user, the P I D, the percent of C P U and memory, the start time, and the command. This is the command you will use most."),
("b09","Finding one process","The whole list is long, so combine it with grep. P s aux, pipe, grep nginx, shows only the lines about nginx. Another option is, p grep nginx, which prints just the P I Ds. Remember, grep may match itself too."),
("b10","Process states","Each process has a state. R means running. S means sleeping, waiting for something, which is normal. D means waiting for disk, and cannot be interrupted. Z means zombie, finished, but not cleaned up by its parent."),
("b11","top: live view","Top, is a live view. It refreshes every few seconds, and sorts by C P U use. At the top, you see uptime, load, memory, and tasks. Below, the busiest processes. Press q to quit."),
("b12","Reading top","Look at the summary. Load average shows how busy the system is. Percent C P U shows how the processors are used. The memory lines show used, free, and cache. The busy table below, shows who is responsible."),
("b13","Keys inside top","Handy keys inside top. Press M, to sort by memory. Press P, to sort by C P U. Press k, to kill a process, by its P I D. Press one, to see each C P U core. And q, to quit."),
("b14","htop: a friendlier top","Htop, is a friendlier version. It has colours, bars, mouse support, and a tree view. It may need to be installed first, with s u d o, apt install htop. Many admins prefer it, but top is always available."),
("b15","Load average","The load average has three numbers, for the last one, five, and fifteen minutes. As a rough rule, on a machine with four cores, a load of four means fully busy. Much higher, means processes are waiting in line."),
("b16","free: memory","Free dash h, shows memory in human units. Total, used, free, and available. Linux uses spare memory as a cache, so low free memory is normal. Look at the available column, to know what is really left."),
("b17","uptime","Uptime, shows how long the system has been running, how many users are logged in, and the load average. A quick first command, when you log in to a server that someone says is slow."),
("b18","Foreground and background","Normally, a command runs in the foreground, and holds your terminal until it ends. Add an ampersand at the end, and it runs in the background. Sleep one hundred ampersand, starts it, and gives your prompt back, immediately."),
("b19","jobs, fg and bg","Jobs, lists your background jobs. F g, brings one to the foreground. B g, resumes a stopped job in the background. Press control and z, to pause a running program. Press control and c, to stop it completely."),
("b20","nohup: keep running","If you close the terminal, background jobs may stop. Put no hup, in front of the command, and it keeps running. No hup, command, ampersand. Output goes to a file called, no hup dot out. For serious work, use a service instead."),
("b21","What is a signal?","How do you ask a process to stop? You send it a signal. A signal is a small message from the system, or from you. Control and c, sends one signal. The kill command sends others. Programs can react to signals."),
("b22","kill: stop a process","K i l l, followed by a P I D, sends the polite stop signal, called S I G T E R M, number fifteen. The program gets a chance to save work, and close files. Example, kill, four two one seven."),
("b23","kill -9","Sometimes a program ignores the polite request. Then use, kill dash nine, which sends S I G K I L L. The system ends the process at once, with no cleanup. Use it only when the polite signal fails, because it can leave messy files."),
("b24","pkill and killall","If you do not know the P I D, use the name. P kill, nginx, or, kill all, nginx, sends the signal to every process with that name. Be careful, because the name may match more than you expect."),
("b25","Other signals","A few more signals. S I G H U P, number one, often asks a service to reload its settings. S I G S T O P pauses a process, and S I G C O N T continues it. Type, kill dash l, to list all of them."),
("b26","Zombie and stuck processes","A zombie has already finished, and only waits for its parent to collect it. You cannot kill a zombie. Instead, fix or restart the parent. A process stuck in the D state, waiting for disk, usually needs the disk problem solved."),
("b27","nice and priority","Not every process is equally important. Nice, sets a priority from minus twenty, the highest, to nineteen, the lowest. Nice dash n ten, command, runs it politely. Re nice changes a running one. Only root can raise priority."),
("b28","Finding what uses a port","A common question. What is using port eighty? Run, s u d o, s s, dash t l n p. It lists listening ports, and the process using each. We will study s s in the networking commands video."),
("b29","What is a service?","A service, also called a daemon, is a process that runs in the background, from boot, with no terminal. Web servers, databases, and S S H are all services. They must start automatically, and restart if they crash."),
("b30","systemd and systemctl","Modern Linux uses system d, to manage services. The tool you use is, system c t l. With it, you can start, stop, restart, and check any service. These commands usually need s u d o."),
("b31","systemctl status","System c t l status, nginx, shows if the service is active, its P I D, how long it has been running, and the last few log lines. Green and active, means running. Red, and failed, means something is wrong."),
("b32","start, stop, restart","S u d o, system c t l, start nginx. Stop nginx. Restart nginx. Restart stops and starts it, causing a short break. Reload asks the service to re read its settings, without stopping, which is gentler, when it is supported."),
("b33","enable and disable","Starting a service, does not make it start at boot. Enable does that. S u d o, system c t l, enable nginx. Disable removes it from boot. And enable dash dash now, enables and starts, in one command."),
("b34","Listing services","System c t l, list dash units, dash dash type service, lists services. Add, dash dash state failed, to see only broken ones. Type, system c t l, is dash active, nginx, for a quick yes or no, useful in scripts."),
("b35","journalctl: service logs","System d keeps logs in a journal. Journal c t l, dash u, nginx, shows the logs of one service. Add dash n fifty, for the last fifty lines. Add dash f, to follow live, like tail dash f."),
("b36","journalctl filters","More filters. Dash dash since, quote, one hour ago, quote, shows recent logs. Dash p err, shows only errors. Dash b, shows logs since the last boot. Combine them, to find the cause of a crash, quickly."),
("b37","A simple service file","Services are defined by unit files, in slash e t c slash system d slash system. A small one has three parts. Unit, with a description. Service, with the command to run, and a restart rule. And Install, which says when to start it."),
("b38","Restart policy","One very useful setting is, restart equals on dash failure. If your program crashes, system d starts it again. After you add or change a unit file, run, system c t l, daemon dash reload, so system d reads it."),
("b39","Scenario: website is down","A real scenario. Your website is down. Step one, system c t l status nginx. It says failed. Step two, journal c t l dash u nginx dash n twenty. The log says, port eighty already in use. Now you know why."),
("b40","Scenario: fix it","Step three, find who uses port eighty, with s s. An old process holds it. Step four, stop that process, with kill. Step five, restart nginx, then check the status again. Active, and running. Problem solved, in five calm steps."),
("b41","Scenario: server is slow","Another one. The server is slow. Run uptime, to see the load. Run top, and press P. One process uses ninety percent of C P U. Check what it is, with p s. Decide, restart it, or fix the application. Measure first, then act."),
("b42","Demo: look at processes","Demo time. Type, p s aux, pipe, head. Then type, top, and press q. Then, sleep two hundred, ampersand, and type, jobs. You see the job running. This output is illustrative, and yours will differ."),
("b43","Demo: stop and manage","Next, type, p grep sleep, to find the P I D. Then, kill, and that number. Type, jobs again, and it shows terminated. Then, system c t l status, s s h. Press q, to leave the status view."),
("b44","Common mistakes","Common mistakes. Using kill dash nine first, instead of the polite signal. Killing a process by name, and hitting more than you wanted. Forgetting enable, so the service is gone after reboot. And forgetting daemon reload, after editing a unit file."),
("b45","Quiz time, part 1","Quiz time. Question one. Which command shows all processes? Question two. Which signal number is the polite stop, S I G T E R M? Pause, and think. The answers come in the next scene."),
("b46","Quiz answers and part 2","Answers. One, p s aux. Two, fifteen. Question three. Which command makes a service start at boot? System c t l enable. And question four. Which command shows a service's logs? Journal c t l dash u."),
("b47","Recap: processes and services","Let's recap, slowly. A process is a running program, with a P I D. P s and top show them. Kill sends signals, polite first, dash nine last. Services run in the background, managed by system c t l. And journal c t l shows their logs."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next in the Linux series, package management, installing software with apt. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, Linux Processes and Services for Beginners, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","Linux processes","How do you see what is running on a Linux server?"),
("r1b","ps aux","P s aux lists every process, with its owner, P I D, C P U, and memory."),
("r1c","top","Top shows a live view. Press P to sort by C P U, and M to sort by memory."),
("r1d","Find one","Pipe p s into grep, to find one process by name."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","kill","How do you stop a stuck process in Linux?"),
("r2b","Polite first","Kill, then the P I D, sends signal fifteen. The program can clean up and exit."),
("r2c","Force","Kill dash nine ends it at once, with no cleanup. Use it as a last resort."),
("r2d","By name","P kill and killall use the name. Check twice, so you do not hit extra processes."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","systemctl","Linux services run with system c t l."),
("r3b","Control","System c t l status, start, stop, and restart control any service."),
("r3c","Boot","Enable makes it start at boot. Disable removes it."),
("r3d","Logs","Journal c t l dash u, then the service name, shows its logs. Add dash f to follow live."),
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
