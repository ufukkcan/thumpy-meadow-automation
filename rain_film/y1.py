"""2. Kapiyi kapat! + 3. sarki: It's Raining in the House"""
from yagmur import *
import film as F
from zaman import S, V
KG = 985                                                        # oyuncularin zemini


def ustu(w, x, y, s, face=1):
    """bulutun x'i, carpma y'si, bulut y'si"""
    return x + face * {"T": 62, "P": 24, "M": 48, "B": 0}[w] * s, y - TEPE[w] * s + 14, y - TEPE[w] * s - 205


# ------------------------------------------------ KAPIYI KAPAT
def k1(c, q):
    """Blip snorkelle kosar, yagmurun altina uzanir: Lovely!"""
    f = q.f; u = seg(f, 6, 44); yat = back(seg(f, 50, 62), 1.2)
    c.save(); cam(c, lerp(960, 1010, k_(f, 30, 70)), lerp(560, 575, k_(f, 30, 70)), lerp(1.0, 1.1, k_(f, 30, 70))); cayir(c, 0, q.g, yol=False)
    X, Y0 = 800, KG; bx, yb, by = ustu("T", X, Y0, 1.15); by += 8
    tut(c, q, "T", X, Y0, 1.15, "bezgin", .8, look=(.05, -.75) if f < 40 else (.7, .5)); islak(c, X, Y0, 1.15, "T", f)
    x = lerp(2150, 1190, u)
    if f < 48:
        hh = zipla(f, 13, 110) if u < 1 else 0; A(c, q, "B", x, Y0 + 20, 1.15, "cosku", face=-1, h=hh); snorkel(c, x, Y0 + 20 - hh, 1.15, -1)
    else:
        simit(c, q, 1190, Y0 + 30 - 90 * math.sin(seg(f, 48, 60) * math.pi), 1.05, 1, "cosku" if f < 62 else "huzur"); yagmur(c, 1080, by + 70, Y0 - 130, 120, f, 9, 10, 26)
    BY(c, q, bx, by, yb, .95, "mutlu", 1.0, 100, look=(.3 * u, .75)); c.restore()


def k2(c, q):
    """Super Pip pozu"""
    f = q.f; a = back(seg(f, 0, 12)); rays(c, 960, 620, 0x59c1ff, 0x7fd0ff, f * .012)
    for k in range(9): c.drawPath(ov(200 * k + 60, 1090, 170, 90), fill(C(0x8fe07a)))
    A(c, q, "M", 1560, 1130, 1.9, "gul", face=-1, look=(.7, -.1), golge=False)
    A(c, q, "P", 860, lerp(1700, 1060, a), 3.5, "kararli" if f < 60 else "cosku", golge=False, wind=1, look=(.2, -.15), hn=(0, 0), hf=(0, 62 + 10 * math.sin(f * .3)), sq=wob(f, 10, -.08, 9, 8))
    if f > 8: isik(c, 860, 640, f, 8, 430, 0xffffff)


def gecis(c, q, a, b, xa, xb, sa, sb, fa, fb, f0, k, ea, eb, yb_=KG, cs=.95, once=None, e2=None, cam_=None, g0=1.0):
    """a saksiyi b'ye verir; bulut saksinin ardindan kayar, FOS. f0: el degistirme karesi"""
    f = q.f; u = ease(seg(f, f0, f0 + 9)); v = back(seg(f, f0 + 9, f0 + 22), 1.4); fos = f >= f0 + 24
    c.save(); cam(c, *(cam_ or ((xa + xb) / 2 + 20, 620, 1.18)), 0, sars_(f, (f0 + 24,), 5), f); cayir(c, 0, q.g, yol=False)
    if once: once(c, q)
    Ea = ea if f < f0 + 12 else "saskin"; lk = (.8, -.45) if f >= f0 + 12 else (.8, .3)
    if fos and b == "M": kb = dict(kabar=1.25 * back(seg(f, f0 + 26, f0 + 40)))
    else: kb = {}
    Eb = eb if not fos else (e2 or "bezgin")
    pz = lambda w, on: {} if on else dict(T=J("T", "goster"), P=J("P", "goster"), M=J("M", "goster"), B=J("B", "goster"))[w]
    if a != "B" and f < f0 + 30: islak(c, xa, yb_, sa, a, f)
    tut(c, q, a, xa, yb_, sa, Ea, k, fa, saks=False, look=lk, **(pz(a, f < f0 + 3) if f < f0 + 12 else (dict(hn=(0, 0), hf=(0, 0)))))
    tut(c, q, b, xb, yb_, sb, Eb, k, fb, saks=False, **({} if fos else dict(look=(.7, .2))), **kb, **(pz(b, f > f0 + 6) if f > f0 - 8 else dict(hn=(0, 0), hf=(0, 0))))
    pa, pb = el(a, xa, yb_, sa, fa), el(b, xb, yb_, sb, fb)
    saksi(c, lerp(pa[0], pb[0], u), lerp(pa[1], pb[1], u) - 70 * math.sin(u * math.pi), lerp(pa[2], pb[2], u), k, q.g)
    if fos: islak(c, xb, yb_, sb, b, f)
    ba, bb = ustu(a, xa, yb_, sa, fa), ustu(b, xb, yb_, sb, fb)
    bx, by = lerp(ba[0], bb[0], v), max(118, lerp(ba[2], bb[2], ease(seg(f, f0 + 9, f0 + 22))))
    if f < f0 + 9: g = g0; yy = ba[1]
    elif not fos: g = 0; yy = bb[1]
    else: g = 1.7 if f < f0 + 42 else 1.0; yy = bb[1]
    yagdir(c, f, bx, by + 60 * cs, yy, cs, g, 92); drizzle(c, bx, by, cs, "mutlu" if f < f0 or fos else "merak", q.g, face=1 if xb > xa else -1, look=(.5, .8), kay=(.25 if xb > xa else -.25) * math.sin(seg(f, f0 + 9, f0 + 22) * math.pi), sq=wob(f, f0 + 22, .1, 9, 7), hrot=0)
    c.restore()


def blipyat(c, q): simit(c, q, 1500, KG + 10, .85)


def k3(c, q): gecis(c, q, "T", "P", 640, 1130, 1.15, 1.3, 1, -1, 30, 1.0, "bezgin", "gul", once=blipyat)


def k4(c, q):
    """Pip yakin: Hey! Now it's me!"""
    f = q.f; c.save(); cam(c, 1010, 760, lerp(1.75, 1.95, f / q.n), 0, sars_(f, (0,), 5), f); cayir(c, 0, q.g, yol=False)
    tut(c, q, "T", 560, KG, 1.15, "gul" if f > 26 else "saskin", 1, saks=False, look=(.9, .1), hn=(0, 0), hf=(0, 0)); tut(c, q, "P", 1060, KG, 1.3, "sok" if f < 8 else "bagir", 1.05, look=(.1, -.6), wind=.1); islak(c, 1060, KG, 1.3, "P", f)
    a = ustu("P", 1060, KG, 1.3); BY(c, q, a[0], a[2] - 6, a[1], .95, "sevinc", 1.4, 88, look=(.1, .8)); c.restore()


def k5(c, q): gecis(c, q, "P", "M", 700, 1160, 1.3, 1.2, 1, -1, 12, 1.1, "eyvah", "merak", e2="sok")
def k6(c, q): gecis(c, q, "M", "B", 700, 1200, 1.2, 1.35, 1, -1, 10, 1.2, "eyvah", "mutlu", e2="cosku", once=lambda c, q: None)


def k7(c, q):
    """sicak patates: saksi ucar, bulut bir o yana bir bu yana"""
    f = q.f; XS = dict(T=330, P=760, M=1160, B=1600); SC = dict(T=1.12, P=1.3, M=1.15, B=1.3); FC = dict(T=1, P=1, M=-1, B=-1)
    SR = "BTPMTBP" + "T"; per = 13; i = min(int(f // per), len(SR) - 2); u = ease(cl((f - i * per) / 9)); kim, onceki = SR[i + 1], SR[i]
    c.save(); cam(c, 960, 590, 1.02, 0, sars_(f, [per * (j + 1) for j in range(7)], 4), f); cayir(c, 0, q.g, yol=False)
    pa, pb = el(onceki, XS[onceki], KG, SC[onceki], FC[onceki]), el(kim, XS[kim], KG, SC[kim], FC[kim])
    px, py = lerp(pa[0], pb[0], u), lerp(pa[1], pb[1], u) - 330 * math.sin(u * math.pi)
    v = ease(cl((f - i * per - 3) / 9)); ua, ub = ustu(onceki, XS[onceki], KG, SC[onceki], FC[onceki]), ustu(kim, XS[kim], KG, SC[kim], FC[kim])
    bx, by = lerp(ua[0], ub[0], v), max(120, lerp(ua[2], ub[2], v))
    for w in "TPMB":
        has = w == kim and u > .8; yon = 1 if px > XS[w] else -1
        tut(c, q, w, XS[w], KG, SC[w], "sok" if has and w != "B" else "cosku" if w == "B" else "eyvah", 1.3, yon if not has else FC[w], saks=False, h=0 if not has else 0, look=(.7, -.5), **({} if has else J(w, "kalk", f)), **(dict(kabar=.9) if w == "M" else {}))
    saksi(c, px, py, lerp(pa[2], pb[2], u), 1.3, q.g, rot=360 * u * (1 if pb[0] > pa[0] else -1) if u < 1 else 0)
    yagdir(c, f, bx, by + 58, ub[1] if v > .5 else ua[1], .95, 1.5 if v > .9 else .4, 90)
    drizzle(c, bx, by, .95, "gayret", q.g, face=1 if ub[0] > ua[0] else -1, kay=.35 * math.sin(v * math.pi) * (1 if ub[0] > ua[0] else -1), look=(.6, .7)); c.restore()


def k8(c, q):
    """Momo (siskin, sirilsiklam): Run to my house!"""
    f = q.f; hiz_zemin(c, f, 0x7fd0ff, 0x9adcff)
    A(c, q, "M", 900, 1330, 3.0, "eyvah" if f < 6 else "bagir", golge=False, kabar=.8, look=(.3, 0), hn=(40, -60), hf=(80, -110 - 8 * math.sin(f * .8)), dans=False, hrot=4 * math.sin(f * .5)); islak(c, 900, 1330, 3.0, "M", f, 10)
    yagdir(c, f, 980, -60, 560, 1.9, 1.0, 130)


def kac(c, q, z=1.0, cx=960, cy=560, yak=0.0, ek=None, tak=0, bas=0):
    """hepsi kosar, bulut pesinde"""
    f = q.f; cm = (q.g) * 30.0
    c.save(); cam(c, cx, cy, z, 0, 3, f); cayir(c, cm, f)
    if ek: ek(cm)
    bx = lerp(250, 380, yak) + 40 * math.sin(f * .13); by = 330 + 26 * math.sin(f * .4)
    drizzle(c, bx, by, .95, "gayret", q.g, face=1, kay=.28, look=(1, .3), hrot=8)
    for k in range(4):                                         # nefes nefese pufcuklar
        v = (f / 22 + k / 4) % 1; c.drawCircle(bx - 130 - 190 * v, by + 40 + 20 * math.sin(k * 3), 24 * (1 - v), fill(C(0xffffff), .8 * (1 - v)))
    yagmur(c, bx - 40, by + 70, 940, 80, f, 9, 10, 26)
    A(c, q, "M", 760, 958, 1.12, "eyvah", **mkosu(q.g)); 
    x, y = 1190, 985; tut(c, q, "T", x, y, 1.15, "eyvah", 1.4, **{**kosu(q.g), "hn": (66, 2 + 5 * math.sin(q.g * .57)), "hf": (44, 0), "lean": 8, "saks": True})
    A(c, q, "P", 1590, 1000, 1.3, "bagir", h=6, **pkosu(q.g)); hh = zipla(f + 5, 15, 120); A(c, q, "B", 470, 1010, 1.15, "cosku", h=hh, uzun=cl(hh / 70), dans=False); snorkel(c, 470, 1010 - hh, 1.15)
    fg(c, cm, 0x4fb85f, 1050); speed(c, f, 7, .35); c.restore()


def k9(c, q): kac(c, q, 1.0)


def k10(c, q):
    """bulut yakindan: ter icinde, dili disarida, pes etmez"""
    f = q.f; cm = q.g * 30.0; c.save(); cam(c, 960, 540, 1.0, 0, 4, f); cayir(c, cm, f, y=960, yol=False); y = 520 + 40 * math.sin(f * .45)
    drizzle(c, 900 + 30 * math.sin(f * .2), y, 3.0, "gayret", q.g, kay=.22, look=(.8, .1), op=.9, smile=.2, low=.1, yanak=1, dolu=.8, hrot=6)
    for k in range(5):
        v = (f / 18 + k / 5) % 1; dml(c, 640 - 380 * v, y - 130 - 90 * math.sin(v * 3) + 50 * k, 20, a=1 - v, rot=-60)
        v = (f / 26 + k / 5) % 1; c.drawCircle(420 - 420 * v, y + 90 + 40 * math.sin(k * 2.2), 70 * (1 - v), fill(C(0xffffff), .75 * (1 - v)))
    speed(c, f, 14, .5); c.restore()


def k18(c, q):
    """ici bos kutuk: hepsi gecer, bulut sikisir, POP"""
    f = q.f; PP = 84; c.save(); cam(c, 960, 580, 1.05, 0, sars_(f, (PP,), 10), f); cayir(c, 4200, q.g, yol=False); kutuk(c, 960, KG - 4, 1.15)
    for w, t0 in (("P", 0), ("T", 10), ("M", 22), ("B", 34)):
        u = (f - t0) / 46; x = lerp(-250, 2200, u); y = KG + 14; z = dict(T=.62, P=1.05, M=.75, B=1.05)[w] if 480 < x < 1430 else dict(T=1.1, P=1.25, M=1.1, B=1.15)[w]
        if -200 < x < 2150 and not (570 < x < 1340): A(c, q, w, x, y, z, "eyvah" if w != "B" else "cosku", **(kosu(q.g) if w == "T" else pkosu(q.g) if w == "P" else mkosu(q.g) if w == "M" else dict(h=zipla(f, 12, 60), dans=False)))
        if w == "T" and -200 < x < 2150 and not (570 < x < 1340): a = el("T", x, y, z); saksi(c, a[0], a[1], a[2], 1.4, q.g)
    if 36 < f < 62: drizzle(c, lerp(-200, 560, seg(f, 38, 60)), lerp(420, 830, seg(f, 38, 60)), .95, "gayret", q.g, kay=.25, look=(1, .3), sq=.3 * seg(f, 54, 60))
    kutuk(c, 960, KG - 4, 1.15, True); 
    if 62 <= f < PP: j = 1 + .5 * math.sin(f * 1.1); drizzle(c, 1370 + 8 * j, 832, .82, "sok" if f < 74 else "gayret", q.g, sq=-.12 * j, look=(.4, 0), golge=None)
    if f >= PP: v = seg(f, PP, q.n); drizzle(c, lerp(1400, 2150, v), 830 - 420 * math.sin(v * 1.9), 1.0, "sok" if v < .6 else "mutlu", f, hrot=360 * v, look=(.5, 0)); word(c, "POP!", 1400, 420, 190 * back(seg(f, PP, PP + 6)), 0xffffff, 0x3f5bb5, 8, 32)
    c.restore()


def k19(c, q):
    """dort ayakli cali: bulut baska yere bakar... yaprak ucu cikmis"""
    f = q.f; G = 78; c.save(); bz = lerp(1.0, 1.15, k_(f, 50, 80)); cam(c, 960, 600, bz); cayir(c, 5200, q.g, yol=False); sal = 2.4 * math.sin(f * .9) * (f < 40 or f > G)
    X = lerp(620, 960, seg(f, 0, 38)) if f < G else 960; [part(c, ov(X + dx, KG + 6 - 12 * abs(math.sin(f * .5 + dx)) * (f < 40), 44, 17), a, b, l, 6) for dx, a, b, l in ((-150, T.TB, T.TS, T.TL), (-50, T.BK, T.BKS, T.PL), (60, C(0x3f73c4), C(0x2f57a0), T.ML), (160, GB, GS, GL))]
    saksi(c, X + 50, KG - 268, 1.0, 1.7, q.g); cali(c, X, KG - 6, 1.25, sal); 
    if f > 14 and f < G + 6: [(T.eye(c, X + dx, KG - 120, 15, 18, {**T.D, "look": (.5 * math.sin(f * .2), -.6)}, C(0x6fd06a), C(0x24613a), 1, 4), T.eye(c, X + dx + 38, KG - 120, 15, 18, {**T.D, "look": (.5 * math.sin(f * .2), -.6)}, C(0x6fd06a), C(0x24613a), 1, 4)) for dx in (-150, 60)]
    u = ease(seg(f, 20, 48)); v = ease(seg(f, 62, 76)); dx = lerp(lerp(-200, 1420, u), X + 40, v); drizzle(c, dx, lerp(330, 380, v) + 10 * math.sin(f * .2), 1.0, "merak" if f < G else "sevinc", q.g, face=1 if f < 60 else -1, look=(.6 * math.sin(f * .25), .3) if f < 56 else (.2, .9))
    if f >= G: yagdir(c, f, dx, 445, KG - 300, 1.0, 1.7, 100)
    c.restore()


def ev_on(c, q, ac=0.0):
    """Momo'nun evi, buyuk on yuz. kapi x 780..1140, y 330..900. ac: 1 acik"""
    f = q.g; sky(c, 0x6fcbff, 0xd9f4ff); hills(c, 200, 700, 190, 420, 0xa6e3df, 0x8fd6c4); tree(c, 90, 900, 1.9, 0xff9ec4, 0xe87aa8); tree(c, 1850, 900, 1.8, 0xff9ec4, 0xe87aa8, kind=0)
    ln = C(0x6a4b6e); part(c, rr(330, 60, 1590, 910, 20), C(0xfff1d8), C(0xf0d6b0), ln, 9, (40, 0)); part(c, path(("M", 230, 130), ("Q", 600, 40, 760, -260), ("L", 1160, -260), ("Q", 1320, 40, 1690, 130)), C(0xff7f8f), C(0xdd5f78), ln, 9, (20, 10))
    for x in (550, 1370): pencere(c, x, 420, 230, 250, f, lambda: c.drawRect(R_(300, 200, 1600, 700), fill(C(0xffe9b8))), .3, 0xff8f9f)
    c.drawPath(rr(752, 292, 1168, 960, 60), fill(C(0xffffff))); c.drawPath(rr(752, 292, 1168, 960, 60), pen(ln, 8)); c.drawPath(rr(782, 326, 1138, 960, 44), fill(C(0xffe2a8)))
    grass(c, 0, 900, 0x9fe57f, 0x62bf62); c.drawPath(path(("M", 770, 900), ("L", 1150, 900), ("L", 1330, 1100), ("L", 590, 1100)), fill(C(0xf4dfae))); part(c, rr(740, 884, 1180, 916, 8), C(0xc9b8e0), C(0xa592c4), ln, 6)


def ev_kapi(c, k):
    """k 1 acik .. 0 kapali; menteseler sagda"""
    x1 = 1138; w = 356 * (1 - .86 * k); part(c, rr(x1 - w, 326, x1, 890, 26 * (1 - k) + 6), C(0x57b6e8), C(0x3a93c9), C(0x2b5a86), 8, (0, 0))
    if k < .5:
        m = w / 356
        for yy in (380, 630): c.drawPath(rr(x1 - w + 46 * m, yy, x1 - 46 * m, yy + 200, 16), pen(C(0x3a93c9), 11))
        c.drawCircle(x1 - w + 32, 640, 17, fill(C(0xffd83d))); c.drawCircle(x1 - w + 32, 640, 17, pen(C(0x2b5a86), 5))


def k11(c, q):
    """hepsi iceri dalar, kapi bulutun yuzune CAT"""
    f = q.f; CT = 62; c.save(); cam(c, 960, 590, lerp(1.0, 1.22, k_(f, 40, 70)), 0, sars_(f, (CT,), 20), f); ac = 1 if f < CT - 5 else 1 - cl((f - CT + 5) / 5); ev_on(c, q)
    c.save(); c.clipRect(R_(782, 100, 2400 if False else 1138, 1100)) if False else None
    for w, t0, s in (("P", 0, 1.2), ("T", 9, 1.1), ("M", 20, 1.1), ("B", 32, 1.1)):
        u = (f - t0) / 24
        if 0 <= u < 1:
            x = lerp(-150, 960, u); y = lerp(1010, 905, u); z = s * lerp(1.15, .82, u); al = 1 - cl((u - .82) / .18)
            c.saveLayer(None, fill(C(0xffffff), al)); A(c, q, w, x, y, z, "eyvah" if w != "B" else "cosku", **(kosu(q.g) if w == "T" else pkosu(q.g) if w == "P" else mkosu(q.g) if w == "M" else dict(h=zipla(f, 12, 70), dans=False)))
            if w == "T": a = el("T", x, y, z); saksi(c, a[0], a[1], a[2], 1.4, q.g)
            c.restore()
    c.restore(); ev_kapi(c, ac)
    if f < CT: u = seg(f, 26, CT); x, y, e, kw = lerp(-260, 930, u), lerp(420, 560, u), "gayret", dict(kay=.3, look=(1, .2), hrot=8)
    else: v = seg(f, CT + 16, q.n); x, y, e, kw = 960, 560 + 250 * v * v, "sok", dict(sq=-.42 * (1 - seg(f, CT + 8, CT + 18)), look=(0, 0), face=1, sis=.22, hrot=-8 * v)
    if f > 24: drizzle(c, x, y, 1.15, e, q.g, **kw)
    if CT <= f < CT + 26: word(c, "SLAM!", 1430, 300, 165 * back(seg(f, CT, CT + 6)), 0xffffff, 0x5a1f4a, 8, 34)
    if f >= CT: [dust(c, 960 + a, 880, f - CT, 1.3, 3) for a in (-160, 160)]
    c.restore()


def kapi_ic(c, f, sars=0):
    """kapinin ici, yakin (Momo'nun mutfagi). kapi x 620..1300"""
    c.drawRect(R_(-100, -100, W + 100, H + 100), grad(0, H, 0xfff0c4, 0xffdba6))
    for x in range(-100, W + 100, 170): c.drawRect(R_(x, -100, x + 85, H + 100), fill(C(0xfff7dc), .55))
    c.drawRect(R_(-100, 960, W + 100, H + 100), fill(C(0xe8b07c))); c.drawRect(R_(-100, 942, W + 100, 966), fill(C(0xffffff)))
    c.drawRect(R_(570, -100, 1350, 960), fill(C(0xffffff))); v = sars * 9 * math.sin(f * 2.7); part(c, rr(620 + v, -60, 1300 + v, 958, 10), C(0x57b6e8), C(0x3a93c9), C(0x2b5a86), 9, (0, 0))
    for y0, y1 in ((40, 420), (540, 900)): c.drawPath(rr(700 + v, y0, 1220 + v, y1, 24), pen(C(0x3a93c9), 14))


def k12(c, q):
    """kilit, surgu, sandalye, bir de Blip"""
    f = q.f; L = (8, 24, 42, 58); y = yas_(f, L); c.save(); cam(c, 960, 540, 1.0, 0, sars_(f, L, 7), f); kapi_ic(c, q.g, .5 if f > 66 and f % 24 < 8 else 0); ln = C(0x5a4a78)
    a = 90 * ease(seg(f, 3, 8)); part(c, ov(700, 480, 52, 52), C(0xffd83d), C(0xe8a91e), ln, 7, (8, 8)); c.save(); c.translate(700, 480); c.rotate(a); c.drawLine(-28, 0, 28, 0, pen(ln, 16)); c.restore()
    x = lerp(980, 560, back(seg(f, 17, 24))); part(c, rr(600, 214, 760, 306, 14), C(0xc7cede), C(0x9aa4b8), ln, 6); part(c, rr(x, 236, x + 330, 284, 22), C(0xe3e8f5), C(0xaab4c8), ln, 6, (0, 10)); part(c, rr(820, 214, 960, 306, 14), C(0xc7cede), C(0x9aa4b8), ln, 6)
    if f > 32:
        z = lerp(900, 0, out(seg(f, 32, 42))); c.save(); c.translate(1010 + z, 1010); c.rotate(-12); T1, T2 = C(0xd99a5a), C(0xb97a3c); TL_ = C(0x7a4a22)
        for x0, x1, y0, y1 in ((-170, -130, -560, 0), (110, 150, -560, 0)): part(c, rr(x0, y0, x1, y1, 12), T1, T2, TL_, 6)
        for yy in (-540, -440): part(c, rr(-170, yy, 150, yy + 54, 14), T1, T2, TL_, 6)
        part(c, rr(-200, -270, 180, -220, 16), T1, T2, TL_, 6); c.restore()
    if f > 48:
        h = lerp(700, 0, out(seg(f, 48, 58), 2)); A(c, q, "B", 990, 770 - h, 2.0, "mutlu" if f > 60 else "cosku", golge=False, look=(0, 0), sq=wob(f, 58, .16, 9, 8)); snorkel(c, 990, 770 - h, 2.0)
    c.restore()


def mutfak(c, q, z=1.0, cx=960, cy=560, sars=0, perde=0.0, disari=None):
    cam(c, cx, cy, z, 0, sars, q.f); m_mutfak(c, q.g, perde=perde, disari=disari)


def dogal(w): return {} if w != "M" else dict(kabar=.5)


def k13(c, q):
    """Ha! No rain in the house!"""
    f = q.f; c.save(); mutfak(c, q, lerp(1.15, 1.3, f / q.n), 940, 620)
    A(c, q, "M", 1330, KG - 5, 1.15, "gul", face=-1, look=(.6, 0), kabar=.5); A(c, q, "P", 1090, KG, 1.25, "gul", face=-1, look=(.7, -.2)); tut(c, q, "T", 660, KG, 1.2, "kurnaz" if f < 6 else "gul", 1.4, look=(.3, 0), lean=-7); A(c, q, "B", 1600, KG + 5, 1.15, "duz", face=-1); snorkel(c, 1600, KG + 5, 1.15, -1); c.restore()


def k14(c, q):
    """pencere: bulut cama yapisir; Pip perdeyi ceker"""
    f = q.f; pk = back(seg(f, 44, 54), 1.1); c.save(); cam(c, 700, 500, 1.55); u = back(seg(f, 6, 18), 1.3)
    ds = lambda: drizzle(c, 420, lerp(620, 330, u), .98, "merak" if f < 30 else "mutlu", q.g, look=(.3, .3), sis=.06, golge=None, hrot=0)
    m_mutfak(c, q.g, disari=ds, perde=pk); x = 860; A(c, q, "P", lerp(1500, x, out(seg(f, 18, 38))), 820, 1.5, "merak" if f < 34 else "kararli", face=-1, look=(.9, -.4), golge=False, hn=(0, 60 + 40 * pk), **(pkosu(q.g) if False else {})); c.drawRect(R_(560, 818, 1260, 1200), fill(C(0xa8703f))); c.drawRect(R_(540, 806, 1280, 838), fill(C(0xd99a5a))); c.restore()


def k15(c, q):
    """anahtar deligi: ince beyaz duman sizar"""
    f = q.f; c.save(); cam(c, 960, 540, lerp(1.0, 1.14, f / q.n)); c.drawRect(R_(-300, -300, 2300, 1400), fill(C(0x57b6e8))); [c.drawRect(R_(x, -300, x + 14, 1400), fill(C(0x3a93c9))) for x in (120, 1780)]; ln = C(0x7a4a12)
    part(c, rr(700, 90, 1220, 990, 70), C(0xffd83d), C(0xe8a91e), ln, 11, (18, 14)); part(c, ov(960, 270, 104, 104), C(0xffe98a), C(0xf0b01e), ln, 10, (14, 14))
    for y in (150, 930): [c.drawCircle(x, y, 16, fill(C(0xc98a12))) for x in (762, 1158)]
    c.drawPath(union(ov(960, 610, 74, 74), path(("M", 925, 640), ("L", 995, 640), ("L", 1024, 830), ("L", 896, 830))), fill(C(0x2b2140)))
    if f < 26 and f > 8: T.eye(c, 960, 610, 46, 52, {**T.D, "look": (.7 * math.sin(f * .5), .1), "big": 1}, C(0xffffff), C(0x3f5bb5), 1, 6)
    for k in range(34):                                        # duman
        t = f - 30 - k * 1.7
        if t > 0:
            v = t / 46; x = 960 + 60 * v * math.sin(v * 5 + k * .35) + 640 * v * v; y = 650 - 120 * math.sin(v * 2.4) - 260 * v * v; r = (20 + 95 * v) * (.8 + .5 * rnd(k, 4)); y += 46 * v * math.sin(k * 2.1)
            c.drawCircle(x, y, r + 5, fill(C(0xa9c6f5), .55)); 
    for k in range(34):
        t = f - 30 - k * 1.7
        if t > 0:
            v = t / 46; x = 960 + 60 * v * math.sin(v * 5 + k * .35) + 640 * v * v; y = 650 - 120 * math.sin(v * 2.4) - 260 * v * v; r = (20 + 95 * v) * (.8 + .5 * rnd(k, 4)); c.drawCircle(x, y + 46 * v * math.sin(k * 2.1), r, fill(C(0xffffff)))
    c.restore()


def k16(c, q):
    """rahatlamis dortlu; arkalarinda duman doner, toplanir, POF"""
    f = q.f; PF = 44; c.save(); mutfak(c, q, 1.12, 960, 600)
    if f < PF:
        u = f / PF
        for k in range(26):
            a = k * .55 + f * .32; r = lerp(330, 24, u) * (1 - k / 60); c.drawCircle(lerp(960, 770, u) + r * math.cos(a), 320 + .55 * r * math.sin(a), lerp(26, 62, u), fill(C(0xffffff), .9))
    else:
        t = f - PF; drizzle(c, 770, 320, 1.12 * back(seg(f, PF, PF + 8)), "sevinc" if t > 20 else "mutlu", q.g, hrot=16 * math.sin(t * 1.2) * math.exp(-t / 9), look=(0, .4))
        if t < 9: burst(c, 770, 320, 150 + 26 * t, 200 + 34 * t, 12, 0xffffff) if t < 3 else dust(c, 770, 360, t, 2.4, 5, 11, 0xffffff)
    for w, x, s, fc, e in (("T", 520, 1.12, 1, "huzur"), ("P", 830, 1.25, 1, "sakin"), ("M", 1140, 1.12, -1, "huzur"), ("B", 1440, 1.15, -1, "duz")):
        ee = e if f < PF + 10 else "saskin"; (tut(c, q, w, x, KG, s, ee, 1.4, fc, look=(0, 0) if f < PF + 26 else (.3, -.8)) if w == "T" else A(c, q, w, x, KG, s, ee, face=fc, look=(0, 0) if f < PF + 26 else (.3, -.8), **dogal(w)))
    snorkel(c, 1440, KG, 1.15, -1); c.restore()


def k17(c, q):
    """dort yuz: Oh no!"""
    f = q.f
    for i, (w, col) in enumerate((("T", 0xffc48a), ("P", 0x8fd0ff), ("M", 0xc3a8ff), ("B", 0xffb3d1))):
        c.save(); c.clipRect(R_(480 * i, 0, 480 * (i + 1), H)); c.drawRect(R_(480 * i, 0, 480 * i + 480, H), fill(C(col))); a = back(seg(f, i * 2, i * 2 + 8))
        x, y, s = {"T": (175, 1240, 2.35), "P": (215, 1000, 3.3), "M": (150, 1190, 2.75), "B": (240, 960, 2.9)}[w]
        A(c, q, w, 480 * i + x, y + 500 * (1 - a), s, "sok", golge=False, look=(.1, -.6), dans=False)
        if w == "B": snorkel(c, 480 * i + x, y + 500 * (1 - a), s)
        c.restore()
        if i: c.drawLine(480 * i, 0, 480 * i, H, pen(C(0xffffff), 16))


S(k1, 128, [(76, 1)], [*yag_fx(128, .5), (12, "hop", .4), (25, "hop", .4), (38, "hop", .4), (61, "plop", .7)], m="hafif")
S(k2, 84, [(12, 2)], [(2, "vup", .5), (10, "parlak", .4)])
S(k3, 92, [(4, 3)], [(0, "yagmur", .5), (32, "hop", .3), (40, "kay", .3), (54, "fos", .9), (60, "yagmur", .5)])
S(k4, 66, [(8, 4)], [*yag_fx(66, .5)])
S(k5, 74, [], [(14, "hop", .3), (22, "kay", .3), (36, "fos", .9), (38, "boing", .5), (44, "yagmur", .5)])
S(k6, 72, [], [(12, "hop", .3), (20, "kay", .3), (34, "fos", .9), (42, "kikir", .6), (42, "yagmur", .5)])
S(k7, 104, [], [(13 * j + a, b, v) for j in range(7) for a, b, v in ((0, "vup", .5), (12, "fos", .45))], m="kovala")
S(k8, 48, [(8, 5)], [(2, "sasir", .4)])
S(k9, 104, [], [*[(k, "pat", .3) for k in range(0, 104, 6)], (20, "hop", .3), (50, "hop", .3), (80, "hop", .3)])
S(k10, 62, [], [(4, "ohh", .5), (24, "ohh", .5), (44, "ohh", .5)])
S(k18, 112, [], [*[(k, "pat", .3) for k in range(0, 60, 6)], (60, "vicik", .7), (70, "gicir", .4), (84, "patlat", .9), (86, "islik_yukari", .4)])
S(k19, 104, [], [(4, "sil", .5), (14, "sil", .5), (24, "sil", .5), (66, "sasir", .4), (78, "fos", 1.0)], m="oyun")
S(k11, 104, [], [(0, "firla", .3), (9, "firla", .3), (20, "firla", .3), (62, "cat", 1.2), (80, "dus2", .5)], m="kovala")
S(k12, 86, [], [(8, "kilit", .9), (24, "kilit", .9), (24, "tak", .6), (42, "tak", .8), (58, "boing", .6), (72, "tak", .3)])
S(k13, 78, [(6, 6)], [], m="hafif")
S(k14, 78, [], [(8, "vicik", .7), (22, "pat", .3), (28, "pat", .3), (46, "perde", .8)])
S(k15, 92, [], [(9, "tik", .3), (32, "tis", .9), (60, "tis", .7)], m="sinsi")
S(k16, 96, [], [(4, "tis", .6), (44, "puf", .9), (46, "ding", .4)])
S(k17, 40, [(8, 7)], [(0, "tada", .3)], m="-")


# =============================================== IT'S RAINING IN THE HOUSE (vurus = 12 kare)
def tavan(c, q, x, yb, s=1.0, g=1.0, e="sevinc", y=230, w=100, **kw): BY(c, q, x, y, yb, s, e, g, w, **{"look": (.2, .7), **kw})
def vur(b, per=1.0): return math.exp(-((b % per) / per) * 5)            # vurusta 1, sonra soner


KAP = (("t", 560, 1.0), ("k", 800, .95), ("f", 1010, 1.15), ("c", 1200, 1.0), ("v", 1420, 1.0))


def kap(c, ad, x, y, s, f=0):
    if ad == "t": tencere(c, x, y, s, 0, False); c.drawPath(ov(x, y - 104 * s, 92 * s, 16 * s), fill(C(0x6fc6ff)))
    elif ad == "k": kase(c, x, y, s, hamur=0x6fc6ff)
    elif ad == "f": fincan(c, x, y, s)
    elif ad == "c": cizme(c, x, y, s, su_=1)
    else: kova(c, x, y, s)


KY = dict(t=104, k=120, f=96, c=128, v=120)


def ha1(c, q):
    """bulut tavanda gezer; herkes kap yetistirir"""
    f, b = q.f, q.b; c.save(); mutfak(c, q, 1.0, 960, 560); X = 960 + 520 * math.sin((b + 4) * .39 - 1.3); masa(c, 240, 620, 750); saksi(c, 430, 752, 1.1, 1.45, q.g)
    for w, dx, s, y, ad in (("T", -300, 1.12, KG, "k"), ("P", -40, 1.25, KG + 12, "f"), ("M", 250, 1.1, KG - 5, "t")):
        x = X + dx + 60 * math.sin(b * .8 + dx); d = math.cos((b + 4) * .39 - 1.3); fc = 1 if d > 0 else -1; kw = kosu(q.g) if w == "T" else pkosu(q.g) if w == "P" else mkosu(q.g)
        kw = {**kw, "hn": dict(T=(40, -200), P=(0, 130), M=(20, -160))[w], "hf": dict(T=(30, -190), P=(0, 60), M=(20, -170))[w], "lean": 4, "look": (.4, -.9)}; A(c, q, w, x, y, s, "eyvah" if w != "M" else "sok", face=fc, **kw)
        hx, hy_ = dict(T=(x + fc * 40 * s, y - 384 * s), P=(x + fc * 6 * s, y - 180 * s), M=(x + fc * 60 * s, y - 330 * s))[w]; kap(c, ad, hx, hy_, .85)
    A(c, q, "B", X + 470, KG + 12, 1.15, "cosku", dans=True, **J("B", "dans", f)); snorkel(c, X + 470, KG + 12 - 12 * 1.15 * abs(math.sin(b * math.pi)), 1.15); tavan(c, q, X, 640, 1.0, 1.2, y=205, kay=.2 * math.cos((b + 4) * .39 - 1.3)); c.restore()


def ha2(c, q):
    """kaplar sirayla calar: plink plonk"""
    b = q.b; c.drawRect(R_(0, 0, W, H), grad(0, H, 0xfff0c4, 0xffdba6)); [c.drawRect(R_(x, 0, x + 90, 820), fill(C(0xfff7dc), .6)) for x in range(-30, W, 180)]; c.drawRect(R_(0, 800, W, H), fill(C(0xe0a878))); c.drawRect(R_(0, 800, W, 818), fill(C(0xbf8452)))
    L = (("t", 260, 1.5), ("k", 640, 1.35), ("f", 990, 1.75), ("c", 1310, 1.55), ("v", 1680, 1.45)); sira = int((b * 2) % 5); u = (b * 2) % 1
    for k, (ad, x, s) in enumerate(L):
        p = u if k == sira else 1; sq = .10 * math.exp(-p * 6) * (k == sira); c.save(); c.translate(x, 930); c.scale(1 + sq, 1 - sq); kap(c, ad, 0, 0, s); c.restore(); top = 930 - KY[ad] * s
        if (k - 1) % 5 == sira: dml(c, x, lerp(-80, top - 20, u * u), 24)
        if k == sira:
            for j in range(7): a = -math.pi * (.15 + .7 * j / 6); dml(c, x + 150 * p * math.cos(a), top + 130 * p * math.sin(a) + 90 * p * p, 11 * (1 - .4 * p), a=1 - p, rot=math.degrees(a) + 90)
            word(c, ("plink", "plonk", "drip", "plop", "drop")[k], x, top - 170 - 50 * p, 118 * min(1, 1.3 - p), (0xffffff, 0xfff3a8, 0xffd0e2, 0xffffff, 0xd8f4ff)[k], 0x3f5bb5, (-8, 6, -5, 8, -6)[k], 24)


def ha3(c, q):
    """Oh no, oh no, oh no! yuzler + yukselen kule"""
    b = q.b - 16; j = int(b // 2.0) % 4; w = "TPMB"[min(j, 3)]; col = ((0xff9ec4, 0xffb3d1), (0x7fd0ff, 0x9adcff), (0xc3a8ff, 0xd0baff), (0x8fe0a8, 0xa6ebba))[j]; hiz_zemin(c, q.f, *col); s = dict(T=2.5, P=3.6, M=2.9, B=3.5)[w]; y = dict(T=1330, P=1090, M=1330, B=1060)[w]
    A(c, q, w, 900, y, s, "sok" if w != "B" else "gul", golge=False, look=(.1, -.6), hrot=7 * math.sin(q.f * .5), **J(w, "kalk", q.f)); 
    if w == "B": snorkel(c, 900, y - 12 * s * abs(math.sin(q.b * math.pi)), s)
    yagdir(c, q.f, 960, -80, y - TEPE[w] * s + 20, 2.0, 1.2, 150)


def ha4(c, q):
    """hepsi masanin altinda; Drizzle masaya yagar, ortu damlatir"""
    b = q.b - 24; c.save(); mutfak(c, q, 1.25, 900, 700); 
    for w, x, s in (("M", 1130, .82), ("T", 640, .78), ("P", 900, 1.0)): A(c, q, w, x, 1010, s, "bezgin" if w == "T" else "merak", face=1 if x < 900 else -1, look=(.2, -.7))
    yuksek_masa(c, 330, 1420, 590, 1000); saksi(c, 760, 592, 1.1, 1.5, q.g); tavan(c, q, 790, 500, 1.0, 1.5, y=310); [dml(c, 380 + 140 * k, 700 + ((q.f * 9 + 77 * k) % 300), 9) for k in range(8)]; A(c, q, "B", 1540, 1005, 1.2, "cosku", face=-1, **J("B", "dans", q.f)); c.restore()


V("house", 1, "TPM", [(ha1, 12, [(b, "yagmur", .4) for b in range(0, 12, 2)]), (ha2, 8, [(k / 2, ("d1", "d2", "d3", "d4", "d1")[k % 5], .8) for k in range(16)]), (ha3, 8, [(b, "d2", .6) for b in range(0, 8, 2)]), (ha4, 8, [(b, "yagmur", .4) for b in range(0, 8, 2)])])


def hb1(c, q):
    """Thumpy kocaman sandvicini yiyecek... bulut gelir"""
    b = q.b; u = ease(cl((b - 1.5) / 3)); c.save(); mutfak(c, q, lerp(1.25, 1.4, (b + 4) / 12), 860, 620); yer = b < 3.5
    A(c, q, "T", 640, 1040, 1.3, "cosku" if yer else "saskin" if b < 5 else "bezgin", look=(.7, .3) if yer else (.4, -.8), hn=(60, -20), hf=(60, -30)); masa(c, 480, 1500, 800); saksi(c, 1290, 804, 1.15, 1.55, q.g); sandvic(c, 930, 802, 1.25, 0, cl((b - 5) / 3)); fincan(c, 1120, 804, .9)
    BY(c, q, lerp(1900, 960, u), 330, 660, 1.0, "merak" if b < 4.5 else "sevinc", 0 if b < 4.6 else 1.5, 100, look=(-.4, .8)); c.restore()


def hb2(c, q):
    """tabak su dolar, sandvic yuzer; ustunde minik ordek gibi doner"""
    b = q.b - 8; c.drawRect(R_(0, 0, W, H), grad(0, H, 0xfff0c4, 0xffdba6)); y = lerp(1000, 640, ease(cl(b / 5))); c.save(); c.translate(960 + 130 * math.sin(b * .9), y + 34 + 14 * math.sin(b * 2)); c.rotate(7 * math.sin(b * 1.6)); sandvic(c, 0, 0, 3.0, 0, cl(b / 6)); c.restore()
    part(c, path(("M", 120, 760), ("Q", 160, 1130, 700, 1130), ("L", 1220, 1130), ("Q", 1760, 1130, 1800, 760), ("L", 1700, 760), ("Q", 1640, 1000, 1220, 1010), ("L", 700, 1010), ("Q", 280, 1000, 220, 760)), C(0x59c1ff), C(0x2f9fe0), C(0x2b4a78), 9)
    c.save(); c.clipPath(path(("M", 205, 700), ("L", 1715, 700), ("Q", 1640, 1000, 1220, 1010), ("L", 700, 1010), ("Q", 280, 1000, 205, 700)), skia.ClipOp.kIntersect, True); su_yuzey(c, y + 40, q.f); c.restore(); yagdir(c, q.f, 960, -90, y - 330, 3.0, 1.3, 190)


def hb3(c, q):
    """Oh no: Thumpy ile islak ekmek dilimi"""
    b = q.b - 16; hiz_zemin(c, q.f, 0xffc48a, 0xffd3a6); A(c, q, "T", 700, 1330, 2.6, "sok" if int(b) % 4 < 2 else "bezgin", golge=False, look=(.7, -.1), hn=(100, -110), hf=(110, -120), dans=False, hrot=5 * math.sin(q.f * .4)); d = 70 * abs(math.sin(b * math.pi / 2)); c.save(); c.translate(1330, 560); c.scale(1 - .06 * d / 70, 1 + .3 * d / 70); sandvic(c, 0, 0, 2.1, 10 * math.sin(b * 1.5), 1); c.restore(); [dml(c, 1130 + 70 * k, 620 + ((q.f * 13 + 91 * k) % 520), 17) for k in range(7)]


def hb4(c, q):
    """Blip kasikla tadina bakar: guzel! soup"""
    b = q.b - 24; k = 1 if b < 2.5 else 0; hiz_zemin(c, 0, 0x8fe0a8, 0xa6ebba); e = "mutlu" if b < 2.6 else "huzur" if b < 5 else "cosku"
    A(c, q, "B", 960, 960, 3.3, e, golge=False, look=(0, .7) if b < 2.5 else (0, 0), hrot=0, dans=False, sq=.05 * math.sin(max(0, b - 4) * P2) if b > 4 else 0); c.save(); c.translate(960, 1190); kase(c, 0, 0, 2.6, hamur=0x9adcff, don=q.f * .1); sandvic(c, -40, -300, 1.0, -8, 1) if False else None; c.restore(); kx = lerp(1250, 1010, ease(cl(b / 2.2))) if b < 4.6 else 1300; ky = lerp(860, 690, ease(cl(b / 2.2))) if b < 4.6 else 560; kasik(c, kx, ky, 58, 1.35)
    if b > 4.4: [kalp(c, 520 + 880 * j, 380 - 30 * math.sin(b * 2 + j), 1.7 * back(cl((b - 4.4) * 1.5)), 0xff6f91) for j in (0, 1)]


V("house", 2, "TPM", [(hb1, 12, [(b, "yagmur", .45) for b in range(9, 12, 2)] + [(8.6, "fos", .7)]), (hb2, 8, [(b, "d2", .6) for b in range(8)] + [(0, "yagmur", .4), (3, "yagmur", .4)]), (hb3, 8, [(b, "vicik", .5) for b in (0, 2, 4)]), (hb4, 8, [(2.2, "yala", .6), (4.4, "ding", .5)])])


def hc1(c, q):
    """cizmeler kapi onunde; bulut uzerlerine yerlesir"""
    b = q.b; c.save(); mutfak(c, q, 1.22, 1130, 640); u = ease(cl((b + 3) / 3)); A(c, q, "M", 820, KG, 1.25, "merak" if b < 3 else "eyvah", look=(.8, .1), kabar=.3); cizme(c, 1190, KG, 1.35, su_=cl((b - 1) / 2)); cizme(c, 1390, KG + 6, 1.35, su_=cl((b - 1) / 2)); A(c, q, "P", 520, KG + 5, 1.2, "merak", look=(.9, 0)); BY(c, q, lerp(500, 1300, u), 340, KG - 170, 1.05, "sevinc", 1.4 if b > -.5 else .3, 125, look=(0, .8)); c.restore()


def hc2(c, q):
    """Momo cizmeyi ters cevirir: su... ordek... """
    b = q.b - 8; f = q.f; hiz_zemin(c, 0, 0xc3a8ff, 0xd0baff); c.drawRect(R_(0, 930, W, H), fill(C(0xe0a878))); A(c, q, "M", 560, 1080, 2.2, "sok" if b > 3 else "merak", golge=False, look=(.8, 0), hn=(90, -90), hf=(110, -110), dans=False); r = lerp(0, 158, ease(cl(b / 1.4))); c.save(); c.translate(1180, 430); c.rotate(r + 5 * math.sin(f * .8) * (b > 1.4)); cizme(c, 0, 90, 2.5); c.restore()
    if b > 1.2:
        k = cl((b - 1.2) * 2) * (1 - cl((b - 6.6) * 2)); c.drawPath(path(("M", 1130, 660), ("L", 1290, 640), ("Q", 1330, 800, 1360, 1000), ("L", 1090, 1000), ("Q", 1130, 800, 1130, 660)), fill(C(0x7cc8ff), .8 * k)); [c.drawLine(1150 + 38 * j, 690, 1140 + 52 * j, 980, pen(C(0xffffff, 190 * k), 8)) for j in range(4)]; c.drawPath(ov(1230, 1000, 420 * cl((b - 1.2) / 3), 50), fill(C(0x7cc8ff), .85)); sicra(c, 1230, 970, f, 12, 190)
    if b > 3.4: u = cl((b - 3.4) / .9); ordek(c, lerp(1210, 1480, out(cl((b - 4.2) / 2))), lerp(640, 985, u * u) + 8 * math.sin(b * 3), 1.7, 200 * (1 - u)); 


def hc3(c, q):
    b = q.b - 16; j = int(b // 2); hiz_zemin(c, q.f, 0xffd86a, 0xffe38f); [A(c, q, w, x, y, s, "sok", golge=False, look=(.2, -.4), **J(w, "kalk", q.f), h=70 * abs(math.sin((b * .5 + i / 3) * math.pi)), dans=False) for i, (w, x, y, s) in enumerate((("T", 380, 1230, 1.9), ("P", 940, 1100, 2.5), ("M", 1450, 1220, 2.1)))]; yagdir(c, q.f, 960, -120, 700, 2.6, 1.0, 380)


def hc4(c, q):
    """Blip cizmeden cikar, bakar, geri girer. Masada saksi: iki yaprak"""
    b = q.b - 24; a = back(cl((b - .3) * 1.8), 1.4) * (1 - ease(cl((b - 4.6) * 1.6))); c.save(); mutfak(c, q, 1.5, 860, 730); masa(c, 200, 700, 800); saksi(c, 560, 804, 1.35, 1.6 + .4 * cl(b / 5), q.g); isik(c, 560, 690, q.f, 5, 70)
    x, y = 1010, 1050; s = 2.5; c.save(); c.clipRect(R_(500, -500, 1600, y - 128 * s + 10)); A(c, q, "B", x, y - 128 * s + 200 - 220 * a, 1.1, "cosku" if b < 4 else "mutlu", golge=False, dans=False, look=(.4 * math.sin(b * 3), 0), **J("B", "salla" if b > 1.5 else "bel", q.f)); snorkel(c, x, y - 128 * s + 200 - 220 * a, 1.1); c.restore(); cizme(c, x, y, s); A(c, q, "M", 1340, 1030, 1.15, "saskin", face=-1, look=(.8, .2))
    if b > 5: sicra(c, x, y - 128 * s, q.f, 9, 130)
    c.restore()


V("house", 3, "TPM", [(hc1, 12, [(b, "yagmur", .45) for b in range(3, 12, 2)] + [(4, "fos", .6)]), (hc2, 8, [(1.3, "sicra", .6), (3.4, "civ", .5), (4.3, "plop", .6)]), (hc3, 8, [(b, "hop", .3) for b in range(0, 8, 2)]), (hc4, 8, [(.4, "pop", .7), (5, "plop", .8)])])
