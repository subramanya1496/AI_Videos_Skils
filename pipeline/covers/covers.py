import sys, importlib
G=(46,160,100); RED=(217,83,79); DARK=(34,36,50)
def build(out,l1,l2,l3,icon,tag):
    import vlib; importlib.reload(vlib)
    from vlib import txt,ctxt,rbox,line,F,CB,PH,INK,ORANGE,BP,GP,YP,PP,S,W,H,d,im,Image
    rbox(330,110,750,200,YP,6,40); ctxt(540,124,"SIMPLE STACKS",F(CB,60),INK)
    ctxt(540,330,l1,F(CB,170),INK); ctxt(540,510,l2,F(CB,170),INK)
    rbox(90,730,990,950,ORANGE,8,30); ctxt(540,745,l3,F(CB,160),(255,255,255))
    icon(vlib)
    rbox(190,1690,890,1790,GP,6,40); ctxt(540,1708,tag,F(PH,52),INK)
    im.resize((W,H),Image.LANCZOS).save(out)
def pill(v,x0,y0,x1,y1,s,fill,size=64,font=None,c=None):
    v.rbox(x0,y0,x1,y1,fill,6,14); v.ctxt((x0+x1)/2,y0+(y1-y0)/2-size*0.55,s,v.F(font or v.PH,size),c or v.INK)
def arr(v,a,b,c,w=9):
    import math
    v.line([a,b],w,c); ang=math.atan2(b[1]-a[1],b[0]-a[0])
    for s in (0.5,-0.5): v.line([b,(b[0]-34*math.cos(ang+s),b[1]-34*math.sin(ang+s))],w,c)
def ic_net(v):
    v.cloud(540,1130,1.7)
    for x,y in [(200,1450),(540,1500),(880,1450)]: v.line([(540,1190),(x,y-60)],6,v.INK); v.laptop(x,y,1.0)
def ic_hsr(v):
    for x,lab,fn in [(190,"HUB",None),(540,"SWITCH",v.switch),(890,"ROUTER",v.router)]:
        if fn: fn(x,1250,1.2)
        else:
            v.rbox(x-110,1210,x+110,1290,v.BP,6); [v.rbox(x-85+i*45,1235,x-60+i*45,1265,(255,255,255),3,3) for i in range(4)]
        v.ctxt(x,1370,lab,v.F(v.CB,70),v.INK)
def ic_file(v):
    v.rbox(70,1130,250,1330,v.YP,7); v.ctxt(160,1190,"FILE",v.F(v.CB,56),v.INK)
    arr(v,(270,1230),(420,1230),v.INK)
    for i in range(3): v.rbox(440+i*110,1190,530+i*110,1270,v.GP,6); v.ctxt(485+i*110,1205,str(i+1),v.F(v.CB,50),v.INK)
    v.laptop(900,1230,1.0)
    v.ctxt(540,1450,"split into packets",v.F(v.PH,64),v.ORANGE)
def ic_ip(v):
    pill(v,160,1130,920,1280,"192.168.1.10",v.BP,92,v.PH); v.ctxt(540,1330,"= the address of a device",v.F(v.PH,56),v.ORANGE)
    v.laptop(540,1500,1.1)
def ic_pp(v):
    pill(v,60,1130,460,1250,"PRIVATE",v.GP,56,v.CB); pill(v,620,1130,1020,1250,"PUBLIC",v.BP,56,v.CB)
    v.ctxt(260,1280,"192.168.x.x",v.F(v.PH,48),v.INK); v.ctxt(820,1280,"203.0.113.7",v.F(v.PH,48),v.INK)
    v.router(540,1200,1.0); arr(v,(300,1370),(780,1370),v.ORANGE); v.ctxt(540,1410,"NAT",v.F(v.CB,80),v.ORANGE)
def ic_v46(v):
    pill(v,90,1120,990,1250,"192.168.1.1",v.BP,86); v.ctxt(540,1270,"IPv4",v.F(v.CB,70),v.INK)
    pill(v,90,1400,990,1530,"2001:db8::1",v.GP,86); v.ctxt(540,1550,"IPv6",v.F(v.CB,70),v.G if hasattr(v,'G') else (46,160,100))
def ic_dns(v):
    pill(v,200,1090,880,1200,"example.com",(255,255,255),72,v.PH); arr(v,(540,1215),(540,1290),v.ORANGE)
    v.rbox(330,1300,750,1440,v.YP,7); v.line([(540,1300),(540,1440)],6); [v.line([(360,1330+k*30),(510,1330+k*30)],4) for k in range(3)]; [v.line([(570,1330+k*30),(720,1330+k*30)],4) for k in range(3)]
    arr(v,(540,1455),(540,1520),v.ORANGE); pill(v,260,1530,820,1620,"203.0.113.7",v.GP,64)
def ic_tu(v):
    pill(v,60,1120,520,1360,"TCP",v.GP,110,v.CB,(46,160,100)); pill(v,560,1120,1020,1360,"UDP",(255,225,200),110,v.CB,v.ORANGE)
    v.ctxt(290,1390,"reliable",v.F(v.PH,64),v.INK); v.ctxt(790,1390,"fast",v.F(v.PH,64),v.INK)
    arr(v,(150,1500),(930,1500),(46,160,100),10); arr(v,(150,1580),(930,1580),v.ORANGE,10)
def ic_hs(v):
    v.laptop(200,1130,0.9); v.rbox(760,1090,940,1180,v.GP,6); v.ctxt(850,1105,"server",v.F(v.PH,40),v.INK)
    for i,(s,c,d) in enumerate([("SYN",(60,120,200),1),("SYN-ACK",(46,160,100),-1),("ACK",v.ORANGE,1)]):
        y=1280+i*130; a,b=((260,y),(800,y+40)) if d>0 else ((800,y),(260,y+40)); arr(v,a,b,c,10); v.ctxt(540,y-62,s,v.F(v.CB,72),c)
def ic_grid(v,nums=(80,443,22,53,25,110)):
    for i,n in enumerate(nums):
        r,c=divmod(i,3); x=100+c*300; y=1120+r*190; v.rbox(x,y,x+260,y+150,v.YP if i%2 else (255,255,255),7,12); v.ctxt(x+130,y+30,str(n),v.F(v.PH,90),v.INK)
def ic_sock(v):
    pill(v,60,1130,720,1260,"203.0.113.7",v.BP,80); v.ctxt(790,1130,"+",v.F(v.CB,150),v.ORANGE); pill(v,840,1130,1020,1260,":443",v.GP,60)
    v.rbox(90,1380,990,1520,v.YP,7,16); v.ctxt(540,1405,"= a socket",v.F(v.CB,100),v.ORANGE)
def ic_term(v):
    v.rbox(80,1110,1000,1560,(34,36,50),7,24)
    for i,(s,c) in enumerate([("$ ss -tulnp",(120,230,150)),("tcp LISTEN :22  sshd",(255,255,255)),("tcp LISTEN :80  nginx",(255,255,255)),("udp UNCONN :53",(255,255,255)),("> which port is yours?",(255,190,120))]): v.txt(130,1150+i*82,s,v.F(v.PH,56),c)
SPEC=[
("Computer Networks","Reel_1_What_Is_A_Computer_Network","WHAT IS A","COMPUTER","NETWORK?",ic_net,"Networking basics in 30 seconds"),
("Computer Networks","Reel_2_Hub_vs_Switch_vs_Router","HUB vs","SWITCH vs","ROUTER",ic_hsr,"Networking basics in 30 seconds"),
("Computer Networks","Reel_3_How_A_File_Travels_Packets","HOW A FILE","TRAVELS","AS PACKETS",ic_file,"Networking basics in 30 seconds"),
("IP Address","Reel1_What_is_an_IP_Address","WHAT IS AN","IP ADDRESS","EXPLAINED",ic_ip,"Networking basics in 30 seconds"),
("IP Address","Reel2_Public_vs_Private_IP_and_NAT","PUBLIC vs","PRIVATE IP","AND NAT",ic_pp,"Networking basics in 30 seconds"),
("IP Address","Reel3_IPv4_vs_IPv6","IPv4","vs","IPv6",ic_v46,"Networking basics in 30 seconds"),
("DNS","Reel_How_DNS_Works_MyVoice","HOW DNS","WORKS","IN 30 SEC",ic_dns,"Networking basics in 30 seconds"),
("TCP vs UDP","Reel_TCP_vs_UDP_in_30_Seconds","TCP","vs","UDP",ic_tu,"Networking basics in 30 seconds"),
("TCP vs UDP","Reel_TCP_Three_Way_Handshake","TCP 3-WAY","HANDSHAKE","EXPLAINED",ic_hs,"Networking basics in 30 seconds"),
("TCP vs UDP","Reel_Port_Numbers_Explained","WHAT IS A","PORT","NUMBER?",ic_grid,"Networking basics in 30 seconds"),
("Ports and Sockets","Reel_Ports_and_Sockets_in_30_Seconds","PORTS &","SOCKETS","IN 30 SEC",ic_sock,"Networking basics in 30 seconds"),
("Ports and Sockets","Reel_6_Ports_Every_Developer_Should_Know","6 PORTS","EVERY DEV","MUST KNOW",lambda v: ic_grid(v,(80,443,22,53,25,3306)),"Networking basics in 30 seconds"),
("Ports and Sockets","Reel_How_to_See_Open_Ports","SEE YOUR","OPEN","PORTS",ic_term,"Networking basics in 30 seconds"),
]

LCOL=[(255,214,214),(255,229,200),(255,243,196),(205,238,215),(205,225,250),(225,215,240),(232,232,232)]
NM=["7 Application","6 Presentation","5 Session","4 Transport","3 Network","2 Data Link","1 Physical"]
def ic_stack(v):
    for i in range(7): pill(v,160,1090+i*68,920,1150+i*68,NM[i],LCOL[i],42,v.PH)
def ic_encap(v):
    rows=[("DATA",[("DATA",v.YP)]),("",[("H4",LCOL[3]),("DATA",v.YP)]),("",[("H3",LCOL[4]),("H4",LCOL[3]),("DATA",v.YP)]),("",[("H2",LCOL[5]),("H3",LCOL[4]),("H4",LCOL[3]),("DATA",v.YP)])]
    for i,(_,parts) in enumerate(rows):
        x=540-sum(150 if s!="DATA" else 300 for s,_c in parts)/2; y=1110+i*130
        for s,c in parts:
            w=150 if s!="DATA" else 300; pill(v,x,y,x+w-10,y+100,s,c,56,v.CB); x+=w
def ic_trbl(v):
    for i,L in enumerate([7,4,3,2,1]):
        y=1100+i*105; pill(v,160,y,920,y+85,NM[7-L],LCOL[7-L],46,v.PH)
    arr(v,(70,1590),(70,1110),v.ORANGE,10)
SPEC+=[
("OSI Model","Reel_OSI_Model_in_30_Seconds","THE OSI","MODEL","IN 30 SEC",ic_stack,"Networking basics in 30 seconds"),
("OSI Model","Reel_What_Happens_When_You_Open_a_Website","DATA GOES","DOWN THE","7 LAYERS",ic_encap,"Networking basics in 30 seconds"),
("OSI Model","Reel_Fix_Network_Problems_Layer_by_Layer","FIX NETWORK","PROBLEMS BY","LAYER",ic_trbl,"Networking basics in 30 seconds"),
]

def ic_https(v):
    for i,(t_,c) in enumerate([("HTTP",(255,243,196)),("+ TLS",(205,238,215)),("= HTTPS",(253,229,208))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,64,v.PH)
def ic_hs(v):
    for i,(t_,c) in enumerate([("1 Client Hello",(205,225,250)),("2 Server certificate",(205,238,215)),("3 Secret key",(225,215,240)),("4 Encrypted!",(253,229,208))]): pill(v,120,1090+i*130,960,1200+i*130,t_,c,52,v.PH)
def ic_cert(v):
    for i,(t_,c) in enumerate([("site name",(255,243,196)),("public key",(255,243,196)),("CA signature",(205,238,215))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,58,v.PH)
SPEC+=[
("HTTPS and TLS","Reel_HTTPS_in_30_Seconds","WHAT THE","PADLOCK","MEANS",ic_https,"Networking basics in 30 seconds"),
("HTTPS and TLS","Reel_The_TLS_Handshake_Explained","THE TLS","HANDSHAKE","IN 30 SEC",ic_hs,"Networking basics in 30 seconds"),
("HTTPS and TLS","Reel_What_Is_a_Website_Certificate","WHAT IS A","WEBSITE","CERTIFICATE?",ic_cert,"Networking basics in 30 seconds"),
]

def ic_restapi(v):
    for i,(t_,c) in enumerate([("You (app)",(205,225,250)),("Waiter = API",(253,229,208)),("Kitchen = server",(205,238,215))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
def ic_methods(v):
    for i,(t_,c) in enumerate([("GET  read",(205,225,250)),("POST  create",(205,238,215)),("PUT  update",(255,243,196)),("DELETE  remove",(255,214,214))]): pill(v,160,1090+i*130,920,1200+i*130,t_,c,52,v.PH)
def ic_codes(v):
    for i,(t_,c) in enumerate([("2xx  success",(205,238,215)),("4xx  your mistake",(255,243,196)),("5xx  server failed",(255,214,214))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
SPEC+=[
("REST APIs","Reel_REST_API_in_30_Seconds","WHAT IS A","REST API?","IN 30 SEC",ic_restapi,"Networking basics in 30 seconds"),
("REST APIs","Reel_GET_POST_PUT_DELETE_Explained","HTTP METHODS","EXPLAINED","GET POST PUT",ic_methods,"Networking basics in 30 seconds"),
("REST APIs","Reel_API_Status_Codes_Explained","API STATUS","CODES","EXPLAINED",ic_codes,"Networking basics in 30 seconds"),
]

def ic_s24(v):
    for i,(t_,c) in enumerate([("24 bits = network",(205,225,250)),("8 bits = hosts",(205,238,215)),("2^8 = 256 addresses",(255,243,196))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,52,v.PH)
def ic_mask(v):
    for i,(t_,c) in enumerate([("255.255.255.0",(255,243,196)),("=  /24",(205,238,215)),("1s = network",(205,225,250))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
def ic_s26(v):
    for i,(t_,c) in enumerate([("32 - 26 = 6 bits",(205,225,250)),("2^6 = 64",(255,243,196)),("64 - 2 = 62 hosts",(205,238,215))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,52,v.PH)
SPEC+=[
("Subnetting and CIDR","Reel_What_Does_Slash_24_Mean","WHAT DOES","/24","MEAN?",ic_s24,"Networking basics in 30 seconds"),
("Subnetting and CIDR","Reel_Subnet_Mask_Explained","SUBNET MASK","EXPLAINED","IN 30 SEC",ic_mask,"Networking basics in 30 seconds"),
("Subnetting and CIDR","Reel_How_Many_Hosts_in_a_Slash_26","HOSTS IN","A /26?","EXPLAINED",ic_s26,"Networking basics in 30 seconds"),
]

def ic_dhcp(v):
    for i,(t_,c) in enumerate([("IP address",(205,238,215)),("Gateway + DNS",(255,243,196)),("Lease: 24 hours",(205,225,250))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
def ic_dora(v):
    for i,(t_,c) in enumerate([("Discover  Offer",(205,225,250)),("Request",(255,243,196)),("Acknowledge",(205,238,215))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
def ic_arp(v):
    for i,(t_,c) in enumerate([("Who has this IP?",(255,243,196)),("I am AA:BB:CC",(205,238,215)),("Cached: arp -a",(205,225,250))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,52,v.PH)
SPEC+=[
("DHCP and ARP","Reel_What_Is_DHCP_in_30_Seconds","WHAT IS","DHCP?","IN 30 SEC",ic_dhcp,"Networking basics in 30 seconds"),
("DHCP and ARP","Reel_DHCP_DORA_Explained","DHCP","D O R A","EXPLAINED",ic_dora,"Networking basics in 30 seconds"),
("DHCP and ARP","Reel_What_Is_ARP","WHAT IS","ARP?","EXPLAINED",ic_arp,"Networking basics in 30 seconds"),
]

def ic_nat(v):
    for i,(t_,c) in enumerate([("192.168.1.10",(205,225,250)),("NAT",(253,229,208)),("203.0.113.5",(205,238,215))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,56,v.PH)
def ic_fw(v):
    for i,(t_,c) in enumerate([("ALLOW  443",(205,238,215)),("DENY  everything else",(255,214,214)),("Stateful: replies OK",(255,243,196))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,50,v.PH)
def ic_natfw(v):
    for i,(t_,c) in enumerate([("NAT = translates",(205,225,250)),("Firewall = decides",(255,214,214)),("Two different jobs",(255,243,196))]): pill(v,160,1100+i*150,920,1220+i*150,t_,c,52,v.PH)
SPEC+=[
("NAT and Firewalls","Reel_What_Is_NAT_in_30_Seconds","WHAT IS","NAT?","IN 30 SEC",ic_nat,"Networking basics in 30 seconds"),
("NAT and Firewalls","Reel_What_Is_a_Firewall","WHAT IS A","FIREWALL?","EXPLAINED",ic_fw,"Networking basics in 30 seconds"),
("NAT and Firewalls","Reel_NAT_vs_Firewall","NAT VS","FIREWALL","NOT THE SAME",ic_natfw,"Networking basics in 30 seconds"),
]
if __name__=="__main__":
    import os; os.makedirs("out",exist_ok=True)
    for topic,name,a,b,c,ic,tag in SPEC:
        build(f"out/{name.replace('Reel','Cover',1)}.png",a,b,c,ic,tag); print(name)
