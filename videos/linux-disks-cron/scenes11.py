from neon11 import *
import neon11
def T(*a,**k): return lambda c,t,u: term(c,t,u,*a,**k)
def F11(name,lines,fs=26,col=GR):
    return lambda c,t,u: term(c,t,u,[("out","\n".join(lines),col)],fs=fs,title=name,a0=0.1)
def pairs2(c,u):
    rows=[("addresses + routes","ip"),("reachability","ping"),("DNS","dig"),("ports","ss"),("the application","curl")]
    for i,(a,b) in enumerate(rows):
        p=back(P(u,0.05+i*0.15,0.2+i*0.15)); y=110+i*92
        if p<=0.05: continue
        col=[CY,GR,YE,MG,PU][i]; c.rect((120,y,1160,y+74),14,PANEL,col+(200,),2)
        if p>0.85: c.text(160,y+37,a,F("inter",28),TX,'lm'); c.text(1120,y+37,b,F("mono",32),col,'rm')
def b01(c,t,u):
    hero(c,t,u,"df · tar · cron",None,CY,110,190); c.text(640,330,typed("space, backups and schedules",P(u,0.25,0.5)),F("inter",38),TX)
    pillrow(c,u,["disk","mount","tar","cron"],440,0.5,0.1,70,16,28)
def b02(c,t,u):
    c.text(640,92,"The Linux series",F("inter",38),CY)
    L=["02  Essential commands","03  Text tools + pipes","04  Users + permissions","05  Processes + services","06  Packages + apt","07  Editors + env vars","08  Bash scripting","09  SSH + remote servers","10  Networking commands","11  Disks, archives, cron"]
    for i,s in enumerate(L):
        col=GR if i==9 else DIM; k=i//5; r=i%5; p=back(P(u,0.05+i*0.07,0.18+i*0.07))
        if p<=0.05: continue
        x0=60+k*590; y=140+r*92; ww=550*p
        c.rect((x0,y,x0+ww,y+72),12,PANEL,(col+(200,)),2)
        if p>0.85: c.text(x0+24,y+36,s,F("inter",25),TX,'lm')
def b03(c,t,u): bul(c,u,["1  df and du: disk space","2  disks and mounts","3  tar and zip archives","4  simple backups","5  cron: scheduled jobs"],title="What we will cover",step=0.15)
b04=T([("cmd","df -h"),("out","Filesystem  Size  Used Avail Use% Mounted on\n/dev/sda1    50G   46G  4.0G  92% /\n/dev/sdb1   200G   40G  160G  20% /data",CY),("out","above 90%? act now   (illustrative)",YE)],fs=21)
b05=T([("cmd","du -sh /var/log"),("out","1.2G   /var/log",CY),("cmd","du -h -d 1 /var | sort -rh | head"),("out","8.0G /var\n6.5G /var/lib\n1.2G /var/log",GR)],fs=22)
def b06(c,t,u): bul(c,u,["sudo du -h -d 1 /var | sort -rh","find the biggest folder","go inside, repeat","logs, caches, old backups"],title="Find the space hog",size=26,step=0.2,mark="tick")
b07=T([("cmd","sudo find /var -type f -size +100M"),("out","/var/log/app.log\n/var/backups/old.tar.gz",CY),("out","check before you delete!",YE)],fs=22)
b08=T([("cmd","df -i"),("out","Filesystem  Inodes IUsed  IFree IUse% Mounted on\n/dev/sda1   3.2M   3.2M   0    100% /",RD),("out","free GBs, but no free inodes",YE),("out","(illustrative output)",DIM)],fs=21)
b09=T([("cmd","lsblk"),("out","NAME   SIZE TYPE MOUNTPOINT\nsda     50G disk\n└─sda1  50G part /\nsdb    200G disk\n└─sdb1 200G part",CY),("out","blank mountpoint = not mounted",YE)],fs=21)
def b10(c,t,u): cards(c,u,[("sda","first SATA/SCSI\ndisk",CY),("nvme0n1","fast SSD",GR),("blkid","type + UUID",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=26,gap=30)
def b11(c,t,u): cards(c,u,[("ext4","Linux default",GR),("xfs","popular on\nservers",CY),("ntfs / fat","Windows / USB",YE)],3,y0=150,y1=420,step=0.2,tsize=40,ssize=26,gap=30)
b12=T([("cmd","sudo mount /dev/sdb1 /mnt/data"),("cmd","ls /mnt/data"),("out","files on the partition appear here",CY),("cmd","sudo umount /mnt/data"),("out","no drive letters: disks mount on folders",YE)],fs=22)
def b13(c,t,u): bul(c,u,["mkfs ERASES the partition","no undo","check lsblk twice","practise on a spare disk or VM"],title="Careful with mkfs",size=29,step=0.2,mark="tick")
b14=F11("/etc/fstab",["# device          mount   type  options  dump pass","UUID=1a2b-3c4d    /data   ext4  defaults 0    2","","# use UUID, not /dev/sdb1"],fs=22,col=CY)
b15=T([("cmd","sudo mount -a"),("out","(no output = fstab is fine)",GR),("out","an error? fix it BEFORE you reboot",RD),("out","a bad fstab can stop boot",YE)],fs=24)
def b16(c,t,u): cards(c,u,[("many files","one file",CY),("copy","email, back up",GR),("compress","smaller size",YE)],3,y0=150,y1=420,step=0.2,tsize=36,ssize=26,gap=30)
b17=T([("cmd","tar -cvf backup.tar project"),("out","project/\nproject/notes.txt",CY),("out","c = create   v = verbose   f = file name",YE)],fs=24)
b18=T([("cmd","tar -czvf backup.tar.gz project"),("out","z = gzip   (j = bzip2,  J = xz)",YE),("cmd","ls -lh backup.tar*"),("out","backup.tar.gz   much smaller   (illustrative)",CY)],fs=22)
b19=T([("cmd","tar -tzf backup.tar.gz"),("out","project/notes.txt",CY),("cmd","tar -xzf backup.tar.gz"),("cmd","tar -xzf backup.tar.gz -C /tmp"),("out","t = list    x = extract    -C = target folder",YE)],fs=22)
def b20(c,t,u): bul(c,u,["list before you extract","use relative paths","--exclude='*.log'","extract into a safe folder first"],title="tar tips",size=28,step=0.2,mark="tick")
b21=T([("cmd","zip -r archive.zip folder"),("cmd","unzip -l archive.zip"),("cmd","unzip archive.zip"),("out","good for sharing with Windows users",YE)],fs=24)
b22=T([("cmd","gzip app.log"),("out","app.log  →  app.log.gz",CY),("cmd","zcat app.log.gz | tail"),("cmd","zgrep error app.log.gz"),("out","search without extracting",GR)],fs=24)
b23=T([("cmd","rsync -a /home/stacks/project/ /backup/project/"),("out","only changes are copied",CY),("cmd","rsync -a --delete src/ dst/"),("out","--delete = exact mirror, removes files!",RD)],fs=21)
b24=F11("backup.sh",["#!/bin/bash","STAMP=$(date +%Y-%m-%d)","tar -czf /backup/project-$STAMP.tar.gz \\","    /home/stacks/project","echo \"done $STAMP\""],fs=24,col=GR)
def b25(c,t,u): cards(c,u,[("3","copies of data",CY),("2","kinds of storage",GR),("1","copy elsewhere",YE)],3,y0=150,y1=420,step=0.2,tsize=90,ssize=28,gap=30)
def b26(c,t,u): cards(c,u,[("every minute","",CY),("every night","",GR),("every Monday","",YE),("@reboot","",MG)],4,y0=190,y1=400,step=0.15,tsize=30,ssize=0,gap=18)
b27=T([("cmd","crontab -e"),("out","(opens your job list in an editor)",CY),("cmd","crontab -l"),("out","0 2 * * * /home/stacks/backup.sh",GR),("out","crontab -r deletes ALL jobs, no questions",RD)],fs=22)
def b28(c,t,u): cards(c,u,[("minute","0-59",CY),("hour","0-23",GR),("day of month","1-31",YE),("month","1-12",MG),("day of week","0-7",PU)],5,y0=150,y1=420,step=0.12,tsize=26,ssize=28,gap=14)
b29=T([("out","0 2 * * *        every day at 02:00",CY),("out","*/5 * * * *      every 5 minutes",GR),("out","30 8 * * 1      Mondays at 08:30",YE),("out","0 0 1 * *        1st of each month",MG)],fs=24)
def b30(c,t,u): cards(c,u,[(",","list: 1,3,5",CY),("-","range: 1-5",GR),("/","step: */10",YE),("@reboot","once at boot",MG)],4,y0=150,y1=420,step=0.15,tsize=46,ssize=26,gap=18)
def b31(c,t,u): pairs(c,u,[("python3 script.py","/usr/bin/python3 ~/script.py"),("works in terminal, fails in cron","tiny PATH: use full paths")])
b32=T([("cmd","crontab -e"),("out","0 2 * * * /home/stacks/backup.sh >> /home/stacks/backup.log 2>&1",CY),("out",">>  append\n2>&1  errors go to the same log",YE)],fs=20)
b33=T([("cmd","chmod +x /home/stacks/backup.sh"),("cmd","cd /tmp && /home/stacks/backup.sh"),("out","done 2026-12-13",GR),("out","works by hand? then schedule it",YE)],fs=23)
def b34(c,t,u): cards(c,u,[("cron.daily","/etc/cron.daily/",CY),("cron.weekly","/etc/cron.weekly/",GR),("cron.monthly","/etc/cron.monthly/",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=25,gap=30)
b35=T([("cmd","grep CRON /var/log/syslog | tail -3"),("out","CRON[812]: (stacks) CMD (/home/stacks/backup.sh)",CY),("cmd","journalctl -u cron --since today"),("out","(illustrative output)",DIM)],fs=20)
def b36(c,t,u): cards(c,u,[("cron","simple, everywhere",CY),("at","run once later",GR),("systemd timer","modern, logged",YE)],3,y0=150,y1=420,step=0.2,tsize=34,ssize=26,gap=30)
b37=F11("/etc/logrotate.d/app",["/var/log/app/*.log {","    daily","    rotate 7","    compress","    missingok","}"],fs=24,col=CY)
b38=T([("cmd","df -h"),("out","/dev/sda1  50G  50G  0  100% /",RD),("cmd","sudo du -h -d 1 /var | sort -rh | head -3"),("out","logs are huge: clean safely, set up logrotate",YE)],fs=22)
def b39(c,t,u): bul(c,u,["write backup.sh (dated tar.gz)","test it by hand","0 2 * * * /path/backup.sh >> log 2>&1","check the archive next morning"],title="Nightly backup",size=26,step=0.2,mark="tick")
def b40(c,t,u): bul(c,u,["syntax right?","script executable?","full paths used?","cron service running?","what does the log say?"],title="Cron did not run?",size=28,step=0.16,mark="tick")
b41=T([("cmd","tar -tzf project-2026-12-12.tar.gz | grep notes"),("out","project/notes.txt",CY),("cmd","tar -xzf project-2026-12-12.tar.gz -C /tmp project/notes.txt"),("out","compare, then copy it back",GR)],fs=19)
b42=T([("cmd","find /backup -name '*.tar.gz' -mtime +30"),("out","(check this list first)",YE),("cmd","find /backup -name '*.tar.gz' -mtime +30 -delete"),("out","older than 30 days: removed",GR)],fs=20)
b43=T([("out","df -h        free space\ndu -sh       folder size\nlsblk        disks",CY),("out","mount / umount\ntar czvf  create\ntar xzf   extract",GR),("out","crontab -e   schedule\ntest first, then schedule",YE)],fs=24)
b44=T([("cmd","df -h"),("cmd","du -sh ~"),("cmd","tar -czvf backup.tar.gz notes"),("cmd","tar -tzf backup.tar.gz"),("out","notes/todo.txt   (illustrative output)",CY)],fs=24)
b45=T([("cmd","crontab -e"),("out","* * * * * date >> /tmp/cron-test.log",CY),("cmd","cat /tmp/cron-test.log"),("out","Sun Dec 13 14:30:01\nSun Dec 13 14:31:01",GR),("out","remove the line after testing",YE)],fs=21)
def b46(c,t,u): pairs(c,u,[("mkfs on the wrong disk","check lsblk twice"),("device name in fstab","use the UUID"),("rsync --delete unchecked","preview first")])
def b47(c,t,u):
    c.text(640,100,"Quick quiz: pause and answer!",F("inter",44),CY)
    for i,s in enumerate(["1. Which command shows free disk space?","2. Which tar letter extracts an archive?","3. How many time fields in a cron line?"]):
        p=back(P(u,0.1+i*0.22,0.28+i*0.22))
        if p>0.05: col=[YE,GR,MG][i]; c.glowrect((100,180+i*120,1180,270+i*120),16,col,10,0.3); c.rect((100,180+i*120,1180,270+i*120),16,PANEL,col,2); (c.text(640,225+i*120,s,F("inter",28),TX) if p>0.85 else None)
    if u>0.85: c.text(640,570,"answers in the next scene",F("interm",26),DIM)
def b48(c,t,u):
    for i,s in enumerate(["1.  df -h","2.  x   (tar -xzf)","3.  five"]):
        p=back(P(u,0.03+i*0.1,0.13+i*0.1)); y=80+i*85
        if p>0.05: col=[YE,GR,MG][i]; c.rect((250,y,1030,y+66),14,PANEL,col,2); check(c,285,y+33,col,0.8,4); (c.text(330,y+33,s,F("mono",26),TX,'lm') if p>0.85 else None)
    pp=back(P(u,0.35,0.5))
    if pp>0.05: c.glowrect((640-100*pp,350,640+100*pp,430),18,RD,10,0.5); c.rect((640-100*pp,350,640+100*pp,430),18,RD); c.poly([(615,368),(615,412),(660,390)],(255,255,255))
    c.glow(640,490,"Subscribe to Simple Stacks",F("inter",50*back(P(u,0.5,0.65))),CY,blur=10)
    if u>0.75: c.text(640,570,"next: Docker basics",F("inter",34),YE)
IDS=[f"b{i:02d}" for i in range(1,49)]
neon11.SC={k:globals()[k] for k in IDS}
def frame(sid,t,u):
    c=C(neon11.BASE); neon11.SC[sid](c,t,u); chrome(c,sid); return c.out()
