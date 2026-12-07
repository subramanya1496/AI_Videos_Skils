
S=[
("b01","NAT and firewalls, made easy","Your home has many devices, phones, laptops, and a television. But your internet provider gives you only one public I P address. How do they all share it? And what keeps the bad traffic out? Today, N A T, and firewalls."),
("b02","Part of the Simple Stacks networking series","This is video eleven on Simple Stacks. We already know I P addresses, ports, subnetting, and D H C P. Now we see how a private network shares one public address, and how it stays protected."),
("b03","What we will cover","Here is our plan. First, why we need N A T. Then how it works, with the N A T table. Then port forwarding. After that, firewalls, rules, and stateful inspection. And we finish with the cloud, a demo, and a quiz."),
("b04","The address shortage","An I P version four address has thirty two bits, so there are about four billion of them. That sounded like a lot, until billions of phones, laptops, and gadgets arrived. The world ran short of public addresses."),
("b05","Private addresses can't cross the internet","Remember private addresses, like one nine two, one six eight, dot, something? Many homes reuse the same ones. Because of that, the internet will not route them. A private address, alone, cannot travel across the internet."),
("b06","The puzzle","So here is the puzzle. Your laptop has a private address. A web server on the internet cannot reply to it. We need a translator, standing at the edge of our network, helping private devices reach the public internet."),
("b07","What is NAT?","That translator is N A T, which stands for Network Address Translation. It rewrites addresses in packets as they pass through. Your router does this, for every device at home, without you doing anything."),
("b08","The office switchboard","Think of an office with one main phone number, and many desks. When an employee calls out, the outside world only sees the main number. When someone calls back, the receptionist knows which desk to connect. N A T works the same way."),
("b09","Where does NAT happen?","N A T happens on the router, at the edge. On one side, the private network, with addresses like one nine two, one six eight, one, dot something. On the other side, the internet, with one public address, given by your provider."),
("b10","Step 1: Outgoing packet","Let's follow a packet. Your laptop, one nine two, one six eight, one, ten, port fifty thousand, wants to reach a web server. The packet leaves the laptop, and arrives at the router."),
("b11","Step 2: The router rewrites it","The router replaces the private source address, with its own public address, say two oh three, dot, zero, dot, one thirteen, dot, five. It also picks a port, and writes everything in the N A T table."),
("b12","The NAT table","The N A T table is a list. It remembers, private address and port, one nine two, one six eight, one, ten, fifty thousand, matches public address and port, two oh three, zero, one thirteen, five, and port forty thousand."),
("b13","Step 3: The reply comes back","The web server replies to the public address, and port forty thousand. The router receives it, looks in the N A T table, finds the match, and changes the destination back to the laptop. The laptop never notices."),
("b14","Many devices, one address","Now a phone also browses. The router gives it the same public address, but a different port, say forty thousand and one. The ports in the table keep each conversation separate. Many devices, one public address."),
("b15","Types of NAT","There are three types. Static N A T, one private address, always mapped to one public address. Dynamic N A T, private addresses share a pool of public ones. And P A T, many devices share a single public address, using ports."),
("b16","PAT: what your home router does","P A T stands for Port Address Translation, sometimes called N A T overload. It is what almost every home router does. One public address, many private devices, and the port numbers keep the conversations apart."),
("b17","Why unsolicited traffic is dropped","Here is a side effect. If someone on the internet sends a packet to your public address, the router checks the table. No entry means nobody inside asked for it, so it is dropped. That gives some natural protection."),
("b18","Port forwarding","But what if you want to host something, like a game server, or a camera? You set up port forwarding. You tell the router, traffic arriving on port twenty five thousand, send to one nine two, one six eight, one, fifty."),
("b19","Port forwarding example","So a friend connects to your public address, port twenty five thousand. The router sees the rule, and forwards the traffic to your game server inside. Without the rule, the router would simply drop it."),
("b20","Be careful with forwarding","But be careful. Every forwarded port is a door into your network. Only forward what you truly need. Avoid U P n P, which lets devices open doors automatically, and keep forwarded services updated."),
("b21","CGNAT","Some providers go further. They use carrier grade N A T, so many homes share one public address. That saves addresses, but port forwarding and hosting at home may not work, because you do not own a public address."),
("b22","NAT downsides and IPv6","N A T has costs. It breaks the idea that every device can reach every other device directly. It makes some apps harder. I P version six has so many addresses that it removes the need for N A T."),
("b23","Now: firewalls","So N A T shares addresses. But what decides which traffic is allowed in, and out? That is the job of a firewall. A firewall is a security guard, standing at the door of your network."),
("b24","The guard with a guest list","Imagine a guard at a building entrance, holding a guest list. If your name is on it, you enter. If not, you are stopped. A firewall checks traffic against rules, and allows, or blocks it."),
("b25","What a rule looks like","A firewall rule has a few parts. The source address. The destination address. The port. The protocol, like T C P. And an action, allow, or deny. For example, allow T C P, port four four three, from anywhere."),
("b26","Rule order","Firewalls read rules from the top, down. The first rule that matches wins, and the rest are ignored. So order matters. Specific rules go first, and a general rule goes last."),
("b27","Default deny","The safest approach is default deny. Block everything, then allow only what you need. The opposite, allow everything, then block bad things, is risky, because you will always miss something."),
("b28","Stateless firewalls","A stateless firewall looks at each packet alone, with no memory. It would need a rule for traffic going out, and another for the reply coming back. It is simple and fast, but easy to get wrong."),
("b29","Stateful firewalls","A stateful firewall remembers connections. If your laptop starts a connection, the firewall notes it, and automatically allows the reply. Uninvited traffic, that matches no connection, is blocked. Most modern firewalls are stateful."),
("b30","Inbound and outbound","Rules apply in two directions. Inbound is traffic coming in to your network, usually strict. Outbound is traffic going out, usually more relaxed. Strong networks also control outbound, to stop malware phoning home."),
("b31","Network and host firewalls","Firewalls live in two places. A network firewall protects a whole network, at the edge, like your router. A host firewall protects one machine, like Windows Defender Firewall, or U F W on Linux. Using both is called defence in depth."),
("b32","The DMZ and web firewalls","A D M Z is a separate zone, for public servers, like a website, kept apart from the internal network. And a web application firewall, a W A F, understands web traffic, and blocks attacks like S Q L injection."),
("b33","Firewalls in the cloud","In the cloud, firewalls are called security groups. Each server has its own rules. For example, a web server allows port four four three from anywhere, and port twenty two, S S H, only from your own I P address."),
("b34","Cloud example","Imagine a cloud web server. Rule one, allow H T T P S, port four four three, from anywhere. Rule two, allow S S H, port twenty two, from my office address only. Everything else is denied, by default."),
("b35","Best practice: least privilege","Good habits. Start with default deny. Open only the ports you need. Close the ones you do not use. Never open S S H, or database ports, to the whole world. This idea is called least privilege."),
("b36","Best practice: keep watching","Also, keep firewall rules documented, and remove old ones. Turn on logging, so you can see blocked attempts. Keep your router and firewall software updated, because old software has known holes."),
("b37","Firewall myths","A firewall is not magic. It cannot stop a user from clicking a bad link, or from running a malicious file. It controls traffic, but it does not replace updates, strong passwords, and careful habits."),
("b38","NAT versus firewall","So what is the difference? N A T changes addresses, so many devices share one. A firewall decides what is allowed. They often live on the same router, which is why people mix them up. But they are different jobs."),
("b39","Full journey","Let's put it together. Your laptop sends a request. The firewall checks the rules, and allows it. N A T swaps the private address for the public one. The server replies. N A T swaps it back, the stateful firewall allows the reply, and the page loads."),
("b40","Demo: private and public address","Let's try it. On your laptop, type, i p a. You see a private address, one nine two, one six eight, one, ten. Then type, curl i f c o n f i g dot me. It shows your public address. Two different addresses, and N A T connects them. The output is illustrative."),
("b41","Demo: a Linux firewall","Now a Linux firewall. With U F W, type, sudo u f w default deny incoming. Then, sudo u f w allow four four three slash t c p. Then, sudo u f w enable. Now only secure web traffic is allowed in."),
("b42","Demo: checking the rules","Check the result with, sudo u f w status. You see the rules, port four four three allowed, everything else denied. And on a router, the command, conntrack dash L, lists the N A T table, with each tracked connection."),
("b43","Common mistakes","Some common mistakes. Thinking N A T is a firewall. Opening ports to the whole world, for convenience. Leaving the router password as the default. And forgetting that rules are read from the top, so order matters."),
("b44","Quiz time, part 1","Quiz time. Question one. What does N A T do? Pause, and think. Question two. Which type of N A T lets many devices share one public address, using ports? Answers in the next scene."),
("b45","Quiz answers and part 2","Answers. One, it translates private addresses, to public ones. Two, P A T. Question three. What is the safest default for a firewall? Default deny, block everything, then allow what you need."),
("b46","Myths","Some myths. N A T is not a firewall, it only translates. A firewall does not make you invincible. And port forwarding is not unsafe by itself, but every open port needs care, and updates."),
("b47","Recap: NAT and firewalls","Let's recap, slowly. N A T lets many private devices share one public address, using a table, and ports. P A T is what homes use. Port forwarding opens a door in. A firewall allows, or blocks traffic, using rules, with default deny, and stateful checks."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next up, Linux networking commands, the tools to test everything we learned. Do watch the earlier videos on I P addresses, and D H C P. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, N A T and Firewalls Explained, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","What is NAT?","What is N A T, and how do many devices share one public I P address?"),
("r1b","Private to public","Your phone and laptop have private addresses. The router swaps them for its one public address, when traffic leaves."),
("r1c","The NAT table","The router remembers each conversation in a table, using port numbers. So when the reply arrives, it knows which device gets it."),
("r1d","One address, many devices","That is how a whole house shares one public I P address."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","What is a firewall?","What is a firewall, and what does it actually do?"),
("r2b","Rules","A firewall is a guard with a rule list. Each rule says, allow or deny, for an address, a port, and a protocol."),
("r2c","Default deny","The safest setting is default deny. Block everything, and allow only what you need."),
("r2d","Stateful","A stateful firewall remembers connections, so replies to your requests are allowed back in."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","NAT vs firewall","Are N A T and a firewall the same thing?"),
("r3b","NAT translates","No. N A T changes addresses, so many devices can share one."),
("r3c","Firewall decides","A firewall decides which traffic is allowed, or blocked."),
("r3d","Same box, two jobs","Your home router does both, so people mix them up. But they are two different jobs."),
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
