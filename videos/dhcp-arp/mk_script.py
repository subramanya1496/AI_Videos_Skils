
S=[
("b01","DHCP and ARP, made easy","When you join your home Wi-Fi, your phone just works. But who gave it an I P address? And how does it find the right device to talk to? Today you will understand D H C P, and A R P, slowly, step by step."),
("b02","Part of the Simple Stacks networking series","This is video ten on Simple Stacks. We already know I P addresses, ports, the O S I model, H T T P S, A P Is, and subnetting. Now we see how devices get their addresses, and find each other."),
("b03","What we will cover","Here is our plan. First, the problem, a new device on a network. Then D H C P, and its four steps. Then leases, and fixing problems. After that, A R P, how it works, and how it can be attacked. We finish with a demo, and a quiz."),
("b04","A new device joins","Imagine you bring a new laptop home, and connect to Wi-Fi. At that moment, the laptop knows nothing. It has no I P address, and does not know who the router is. Yet, a second later, the internet works. How?"),
("b05","What a device needs","To use a network, a device needs four things. An I P address. A subnet mask. A default gateway, which is the router. And a D N S server, to turn names into addresses. Someone has to provide all four."),
("b06","The manual way","You could type these four values by hand on every device. That is called a static configuration. For one laptop, fine. But for a hundred phones, and laptops, and tablets, it is slow, boring, and easy to get wrong."),
("b07","What is DHCP?","The answer is D H C P, which stands for Dynamic Host Configuration Protocol. It is a service that gives network settings to devices automatically. A device asks, D H C P answers, and nobody types anything."),
("b08","The hotel front desk","Think of a hotel front desk. A guest arrives and asks for a room. The receptionist picks a free room, hands over a key, and writes down when the stay ends. D H C P does the same, but with I P addresses."),
("b09","Where is the DHCP server?","Where does the D H C P server live? At home, it is inside your router. In a company, it can be a separate server. It holds a pool of addresses, called a scope, for example one nine two, one six eight, one, hundred to two hundred."),
("b10","The four steps: DORA","D H C P works in four steps. The first letters spell, D O R A. Discover. Offer. Request. Acknowledge. Think of Dora the explorer, a good way to remember. Let's walk through each step, slowly."),
("b11","Step 1: Discover","First, Discover. The new device has no address, so it shouts to everyone on the network, is there a D H C P server here? It sends a broadcast, from address zero dot zero dot zero dot zero, to two fifty five dot two fifty five dot two fifty five dot two fifty five."),
("b12","Step 2: Offer","Second, Offer. The D H C P server hears the shout, and replies with an offer. It says, you can use one nine two, one six eight, one, one hundred two, for the next twenty four hours. It also lists the mask, gateway, and D N S."),
("b13","Step 3: Request","Third, Request. The device says, yes please, I would like that address. It sends this as a broadcast again, so if there are other D H C P servers, they know their offers were not chosen."),
("b14","Step 4: Acknowledge","Fourth, Acknowledge. The server confirms, it is yours. It records the lease, and the device can finally configure itself, and start using the network. The whole conversation takes just a fraction of a second."),
("b15","What is inside the offer?","The offer carries a full package. The I P address, the subnet mask, the default gateway, the D N S servers, and the lease time. D H C P uses U D P, port sixty seven on the server, and port sixty eight on the client."),
("b16","Leases","An address is not given forever. It is leased, like renting a room. The lease time may be eight hours, or a day, or a week. When time runs out, the address goes back into the pool, for someone else to use."),
("b17","Renewing a lease","Devices do not wait for the last minute. At half of the lease time, the device asks the server to renew. If the server says yes, the clock resets. That is why your phone keeps the same address for days."),
("b18","Static, dynamic and reserved","Most devices use dynamic addresses, which can change. But printers, servers, and cameras should keep one address. You can set a static address on the device. Or better, make a D H C P reservation, which always gives the same address to the same device."),
("b19","Releasing and renewing","When you leave a network, a device can release its address, so it returns to the pool. On Windows, the commands are I P config slash release, and slash renew. On Linux, you can restart the network service, or use dhclient."),
("b20","The 169.254 address","Sometimes a device shows an address starting with one sixty nine, dot two fifty four. That means the device asked for an address, but nobody answered. It gave itself a fallback address. It is a sign that D H C P is not working."),
("b21","Common DHCP problems","Two other problems. The pool can run out of addresses, so new devices get nothing. Or a rogue D H C P server, maybe a second router plugged in by mistake, gives wrong settings, and breaks the internet for everyone."),
("b22","Fixing DHCP problems","So, if a device has no address, check these. Is the cable or Wi-Fi connected? Is the D H C P server running? Is the pool full? Try releasing and renewing. And check for a second router, giving out addresses."),
("b23","DHCP relay","Discover is a broadcast, and routers do not forward broadcasts. So in a big network, with many subnets, one D H C P server can still help, through a relay. The relay catches the broadcast, and passes it to the server directly."),
("b24","Now ARP: the second problem","Now, the second question. Your laptop has an I P address, and knows it wants to reach one nine two, one six eight, one, twenty. But on a local network, data is delivered using hardware addresses. How does it find that one?"),
("b25","IP address and MAC address","Every device has two addresses. An I P address, which can change, and tells where you are in the network. And a M A C address, burned into the network card, which looks like A A, B B, C C, one one, two two, three three."),
("b26","Shouting in a room","Imagine a room full of people. You know someone is called Priya, but not which person she is. So you shout, Priya, where are you? Everyone hears, but only Priya answers, and says, I am here. That is exactly how A R P works."),
("b27","ARP request","A R P stands for Address Resolution Protocol. The laptop sends an A R P request, as a broadcast, to everyone on the local network. It asks, who has one nine two, one six eight, one, twenty? Please tell one nine two, one six eight, one, ten."),
("b28","ARP reply","Every device receives the request, but only the owner of that address answers. It replies directly to the asker, saying, one nine two, one six eight, one, twenty is at this M A C address. Now the laptop knows where to send the data."),
("b29","The ARP cache","Asking every single time would be slow. So the laptop remembers the answer in an A R P cache, a small table of I P addresses, and M A C addresses. Entries expire after a few minutes, and are asked for again, if needed."),
("b30","Viewing the cache","You can see this table yourself. Type, a r p, space, dash a, on Windows, Linux, or Mac. You will see a list of I P addresses, with their M A C addresses. On Linux, you can also use, i p neigh."),
("b31","Same network or not?","Before sending, the laptop checks the subnet mask, from the last video. If the destination is in the same network, it uses A R P to ask for that device directly. If not, it needs a different plan."),
("b32","Different network: ask for the gateway","If the destination is on another network, the laptop does not ask for the far away device. Instead, it uses A R P to find the M A C address of its default gateway, the router, and hands the data to the router."),
("b33","Addresses at each hop","So the I P address stays the same from start to end, but the M A C addresses change at every hop. Each link uses its own pair of M A C addresses. The I P address says where it finally goes. The M A C says the next step."),
("b34","Gratuitous ARP","Sometimes a device announces itself, without being asked. This is a gratuitous A R P. It says, I am one nine two, one six eight, one, twenty, at this M A C. It updates caches, and also detects if someone else already uses that address."),
("b35","ARP has no security","Here is a weakness. A R P was designed long ago, when everyone on a network was trusted. Any device can send a reply, even if nobody asked. And devices simply believe the replies they receive. There is no checking."),
("b36","ARP spoofing","An attacker can use this. They send fake replies saying, the router is at my M A C address. Now the victim sends traffic to the attacker first, who can read it, change it, and pass it on. This is called A R P spoofing, or poisoning."),
("b37","Defending against ARP attacks","How do we defend? Use H T T P S, so stolen traffic is still encrypted. Use switches with dynamic A R P inspection. Use static entries for key devices. And be careful on public Wi-Fi, where you do not know who else is there."),
("b38","Full journey: joining Wi-Fi","Let's put it all together. Your phone joins Wi-Fi. First, D H C P gives it an address, mask, gateway, and D N S. Then, A R P finds the router's M A C address. Now the phone is ready to talk to the world."),
("b39","Full journey: opening a website","Then you open a website. D N S turns the name into an I P address. The phone sees it is another network, so it sends data to the router's M A C. The router passes it on, and H T T P S protects the conversation."),
("b40","Demo: your address settings","Let's look at a real example. On Windows, type, i p config slash all. You see your I P address, mask, gateway, D N S servers, and even the D H C P server, with the lease start and end times. The output here is illustrative."),
("b41","Demo: the ARP table","Next, type, a r p, dash a. We see the router, at one nine two, one six eight, one, one, with its M A C address, listed as dynamic. Dynamic means it was learned through A R P, and will expire."),
("b42","Demo: ping fills the cache","Now ping a device we have not talked to, say one nine two, one six eight, one, twenty. Then run, a r p, dash a, again. A new line appears. The ping triggered an A R P request, and the answer was cached."),
("b43","Common mistakes","Let's clear up some common mistakes. A R P is not used on the internet, only on the local network. D H C P does not give addresses forever, only leases. And one sixty nine dot two fifty four does not mean the internet is down, only that D H C P failed."),
("b44","Quiz time, part 1","Quiz time. Question one. What do the letters D O R A stand for? Pause, and think. Question two. Which protocol finds a M A C address from an I P address? Answers in the next scene."),
("b45","Quiz answers and part 2","Answers. One, Discover, Offer, Request, Acknowledge. Two, A R P. Question three. A device has the address one sixty nine, dot two fifty four, dot, something. What does it mean? D H C P did not answer."),
("b46","Myths","Some myths. D H C P is not only for home routers, companies use it too. A R P does not cross routers, each network uses its own. And a changed I P address is not a hack, it may simply be a new lease."),
("b47","Recap: DHCP and ARP","Let's recap, slowly. D H C P gives devices an address, mask, gateway, and D N S, using Discover, Offer, Request, Acknowledge. The address is leased. A R P finds a M A C address from an I P address, using a broadcast request, and a reply. Replies are cached. But A R P has no security."),
("b48","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next up is N A T, and firewalls, how your home shares one public address. Do watch the earlier videos on I P addresses, and subnetting. See you in the next one."),
]
CTA="Want the full story, in detail? Watch my video, D H C P and A R P Explained, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","What is DHCP?","What is D H C P, and why does your phone get an address, without you typing anything?"),
("r1b","Automatic settings","D H C P is a service, usually inside your router. It gives every new device an I P address, a subnet mask, a gateway, and D N S."),
("r1c","Leases","The address is leased, like a hotel room. When the time is up, it returns to the pool."),
("r1d","No DHCP?","No answer? You get one sixty nine, dot two fifty four. D H C P failed."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","DHCP: DORA","How does D H C P give you an address? Just remember the word, D O R A."),
("r2b","Discover and Offer","Discover, the device shouts, is there a server? Offer, the server replies with an address to use."),
("r2c","Request and Acknowledge","Request, the device says, yes, I want it. Acknowledge, the server confirms, it is yours."),
("r2d","Four steps","Four steps, a fraction of a second, and your phone is online."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","What is ARP?","What is A R P, and why does every network need it?"),
("r3b","Who has this IP?","Your laptop knows an I P address, but needs the M A C address. So it shouts to everyone, who has this I P address?"),
("r3c","The reply","Only the owner replies, saying, I am here, and this is my M A C address."),
("r3d","The cache","The laptop remembers the answer in an A R P cache. See it, with a r p, dash a."),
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
