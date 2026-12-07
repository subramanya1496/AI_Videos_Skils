S=[
("h01","HTTPS, made easy","Every time you see the little padlock in your browser, something clever is happening. Your data is being locked, before it leaves your computer. Today, you will understand exactly how, step by step, and slowly. This is H T T P S, and T L S, explained for complete beginners."),
("h02","Part of the Simple Stacks networking series","This is video seven on Simple Stacks. In the last video, we learned the seven layers of the O S I model. We said that the padlock is T L S, near layer six. Now, we open that padlock, and look inside."),
("h03","What we will cover","Here is our plan. First, a quick look at H T T P. Then, the problem with it. Then, the ideas that fix the problem: encryption, keys, and certificates. After that, the T L S handshake, step by step. And we finish with a demo, and a quiz."),
("h04","HTTP: the language of the web","First, H T T P. It stands for Hypertext Transfer Protocol. It is the language that your browser and a web server use to talk. It is a simple conversation. The browser asks, and the server answers. A request, and a response."),
("h05","An HTTP request","A request is just text. The first line says what you want. For example, G E T, slash, which means, give me the home page. Then come a few headers, such as Host, which says which website you want. That is all."),
("h06","An HTTP response","The server answers with a response. The first line has a status code, like two hundred, O K. Then come headers, and then the body, which is the web page itself, written in H T M L. Your browser reads it, and draws the page."),
("h07","Status codes","You have probably seen some status codes. Two hundred means success. Three oh one means, this page has moved. Four oh four means, not found. And five hundred means, the server had an error. The first digit tells you the story."),
("h08","The problem: plain text","Now, the problem. Plain H T T P travels as readable text. Your request, your password, your messages, everything, crosses many devices on its way. Wi-Fi routers, internet providers, and other networks. Anyone along the path could read it."),
("h09","Three dangers","There are three dangers. One, eavesdropping. Someone reads your data. Two, tampering. Someone changes the data on the way. Three, impersonation. Someone pretends to be your bank. We need a fix for all three."),
("h10","HTTPS = HTTP + TLS","The fix is H T T P S. The S stands for secure. It is the same H T T P conversation, but inside a protected tunnel, created by a protocol called T L S, which stands for Transport Layer Security. Its old name was S S L."),
("h11","Three promises of HTTPS","T L S makes three promises. Privacy, because the data is encrypted. Integrity, because any change is detected. And authentication, because you can check that the server really is who it says it is."),
("h12","What is encryption?","What is encryption? It is scrambling a message, using a secret number, called a key, so that only someone with the right key can unscramble it. Without the key, the data looks like random nonsense."),
("h13","Symmetric encryption","The simplest way is symmetric encryption. The same key locks, and unlocks. Like a house key. It is very fast, which is great. But there is a big problem. How do you send that key to the other person, safely, over the internet?"),
("h14","Asymmetric encryption","The clever answer is asymmetric encryption. Here, there are two keys, a pair. A public key, which you can share with everyone, and a private key, which you never share. Think of an open padlock. Anyone can snap it shut. Only you have the key to open it."),
("h15","Use both: the best of both worlds","But asymmetric encryption is slow. So T L S uses both. It uses the slow, clever method, to agree on a secret key. Then it uses the fast method, with that secret key, for the real data."),
("h16","But who is the server?","One question is still open. When the server sends you a public key, how do you know that it really belongs to your bank, and not to a thief? We need a way to prove identity. That is the job of a certificate."),
("h17","What is a certificate?","A certificate is like an identity card for a website. It contains the website's name, its public key, the dates when it is valid, and who issued it. And at the bottom, there is a signature, which proves that it is genuine."),
("h18","Certificate Authority","Who issues these cards? A Certificate Authority, or C A. Think of a passport office. It checks that you really control the website, and then signs your certificate. Well known C As include Let's Encrypt, DigiCert, and Sectigo."),
("h19","The chain of trust","Your browser and your computer come with a built-in list of trusted root C As. A website's certificate is usually signed by an intermediate C A, which is signed by a root. This is the chain of trust. If the chain leads to a trusted root, the browser trusts the site."),
("h20","How a signature is checked","How is a signature checked? The C A signs the certificate using its private key. The browser checks it using the C A's public key. If even one letter of the certificate is changed, the check fails. So a fake certificate is easy to spot."),
("h21","The TLS handshake","Now we can understand the T L S handshake. It is a short conversation, at the start, where the browser and the server agree how to protect the connection. It takes only milliseconds. Let's go through it, step by step."),
("h22","Step 1: Client Hello","Step one: Client Hello. Your browser says, hello! Here are the T L S versions I support. Here are the encryption methods I know. Here is a random number. And here is the website name I want."),
("h23","Step 2: Server Hello and certificate","Step two: Server Hello. The server replies. I choose this version, and this method. Here is my random number. And here is my certificate, with my public key."),
("h24","Step 3: Check the certificate","Step three: your browser checks the certificate. Is the name the same as the website I asked for? Is it still valid, today? Is it signed by a C A that I trust? If any answer is no, the browser shows a warning."),
("h25","Step 4: Make a shared secret","Step four: both sides create the same secret key, without ever sending it. This uses a clever math trick, called a key exchange. It works a little like mixing paint colors. Let me show you."),
("h26","Mixing paint colors","Both sides start with the same public yellow paint. Each adds a private secret color, and sends the mixture to the other. Then each adds their own secret color again. Both now have the same final color. A spy saw only the mixtures, and cannot unmix them."),
("h27","Step 5: Finished","Step five: both sides say, finished, using the new key, and check that everything matches. From now on, everything is encrypted, with the fast, shared session key. The handshake is complete, and the padlock appears."),
("h28","HTTP inside the tunnel","Now the browser sends its normal H T T P request, but it is encrypted. Only the server can read it. The server sends its response, also encrypted. A spy in the middle sees only scrambled bytes."),
("h29","The whole journey","Let's see the whole journey. First, T C P does its three-way handshake. Then comes the T L S handshake. Then, the encrypted H T T P request and response. Each step builds on the one before."),
("h30","Port 443 and the layers","H T T P S uses port four forty three. Plain H T T P uses port eighty. In the O S I model, T L S sits between the transport layer and the application layer, which is why we place it near layer six."),
("h31","TLS 1.3","Modern browsers use T L S one point three. It is faster, because the handshake needs only one round trip. And it is more secure, because it removed old, weak methods. The old S S L versions, and early T L S, are now retired."),
("h32","What can a spy see?","What can a spy see? With H T T P, everything. With H T T P S, the spy can still see which server you connect to, and roughly how much data you send. But the pages, the passwords, and the messages are hidden."),
("h33","The padlock is not a trust badge","A warning. The padlock does not mean that a website is honest. It means that the connection is private, and that the site has a valid certificate. A scam site can also have a padlock. Always check the web address."),
("h34","Certificate errors","Sometimes, your browser shows a big warning. The usual reasons: the certificate expired, the name does not match, or the C A is not trusted. Do not click through, especially on banking or login pages. It may be an attack."),
("h35","Free certificates: Let's Encrypt","Years ago, certificates cost money. Today, a free C A called Let's Encrypt gives certificates automatically. They last ninety days, and tools renew them for you. That is why almost every website uses H T T P S now."),
("h36","Redirects and HSTS","A good website redirects H T T P to H T T P S, using a three oh one status code. It can also send a header called H S T S, which tells the browser, always use H T T P S for this site. This prevents downgrade attacks."),
("h37","Mixed content","One more thing for developers. If an H T T P S page loads a script or an image over plain H T T P, that is called mixed content. Browsers block it, or warn about it, because one weak link can break the protection."),
("h38","Demo: look at a certificate","Let's try some tools. In your browser, click the padlock next to the address. Choose connection is secure, then certificate. You can see who it was issued to, who issued it, and the expiry date."),
("h39","Demo: curl","Now in the terminal. Type curl dash v, followed by an H T T P S address. You will see the T L S handshake lines: the version, the cipher, and the certificate details. Then you see the H T T P request and response."),
("h40","Demo: openssl","For a closer look, use open S S L. Type openssl s underscore client, dash connect, example dot com, colon, four four three. Then pipe it into openssl x five oh nine, to print the subject, the issuer, and the dates."),
("h41","Real world: cafe Wi-Fi","Why does this matter? Imagine you are in a cafe, using free Wi-Fi. Someone on the same network can capture your traffic. With H T T P, they can read it. With H T T P S, they see only scrambled bytes."),
("h42","Developer checklist","If you build websites, remember the basics. Use H T T P S everywhere. Redirect H T T P to H T T P S. Renew certificates before they expire. Use T L S one point two, or higher. And never ignore certificate errors in your code."),
("h43","Quick quiz: pause and answer!","Quick quiz. Pause and answer. One, what does the S in H T T P S stand for? Two, which key do you share, public or private? Three, who signs a website's certificate? Four, which port does H T T P S use? Answers next."),
("h44","Quiz answers","Answers. One, secure. Two, the public key. Three, a Certificate Authority. Four, port four forty three. How many did you get right? It is fine if you need to watch again."),
("h45","Common myths","Three common myths. A padlock does not mean a safe website. H T T P S does not hide which site you visit. And H T T P S is not slow. Modern T L S adds only a tiny delay."),
("h46","Recap: HTTPS and TLS","Let's recap, slowly. H T T P is plain text. H T T P S adds T L S, for privacy, integrity, and identity. Asymmetric keys agree on a secret. Symmetric keys encrypt the data. Certificates, signed by C As, prove who the server is. And the handshake sets it all up, in milliseconds."),
("h47","Subscribe to Simple Stacks","If this helped, please like the video, and subscribe to Simple Stacks. Next up is how R E S T A P Is work. Do watch the earlier videos, on the O S I model, and ports and sockets. Thanks for watching, and see you in the next one!"),
]
CTA="Want the full story, in detail? Watch my video, H T T P S and T L S Explained, on my YouTube channel, Simple Stacks. Follow for more tech basics!"
R=[
("r1a","What does the padlock mean?","What does the padlock in your browser really mean? It means H T T P S."),
("r1b","HTTP is plain text","Plain H T T P is readable text. Anyone on the path can read your password."),
("r1c","HTTPS adds TLS","H T T P S adds T L S. It encrypts your data, and checks the server's identity."),
("r1d","Spies see scrambled bytes","So a spy sees only scrambled bytes."),
("r1e","Full video on Simple Stacks",CTA),
("r2a","The TLS handshake","How does your browser make a secure connection? With the T L S handshake."),
("r2b","Client Hello","Step one: the browser says hello, and lists what it supports."),
("r2c","Server certificate","Step two: the server replies, with its certificate."),
("r2d","Secret key and encrypt","Step three: both sides agree on a secret key, and start encrypting."),
("r2e","Full video on Simple Stacks",CTA),
("r3a","What is a certificate?","What is a website certificate? It is an I D card for a website."),
("r3b","Name and public key","It holds the site's name, and its public key."),
("r3c","Signed by a CA","A Certificate Authority signs it, like a passport office."),
("r3d","Wrong signature = warning","If the signature is wrong, your browser warns you."),
("r3e","Full video on Simple Stacks",CTA),
]
out=[dict(id=i,say=s,cap=c) for i,c,s in S+R]
long=[o for o in out if o['id'].startswith('h')]
open('script_text.py','w').write("SCENES = "+repr(long).replace("}, {","},\n {")+"\n")
reels=[o for o in out if o['id'].startswith('r')]
open('../reels_all.py','w').write("SCENES = "+repr(reels).replace("}, {","},\n {")+"\n")
for k in "123":
    rr=[o for o in reels if o['id'].startswith('r'+k)]
    for o in rr: o['id']=o['id'][2]
    open(f'../reels/r{k}/script_text.py','w').write("SCENES = "+repr(rr).replace("}, {","},\n {")+"\n")
w=sum(len(o['say'].split()) for o in long); print(len(long),w,w/150,"min@150wpm")
