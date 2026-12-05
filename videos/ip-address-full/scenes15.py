from ip_base import *
import math
a8_ = a8; a11_ = a11

def mw(size): return tw("0", 'm', size)
def tick(x, y, p, sd=0):
    stroke(wob([(x-18, y), (x-6, y+15), (x+20, y-18)], 700+sd, 0.6), p, GREEN, 7)
def cross(x, y, p, sd=0):
    stroke(wob([(x-16, y-16), (x+16, y+16)], 710+sd, 0.6), clamp(p*2), RED, 7)
    stroke(wob([(x+16, y-16), (x-16, y+16)], 711+sd, 0.6), clamp(p*2-1), RED, 7)
def ic_bulb(cx, cy, sd, on):
    c = ell_pts(cx, cy, 68, 68, 26)
    st = [(wob(c, sd, 1.2, closed=True), INK, 4)]
    if on:
        for k in range(8):
            a = math.radians(k*45+22)
            st.append((wob([(cx+86*math.cos(a), cy+86*math.sin(a)), (cx+112*math.cos(a), cy+112*math.sin(a))], sd+1+k, 0.4), ORANGE, 5))
    return [(c, YEL if on else WHITE)], st
def bits_row(x0, y, vals, bits, p0, u, shows, sd, w=92, h=80, ysz=56, lab=True):
    """row of 8 boxes. shows[i]=(a,b) reveal window for bit i; values labelled above"""
    for i, pv in enumerate(vals):
        x = x0+i*100
        if lab: text(x+w/2, y-26, str(pv), 'h', 26, GRAY, P(u, p0, p0+0.04))
        pb = P(u, p0, p0+0.05)
        box(x, y, x+w, y+h, YEL_P if bits[i] else WHITE, pb, sd+i, r=8)
        a, b = shows[i]
        if pb >= 1 and u > a: text(x+w/2, y+h/2, str(bits[i]), 'b', ysz, INK, P(u, a, b))
V8 = [128, 64, 32, 16, 8, 4, 2, 1]

def b1(t, u):
    text(640, 120, "IP Address", 'b', 110, INK, P(t, 0.2, 1.4))
    stroke(wob([(380+i*26, 190+(8 if i % 2 else -2)) for i in range(21)], 5, 0.8), P(t, 1.4, 2.2), ORANGE, 5)
    text(640, 250, "The complete beginner's guide", 'h', 46, BLUE, P(t, 1.6, 2.7))
    draw_ic(ic_cloud, P(u, 0.12, 0.26), 640, 395, 5, 170, 66); text(640, 395, "Internet", 'b', 40, BLUE, P(u, 0.22, 0.3))
    for i, (x, tag) in enumerate([(160, "203.0.113.10"), (450, "198.51.100.7"), (830, "192.0.2.55"), (1120, "203.0.113.42")]):
        a = 0.3+i*0.1
        stroke(wob([(640+(x-640)*0.3, 450), (x, 505)], 20+i, 1.2), P(u, a, a+0.08), GRAY, 3)
        laptop(x, 540, P(u, a+0.04, a+0.14), 30+i, None)
        text(x, 596, tag, 'h', 24, BLUE, P(u, a+0.12, a+0.22))
def b2(t, u):
    xs = [150, 395, 640, 885, 1130]
    for i, x in enumerate(xs):
        draw_ic(ic_house, P(u, 0.04+i*0.03, 0.16+i*0.03), x, 290, 40+i)
        text(x, 230-30, "?", 'b', 56, RED, P(u, 0.2+i*0.03, 0.3+i*0.03)) if u < 0.58 else None
        text(x, 372, "No. "+str(10+i*2), 'b', 36, GREEN, P(u, 0.6+i*0.05, 0.68+i*0.05))
    pg = P(u, 0.3, 0.4); draw_ic(ic_box, pg, 120, 470, 180, 540, 51, YEL, 6);
    if pg >= 1: text(150, 505, "gift", 'h', 24, INK)
    text(640, 470, "Where do they live? Lost gift!", 'b', 40, RED, P(u, 0.4, 0.56)) if u < 0.6 else None
    arrow((190, 505), (590, 400), P(u, 0.82, 0.92), GREEN, 4, 52)
    text(760, 520, "send it to this one", 'b', 42, GREEN, P(u, 0.84, 1.0))
def b3(t, u):
    text(640, 135, "IP = Internet Protocol", 'b', 70, INK, P(u, 0.02, 0.18))
    box(100, 230, 560, 330, BLUE_P, P(u, 0.2, 0.3), 3)
    if P(u, 0.2, 0.3) >= 1: text(330, 280, "protocol = a set of rules", 'h', 32, INK, P(u, 0.3, 0.42))
    text(330, 385, "everyone agrees to follow them", 'h', 26, GRAY, P(u, 0.38, 0.5))
    text(330, 440, "like the rules of a language", 'h', 26, BLUE, P(u, 0.42, 0.52))
    pb = P(u, 0.52, 0.62); draw_ic(ic_box, pb, 680, 215, 1190, 540, 4, YEL_P)
    if pb >= 1:
        text(935, 262, "The Internet Protocol rulebook", 'b', 34, INK, P(u, 0.62, 0.7))
        text(935, 330, "- how data is addressed", 'h', 30, INK, P(u, 0.68, 0.76)); text(935, 385, "- how data is sent", 'h', 30, INK, P(u, 0.74, 0.8))
        stroke(wob([(780, 345), (1090, 345)], 5, 1), P(u, 0.84, 0.9), ORANGE, 5)
        text(935, 465, "the address part = the IP address", 'b', 32, ORANGE, P(u, 0.86, 0.98))
def b4(t, u):
    pp = P(u, 0.04, 0.2); draw_ic(ic_box, pp, 90, 190, 340, 340, 6, BLUE_P)
    if pp >= 1:
        stroke(wob([(110, 320), (190, 235), (240, 290), (280, 250), (320, 320)], 7, 1), P(u, 0.14, 0.24), GREEN, 5)
        stroke(wob(ell_pts(285, 225, 18, 18, 14), 8, 0.5), P(u, 0.16, 0.24), ORANGE, 4)
    text(215, 375, "a photo", 'h', 28, INK, P(u, 0.18, 0.26))
    arrow((360, 265), (470, 265), P(u, 0.26, 0.34), INK, 4, 9)
    for k in range(12):
        c, r = k % 4, k//4; a = 0.34+k*0.02; x = 500+c*180; y = 170+r*70
        pb = P(u, a, a+0.04); draw_ic(ic_box, pb, x, y, x+140, y+52, 10+k, YEL_P if (c+r) % 2 == 0 else GREEN_P, 6, 3)
        if pb >= 1: text(x+70, y+26, "packet "+str(k+1), 'h', 24, INK)
    text(1040, 395, "...hundreds more", 'h', 24, GRAY, P(u, 0.62, 0.7))
    pe = P(u, 0.7, 0.8); draw_ic(ic_envelope, pe, 380, 505, 30, 250, 110)
    if pe >= 1:
        box(300, 470, 460, 530, YEL, P(u, 0.84, 0.92), 31, "label", 32, 'b', 1.0)
        text(700, 505, "each packet is like a small envelope", 'h', 30, INK, P(u, 0.74, 0.86))
        text(700, 555, "with a label on the outside", 'h', 30, BLUE, P(u, 0.88, 1.0))
def b5(t, u):
    draw_ic(ic_envelope, P(u, 0.02, 0.12), 400, 190, 40, 520, 180)
    text(190, 215, "FROM:  198.51.100.7", 'h', 30, INK, P(u, 0.12, 0.26), 'l'); text(190, 258, "TO:       203.0.113.10", 'h', 30, INK, P(u, 0.3, 0.44), 'l')
    text(680, 215, "source: where it came from", 'h', 28, ORANGE, P(u, 0.2, 0.32), 'l'); text(680, 258, "destination: where it is going", 'h', 28, BLUE, P(u, 0.36, 0.48), 'l')
    laptop(130, 470, P(u, 0.46, 0.54), 50); laptop(1150, 470, P(u, 0.46, 0.54), 51)
    for i, x in enumerate((400, 640, 880)):
        draw_ic(ic_router, P(u, 0.5+i*0.03, 0.58+i*0.03), x, 480, 52+i)
    for i, (a, b) in enumerate([(215, 315), (475, 555), (715, 795), (955, 1065)]):
        arrow((a, 480), (b, 480), P(u, 0.56+i*0.02, 0.62+i*0.02), GRAY, 3, 60+i)
    text(640, 410, "routers read the destination", 'h', 26, GRAY, P(u, 0.62, 0.74))
    packet(u, 0.66, 0.96, 1.2, (215, 480), (1065, 480), "to 203.0.113.10", 'q', (0, -66))
def b6(t, u):
    text(360, 130, "Postal system", 'b', 44, ORANGE, P(u, 0.04, 0.12)); text(920, 130, "Computer network", 'b', 44, BLUE, P(u, 0.04, 0.12))
    rows = [("House", "Device"), ("Street address", "IP address"), ("Post office", "Router"), ("Letter", "Packet")]
    for i, (a, b) in enumerate(rows):
        y = 220+i*85; s0 = [0.14, 0.3, 0.5, 0.62][i]
        box(140, y-32, 580, y+32, ORANGE_P, P(u, s0, s0+0.05), 70+i, a, 32)
        arrow((600, y), (700, y), P(u, s0+0.05, s0+0.1), INK, 3.5, 75+i)
        box(720, y-32, 1160, y+32, BLUE_P, P(u, s0+0.08, s0+0.13), 80+i, b, 32)
    text(640, 570, "Same idea, different world", 'b', 46, GREEN, P(u, 0.84, 1.0))
def b7(t, u):
    text(640, 150, "IPv4 address", 'b', 54, BLUE, P(u, 0.02, 0.1))
    xs = [135, 405, 675, 945]
    for i, v in enumerate(["192", "168", "1", "15"]):
        a = 0.2+i*0.09; pb = P(u, a, a+0.07)
        text(xs[i]+100, 232, "octet "+str(i+1), 'h', 24, GRAY, P(u, 0.58, 0.64))
        box(xs[i], 260, xs[i]+200, 380, BLUE_P if i % 2 == 0 else GREEN_P, pb, 50+i)
        if pb >= 1: text(xs[i]+100, 320, v, 'b', 80, INK, P(u, a+0.05, a+0.1))
        if i < 3: text(xs[i]+235, 362, ".", 'b', 90, INK, P(u, a+0.07, a+0.11))
    text(640, 455, "each octet: 0 to 255", 'b', 52, ORANGE, P(u, 0.74, 0.92)); text(640, 525, "(why 255? we'll see in a moment)", 'h', 30, GRAY, P(u, 0.8, 0.98))
def b8(t, u):
    rows = [("192.168.1.15", True, "", 0.08, 0.2), ("10.0.0.5", True, "", 0.24, 0.36), ("300.10.1.1", False, "300 is bigger than 255", 0.4, 0.52), ("123.45.67", False, "only three numbers", 0.66, 0.78)]
    for i, (ad, ok, why, a, b) in enumerate(rows):
        y = 190+i*95
        box(110, y-36, 520, y+36, WHITE, P(u, a, a+0.04), 90+i)
        text(130, y, ad, 'm', 38, INK, P(u, a, a+0.1), 'l')
        (tick if ok else cross)(590, y, P(u, b, b+0.08), i)
        if why: text(650, y, why, 'h', 32, RED, P(u, b+0.04, b+0.14), 'l')
        elif ok: text(650, y, "valid", 'h', 32, GREEN, P(u, b+0.04, b+0.12), 'l')
def b9(t, u):
    draw_ic(ic_bulb, P(u, 0.18, 0.3), 330, 280, 11, False); draw_ic(ic_bulb, P(u, 0.3, 0.42), 950, 280, 12, True)
    text(330, 395, "off", 'b', 44, GRAY, P(u, 0.32, 0.42)); text(950, 395, "on", 'b', 44, ORANGE, P(u, 0.4, 0.5))
    text(330, 280, "0", 'b', 80, INK, P(u, 0.42, 0.5)); text(950, 280, "1", 'b', 80, INK, P(u, 0.48, 0.56))
    text(640, 130, "Computers know two states", 'b', 48, BLUE, P(u, 0.04, 0.2))
    text(640, 490, "1 bit = a single 0 or 1", 'b', 56, INK, P(u, 0.64, 0.84)); text(640, 550, "bit = binary digit", 'h', 32, GRAY, P(u, 0.8, 0.94))
def b10(t, u):
    text(640, 125, "values double as you go left", 'b', 42, BLUE, P(u, 0.3, 0.46)); arrow((960, 160), (320, 160), P(u, 0.32, 0.48), BLUE, 3.5, 12)
    for i, pv in enumerate(V8):
        x = 240+i*100; a = 0.04+i*0.028
        box(x, 220, x+92, 300, WHITE, P(u, a, a+0.04), 20+i, r=8)
    for k in range(8):
        i = 7-k; x = 240+i*100; a = 0.5+k*0.04
        text(x+46, 260, str(V8[i]), 'b', 40, INK, P(u, a, a+0.04))
    stroke(wob([(240, 330), (240, 345), (1032, 345), (1032, 330)], 13, 1), P(u, 0.2, 0.32), ORANGE, 4)
    text(636, 385, "8 bits = 1 byte", 'b', 46, ORANGE, P(u, 0.24, 0.36))
    text(640, 480, "add up the positions that are switched ON", 'h', 38, GREEN, P(u, 0.84, 1.0))
def b11(t, u):
    text(640, 118, "192 in binary", 'b', 46, BLUE, P(u, 0.02, 0.1)); bits = [1, 1, 0, 0, 0, 0, 0, 0]
    sh = [(0.12, 0.2), (0.2, 0.28)]+[(0.56+k*0.02, 0.6+k*0.02) for k in range(6)]
    bits_row(240, 200, V8, bits, 0.02, u, sh, 60)
    text(640, 345, "128 + 64 = 192", 'b', 50, GREEN, P(u, 0.34, 0.52))
    text(640, 435, "11000000", 'm', 84, INK, P(u, 0.7, 0.9)); text(640, 515, "192 = 11000000 in binary", 'h', 34, ORANGE, P(u, 0.9, 1.0))
def b12(t, u):
    text(130, 190, "10", 'b', 64, BLUE, P(u, 0.02, 0.08))
    bits = [0, 0, 0, 0, 1, 0, 1, 0]
    sh = [(0.42+k*0.02, 0.46+k*0.02) for k in range(8)]; sh[4] = (0.12, 0.2); sh[6] = (0.2, 0.28)
    bits_row(240, 150, V8, bits, 0.02, u, sh, 70, h=72, ysz=50)
    text(640, 262, "8 + 2 = 10", 'b', 42, GREEN, P(u, 0.3, 0.42))
    text(130, 390, "255", 'b', 64, ORANGE, P(u, 0.62, 0.72))
    for i in range(8):
        x = 240+i*100; pb = P(u, 0.66, 0.7)
        box(x, 360, x+92, 432, YEL if u > 0.74+i*0.01 else WHITE, pb, 80+i, r=8)
        if pb >= 1 and u > 0.74+i*0.01: text(x+46, 396, "1", 'b', 50, INK)
    text(640, 495, "all 8 bits on = 255, the biggest octet", 'b', 42, INK, P(u, 0.8, 0.96))
def b13(t, u):
    text(640, 135, "IPv4 = 4 octets", 'b', 50, BLUE, P(u, 0.02, 0.14))
    sq = 28
    for o in range(4):
        x0 = 90+o*(8*sq+8+46)
        text(x0+4*sq, 225, "octet "+str(o+1), 'h', 26, GRAY, P(u, 0.06+o*0.025, 0.12+o*0.025))
        for k in range(8):
            a = 0.14+o*0.04+k*0.004
            pb = P(u, a, a+0.03); draw_ic(ic_box, pb, x0+k*(sq+1), 255, x0+k*(sq+1)+sq, 255+sq+8, 100+o*8+k, YEL_P if o % 2 == 0 else GREEN_P, 4, 2.5)
    x0 = 90
    stroke(wob([(x0, 320), (x0, 332), (x0+8*29-1, 332), (x0+8*29-1, 320)], 14, 1), P(u, 0.28, 0.38), ORANGE, 4)
    text(x0+116, 365, "8 bits", 'b', 36, ORANGE, P(u, 0.3, 0.4))
    stroke(wob([(90, 415), (90, 430), (1180, 430), (1180, 415)], 15, 1), P(u, 0.38, 0.5), BLUE, 4)
    text(640, 470, "4 x 8 = 32 bits", 'b', 52, BLUE, P(u, 0.4, 0.52))
    text(640, 535, "2 to the power of 32 = 4,294,967,296", 'h', 38, INK, P(u, 0.55, 0.72)); text(640, 585, "about 4.3 billion addresses", 'b', 40, GREEN, P(u, 0.72, 0.92))
def b14(t, u):
    xs = [110, 390, 670, 950]; dec = ["192", "168", "1", "15"]; binr = ["11000000", "10101000", "00000001", "00001111"]
    text(640, 112, "For people: dotted decimal", 'b', 38, BLUE, P(u, 0.18, 0.32))
    for i in range(4):
        a = 0.04+i*0.03; box(xs[i], 150, xs[i]+220, 250, BLUE_P, P(u, a, a+0.05), 110+i)
        if P(u, a, a+0.05) >= 1: text(xs[i]+110, 200, dec[i], 'b', 66, INK, P(u, a+0.04, a+0.1))
        if i < 3: text(xs[i]+250, 232, ".", 'b', 70, INK, P(u, a+0.04, a+0.1))
    for i in range(4):
        a = 0.44+i*0.05
        arrow((xs[i]+110, 258), (xs[i]+110, 345), P(u, a, a+0.04), GRAY, 3, 120+i)
        box(xs[i], 355, xs[i]+220, 435, YEL_P, P(u, a+0.02, a+0.07), 130+i)
        if P(u, a+0.02, a+0.07) >= 1: text(xs[i]+110, 395, binr[i], 'm', 36, INK, P(u, a+0.06, a+0.12))
    text(640, 485, "For computers: 32 bits", 'b', 38, GREEN, P(u, 0.62, 0.76)); text(640, 550, "the exact same address, written two ways", 'h', 34, ORANGE, P(u, 0.8, 0.98))
def b15(t, u):
    f = F('b', 96); full = "192.168.1.15"; net = "192.168.1"
    wf = CTX.d.textlength(full, font=f)/S; wn = CTX.d.textlength(net, font=f)/S; x0 = 640-wf/2
    if u > 0.2: fill([(x0-12, 140), (x0+wn+4, 140), (x0+wn+4, 250), (x0-12, 250)], BLUE_P, (0, 0))
    if u > 0.46: fill([(x0+wn+4, 140), (x0+wf+12, 140), (x0+wf+12, 250), (x0+wn+4, 250)], ORANGE_P, (0, 0))
    text(640, 195, full, 'b', 96, INK, P(u, 0.02, 0.12))
    stroke(wob([(x0-8, 265), (x0-8, 280), (x0+wn, 280), (x0+wn, 265)], 70, 1), P(u, 0.2, 0.28), BLUE, 4)
    text(x0+wn/2, 335, "network part\n(which network)", 'h', 30, BLUE, P(u, 0.24, 0.34)); text(x0+wn/2, 405, "like the name\nof a street", 'h', 26, GRAY, P(u, 0.34, 0.44))
    stroke(wob([(x0+wn+8, 265), (x0+wn+8, 280), (x0+wf+8, 280), (x0+wf+8, 265)], 71, 1), P(u, 0.46, 0.54), ORANGE, 4)
    text(x0+wn+(wf-wn)/2, 335, "host part\n(which device)", 'h', 30, ORANGE, P(u, 0.5, 0.6)); text(x0+wn+(wf-wn)/2, 405, "like a house\nnumber", 'h', 26, GRAY, P(u, 0.6, 0.7))
    f2 = F('b', 50)
    for i, h in enumerate(("15", "20", "31")):
        y = 480+i*0; x = 250+i*300; a = 0.76+i*0.06; wn2 = CTX.d.textlength("192.168.1.", font=f2)/S; w2 = CTX.d.textlength("192.168.1."+h, font=f2)/S
        if u > a: fill([(x-6, y-30), (x+wn2, y-30), (x+wn2, y+30), (x-6, y+30)], BLUE_P, (0, 0)); fill([(x+wn2, y-30), (x+w2+6, y-30), (x+w2+6, y+30), (x+wn2, y+30)], ORANGE_P, (0, 0))
        text(x, y, "192.168.1."+h, 'b', 50, INK, P(u, a, a+0.06), 'l')
    text(640, 555, "same network part = same street", 'b', 40, GREEN, P(u, 0.88, 1.0))
def b16(t, u):
    xb = 330; sz = 30; m = mw(sz)
    ipb = "11000000.10101000.00000001.00001111"; mkb = "11111111.11111111.11111111.00000000"
    text(60, 215, "IP address", 'h', 28, GRAY, P(u, 0.02, 0.1), 'l'); text(60, 255, "192.168.1.15", 'b', 36, INK, P(u, 0.04, 0.12), 'l')
    text(60, 365, "Subnet mask", 'h', 28, GRAY, P(u, 0.22, 0.3), 'l'); text(60, 405, "255.255.255.0", 'b', 36, INK, P(u, 0.24, 0.32), 'l')
    wnet = m*26; wh = m*9
    if u > 0.4: fill([(xb-6, 215), (xb+wnet-m*0.3, 215), (xb+wnet-m*0.3, 275), (xb-6, 275)], BLUE_P, (0, 0)); fill([(xb-6, 345), (xb+wnet-m*0.3, 345), (xb+wnet-m*0.3, 405), (xb-6, 405)], BLUE_P, (0, 0))
    if u > 0.52: fill([(xb+wnet-m*0.3, 215), (xb+wnet+wh+6, 215), (xb+wnet+wh+6, 275), (xb+wnet-m*0.3, 275)], ORANGE_P, (0, 0)); fill([(xb+wnet-m*0.3, 345), (xb+wnet+wh+6, 345), (xb+wnet+wh+6, 405), (xb+wnet-m*0.3, 405)], ORANGE_P, (0, 0))
    text(xb, 245, ipb, 'm', sz, INK, P(u, 0.06, 0.2), 'l'); text(xb, 375, mkb, 'm', sz, INK, P(u, 0.26, 0.4), 'l')
    text(xb+wnet/2, 455, "1s = network", 'b', 38, BLUE, P(u, 0.42, 0.52)); text(xb+wnet+wh/2, 455, "0s = host", 'b', 38, ORANGE, P(u, 0.54, 0.62))
    text(640, 530, "255.255.255.0: first 3 numbers = network, last = host", 'h', 34, INK, P(u, 0.68, 0.94))
def b17(t, u):
    text(640, 140, "192.168.1.15 /24", 'b', 84, INK, P(u, 0.02, 0.18))
    sq = 30
    for k in range(32):
        o = k//8; x = 139+k*sq+o*14; a = 0.2+k*0.007 if k < 24 else 0.46
        pb = P(u, a, a+0.04); draw_ic(ic_box, pb, x, 260, x+sq-2, 296, 200+k, BLUE_P if k < 24 else ORANGE_P, 4, 2.5)
    stroke(wob([(139, 315), (139, 330), (139+24*sq+28-2, 330), (139+24*sq+28-2, 315)], 16, 1), P(u, 0.36, 0.46), BLUE, 4)
    text(139+(24*sq+28)/2, 365, "24 bits = network", 'b', 38, BLUE, P(u, 0.36, 0.46))
    xh = 139+24*sq+42
    stroke(wob([(xh, 315), (xh, 330), (xh+8*sq-2, 330), (xh+8*sq-2, 315)], 17, 1), P(u, 0.48, 0.56), ORANGE, 4); text(xh+4*sq, 365, "8 bits = host", 'b', 34, ORANGE, P(u, 0.5, 0.58))
    text(640, 440, "/24  =  255.255.255.0", 'b', 54, GREEN, P(u, 0.5, 0.64))
    box(330, 485, 950, 555, YEL_P, P(u, 0.68, 0.78), 18, "CIDR notation: address + mask in one go", 32, 'h', P(u, 0.78, 0.96))
def b18(t, u):
    text(640, 125, "8 host bits: 2 to the power of 8 = 256 addresses", 'h', 36, INK, P(u, 0.1, 0.3))
    def row(y, a, fc, addr, name, desc, sd):
        box(110, y-38, 1170, y+38, fc, P(u, a, a+0.05), sd)
        if P(u, a, a+0.05) >= 1:
            text(140, y, addr, 'm', 32, INK, P(u, a+0.04, a+0.12), 'l'); text(520, y-12, name, 'b', 36, INK, P(u, a+0.06, a+0.14), 'l'); text(520, y+22, desc, 'h', 24, GRAY, P(u, a+0.1, a+0.18), 'l')
    row(215, 0.36, ORANGE_P, "192.168.1.0", "Network address", "all host bits 0: the network's own name", 220)
    row(395, 0.54, PURPLE_P, "192.168.1.255", "Broadcast address", "all host bits 1: talks to everyone at once", 221)
    row(305, 0.74, GREEN_P, "1.1 to .254", "254 usable addresses", "for real devices: laptops, phones, printers", 222)
    text(640, 505, "256 - 2 reserved = 254", 'b', 52, GREEN, P(u, 0.8, 0.96))
def b19(t, u):
    laptop(250, 330, P(u, 0.04, 0.16), 230); laptop(1030, 330, P(u, 0.1, 0.22), 231)
    text(250, 410, "192.168.1.10", 'h', 28, BLUE, P(u, 0.2, 0.3)); text(1030, 410, "192.168.1.12", 'h', 28, BLUE, P(u, 0.24, 0.34))
    draw_ic(ic_router, P(u, 0.14, 0.26), 640, 340, 232); text(640, 410, "switch / Wi-Fi", 'h', 24, GRAY, P(u, 0.26, 0.34))
    arrow((335, 330), (545, 335), P(u, 0.28, 0.36), GRAY, 3, 233); arrow((735, 335), (945, 330), P(u, 0.28, 0.36), GRAY, 3, 234)
    box(380, 130, 900, 200, YEL_P, P(u, 0.4, 0.5), 235, "same network part: 192.168.1", 32, 'h', P(u, 0.5, 0.64))
    packet(u, 0.68, 0.96, 1.2, (335, 330), (945, 330), "Hi there!", 'q', (0, -52))
    text(640, 520, "talk to each other directly", 'b', 44, GREEN, P(u, 0.72, 0.9))
def b20(t, u):
    laptop(150, 330, P(u, 0.04, 0.16), 240); text(150, 410, "192.168.1.10", 'h', 26, BLUE, P(u, 0.1, 0.2))
    draw_ic(ic_router, P(u, 0.4, 0.5), 600, 345, 241); text(600, 425, "Default gateway", 'b', 34, INK, P(u, 0.62, 0.72)); text(600, 462, "192.168.1.1  (your router)", 'h', 24, GRAY, P(u, 0.7, 0.8))
    draw_ic(ic_cloud, P(u, 0.14, 0.28), 1040, 330, 242, 150, 62); text(1040, 330, "Internet\n(other networks)", 'h', 30, BLUE, P(u, 0.26, 0.34))
    arrow((235, 330), (500, 335), P(u, 0.44, 0.52), GRAY, 3, 243); arrow((700, 335), (880, 330), P(u, 0.84, 0.9), GRAY, 3, 244)
    text(640, 170, "Not my network. I can't deliver this directly!", 'h', 32, RED, P(u, 0.3, 0.42)) if u < 0.5 else None
    packet(u, 0.5, 0.64, 0.7, (235, 330), (500, 335), "to 203.0.113.10", 'q', (0, -56))
    text(640, 540, "the gateway knows how to forward it further", 'b', 38, GREEN, P(u, 0.84, 1.0))
def b21(t, u):
    draw_ic(ic_cloud, P(u, 0.2, 0.32), 1020, 300, 250, 160, 66); text(1020, 300, "The whole\ninternet", 'h', 30, BLUE, P(u, 0.3, 0.38))
    text(1020, 400, "each public IP is unique", 'b', 32, BLUE, P(u, 0.36, 0.5))
    draw_ic(ic_building, P(u, 0.5, 0.6), 170, 300, 251); text(170, 395, "Your ISP", 'b', 34, INK, P(u, 0.56, 0.64))
    draw_ic(ic_router, P(u, 0.6, 0.7), 590, 320, 252); text(590, 395, "Public IP:  203.0.113.10", 'h', 28, GREEN, P(u, 0.68, 0.78))
    arrow((265, 310), (490, 320), P(u, 0.62, 0.7), GRAY, 3, 253); text(380, 285, "gives", 'h', 26, GRAY, P(u, 0.66, 0.72))
    arrow((690, 320), (860, 310), P(u, 0.78, 0.86), GREEN, 3.5, 254)
    text(640, 520, "this is how the rest of the world sees you", 'b', 40, ORANGE, P(u, 0.84, 1.0))
def house_tag(x, y, name, ip, p, sd):
    draw_ic(ic_house, p, x, y, sd); text(x, y+80, name, 'h', 26, INK, p)
def b22(t, u):
    house_tag(190, 230, "Home A", "", P(u, 0.04, 0.14), 260); house_tag(470, 230, "Home B", "", P(u, 0.1, 0.2), 261)
    text(190, 345, "192.168.1.10", 'b', 34, ORANGE, P(u, 0.36, 0.46)); text(470, 345, "192.168.1.10", 'b', 34, ORANGE, P(u, 0.42, 0.52))
    text(330, 410, "same address, no conflict!", 'b', 40, GREEN, P(u, 0.54, 0.64))
    text(330, 465, "these addresses never cross the internet", 'h', 26, GRAY, P(u, 0.62, 0.74))
    text(330, 140, "private: only inside your network", 'h', 28, BLUE, P(u, 0.1, 0.3))
    pb = P(u, 0.74, 0.8); draw_ic(ic_box, pb, 700, 130, 1230, 570, 262, (255, 253, 246))
    if pb >= 1:
        text(965, 180, "Private ranges", 'b', 44, ORANGE, P(u, 0.78, 0.84))
        for i, s in enumerate(["10.0.0.0 - 10.255.255.255", "172.16.0.0 - 172.31.255.255", "192.168.0.0 - 192.168.255.255"]):
            a = [0.82, 0.88, 0.94][i]; text(965, 280+i*85, s, 'm', 24, INK, P(u, a, a+0.06))
def b23(t, u):
    text(640, 135, "available public IPv4 addresses", 'h', 30, GRAY, P(u, 0.02, 0.1))
    pb = P(u, 0.04, 0.12); draw_ic(ic_box, pb, 200, 160, 1080, 230, 270, WHITE, 10)
    fr = 1-0.95*ease(P(u, 0.5, 0.72))
    if pb >= 1 and fr > 0: fill(rrect_pts(206, 166, 206+868*fr, 224, 8), GREEN_P if fr > 0.25 else (247, 205, 200), (0, 0))
    if u > 0.72: text(1160, 195, "EMPTY!", 'b', 40, RED, P(u, 0.72, 0.8))
    for i, w in enumerate(["Phones", "Laptops", "TVs", "Watches", "Cameras", "Cars"]):
        a = 0.14+i*0.06; x = 100+i*185
        box(x, 290, x+160, 345, [YEL_P, BLUE_P, GREEN_P, ORANGE_P, PURPLE_P, YEL_P][i], P(u, a, a+0.05), 271+i, w, 28)
    text(640, 400, "...more devices than addresses", 'h', 32, GRAY, P(u, 0.46, 0.58))
    box(170, 460, 590, 540, ORANGE_P, P(u, 0.8, 0.88), 280, "Fix 1:  NAT", 40, 'b', P(u, 0.84, 0.92)); box(690, 460, 1110, 540, GREEN_P, P(u, 0.86, 0.94), 281, "Fix 2:  IPv6", 40, 'b', P(u, 0.9, 0.98))
def b24(t, u): a8_(t, u)
def b25(t, u):
    text(280, 135, "Private (inside)", 'b', 38, ORANGE, P(u, 0.04, 0.12)); text(920, 135, "Public (outside)", 'b', 38, BLUE, P(u, 0.04, 0.12))
    stroke(wob([(100, 170), (1180, 170)], 290, 1), P(u, 0.06, 0.14), INK, 3)
    rows = [("192.168.1.10:51000", "203.0.113.10:40001"), ("192.168.1.11:52000", "203.0.113.10:40002"), ("192.168.1.12:53000", "203.0.113.10:40003")]
    for i, (a, b) in enumerate(rows):
        y = 235+i*75; s0 = 0.14+i*0.1
        text(130, y, a, 'm', 32, INK, P(u, s0, s0+0.08), 'l'); arrow((620, y), (700, y), P(u, s0+0.06, s0+0.1), GRAY, 3, 291+i); text(730, y, b, 'm', 32, INK, P(u, s0+0.08, s0+0.16), 'l')
    box(380, 445, 900, 505, YEL_P, P(u, 0.5, 0.58), 295, "port = a number after the colon (later video)", 26, 'h', P(u, 0.58, 0.72))
    if u > 0.78: fill([(730, 255), (730+mw(32)*13, 255), (730+mw(32)*13, 262), (730, 262)], YEL, (0, 0)); fill([(730, 330), (730+mw(32)*13, 330), (730+mw(32)*13, 337), (730, 337)], YEL, (0, 0)); fill([(730, 405), (730+mw(32)*13, 405), (730+mw(32)*13, 412), (730, 412)], YEL, (0, 0))
    text(640, 555, "one public IP for every device at home", 'b', 42, GREEN, P(u, 0.8, 0.98))
def b26(t, u):
    text(130, 170, "IPv4", 'b', 48, BLUE, P(u, 0.04, 0.12), 'l'); box(300, 140, 500, 200, BLUE_P, P(u, 0.1, 0.2), 300, "32 bits", 34, 'b', P(u, 0.2, 0.26))
    text(130, 285, "IPv6", 'b', 48, GREEN, P(u, 0.16, 0.24), 'l'); box(300, 255, 1100, 315, GREEN_P, P(u, 0.22, 0.34), 301, "128 bits", 34, 'b', P(u, 0.32, 0.4))
    text(640, 405, "about 340 undecillion addresses", 'b', 52, INK, P(u, 0.4, 0.62)); text(640, 462, "(a number with 39 digits)", 'h', 32, GRAY, P(u, 0.64, 0.76))
    text(640, 540, "enough for every grain of sand, with plenty left over", 'h', 34, ORANGE, P(u, 0.78, 0.98))
def b27(t, u):
    text(640, 125, "hexadecimal: digits 0-9 and letters a-f", 'h', 32, GRAY, P(u, 0.02, 0.26))
    sz = 40; full = "2001:0db8:0000:0000:0000:0000:0000:0001"; step1 = "2001:db8:0:0:0:0:0:1"
    text(640, 215, full, 'm', sz, INK, P(u, 0.06, 0.3))
    wfull = mw(sz)*len(full); xs = 640-wfull/2
    stroke(wob([(xs, 245), (xs, 258), (xs+wfull, 258), (xs+wfull, 245)], 310, 1), P(u, 0.3, 0.42), ORANGE, 4); text(640, 290, "8 groups, separated by colons", 'b', 34, ORANGE, P(u, 0.32, 0.46))
    text(640, 370, step1, 'm', sz, INK, P(u, 0.5, 0.62)); text(640, 412, "drop the leading zeros in each group", 'h', 28, BLUE, P(u, 0.52, 0.68))
    text(640, 485, "2001:db8::1", 'm', 54, INK, P(u, 0.72, 0.86)); text(640, 545, ":: replaces a run of zero groups (only once!)", 'h', 30, GREEN, P(u, 0.8, 0.98))
def b28(t, u):
    for i, (y, fc, nm, sub, col) in enumerate([(160, BLUE_P, "IPv4", "private addresses + NAT keep it working", BLUE), (350, GREEN_P, "IPv6", "growing every year", GREEN)]):
        a = 0.06+i*0.14; pb = P(u, a, a+0.08); draw_ic(ic_box, pb, 120, y, 1160, y+120, 320+i, fc, 16)
        if pb >= 1:
            text(180, y+60, nm, 'b', 60, col, P(u, a+0.08, a+0.16), 'l'); text(420, y+60, sub, 'h', 32, INK, P(u, a+0.1, a+0.2), 'l')
            for k in range(6):
                x = 140+((t*90+k*170+i*60) % 1000)
                if x < 1140: CTX.d.ellipse([(x-8)*S, (y+102)*S, (x+8)*S, (y+118)*S], fill=col)
    text(640, 540, "as a beginner, focus on IPv4 first", 'b', 44, ORANGE, P(u, 0.72, 0.92))
def b29(t, u):
    pa = P(u, 0.06, 0.14); draw_ic(ic_box, pa, 70, 110, 620, 540, 330, YEL_P, 16)
    pb = P(u, 0.5, 0.58); draw_ic(ic_box, pb, 660, 110, 1210, 540, 331, BLUE_P, 16)
    if pa >= 1:
        text(345, 160, "Static", 'b', 56, INK, P(u, 0.12, 0.2)); text(345, 235, "typed in by hand", 'h', 34, INK, P(u, 0.16, 0.26)); text(345, 285, "stays the same", 'h', 34, INK, P(u, 0.24, 0.34))
        text(345, 350, "servers, printers...", 'h', 32, ORANGE, P(u, 0.36, 0.5)); draw_ic(ic_rack, P(u, 0.4, 0.5), 345, 450, 332, WHITE)
    if pb >= 1:
        text(935, 160, "Dynamic", 'b', 56, INK, P(u, 0.56, 0.64)); text(935, 235, "given automatically", 'h', 34, INK, P(u, 0.6, 0.7)); text(935, 285, "may change over time", 'h', 34, INK, P(u, 0.68, 0.76))
        text(935, 350, "phones, laptops...", 'h', 32, ORANGE, P(u, 0.8, 0.92)); laptop(935, 440, P(u, 0.82, 0.92), 333)
def b30(t, u):
    laptop(130, 300, P(u, 0.04, 0.14), 340); draw_ic(ic_router, P(u, 0.1, 0.2), 1150, 300, 341)
    text(130, 365, "your laptop", 'h', 24, GRAY, P(u, 0.12, 0.2)); text(1150, 365, "router = DHCP server", 'h', 24, GRAY, P(u, 0.16, 0.26))
    text(640, 100, "DHCP = Dynamic Host Configuration Protocol", 'h', 30, GRAY, P(u, 0.02, 0.16))
    msgs = [("D", "D = Discover: is anyone there?", 1, 0.34, 0.46, BLUE), ("O", "O = Offer: you can have 192.168.1.15", -1, 0.5, 0.62, ORANGE), ("R", "R = Request: yes please!", 1, 0.66, 0.76, BLUE), ("A", "A = Acknowledge: it's yours", -1, 0.8, 0.9, GREEN)]
    for i, (L, s, d, a, b, c) in enumerate(msgs):
        y = 170+i*88; p0, p1 = ((270, y), (1010, y)) if d == 1 else ((1010, y), (270, y))
        arrow(p0, p1, P(u, a, b), c, 4, 350+i)
        text(640, y-26, s, 'h', 28, INK, P(u, a, b))
        text(630, y+0, "", 'h', 20) if False else None
    text(640, 540, "D - O - R - A", 'b', 60, ORANGE, P(u, 0.93, 1.0))
def b31(t, u):
    laptop(170, 200, P(u, 0.02, 0.1), 360); text(170, 262, "192.168.1.15", 'h', 24, BLUE, P(u, 0.08, 0.16))
    draw_ic(ic_clock, P(u, 0.1, 0.2), 450, 190, 361, 50); text(560, 190, "a lease: often a day or more", 'h', 30, INK, P(u, 0.18, 0.34), 'l')
    pb = P(u, 0.24, 0.32); draw_ic(ic_box, pb, 140, 330, 1140, 390, 362, WHITE, 10)
    if pb >= 1:
        fr = P(u, 0.32, 0.5)*0.85 if u < 0.5 else (0.85 if u < 0.62 else 0.0)
        if u >= 0.62: fr = P(u, 0.62, 0.66)*0.15
        if fr > 0: fill(rrect_pts(146, 336, 146+988*fr, 384, 8), ORANGE_P, (0, 0))
    if 0.46 < u < 0.64: bubble(1000, 285, "Renew, please!", WHITE, BLUE, 26)
    if u > 0.62: text(640, 360, "renewed", 'b', 32, GREEN, P(u, 0.62, 0.68))
    pp = P(u, 0.68, 0.76); draw_ic(ic_box, pp, 450, 450, 830, 540, 363, PURPLE_P, 12)
    if pp >= 1: text(640, 495, "address pool", 'b', 36, INK, P(u, 0.74, 0.8))
    if 0.76 < u < 0.9: f = ease(P(u, 0.76, 0.88)); bubble(170+(640-170)*f, 285+(495-285)*f, "192.168.1.15", WHITE, GREEN, 24)
    text(1000, 495, "device leaves:\nthe address is free", 'h', 26, GRAY, P(u, 0.7, 0.8)); text(1000, 565, "so it can change!", 'b', 40, ORANGE, P(u, 0.9, 1.0))
def b32(t, u):
    laptop(260, 330, P(u, 0.04, 0.14), 130)
    loop = [(262+85*math.cos(math.radians(th)), 222+72*math.sin(math.radians(th))) for th in range(40, -221, -10)]; pl = P(u, 0.14, 0.26)
    stroke(wob(loop[:-1], 131, 0.8, step=60), pl, ORANGE, 4); arrow(loop[-2], loop[-1], 1 if pl >= 1 else 0, ORANGE, 4, 132)
    text(260, 112, "127.0.0.1", 'b', 40, ORANGE, P(u, 0.04, 0.16)); text(260, 415, "localhost = this computer", 'b', 34, INK, P(u, 0.24, 0.4)); text(260, 455, "(no network needed)", 'h', 26, GRAY, P(u, 0.5, 0.62))
    pt = P(u, 0.58, 0.68); term(560, 150, 1230, 420, pt, 133)
    if pt >= 1:
        text(590, 225, "$ ping 127.0.0.1", 'm', 24, GREEN_T, P(u, 0.7, 0.78), 'l'); text(590, 285, "64 bytes from 127.0.0.1: time=0.04 ms", 'm', 22, WHITE, P(u, 0.78, 0.86), 'l')
        text(590, 330, "64 bytes from 127.0.0.1: time=0.05 ms", 'm', 22, WHITE, P(u, 0.86, 0.94), 'l'); text(1200, 395, "(illustrative output)", 'h', 20, GREY_T, P(u, 0.92, 0.98), 'r')
def b33(t, u):
    pa = P(u, 0.1, 0.18); draw_ic(ic_box, pa, 70, 130, 620, 540, 370, GREEN_P, 16)
    if pa >= 1:
        text(345, 215, "0.0.0.0", 'b', 80, INK, P(u, 0.14, 0.26)); text(345, 305, "any address, or\nnot known yet", 'h', 34, INK, P(u, 0.26, 0.42)); text(345, 420, "you will see it in\nserver settings", 'h', 30, GRAY, P(u, 0.42, 0.52))
    pb = P(u, 0.5, 0.58); draw_ic(ic_box, pb, 660, 130, 1210, 540, 371, ORANGE_P, 16)
    if pb >= 1:
        text(935, 215, "169.254.x.x", 'b', 76, INK, P(u, 0.54, 0.64)); text(935, 300, "asked DHCP: no answer", 'h', 32, RED, P(u, 0.64, 0.74)); text(935, 350, "so it gave itself one", 'h', 32, INK, P(u, 0.74, 0.84))
        text(935, 450, "a clue: something is wrong\nwith the network", 'b', 34, RED, P(u, 0.88, 1.0))
def b34(t, u):
    draw_ic(ic_building, P(u, 0.04, 0.14), 150, 190, 380); text(150, 285, "Your ISP", 'b', 32, INK, P(u, 0.1, 0.2))
    draw_ic(ic_router, P(u, 0.14, 0.24), 460, 200, 381); text(460, 275, "203.0.113.10", 'h', 28, GREEN, P(u, 0.2, 0.3)); arrow((245, 190), (360, 200), P(u, 0.14, 0.22), GRAY, 3, 382)
    text(300, 360, "At home: usually dynamic", 'b', 36, BLUE, P(u, 0.26, 0.4)); text(300, 405, "can change when the router restarts", 'h', 26, GRAY, P(u, 0.36, 0.5))
    text(300, 475, "Businesses: often a paid static IP", 'b', 32, ORANGE, P(u, 0.5, 0.66))
    pb = P(u, 0.64, 0.72); draw_ic(ic_box, pb, 700, 120, 1230, 550, 383, WHITE, 14)
    if pb >= 1:
        stroke(wob(ell_pts(965, 250, 95, 95, 28), 384, 1.2, closed=True), P(u, 0.7, 0.78), GRAY, 3.5)
        fill(ell_pts(965, 240, 14, 14, 12), RED, (0, 0)) if u > 0.76 else None
        text(965, 380, "roughly your area + provider", 'h', 28, INK, P(u, 0.72, 0.82))
        text(880, 455, "Your name?", 'h', 30, INK, P(u, 0.84, 0.9), 'c'); cross(1050, 455, P(u, 0.88, 0.94), 5)
        text(880, 505, "Exact home address?", 'h', 28, INK, P(u, 0.9, 0.96), 'c'); cross(1130, 505, P(u, 0.94, 1.0), 6)
def b35(t, u):
    a11_(t, u)
    text(640, 568, "On a Mac: Wi-Fi network settings", 'h', 28, GRAY, P(u, 0.78, 0.96))
def b36(t, u):
    laptop(130, 330, P(u, 0.04, 0.14), 390); text(130, 410, "192.168.1.15\n(private)", 'h', 26, ORANGE, P(u, 0.1, 0.3))
    draw_ic(ic_router, P(u, 0.2, 0.3), 560, 340, 391); arrow((215, 330), (470, 335), P(u, 0.24, 0.32), GRAY, 3, 392)
    draw_ic(ic_cloud, P(u, 0.34, 0.44), 1040, 340, 393, 150, 62); text(1040, 340, "Internet", 'b', 38, BLUE, P(u, 0.42, 0.5)); arrow((660, 340), (880, 340), P(u, 0.36, 0.44), GRAY, 3, 394)
    text(560, 420, "203.0.113.10\n(public)", 'h', 26, GREEN, P(u, 0.62, 0.8))
    box(760, 130, 1230, 200, WHITE, P(u, 0.34, 0.44), 395, "what is my IP", 32, 'h', P(u, 0.44, 0.56));
    if 0.6 < u: bubble(1000, 245, "Your IP: 203.0.113.10", GREEN_P, GREEN, 26)
    text(640, 540, "different addresses, and that's normal", 'b', 44, INK, P(u, 0.86, 1.0))
def b37(t, u):
    term(140, 110, 1140, 520, P(u, 0.02, 0.1), 400)
    if P(u, 0.02, 0.1) >= 1:
        text(180, 180, "$ ping 192.168.1.1", 'm', 28, GREEN_T, P(u, 0.12, 0.22), 'l')
        for k in range(3): text(180, 230+k*44, "64 bytes from 192.168.1.1: time=%d ms" % (2+k//2+(k % 2)), 'm', 26, WHITE, P(u, 0.36+k*0.06, 0.42+k*0.06), 'l')
        text(180, 390, "$ ping 192.168.1.99", 'm', 28, GREEN_T, P(u, 0.56, 0.64), 'l'); text(180, 440, "Request timed out.", 'm', 28, (255, 120, 110), P(u, 0.66, 0.78), 'l')
        text(1110, 495, "(illustrative output)", 'h', 20, GREY_T, P(u, 0.9, 1.0), 'r')
    text(1000, 240, "reply = reachable\ntime = how fast", 'h', 28, GREEN_T, P(u, 0.46, 0.58), 'r')
    text(1000, 360, "no reply = something\nis wrong", 'h', 28, (255, 160, 150), P(u, 0.68, 0.8), 'r')
def b38(t, u):
    pa = P(u, 0.06, 0.12); draw_ic(ic_box, pa, 70, 110, 610, 480, 410, PURPLE_P, 16)
    pb = P(u, 0.36, 0.42); draw_ic(ic_box, pb, 670, 110, 1210, 480, 411, BLUE_P, 16)
    if pa >= 1:
        text(340, 155, "MAC address", 'b', 48, INK, P(u, 0.1, 0.18)); draw_ic(ic_chip, P(u, 0.14, 0.22), 340, 240, 412)
        text(340, 305, "00:00:5E:00:53:2A", 'm', 28, INK, P(u, 0.2, 0.28)); text(340, 355, "built into the network card\nnormally stays the same", 'h', 28, INK, P(u, 0.24, 0.38))
        text(340, 435, "like your NAME", 'b', 38, PURPLE_P if False else (120, 80, 170), P(u, 0.6, 0.7))
    if pb >= 1:
        text(940, 155, "IP address", 'b', 48, INK, P(u, 0.4, 0.46)); draw_ic(ic_house, P(u, 0.44, 0.52), 940, 245, 413)
        text(940, 330, "assigned by the network\ncan change", 'h', 28, INK, P(u, 0.46, 0.58))
        text(940, 435, "like your CURRENT ADDRESS", 'b', 34, BLUE, P(u, 0.68, 0.78))
    text(640, 545, "names stay with you, addresses change when you move", 'b', 38, ORANGE, P(u, 0.82, 1.0))
def b39(t, u):
    items = [("An IP address is a person", "Fact: it identifies a connection"), ("An IP shows my exact home", "Fact: only a rough area"), ("Private IPs must be unique worldwide", "Fact: reused in millions of homes"), ("Changing my IP makes me safe", "Fact: it only changes what others see")]
    for i, (m_, f_) in enumerate(items):
        y = 150+i*110; a = 0.06+i*0.22
        pm = P(u, a, a+0.05); box(50, y-38, 620, y+38, (250, 225, 222), pm, 420+i, m_, 28)
        if pm >= 1: stroke(wob([(70, y), (600, y)], 430+i, 1), P(u, a+0.05, a+0.1), RED, 3)
        arrow((635, y), (680, y), P(u, a+0.08, a+0.11), GRAY, 3, 440+i)
        box(695, y-38, 1235, y+38, GREEN_P, P(u, a+0.1, a+0.15), 450+i, f_, 28)
def b40(t, u):
    qs = [("1. How many numbers in an IPv4 address?", "Four", 0.1), ("2. Largest value of one octet?", "255", 0.24), ("3. Which address means this computer?", "127.0.0.1", 0.36), ("4. What does DHCP do?", "Hands out addresses automatically", 0.52), ("5. What does NAT let you do?", "Share one public address", 0.7)]
    for i, (q, a_, s0) in enumerate(qs):
        y = 160+i*88
        text(60, y, q, 'h', 30, INK, P(u, s0, s0+0.06), 'l')
        text(640, y+34, a_, 'b', 36, GREEN, P(u, s0+0.07, s0+0.12), 'l') if False else None
        text(780, y, a_, 'b', 34, GREEN, P(u, s0+0.08, s0+0.14), 'l')
def b41(t, u):
    items = [("An IP address = a label so packets find the device", BLUE_P), ("IPv4: 4 octets, 32 bits    |    IPv6: 128 bits", GREEN_P), ("Subnet mask / CIDR: network part + host part", PURPLE_P), ("Private IPs stay inside, NAT shares one public IP", ORANGE_P), ("DHCP hands out dynamic IPs (static = by hand)", YEL_P), ("Tools: ipconfig / ip addr to look, ping to test", BLUE_P)]
    for i, (s, c) in enumerate(items):
        a = 0.04+[0, 0.14, 0.3, 0.44, 0.64, 0.78][i]; pb = P(u, a, a+0.07); box(90, 100+i*82, 1190, 165+i*82, c, pb, 460+i)
        if pb >= 1: text(640, 132+i*82, s, 'h', 32, INK, P(u, a+0.07, a+0.14))
def b42(t, u):
    text(640, 110, "Next video: how DNS works", 'b', 66, INK, P(u, 0.18, 0.36))
    box(90, 200, 430, 290, BLUE_P, P(u, 0.36, 0.44), 470, "example.com", 44, 'b', P(u, 0.44, 0.5)); arrow((445, 245), (530, 245), P(u, 0.48, 0.54), INK, 4, 471)
    box(540, 190, 740, 300, YEL_P, P(u, 0.5, 0.58), 472, "DNS", 64, 'b', 1.0); arrow((755, 245), (840, 245), P(u, 0.58, 0.64), INK, 4, 473)
    box(850, 200, 1190, 290, GREEN_P, P(u, 0.62, 0.7), 474, "203.0.113.10", 44, 'b', P(u, 0.68, 0.76))
    text(640, 350, "names  ->  IP addresses", 'h', 34, GRAY, P(u, 0.6, 0.72))
    box(200, 440, 600, 520, ORANGE_P, P(u, 0.74, 0.82), 475, "Like this video", 38, 'b', P(u, 0.8, 0.88)); box(680, 440, 1080, 520, GREEN_P, P(u, 0.8, 0.88), 476, "Subscribe for more", 38, 'b', P(u, 0.86, 0.94))

SC = {f"b{i}": globals()[f"b{i}"] for i in range(1, 43)}
H = {2: "Why do we need addresses?", 3: "What does IP mean?", 4: "Data travels in packets", 5: "Source and destination", 6: "Postal system vs networks", 7: "IPv4: four numbers", 8: "Is it valid?", 9: "Binary: bits", 10: "Bytes and place values", 11: "192 in binary", 12: "10 and 255 in binary", 13: "32 bits in total", 14: "Same address, two forms", 15: "Network part + host part", 16: "The subnet mask", 17: "CIDR: the slash number", 18: "Usable addresses in a /24", 19: "Same network", 20: "Reaching other networks", 21: "Public IP addresses", 22: "Private IP addresses", 23: "Running out of IPv4", 24: "NAT: sharing one public IP", 25: "The NAT table", 26: "IPv6: a much bigger space", 27: "Writing IPv6 addresses", 28: "IPv4 and IPv6 together", 29: "Static vs dynamic", 30: "DHCP: DORA", 31: "DHCP leases", 32: "Special address: localhost", 33: "More special addresses", 34: "Where public IPs come from", 35: "Find your own IP", 36: "Private vs public: what you see", 37: "ping: is it reachable?", 38: "IP address vs MAC address", 39: "Myths vs facts", 40: "Quick quiz", 41: "Recap"}
HEAD = {f"b{k}": v for k, v in H.items()}
