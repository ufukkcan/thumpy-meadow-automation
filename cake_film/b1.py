"""Bolum 1: acilis + The Runaway Cake + begeni ani"""
import math
import film as F
from dekor import *
from zaman import S, V

el = lambda x, y, s, hx, hy_: ((hx - x) / s - 14, (hy_ - y) / s + 176)          # Thumpy yakin el -> dunya noktasi
elf = lambda x, y, s, hx, hy_: ((hx - x) / s - 90, (hy_ - y) / s + 196)         # Thumpy uzak el
CAMUR = dict(sky=(0x8fd0ff, 0xf0f6e8), h1=(0xc9b5e8, 0xb39ed8), h2=(0xc4d77a, 0xa0bb5c), t1=(0x7fc06a, 0x5a9f55), g=(0xa8b85a, 0x7c8c3f), rd=0x8a5a3a, rdd=0x6a4228)
KOPRU = None


def kosu(g, k=1.0):
    return dict(T.run(g / 11.0, 82, 84, 40), lean=16, hn=(104 + 16 * math.sin(g * .57), -34 + 14 * math.cos(g * .57)), hf=(92, -44 + 14 * math.sin(g * .57)),
                tail=.7 + .5 * math.sin(g * .57), look=(1, 0), dans=False)


def pkosu(g):
    return dict(T.run(g / 7.0, 40, 44, 50), lean=12, wind=1, hn=(0, 50 + 20 * math.sin(g * .6)), hf=(0, -10), look=(1, 0), dans=False)


def camasir(c, cm, f):
    c.drawLine(-900, 330, W + 900, 330, pen(MOR, 7))
    for k in range(int(cm // 1500), int((cm + W) // 1500) + 2):
        c.drawLine(k * 1500 - cm + 200, 300, k * 1500 - cm + 200, 860, pen(C(0x9a6a45), 24))
    for k in range(int((cm - 300) // 360), int((cm + W + 300) // 360) + 1):
        x = k * 360 - cm
        F.item(c, ("shirt", "sheet", "sock", "shorts", "sheet")[k % 5], x, 330, f, k)
        for dx in (-40, 40):
            c.drawLine(x + dx, 322, x + dx, 346, pen(C(0xff9d3c), 10))


def aycicek(c, cm):
    for k in range(int((cm - 200) // 230), int((cm + W + 200) // 230) + 1):
        x, y = k * 230 - cm, 812
        yy = y - 200 - 30 * rnd(k, 1)
        c.drawLine(x, y, x, yy, pen(C(0x5cae4a), 12))
        for q in range(12):
            a = q / 12 * P2
            c.drawPath(ov(x + 44 * math.cos(a), yy + 44 * math.sin(a), 22, 12, math.degrees(a)), fill(C(0xffc02e)))
        c.drawCircle(x, yy, 32, fill(C(0x8a5a34)))


def camurlu(c, f, cm):
    for k, x in strip(cm, 1, 210, 900):
        c.drawPath(ov(x, 905 + 26 * rnd(k, 3), 90 + 40 * rnd(k, 4), 15), fill(C(0x5a3822))); c.drawPath(ov(x - 14, 901 + 26 * rnd(k, 3), 34, 5), fill(C(0xb98a62)))


def sicrat(c, x, y, f, col=0x7a4c2e, n=6, dolu=0):
    for k in range(n):
        d = (f * 1.0 + k * 2.3) % 14
        c.drawCircle(x - d * (9 + 6 * rnd(k, 1)), y - 14 * d * (.7 + .5 * rnd(k, 2)) + 1.15 * d * d, 9 + 7 * rnd(k, 3), fill(C(col)))


def pasta_pip(q, **kw):
    """pastanin icindeki Pip pozu; konusma/sarki agzi"""
    o = max(q.ses("P"), float(__import__("dekor").NOTA[q.g]) if q.b is not None and "P" in q.soyle and q.b >= 0 else 0)
    return {**F.pip_in_cake(q.g), "op": max(.15, .95 * o) if o > .04 else (.35 if q.soyle else .5), **kw}


def kov(c, q, pal, z=1.17, rot=9, cx=960, cy=545, v=40, pk=False, te="bagir", ust=None, arka=None, px=None, tx=560, rx=1330, on=0x4d9e4a, camur=False, hopk=1.0, terse=False):
    g = q.g
    cm = g * v
    c.save()
    if terse:
        c.translate(W, 0); c.scale(-1, 1)
    cam(c, cx, cy, z, rot)
    w_yol(c, cm, pal, g, (lambda: arka(cm)) if arka else None)
    if camur:
        camurlu(c, g, cm)
    if ust:
        ust(cm)
    hop = 26 * max(0, math.sin(g * .42)) ** 2 * hopk
    T.shadow(c, rx, 930, 230)
    ride(c, rx + 40 * math.sin(g * .09), 930, 1.0, g, shear=.09 * math.sin(g * .42) + .03, hop=hop, rot=2 * math.sin(g * .42), sq=.04 * math.sin(g * .84), pipk=pasta_pip(q) if pk else None, top=not pk)
    if camur:
        sicrat(c, rx - 150, 925, g); sicrat(c, rx + 60, 925, g + 5); sicrat(c, tx - 60, 930, g + 3)
    A(c, q, "T", tx + 50 * math.sin(g * .06), 938, 1.02, te, **kosu(g))
    if px:
        A(c, q, "P", px + 30 * math.sin(g * .11), 965, 1.05, "bagir", **pkosu(g))
    speed(c, g, 8, .45, ymin=-60, ymax=760)
    if on:
        fg(c, cm, on)
    c.restore()


# =============================================== ACILIS
def a2(c, q):
    kov(c, q, BAHCE, 1.05, 7, pk=True, cy=560)


def a3(c, q):
    f = q.f
    dur = 22
    u = min(f, dur)
    c.save()
    if f >= dur:
        k = seg(f, dur, dur + 5) * .55
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1 - k * .8, k * .4, k * .2, 0, .02, k * .2, 1 - k * .7, k * .3, 0, .04, k * .2, k * .3, 1 - k * .5, 0, .12, 0, 0, 0, 1, 0])))
    cam(c, 960, 540, 1.0 + .06 * k_(f, dur, dur + 6), 0)
    m_gol(c, u, 1)
    x = lerp(100, 1180, seg(u, 0, dur)); y = 870 - 330 * math.sin(seg(u, 5, 34) * math.pi) if u > 5 else 870
    ride(c, x + 260, y, .95, u, pipk={**F.pip_in_cake(8), **E["sok"], "wind": 1}, top=False, rot=-14 * seg(u, 5, 12))
    if f >= dur:
        c.restore()
    c.restore()
    if f >= dur:
        c.drawRect(R_(0, 0, W, H), fill(C(0xffffff), .8 * (1 - seg(f, dur, dur + 5))))
    # Thumpy donmaz, bize doner
    if f < dur:
        A(c, q, "T", lerp(-300, 470, out(seg(f, 2, 20))), 960, 1.35, "sok", **kosu(q.g))
    else:
        t = k_(f, dur + 4, dur + 12)
        A(c, q, "T", 470, lerp(960, 1080, t), lerp(1.35, 1.85, t), "sok" if f < dur + 14 else "eyvah", look=(lerp(1, .1, t), .05), hn=lerp2((60, -40), (20, -6), t), hf=lerp2((60, -90), (24, -40), t), lean=lerp(10, 0, t))
    e0 = q.n - 14
    if f > e0:
        iris(c, lerp(1300, 0, k_(f, e0, q.n - 1)), 640, 520, 0xffd34d)


S(lambda c, q: F.s8(c, q.f + 20, 60), 40, [(4, 0)], [(0, "gir", .6)], m="kovala")
S(a2, 50, [(6, 1)])
S(a3, 130, [(40, 2)], [(6, "islik_yukari", .5), (22, "kamera", .9), (118, "vuhu", .5)], m="kovala2")


# =============================================== MUTFAK
def mut(c, q, T_=None, P_=None, z=1.0, cx=960, cy=540, perde=0.0, disari=None, malz=True, kase_=True, kk=0.0, mk=None, kapi=0.0, kapida=None, sars=0, ustte=None, rot=0):
    """mutfak ana duzeni; T_: Thumpy kw, P_: Pip kw"""
    c.save()
    cam(c, cx, cy, z, rot, sars * 14, q.f)
    m_mutfak(c, q.g, disari, perde, kapi, kapida, sars)
    if T_ is not None:
        t = {"x": 560, "y": 945, "s": 1.4, "e": "mutlu", **T_}
        A(c, q, "T", t.pop("x"), t.pop("y"), t.pop("s"), t.pop("e"), golge=False, **t)
    masa(c)
    if malz:
        un(c, 960, 752, .72, 3); seker(c, 1330, 752, 0, .72)
    mikser(c, 1130, 752, .84, q.f, **(mk or {}))
    if kase_:
        a = q.vur * P2 * .5 if kk else 0
        kx = 800 + 30 * math.cos(a)
        kasik(c, kx, 690, 8 + 8 * math.cos(a), .62)
        kase(c, 800, 758, .74, don=a)
    if P_ is not None:
        p = {"x": 330, "y": 752, "s": 1.2, "e": "mutlu", **P_}
        A(c, q, "P", p.pop("x"), p.pop("y"), p.pop("s"), p.pop("e"), golge=False, **p)
    if ustte:
        ustte()
    c.restore()


def karistir(q, x=560, y=945, s=1.4):
    a = q.vur * P2 * .5
    return dict(hn=el(x, y, s, 812 + 30 * math.cos(a), 612), hf=elf(x, y, s, 880, 690))


def k1(c, q):
    f = q.f
    mut(c, q, dict(e="cosku" if f > 14 else "mutlu", look=(.2, 0), **(J("T", "kalk", f) if f > 20 else J("T", "bel"))), dict(e="mutlu", look=(1, -.2), **J("P", "kalk" if f > 60 else "bel", f)), lerp(1.0, 1.08, k_(f, 0, 70)), kase_=False, malz=False)
    if f < 14:
        iris(c, lerp(0, 1300, ease(f / 13)), 640, 520, 0xffd34d)


def k2(c, q):
    f = q.f
    mut(c, q, dict(e="cosku", look=(-.7, .1), **J("T", "kalk", f)), dict(e="cosku", h=70 * abs(math.sin(f * .21)), look=(.3, 0), **J("P", "kalk", f)), 1.22, 760, 600, malz=False, kase_=False,
        ustte=lambda: [fnk() for a, fnk in ((26, lambda: kase(c, 800, 758, .74 * back(seg(f, 26, 32)))), (33, lambda: un(c, 960, 752, .72 * back(seg(f, 33, 39)), 3)), (40, lambda: yumurta(c, 460, 726, .7 * back(seg(f, 40, 46))))) if f >= a])


def m1(c, q):
    mut(c, q, dict(e="mutlu", look=(.5, .5), **karistir(q)), dict(e="mutlu", look=(.8, 0), **J("P", "dans", q.g)), lerp(1.0, 1.1, q.f / q.n), 900, 545, kk=1)


def m2(c, q):
    """kaseye tepeden bakis: girdap; her 'stir'de sicrama"""
    f, g = q.f, q.g
    c.save(); cam(c, 960, 540, 1.0, 4 * math.sin(q.b * math.pi * .5))
    c.drawRect(R_(-900, -900, W + 900, H + 900), fill(C(0xffffff)))
    for x in range(-900, W + 900, 170):
        c.drawRect(R_(x, -900, x + 85, H + 900), fill(C(0x8fc8ff), .5)); c.drawRect(R_(-900, x, W + 900, x + 85), fill(C(0x8fc8ff), .5))
    part(c, ov(960, 540, 480, 480), C(0x59c1ff), C(0x2f9fe0), C(0x2b4a78), 12, (30, 30))
    c.drawPath(ov(960, 540, 420, 420), fill(C(0x2f9fe0))); c.drawPath(ov(960, 540, 405, 405), fill(C(0xffe3a8)))
    a = q.b * P2 * .5
    for k in range(5):
        p = skia.Path()
        for j in range(26):
            u = j / 25; r = 370 * (1 - u * .8); w_ = a + k * P2 / 5 + u * 3.4
            (p.moveTo if j == 0 else p.lineTo)(960 + r * math.cos(w_), 540 + r * math.sin(w_))
        c.drawPath(p, pen(C((0xfff6d8, 0xffd08a)[k % 2]), 26))
    kx, ky = 960 + 220 * math.cos(a), 540 + 220 * math.sin(a)
    c.save(); c.translate(kx, ky); c.rotate(28); c.scale(2.1, 2.1); kasik(c, 0, 0, 0); c.restore()
    for k, bb in enumerate((8, 9, 10, 12, 13, 14)):            # stir stir stir
        d = (q.b - bb) * 12
        if 0 <= d < 16:
            for j in range(7):
                w_ = a + j * .9; r = 260 + 34 * d
                T.splat(c, 960 + r * math.cos(w_), 540 + r * math.sin(w_) + .8 * d * d, 30 * (1 - d / 20), j, 0xffe3a8, 0xd9a85a)
    for k, (bx, by, w_, e_) in enumerate(((240, 1330, "T", 2.3), (1700, 1240, "P", 2.0))):
        A(c, q, w_, bx, by, e_, "cosku", face=1 if k == 0 else -1, look=(.8, .0), golge=False)
    c.restore()


def m3(c, q):
    f = q.f
    sx, sy = 830 + 50 * math.sin(q.b * math.pi * .5), 330 + 16 * math.sin(f * .4)
    def tepe():
        A(c, q, "P", sx - 110, sy + 70, 1.15, "mutlu", golge=False, dans=False, look=(.8, .7), wind=.5, hn=(0, 110 + 60 * math.sin(f * 1.3)), hf=(0, 20))
        seker(c, sx, sy - 30, 158 + 12 * math.sin(f * 1.1), .9)
        for k in range(26):
            u = (f * .045 + k / 26) % 1
            c.drawPath(ov(sx + 6 + 80 * (rnd(k, 1) - .5) * (.4 + u), sy + 50 + 250 * u, 6, 6), fill(C((0xffffff, 0xffb3d1, 0xbfeaff)[k % 3])))
        isik(c, 800, 640, f, 6, 110, 0xffffff)
    mut(c, q, dict(e="cosku", look=(.6, -.5), **karistir(q)), None, 1.25, 720, 590, kk=1, ustte=tepe)


def m4(c, q):
    """yum yum: ikisi yakin, dudak yalama"""
    f = q.f
    hiz_zemin(c, f, 0xff9ec4, 0xffb3d1)
    A(c, q, "T", 560, 1480, 2.7, "gul", look=(.6 if (int(q.b) // 2) % 2 else .1, .2), hn=(60, -20 - 30 * abs(math.sin(q.b * math.pi))), golge=False)
    A(c, q, "P", 1440, 1120, 2.9, "gul", face=-1, look=(.5, -.2), **J("P", "dans", f), golge=False)
    for k in range(6):
        if q.b >= 24 + (0, 1, 2, 4, 5, 6)[k]:
            d = (q.b - 24 - (0, 1, 2, 4, 5, 6)[k]) * 12
            if d < 14:
                x, y = (380 + 230 * k) % 1500 + 200, 240 + 60 * (k % 2)
                c.save(); c.translate(x, y - 5 * d); c.scale(back(d / 5) if d < 5 else 1, back(d / 5) if d < 5 else 1)
                c.drawPath(path(("M", 0, 40), ("C", -90, -20, -50, -90, 0, -46), ("C", 50, -90, 90, -20, 0, 40)), pen(C(0x9a1f4a), 14)); c.drawPath(path(("M", 0, 40), ("C", -90, -20, -50, -90, 0, -46), ("C", 50, -90, 90, -20, 0, 40)), fill(C(0xff4f6f)))
                c.restore()


S(k1, 76, [(18, 3)], [(2, "vuhu", .4), (18, "can", .5)], m="hafif")
S(k2, 56, [(3, 4)], [(26, "pop"), (33, "pop"), (40, "pop")])
V("mix", 1, "TP", [(m1, 12), (m2, 8, [(b, "plop", .5) for b in (0, 1, 2, 4, 5, 6)]), (m3, 8, [(b * .5, "seker", .35) for b in range(16)]), (m4, 8, [(b, "pop", .4) for b in (0, 1, 2, 4, 5, 6)])])


# ---- abone ani 1
def d1(c, q):
    """Pip dugmeyi gorur"""
    f = q.f
    z = lerp(1.25, 1.75, k_(f, 6, 30))
    mut(c, q, dict(e="mutlu", look=(.9, .1), **J("T", "bel")), dict(x=lerp(760, 850, out(seg(f, 0, 10))), e="cosku" if f > 12 else "merak", look=(.9, -.8), wind=.2, **J("P", "goster" if f > 14 else "bel", f), hrot=-8), z, 1080, lerp(560, 500, k_(f, 6, 30)), kase_=False, malz=False, mk=dict(parla=.5 + .5 * math.sin(f * .5)))


def d2(c, q):
    """ziplar, basar, mikser cildirir"""
    f = q.f
    bas = 22
    u = seg(f, 6, bas)
    px, py = lerp(850, 1190, u), lerp(752, 372, u) - 190 * math.sin(u * math.pi)
    b = seg(f, bas, bas + 3)
    h = seg(f, bas + 4, bas + 12)
    pe = dict(x=px, y=py + 26 * b, e="cosku" if f < bas + 6 else "sok", sq=.16 * seg(f, 0, 5) * (f < 6) + wob(f, bas, .3, 8, 6), wind=.7 * (0 < u < 1) + h, look=(.6, .6), **J("P", "kalk", f))
    pe["x"] += 14 * h * math.sin(f * 2.6)
    mut(c, q, dict(e="sok" if f > bas + 4 else "mutlu", look=(1, -.3), **J("T", "bel")), pe, 1.25, 1000, 520, malz=False, kase_=False, mk=dict(bas=b, hiz=2.2 * h, parla=.6 * (f < bas)), sars=h * .7)
    if h > 0:
        for k in range(16):
            d = (f * 1.3 + k * 3.1) % 18
            a = -math.pi * (.08 + .84 * rnd(k, 1))
            T.splat(c, 1180 + 46 * d * math.cos(a), 560 + 46 * d * math.sin(a) + 2.0 * d * d, 22 + 20 * rnd(k, 2), k, (0xffe3a8, 0xffffff)[k % 2], 0xd9a85a)
        word(c, "BRRRRR!", 520 + 10 * math.sin(f * 2.3), 180, 150 * back(h), 0xffd83d, 0x7d1f4a, -7, 34)


def unbulut(c, f, k):
    rays(c, 960, 560, 0xffc93c, 0xffd86a, f * .02)
    for j in range(26):
        a, r = j * 2.4, 90 * math.sqrt(j) * out(k)
        c.drawCircle(960 + 1.5 * r * math.cos(a), 560 + r * math.sin(a), 190 * out(k) * (.7 + .4 * rnd(j, 1)) + 14, fill(C(0xb9a58a)))
    for j in range(26):
        a, r = j * 2.4, 90 * math.sqrt(j) * out(k)
        c.drawCircle(960 + 1.5 * r * math.cos(a), 560 + r * math.sin(a), 190 * out(k) * (.7 + .4 * rnd(j, 1)), fill(C(0xffffff)))


def d3(c, q):
    unbulut(c, q.f, seg(q.f, 0, 8))
    if q.f > 3:
        word(c, "POOF!", 960, 540, 270 * back(seg(q.f, 3, 9), 2.4), 0xffd83d, 0x7d1f4a, 4, 46)


def d4(c, q):
    """ikisi de bembeyaz; goz kirparlar; silkelenirler"""
    f = q.f
    k = .82 * (1 - k_(f, 52, 60))
    c.save(); cam(c, 760, 610, 1.4)
    m_mutfak(c, q.g)
    sh = 12 * math.sin(f * 2.8) * (44 < f < 60)
    e = dict(E["duz"], smile=.05) if f < 30 else dict(E["gul"])
    if f in (10, 11, 20, 21, 22):
        e["lid"] = .98
    unlu(c, k); A(c, q, "T", 590 + sh, 965, 1.4, e, look=(0 if f < 24 else .9, 0), golge=False, **J("T", "bel" if f < 30 else "dans", f)); c.restore()
    masa(c)
    unlu(c, k); A(c, q, "P", 960 - sh, 752, 1.35, e, face=-1, look=(0 if f < 24 else .9, 0), golge=False, **J("P", "bel" if f < 30 else "dans", f)); mikser(c, 1230, 752, .84, f, bas=1); c.restore()
    for j in range(12):
        u = seg(f, 0, 40)
        c.drawCircle(300 + 110 * j, 760 - 60 * rnd(j, 1) - 60 * u, 120 * (1 - u) * (.6 + .6 * rnd(j, 2)), fill(C(0xffffff), .9))
    if 44 < f < 74:
        for j in range(22):
            d = f - 45; a = j * 2.4
            c.drawCircle((610 if j % 2 else 960) + (20 + 14 * d) * math.cos(a), 640 + (20 + 9 * d) * math.sin(a), max(0, 30 - d), fill(C(0xffffff), .9))
    c.restore()
    if f < 6:
        c.drawRect(R_(0, 0, W, H), fill(C(0xffffff), 1 - f / 6))


S(d1, 66, [(8, 5)], [(8, "can", .6)], m="sinsi")
S(d2, 54, [], [(6, "vup", .6), (22, "tik", 1.0), (22, "boing", .5), (27, "mikser", .7)], m="gergin")
S(d3, 22, [], [(0, "puf", 1.0)], m="-")
S(d4, 84, [], [(10, "tek", .5), (20, "tek", .5), (30, "kikir", .5), (45, "silkele", .5)])


# ---- 2. kita: yumurta
def y1(c, q):
    f = q.f
    vur = max(0, math.sin(q.b * math.pi)) if q.b > 0 else 0
    ex, ey = 800, 634 - 46 * vur
    def u():
        yumurta(c, ex, ey, .8, 20)
        if q.b > 0 and q.b % 2 < .3 or q.b % 2 > 1.75 and q.b > 0:
            for k in range(6):
                a = -math.pi * (k + .5) / 6
                c.drawLine(ex + 60 * math.cos(a), 660 + 50 * math.sin(a), ex + 100 * math.cos(a), 650 + 90 * math.sin(a), pen(C(0xffffff), 9))
    mut(c, q, dict(e="kararli" if q.b < 0 else "mutlu", hn=el(560, 945, 1.4, 772, ey + 10), hf=elf(560, 945, 1.4, 890, 700), look=(.5, .5)), dict(x=1000, face=-1, look=(.8, .2), **J("P", "dans", q.g)), 1.3, 760, 620, malz=False, kase_=True, ustte=u)


def y2(c, q):
    """hokkabaz Pip: yumurtalar 'oops oops oops' diye duser"""
    f = q.f
    def u():
        for k in range(6):
            bb = 8 + (0, 1, 2, 4, 5, 6)[k]
            x1 = 300 + 190 * k if k != 5 else 610
            d = (q.b - bb)
            if d < 0:
                a = q.b * 1.6 + k * P2 / 6
                yumurta(c, 860 + 230 * math.cos(a), 420 + 130 * math.sin(a), .6, f * 14 + k * 50)
            elif d < .6 and k != 5:
                yumurta(c, lerp(860, x1, d / .6), lerp(420, 740, (d / .6) ** 2) - 60 * math.sin(d / .6 * math.pi), .6, f * 20)
            elif k != 5:
                kirik(c, x1, 744, .8 * back(cl((d - .6) * 4)))
    mut(c, q, dict(e="sok", look=(.5 * math.sin(f * .3), -.4), **J("T", "bel")), dict(x=860, y=752, e="eyvah" if q.b > 8.5 else "cosku", teeth=0, look=(.8 * math.sin(f * .5), -.8), hn=(0, 110 + 40 * math.sin(f * .9)), hf=(0, 40 - 40 * math.sin(f * .9))), 1.12, 800, 560, malz=False, kase_=False, ustte=u)


def burun(c, x, y, s, kay=0):
    """Thumpy'nin burnundaki yumurta (bas merkezine gore)"""
    kirik(c, x + 112 * s, y - 296 * s + kay, .62 * s)


def y3(c, q):
    f = q.f
    hiz_zemin(c, f, 0x7fd0f5, 0x9fdefa)
    x, y, s = 860, 1420, 2.7
    d = min(1, seg(f, 0, 7))
    bnc = -12 * s * abs(math.sin(q.b * math.pi))
    A(c, q, "T", x, y, s, "sok" if f < 20 else "duz", look=(.95, .75), hn=(-30, -20 * abs(math.sin(q.b * math.pi))), golge=False)
    kirik(c, x + 104 * s, lerp(-200, y - 304 * s + bnc, d ** 2), .62 * s)
    if f > 8:
        c.drawPath(path(("M", x + 118 * s, y - 290 * s + bnc), ("Q", x + 122 * s, y - 250 * s + bnc, x + 118 * s, y - 280 * s + bnc + 90 * seg(f, 10, 90)), close=False), pen(C(0xffffff), 22))


def y4(c, q):
    f = q.f
    hiz_zemin(c, f, 0xffc93c, 0xffd86a)
    x, y, s = 760, 1420, 2.7
    w_ = math.sin(q.b * P2)
    yok = seg(q.b, 24, 30)
    bnc = -12 * s * abs(math.sin(q.b * math.pi))
    A(c, q, "T", x + 8 * w_, y, s, "gul", look=(.9, .3), lid=.4, golge=False)
    if yok < 1:
        kirik(c, x + 104 * s + 24 * w_, y - 304 * s + bnc, .62 * s * (1 - yok))
    A(c, q, "P", 1660 + 30 * w_, 930, 2.6, "kararli", face=-1, look=(.8, 0), golge=False, cape=False, hf=(0, 10 + 20 * w_))
    bx, by = 1160 + 66 * w_, y - 300 * s
    part(c, path(("M", bx - 70, by - 90), ("Q", bx + 20, by - 130, bx + 130, by - 60), ("Q", bx + 220, by - 40, 1490 + 30 * w_, 690), ("L", 1470 + 30 * w_, 760), ("Q", bx + 200, by + 110, bx + 100, by + 120), ("Q", bx - 10, by + 150, bx - 70, by + 80), ("Q", bx - 110, by, bx - 70, by - 90)), T.RED, T.REDS, C(0x7d1730), 9, (14, 16))
    for k in range(3):
        c.drawLine(bx + 150 + 40 * k, by - 10 + 22 * k, bx + 70 + 30 * k, by + 60 + 10 * k, pen(T.REDS, 8))
    if yok > .7:
        isik(c, x + 104 * s, y - 304 * s, f, 7, 190, 0xffffff)


V("mix", 2, "TP", [(y1, 12, [(4 + b, "tak", .5) for b in (0, 2, 4, 6)]), (y2, 8, [(b + .55, "plop", .7) for b in (0, 1, 2, 4, 5)]), (y3, 8, [(.4, "plop", 1.0)]), (y4, 8, [(b, "sil", .5) for b in (0, 1, 2, 4, 5, 6)])])


# ---- 3. kita: sessizce
def z1(c, q):
    """Momo pencerenin onunden gecer; ikisi egilir"""
    f = q.f
    u = seg(f, 10, q.n)
    eg = k_(f, 26, 36)
    def dis():
        A(c, q, "M", lerp(160, 700, u), 620, 1.05, "sakin", golge=False, dans=False, **{**T.run(f / 22, 26, 20, 20), "look": (.8, 0)})
    mut(c, q, dict(y=945 + 230 * eg, e="eyvah" if eg > .5 else "mutlu", teeth=0, look=(-.7, -.4), **J("T", "bel")), dict(x=880, y=752, sq=.3 * eg, e="eyvah" if eg > .5 else "mutlu", teeth=0, face=-1, look=(.8, -.4), hf=(0, 66), hn=(0, 0)), 1.12, 720, 560, malz=False, disari=dis, kase_=False)


def z2(c, q):
    """parmak ucunda: siluetler, pasta katlari ellerinde"""
    f = q.f
    c.drawRect(R_(0, 0, W, H), grad(0, 1080, 0x3b2f7a, 0x7a5fc0))
    c.drawPath(ov(960, 700, 900, 420), fill(C(0xb79af0), .35))
    c.drawRect(R_(0, 930, W, H), fill(C(0x2d2360)))
    ad = q.b * .5
    x = lerp(100, 900, f / q.n)
    st = abs(math.sin(q.b * math.pi * .5))
    pz = dict(T.run(ad * .5, 60, 70, 20)); pz["hip"] = (0, -30 * st)
    A(c, q, "T", x, 960, 1.25, "kurnaz", look=(.9, -.2), dans=False, **pz, hn=el(0, 0, 1, 70, -330), hf=elf(0, 0, 1, 130, -330), lean=6)
    T._tier(c, 160, 100, 960 - 1.25 * (346 + 30 * st), 0, C(0xfff0d2), C(0xf1cfa0), C(0x8d3b67), C(0xff8fbf), C(0xe96aa3), 0) if False else None
    c.save(); c.translate(x + 120, 960 - 1.25 * (348 + 30 * st)); T.cake(c, 0, 0, 1.0, hole=True, shear=.03 * math.sin(f * .4)); c.restore()
    pz = dict(T.run(ad * .5 + .25, 34, 40, 24)); pz["hip"] = (0, -20 * st)
    A(c, q, "P", x + 560, 965, 1.35, "kurnaz", look=(.9, -.2), dans=False, **pz, hn=(0, 150), hf=(0, 66))
    T.cherry(c, x + 566, 965 - 1.35 * (196 + 20 * st), 1.3)
    for k, bb in enumerate((8, 9, 10, 12, 13, 14)):
        d = q.b - bb
        if 0 <= d < .9:
            word(c, ("tip", "tip", "toe")[k % 3], 500 + 460 * (k % 3), 230 - 30 * d, 110 * back(cl(d * 5)), 0xffffff, 0x2d2360, (-6, 3, 7)[k % 3], 22)


def z3(c, q):
    """perde kapanir; Momo merakla bakar"""
    f = q.f
    p = k_(q.b, 20, 21.2)
    def dis():
        A(c, q, "M", 430, 600, 1.15, "merak", golge=False, dans=False, look=(.8 * math.sin(f * .09), .3), hrot=6 * math.sin(f * .1), hf=(20, -60))
    u = seg(q.b, 18.6, 20)
    def on():
        A(c, q, "P", lerp(1000, 640, u), lerp(752, 420, u) - 120 * math.sin(u * math.pi) + 40 * p, 1.1, "kararli", face=-1, golge=False, wind=.6, look=(.8, 0), **J("P", "tut"))
    mut(c, q, dict(e="eyvah", teeth=0, look=(-.8, -.3), x=700, y=1000, **J("T", "tut")), None, 1.4, 640, 480, perde=p, disari=dis, malz=False, kase_=False, ustte=on)


def z4(c, q):
    """katlar ust uste, krema, seker"""
    f = q.f
    hiz_zemin(c, f, 0x9a7bf0, 0xae93f7)
    masa(c, 560, 1360, 830)
    k1_, k2_ = q.b - 24, q.b - 26
    y0 = 832
    if k1_ < 2:
        c.save(); c.translate(960, y0 - 700 * (1 - cl(k1_ / .8)) ** 2); T.cake(c, 0, 0, 1.55, hole=True, sq=wob(f, 10, .16, 8, 6)); c.restore()
    else:
        d = cl((k2_) / .8)
        T.cake(c, 960, y0, 1.55, hole=True)
        c.save(); c.translate(0, -700 * (1 - d) ** 2); T.cake(c, 960, y0, 1.55, top=False, sq=wob(k2_ * 12, 10, .12, 8, 6)) if d > .95 else (c.clipRect(R_(0, -900, W, y0 - 92 * 1.55 + 6)), T.cake(c, 960, y0, 1.55, top=False)); c.restore()
    A(c, q, "T", 330, 1010, 1.3, "cosku", look=(.9, -.1), **J("T", "dans", f)); A(c, q, "P", 1600, 1000, 1.7, "cosku", face=-1, look=(.9, -.1), **J("P", "dans", f))
    if k2_ > 1:
        isik(c, 960, 560, f, 10, 330)


def z5(c, q):
    f = q.f
    hiz_zemin(c, f, 0xffd34d, 0xffe27f)
    masa(c, 560, 1360, 830)
    T.cake(c, 960, 832, 1.6, top=False, sq=wob(f, 0, .1, 8, 8))
    A(c, q, "T", 330, 1010, 1.3, "cosku", look=(.9, -.1), **J("T", "kalk", f))
    A(c, q, "P", 1600, 1000, 1.8, "cosku", face=-1, look=(.3, 0), h=40 * abs(math.sin(f * .3)), **J("P", "kalk", f))
    isik(c, 960, 560, f, 12, 380, 0xffffff); confetti(c, f, 40)


V("mix", 3, "TP", [(z1, 12), (z2, 8, [(b, "parmak", .5) for b in (0, 1, 2, 4, 5, 6)]), (z3, 8, [(2.4, "vup", .5), (4, "perde", .5)]), (z4, 8, [(.8, "plop", .8), (2.8, "plop", .8), (4, "can", .6)])])
S(z5, 52, [(4, 6)], [(0, "tada", .9)], m="-")


# ---- kapi
def kapi(c, q, z, cx, cy, kapi_=0.0, M_=None, T_=None, P_=None, sars=0, koku=False, rot=0):
    c.save(); cam(c, cx, cy, z, rot, sars * 8, q.f)
    m_mutfak(c, q.g, None, 1.0, kapi_, (lambda: A(c, q, "M", M_.get("x", 1590), 892, 1.22, M_["e"], face=-1, golge=False, **{k: v for k, v in M_.items() if k not in ("e", "x")})) if M_ else None, sars)
    T.wagon(c, 820, 985, 1.15); T.cake(c, 820, 985 - 94 * 1.15, 1.15, top=False)
    if T_:
        t = dict(T_); A(c, q, "T", t.pop("x", 900), 1000, 1.45, t.pop("e"), **t)
    if P_:
        p = dict(P_); A(c, q, "P", p.pop("x", 1230), p.pop("y", 1000), p.pop("s", 1.4), p.pop("e"), **p)
    if koku:
        for k in range(4):
            x = 1010 + 60 * k
            p = skia.Path(); p.moveTo(x, 930)
            for j in range(1, 14):
                p.lineTo(x + 16 * math.sin(j * .9 + q.f * .4 + k), 930 - 16 * j)
            c.drawPath(p, pen(C(0x7a8f2a), 18)); c.drawPath(p, pen(C(0xc4dd4a), 9))
    c.restore()


def e1(c, q):
    f = q.f
    k = max(0, math.sin(f * .9)) * (f < 12 or 18 < f < 30)
    kapi(c, q, 1.1, 1080, 560, 0, None, dict(x=560, e="sok", look=(1, 0), hn=(20, -20), hf=(10, -60)), dict(x=1180, e="sok", look=(1, -.2), **J("P", "kalk", f)), sars=k)
    for a, x in ((0, 1300), (18, 1420)):
        if a <= f < a + 16:
            word(c, "KNOCK!", x - 100, 200 + 60 * (a > 0), 120 * back(seg(f, a, a + 5)), 0xffffff, 0x2b5a86, 5 if a else -5, 28)


def e2(c, q):
    f = q.f
    o = back(seg(f, 14, 22), 1.2)
    lx = math.sin(f * .16)
    kapi(c, q, lerp(1.1, 1.25, k_(f, 20, 60)), 1180, 580, cl(o), dict(e="mutlu", look=(.7, .0), hrot=5 * lx, **J("M", "salla" if f < 50 else "bel", f)),
         dict(x=lerp(560, 900, out(seg(f, 0, 10))), e="eyvah" if f > 12 else "sok", look=(.9, 0), hn=(-90, -60), hf=(50, -80)), dict(x=1240, e="eyvah", teeth=0, look=(.8, -.2), **J("P", "bel")))


def e3(c, q):
    f = q.f
    k = k_(f, 22, 32)
    kapi(c, q, lerp(1.6, 2.1, k), lerp(1090, 1030, k), lerp(640, 880, k), 1, dict(e="merak", look=(.7, .3)), dict(e="sok" if f < 40 else "eyvah", look=(.6, .8 if f > 30 else 0), hn=(-90, -60), hf=(50, -80), fnr=-10 * abs(math.sin(f * .5)) * (f > 30), ffr=-10 * abs(math.cos(f * .5)) * (f > 30)),
         dict(x=1290, y=1000, e="kurnaz", look=(-.6 if f > 18 else .4, .5), **J("P", "goster" if f > 18 else "bel", f)), koku=f > 30)


def e4(c, q):
    f = q.f
    kap = 1 - seg(f, 58, 63)
    c.save()
    kapi(c, q, 1.75, 1430, 640, kap, dict(e="eyvah" if f < 34 else "duz", teeth=0, smile=-.7, look=(.6, .3), hn=(54, -60) if f < 34 else (0, 0), hf=(0, 0) if f < 34 else (34 + 16 * math.sin(f * .6), -126), hrot=-10, x=1590 + 160 * seg(f, 48, 60)), dict(e="eyvah", look=(.9, 0), hn=(-90, -60), hf=(50, -80)), dict(x=1240, y=1000, e="kurnaz", look=(.8, 0), **J("P", "salla", f)), sars=wob(f, 63, 1, 5, 4))
    c.restore()


def e5(c, q):
    f = q.f
    kapi(c, q, 1.15, 960, 590, 0, None, dict(x=560, e=dict(E["sakin"], lid=.6) if f < 24 else "gul", sq=.12 * k_(f, 2, 20) * (1 - k_(f, 24, 30)), look=(.7, 0), hn=(50, -60) if f < 24 else (20, 0)), dict(x=1150, e="gul", face=-1, look=(.8, 0), **J("P", "kalk" if f > 24 else "bel", f)))
    if f < 24:
        c.drawCircle(1010 + 6 * f, 470 - 2 * f, 20 + 2 * f, fill(C(0xffffff), .8 * (1 - f / 24)))


S(e1, 44, [], [(0, "tak", 1.0), (6, "tak", 1.0), (18, "tak", 1.0), (24, "tak", 1.0)], m="-")
S(e2, 116, [(28, 7)], [(0, "vup", .5), (14, "kapi", .6)], m="sinsi")
S(e3, 84, [(4, 8)], [(24, "vup", .4), (32, "koku", .4)])
S(e4, 76, [(4, 9)], [(60, "carp", .8)])
S(e5, 50, [], [(2, "ohh", .4), (26, "kikir", .5)], m="hafif")


# =============================================== TEPE
def h2(c, q):
    f = q.f
    c.save(); cam(c, 960, 560, lerp(1.25, 1.4, f / q.n))
    w_tepe(c, q.g); grass(c, 0, 850, 0x86dc62, 0x57b84f); flags(c, 40, 160, 1880, 180, 70, f, 13)
    T.wagon(c, 1290, 960, 1.1); T.cake(c, 1290, 960 - 103, 1.1)
    tt = seg(f, 40, 60)
    A(c, q, "T", 700 + 5 * math.sin(f * 2.6) * tt, 960, 1.3, "cosku", look=(.4, -.1), h=14 * abs(math.sin(f * .5)) * tt, **J("T", "kalk" if f > 8 else "bel", f))
    A(c, q, "P", 1030, 965, 1.35, "mutlu" if f < 36 else "sok", face=-1 if f > 30 else 1, look=(.8, -.6), **J("P", "bel" if f < 40 else "kalk", f))
    c.restore()


def h0(c, q):
    """tepeye cikaris: Thumpy ceker, Pip iter"""
    f = q.f
    u = f / q.n
    c.save(); cam(c, 960, 600, 1.12, -9)
    c.save(); c.translate(-300 * u, 0); w_tepe(c, q.g); c.restore()
    grass(c, 300 * u, 850, 0x86dc62, 0x57b84f)
    g = f * .7
    x = lerp(760, 940, u)
    T.shadow(c, x, 960, 230); T.wagon(c, x, 960, 1.05, roll=f * 5, handle=12); T.cake(c, x, 960 - 99, 1.05, top=False, shear=-.05 + .05 * math.sin(f * .35))
    A(c, q, "T", x + 440, 965, 1.15, "kararli" if (f // 30) % 2 == 0 else "bagir", teeth=1 if (f // 30) % 2 else 0, look=(.9, 0), dans=False, lean=20, **{**T.run(f / 24, 50, 40, 26)}, hn=(-110, 20), hf=(-60, 10))
    A(c, q, "P", x - 262, 972, 1.2, "kararli", look=(.9, 0), dans=False, lean=22, **T.run(f / 12, 26, 26, 30), hn=(0, 80), hf=(0, 8))
    for k in range(3):
        d = (f + 6 * k) % 18
        c.drawPath(ov(x + 520 - 7 * d + 20 * k, 520 - 7 * d + .6 * d * d, 8, 12), fill(C(0x7fd8ff)))
    c.restore()


S(h0, 104, [], [(4, "gicir", .3), (40, "gicir", .3), (76, "gicir", .3), (88, "ohh", .3)], m="hafif")
S(lambda c, q: F.s1(c, q.f, 80), 80, [(4, 10)], [(41, "ding", .9)])
S(h2, 112, [(4, 11), (44, 12)])
S(lambda c, q: F.s2(c, q.f, 50), 50, [], [(0, "titre", .6), (29, "firla", .7)], m="gergin")
S(lambda c, q: F.s3(c, q.f, 20), 20, [], [(5, "thump", 1.25)], m="-")
S(lambda c, q: F.s4(c, q.f, 50), 50, [], [(4, "pop", .6), (24, "boing", 1.0), (28, "yuvarlan", .6)])


def h5(c, q):
    f = q.f
    F.cam and None
    a = dict(q.f and {} or {})
    F.s5(c, f, 40) if not q.konusan() else None
    if q.konusan():
        hiz_zemin(c, f, 0xb48cf5, 0xc6a5fb)
        v = 5 * math.sin(f * 2.9)
        A(c, q, "T", 640 + v, 1560, 3.0, "eyvah", look=(.5, 0), hn=(-70, -70), hf=(20, -90), golge=False); A(c, q, "P", 1440 - v, 1070, 3.0, "eyvah", face=-1, look=(.4, 0), hn=(0, 110), hf=(0, 60), golge=False)


S(h5, 46, [(31, 13)], [(18, "boing", .7)])


# =============================================== KOVALAMACA
def tekerlek(c, q, pal, pk=False, camur=False, extra=None):
    """alcak yakin: tekerler + sallanan pasta"""
    g = q.g
    c.save(); cam(c, 960, 640, 1.0, 6)
    w_yol(c, g * 60, pal, g, extra)
    c.drawRect(R_(-900, 880, W + 900, H + 900), fill(C(pal.get("rd", 0xf4dfae))))
    for k, x in strip(g * 60, 1, 190, 900):
        c.drawPath(ov(x, 960 + 90 * rnd(k, 1), 60, 14), fill(C(pal.get("rdd", 0xdfc083))))
    hop = 40 * max(0, math.sin(q.vur * math.pi)) ** 2
    ride(c, 980, 1010, 2.0, g, shear=.12 * math.sin(q.vur * math.pi), hop=hop, rot=3 * math.sin(q.vur * math.pi), sq=.05 * math.sin(q.vur * P2), pipk=pasta_pip(q) if pk else None, top=not pk, roll=g * 30)
    for j in range(2):
        if camur:
            sicrat(c, 760 + 420 * j, 1000, g + 6 * j, n=9)
        else:
            dust(c, 700 + 420 * j, 1005, (g + 5 * j) % 14, 1.2, j)
    speed(c, g, 10, .5, ymin=0, ymax=760)
    c.restore()


def yuz(c, q, a, b, w="T", e="bagir", dis=False, kir=False):
    """yakin yuz: 'Stop, stop!'"""
    g = q.g
    hiz_zemin(c, g, a, b); speed(c, g, 14, .5)
    v = abs(math.sin(q.vur * math.pi))
    if w == "T":
        A(c, q, "T", 700 if dis else 880, 1500 - 30 * v, 2.9, e, look=(.8, 0), lean=8, hf=(70, -120 * v - 10), hn=(-10, 0), golge=False, dans=False)
        if dis:
            A(c, q, "P", 1560, 1050 - 60 * v, 2.3, e, look=(.8, 0), wind=.1, golge=False, dans=False, **J("P", "kalk", g))
        else:
            word(c, "STOP!", 1530, 300 - 40 * v, 150 + 50 * v, 0xffffff, 0x8a1f4a, 6, 34)
        if kir:
            for k in range(7):
                T.splat(c, (800, 1010, 790, 1090, 900, 700, 900)[k], (600, 745, 930, 640, 1010, 1040, 455)[k] - 30 * v, 22 + 14 * rnd(k, 1), k, 0x8a5a3a, 0x5a3822)
    else:
        T.cake(c, 960, 1240, 2.6, hole=True, shear=.05 * math.sin(g * .5))
        A(c, q, "P", 960, 1090, 3.0, e, look=(.4, 0), wind=.9, legs=False, golge=False, dans=False, lean=6 * math.sin(q.vur * math.pi), **J("P", "kalk", g))
        T.splat(c, 960, 990, 235, 4, 0xffffff, 0xb9a7d6)


def c1a(c, q): kov(c, q, BAHCE, px=830)
def c1b(c, q): tekerlek(c, q, BAHCE)
def c1c(c, q): yuz(c, q, 0xff8f6b, 0xffa585, dis=True)
def c1d(c, q): kov(c, q, TARLA, 1.0, 3, 960, 520, arka=lambda cm: aycicek(c, cm), px=860, on=0x6aa83f, tx=480, rx=1380)


V("stop", 1, "TP", [(c1a, 12, [(0, "yuvarlan", .4)]), (c1b, 8), (c1c, 8), (c1d, 8)])
S(lambda c, q: F.s7(c, q.f, 60), 60, [(11, 14)], [(0, "fren", .4), (42, "splat", 1.0), (42, "thump", .5)], m="kovala")
S(lambda c, q: F.s8(c, q.f, 60) if not q.konusan() else yuz(c, q, 0x58c8f5, 0x7fd8fb, "P", "cosku"), 76, [(29, 15)], [(18, "pop", .7)])


def c2a(c, q): kov(c, q, CAMAS, 1.08, 2.5, pk=True, v=34, arka=lambda cm: fence(c, cm * .6, 806), ust=lambda cm: camasir(c, cm, q.g), on=0x3f9450, tx=520, rx=1290)
def c2b(c, q): yuz(c, q, 0x6fd3c0, 0x8fe3d2, "P", "cosku")
def c2c(c, q): yuz(c, q, 0xf58fb5, 0xf9a8c6)
def c2d(c, q): kov(c, q, CAMAS, 1.35, -3, 900, 640, pk=True, v=34, arka=lambda cm: fence(c, cm * .6, 806), ust=lambda cm: camasir(c, cm, q.g), on=0x3f9450, terse=True, tx=520, rx=1290)


V("stop", 2, "TP", [(c2a, 12), (c2b, 8), (c2c, 8), (c2d, 8)])


def g2(c, q):
    F.s9(c, q.f, 80)


def g2b(c, q):
    """sort basinda: 'Who turned off the light?'"""
    f = q.f
    hiz_zemin(c, f, 0x5b6fe0, 0x6d80ea)
    kal = seg(f, 40, 46)
    x = 860 + 26 * math.sin(f * .5) * (1 - kal)
    A(c, q, "T", x, 1480, 2.8, "duz" if kal < .5 else "gul", look=(.3, 0), hn=(-60 + 20 * math.sin(f * .6), -70), hf=(60, -90 + 30 * math.sin(f * .7)), golge=False)
    c.save(); c.translate(x + 100, 1480 - 2.8 * 405 - 760 * kal ** 2); c.rotate(4 * math.sin(f * .5) + 200 * kal); c.scale(3.5, 3.0); shorts(c, 1); c.restore()


S(g2, 62, [], [(13, "vup", .7), (54, "vup", .8), (54, "boing", .8)], m="kovala")
S(g2b, 62, [(5, 16)], [(40, "firla", .4)])


def c3a(c, q): kov(c, q, CAMUR, 1.12, 5, pk=True, camur=True, on=0x6a7a3a, tx=520)
def c3b(c, q): tekerlek(c, q, CAMUR, True, True)
def c3c(c, q): yuz(c, q, 0xc98a5a, 0xd99c6c, kir=True)
def c3d(c, q): kov(c, q, CAMUR, 1.0, -2, 960, 520, pk=True, camur=True, on=0x6a7a3a, tx=450, rx=1350, te="sok", hopk=2)


V("stop", 3, "TP", [(c3a, 12), (c3b, 8, [(b, "plop", .35) for b in range(8)]), (c3c, 8), (c3d, 8)])


def g3(c, q):
    """gobek ustu kayip arabayi gecer"""
    f, g = q.f, q.g
    c.save(); cam(c, 960, 560, 1.12, 3)
    cm = g * 44
    w_yol(c, cm, CAMUR, g); camurlu(c, g, cm)
    rx = 1200 - 420 * k_(f, 20, 70)
    tx = lerp(120, 1500, ease(seg(f, 4, 62))) + 900 * seg(f, 74, 92) ** 2
    ride(c, rx, 925, 1.0, g, shear=.07 * math.sin(g * .4), hop=14 * abs(math.sin(g * .4)), pipk=pasta_pip(q, look=(cl((tx - rx) / 400, -1, 1), .1), face=1), top=False)
    e = "cosku" if f < 58 else "sok"
    T.shadow(c, tx + 60, 960, 260)
    c.save(); c.translate(tx, 948); c.rotate(78 + 3 * math.sin(f * .6), 0, -70)
    A(c, q, "T", 0, 40, 1.05, e, look=(.5, -.6), golge=False, hn=(-40, -120), hf=(60, -170), hrot=-64, tail=.8 * math.sin(f * .5), fn=(-20, 20), ff=(0, 24)); c.restore()
    for j in range(3):
        sicrat(c, tx - 40 + 120 * j, 950, g * 1.4 + 5 * j, n=7)
    speed(c, g, 8, .4, ymin=0, ymax=700); fg(c, cm, 0x6a7a3a)
    c.restore()


S(g3, 96, [(8, 17)], [(0, "fren", .5), (4, "kay", .5), (76, "firla", .5)], m="kovala")


def karma(c, q):
    """agaclarin arasinda ters yuz kovalamaca (4 gecis)"""
    f = q.f; g = q.g
    w_yol(c, 300, BAHCE, g)
    R = [0, 74, 148, 226]
    j = sum(f >= a for a in R) - 1; d = f - R[j]
    pk = pasta_pip(q)
    y = 930
    if j == 0:
        x = lerp(-300, 2900, d / 74)
        ride(c, x, y, 1.0, g, shear=.08 * math.sin(g * .5), hop=14 * abs(math.sin(g * .5)), pipk=pk, top=False); A(c, q, "T", x - 700, y + 8, 1.05, "bagir", **kosu(g))
    elif j == 1:                                              # araba Thumpy'yi kovalar
        c.save(); c.translate(W, 0); c.scale(-1, 1)
        x = lerp(-300, 2900, d / 74)
        A(c, q, "T", x, y + 8, 1.05, "sok", **{**kosu(g), "look": (-.9, 0), **J("T", "kalk", g)}); ride(c, x - 640, y, 1.0, g, shear=.08 * math.sin(g * .5), hop=14 * abs(math.sin(g * .5)), pipk=pk, top=False); c.restore()
    elif j == 2:                                              # Thumpy arabada, Pip kosar
        x = lerp(-300, 2900, d / 78)
        T.shadow(c, x, y, 230); T.wagon(c, x, y, 1.0, roll=g * 24)
        A(c, q, "T", x - 10, y - 78, .95, "cosku", golge=False, dans=False, hip=(0, 26), fn=(34, -10), ff=(40, -10), look=(.5, 0), **J("T", "kalk", g))
        px = x - 620
        c.save(); c.translate(px + 10, y - 170); T.cake(c, 0, 0, .8, hole=True, shear=.1 * math.sin(g * .6)); c.restore()
        A(c, q, "P", px, y + 20, 1.2, "bagir", **{**pkosu(g), "hn": (0, 150), "hf": (0, 66)})
    else:                                                     # agac arkasindan bakarlar; araba tek basina gecer
        x = 960 + 40 * math.sin(d * .1) if d < 62 else 960 + 1500 * seg(d, 62, 92) ** 2
        ko = k_(d, 6, 14)
        if d < 34:
            A(c, q, "P", lerp(1660, 1480, ko), y, 1.25, "merak", face=-1, look=(.9, 0))
        A(c, q, "T", lerp(200, 380, ko), y + 8, 1.1, "merak" if d < 60 else "sok", look=(.9, 0))
        u = seg(d, 34, 50)
        if d < 50:
            T.shadow(c, x, y, 230); T.wagon(c, x, y, 1.0, roll=20 * math.sin(d * .1)); T.cake(c, x, y - 94, 1.0, hole=True)
            if u > 0:
                A(c, q, "P", lerp(1480, x, u), lerp(y, y - 150, u) - 300 * math.sin(u * math.pi), 1.25, "cosku", face=-1, golge=False, wind=.7, look=(.8, .3), **J("P", "kalk", g))
        else:
            ride(c, x, y, 1.0, g if d > 62 else 0, pipk={**pk, **(E["sok"] if d > 60 else {})}, top=False, sq=wob(d, 50, .2, 8, 6))
    for x in (150, 960, 1770):                                # on agaclar
        tree(c, x, 1050, 2.0 if x != 960 else 1.9, 0xff9ec4, 0xe87aa8, kind=0 if x != 960 else 1) if not (j == 3 and x == 960) else None
    fg(c, 0, 0x4d9e4a, y=1040)


S(karma, 326, [], [(0, "vuhu", .4), (74, "fren", .3), (80, "vuhu", .3), (148, "kikir", .4), (226, "fren", .3), (232, "vup", .4), (238, "vup", .4), (50 + 226, "splat", .5), (62 + 226, "firla", .5)], m="kovala")


def kop(c, q, z=1.0, cx=960, cy=560, rot=0, v=30, pk=True, te="bagir", tx=560, rx=1240, terse=False):
    g = q.g
    c.save()
    if terse:
        c.translate(W, 0); c.scale(-1, 1)
    cam(c, cx, cy, z, rot)
    cm = g * v
    b = 12 * math.sin(q.vur * P2)
    m_kopru(c, g, b, cm); tahtalar(c, b, cm=cm)
    ride(c, rx, guverte(rx, b), .95, g, shear=.08 * math.sin(g * .42), hop=18 * abs(math.sin(q.vur * math.pi)), pipk=pasta_pip(q), top=False)
    A(c, q, "T", tx, guverte(tx, b) + 6, .98, te, **kosu(g))
    speed(c, g, 7, .4, ymin=0, ymax=640)
    c.restore()


def c4a(c, q): kop(c, q, 1.0)
def c4b(c, q): kop(c, q, 1.7, 1230, 640, 3)
def c4c(c, q): yuz(c, q, 0x59b8f0, 0x74c8f7)
def c4d(c, q): kop(c, q, 1.15, 900, 600, -3, tx=lerp(560, 860, k_(q.f, 0, q.n)), te="kararli", terse=True)


V("stop", 4, "TP", [(c4a, 12, [(b * 2, "tak", .25) for b in range(6)]), (c4b, 8), (c4c, 8), (c4d, 8)])


def b1(c, q):
    """tutarlar: gicirdar, durur"""
    f = q.f
    dur = k_(f, 0, 56)
    c.save(); cam(c, 1000, 590, lerp(1.2, 1.35, dur), 0, 5 * (1 - dur), f)
    cm = 24 * f - 24 * f * f / 112 if f < 56 else 24 * 28
    m_kopru(c, q.g, 0, cm); tahtalar(c, 0, cm=cm)
    rx = 1230
    ride(c, rx, guverte(rx), .95, f, roll=cm * .9, shear=.12 * (1 - dur) + wob(f, 56, -.16, 12, 10), pipk={**F.pip_in_cake(f), **E["kararli" if f < 60 else "mutlu"], "look": (-.6, 0), "hn": (0, 140 + 30 * math.sin(f * 1.4) * (1 - dur))}, top=False)
    A(c, q, "T", 905, guverte(905) + 6, .98, "bagir" if f < 56 else "sok", dans=False, lean=-20 * (1 - k_(f, 58, 66)), hn=(108, -8), hf=(74, 0), look=(.9, 0), teeth=1 if f < 56 else 0, fn=(60 * (1 - dur), 0), ff=(50 * (1 - dur), 0))
    if f < 56:
        for j in range(2):
            dust(c, 930 + 60 * j, guverte(905), (f + 6 * j) % 12, .7, j)
    c.restore()


def b2(c, q):
    f = q.f
    c.save(); cam(c, 1060, 560, 1.4)
    m_kopru(c, q.g); tahtalar(c)
    zp = k_(f, 44, 60)
    ride(c, 1230, guverte(1230), .95, 0, pipk={**pasta_pip(q), **({} if f < 58 else E["sok"]), "look": (-.4, -.2 * (f > 40)), "hn": (0, 140 + 14 * math.sin(f * .8))}, top=False)
    A(c, q, "T", 860, guverte(860) + 6, 1.0, "cosku", look=(.5, -.2), h=70 * abs(math.sin(f * .2)) * (f > 18), **J("T", "kalk" if f > 18 else "bel", f))
    c.restore()


def b3(c, q):
    """Pip: 'Thumpy, no...'"""
    f = q.f
    hiz_zemin(c, f, 0x7a6ff0, 0x8f85f7)
    c.save(); cam(c, 960, 620, lerp(1.0, 1.3, k_(f, 10, 44)))
    T.cake(c, 960, 1240, 2.6, hole=True)
    A(c, q, "P", 960, 1090, 3.0, "sok" if f < 6 else "eyvah", teeth=0, look=(-.5, -1 + .2 * math.sin(f * .3)), legs=False, golge=False, hn=(0, 20), hf=(0, 40)); T.splat(c, 960, 990, 235, 4, 0xffffff, 0xb9a7d6); c.restore()



def b4(c, q):
    """kopru yay gibi: coker, firlatir"""
    f = q.f
    bend = 150 * seg(f, 2, 7) if f < 7 else 150 * math.exp(-(f - 7) / 9) * math.cos((f - 7) * .8)
    c.save(); cam(c, 960, lerp(600, 420, k_(f, 8, 24)), 1.0, 0, 16 * math.exp(-max(0, f - 3) / 6), f)
    m_kopru(c, q.g, bend); tahtalar(c, bend)
    A(c, q, "T", 640, guverte(640, bend) + 6, .98, "cosku" if f < 12 else "sok", look=(.9, -.9 * (f > 9)), sq=wob(f, 2, .2, 9, 7), **J("T", "kalk", f))
    fl = max(0, f - 8)
    ride(c, 1230 + 14 * fl, guverte(1230, bend) - 44 * fl + .5 * fl * fl if f >= 8 else guverte(1230, bend), .95, f, pipk={**F.pip_in_cake(f), **E["sok"], "wind": min(1, fl / 6), "look": (.2, -.6)}, rot=-16 * seg(f, 8, 16), top=False)
    if f < 14:
        dust(c, 640, guverte(640, bend), f - 2, 1.5, 2)
    c.restore()


S(b1, 84, [], [(0, "gicir", .7), (4, "fren", .4), (57, "ohh", .3)], m="gergin")
S(b2, 66, [(4, 18), (24, 19)], [(20, "can", .5)], m="hafif")
S(b3, 46, [(8, 20)], [(14, "dus", .3)], m="-")
S(lambda c, q: F.s3(c, q.f, 20), 20, [], [(5, "thump", 1.25)])
S(b4, 44, [], [(2, "tak", .8), (8, "boing", 1.2), (9, "firla", .7)])
S(lambda c, q: F.s11(c, q.f, 80), 80, [], [(0, "vuhu", .4)], m="ruya")


# =============================================== GOL
def golde(c, q, x=1250, bat=0.0, pe=None, rot=0, dalga=0):
    """nilufer + araba + Pip"""
    f = q.g
    y = 890 + 5 * math.sin(f * .1) + 34 * bat
    for k in range(3):
        u = (f * .012 + k / 3) % 1
        c.drawPath(ov(x, y + 10, 330 + 240 * u, 50 + 40 * u), pen(C(0xffffff, 150 * (1 - u)), 6))
    nilufer(c, x, y, 1.0, bat)
    ride(c, x, y + 6, .8, 0, roll=0, pipk={**pasta_pip(q), **(pe or {})}, top=False, rot=rot + 2.5 * math.sin(f * .08))
    if bat > 0:
        c.save(); c.clipRect(R_(x - 420, y + 34 - 30 * bat, x + 420, H + 400))
        c.drawPath(ov(x, y + 62, 330, 46), fill(C(0x4fb4d4), .8)); c.restore()


def l1(c, q):
    """plop"""
    f = q.f
    c.save(); cam(c, 1130, 640, 1.2, 0, 10 * math.exp(-max(0, f - 14) / 5) * (f >= 14), f)
    m_gol(c, q.g)
    if f < 14:
        nilufer(c, 1250, 890, 1.0); ride(c, 1250 - 12 * (14 - f), 896 - 60 * (14 - f), .8, f, pipk={**F.pip_in_cake(f), **E["sok"], "wind": 1}, top=False, rot=16 * (1 - f / 14))
    else:
        golde(c, q, pe=dict(E["sok"] if f < 34 else E["merak"], sq=wob(f, 14, .25, 9, 8), wind=.1, look=(.8 * math.sin(f * .16), .5), hn=(0, 40), hf=(0, 20)), bat=max(0, wob(f, 14, 1, 14, 9)))
        for k in range(16):
            d = f - 14; a = -math.pi * (.06 + .88 * k / 15)
            c.drawPath(ov(1250 + (120 + 20 * d) * math.cos(a) * 1.4, 890 + (30 + 40 * rnd(k, 1)) * d * math.sin(a) * .8 + 2.2 * d * d, 11, 16), fill(C(0xdff7ff), 1 - seg(f, 30, 44)))
    A(c, q, "B", 590, 912, .8, "sok" if f < 40 else "merak", look=(.8, .1))
    c.restore()


def l2(c, q):
    """yaprak yavasca batiyor"""
    f = q.f
    c.save(); cam(c, 1230, 760, 1.9)
    m_gol(c, q.g)
    golde(c, q, bat=.5 + .5 * k_(f, 0, q.n), pe=dict(E["eyvah"], teeth=0, wind=.05, look=(-.2 + .5 * math.sin(f * .14), .9), hn=(0, 30), hf=(0, 46)))
    for k in range(6):
        u = (f * .03 + k / 6) % 1
        c.drawCircle(1000 + 90 * k, 960 - 50 * u, 12 * (1 - u) + 4, pen(C(0xffffff), 5))
    c.restore()


def uz(c, q, z=1.25, cx=560, cy=640, te="uzgun", B_=None, T_=None, karanlik=.0):
    c.save(); cam(c, cx, cy, z)
    m_gol(c, q.g); golde(c, q, 1330, .6, dict(E["merak"], look=(-.8, 0), wind=.05))
    A(c, q, "T", 330, 940, 1.15, te, **{"dans": False, "look": (.3, .9), "sq": .05, "tail": -.6, "hn": (6, 14), "hf": (0, 12), **(T_ or {})})
    if B_ is not None:
        b = {"x": 570, "e": "merak", "look": (-.7, -.4), **B_}
        A(c, q, "B", b.pop("x"), b.pop("y", 950), .85, b.pop("e"), **b)
    c.restore()
    if karanlik:
        c.drawRect(R_(0, 0, W, H), fill(C(0x2a3a6e), karanlik))


def u1(c, q):
    f = q.f
    uz(c, q, lerp(1.0, 1.25, k_(f, 0, q.n)), lerp(960, 640, k_(f, 0, q.n)), lerp(560, 640, k_(f, 0, q.n)), karanlik=.10)


def u2(c, q):
    """ayaklarina bakar (yakin plan ayak); Blip pat pat"""
    f = q.f
    pat = max(0, math.sin(f * .42)) if f > 34 else 0
    c.save(); cam(c, 520, 850, 2.3)
    m_gol(c, q.g)
    A(c, q, "T", 330, 940, 1.15, "uzgun", dans=False, look=(.3, .9), fnr=-8 * max(0, math.sin(f * .3)) * (f < 30), hn=(6, 14))
    bx = lerp(900, 600, out(seg(f, 10, 28)))
    A(c, q, "B", bx, 950, .85, "merak", h=60 * abs(math.sin(seg(f, 10, 28) * P2)), look=(-.8, -.2), hn=(-50 + 6 * pat, 6 - 26 * pat))
    c.restore()


def u3(c, q):
    f = q.f
    c.drawRect(R_(0, 0, W, H), grad(0, 1080, 0x7fa4d8, 0xc3dbf0))
    for k in range(5):
        cloud(c, 200 + 420 * k + f * .5, 170 + 70 * (k % 2), 1.1, 0xe4eefa, sh=0xc4d6ee)
    A(c, q, "T", 860, 1470, 2.8, "uzgun", dans=False, look=(.2, .8), golge=False, hrot=6)
    u = (f * .02) % 1
    if f > 26:
        c.drawPath(path(("M", 0, 0)), pen(C(0xffffff), 1))
        dy = 26 * ((f - 26) * .06 % 1) ** 2 * 10
        c.drawPath(ov(905, 660 + dy, 14, 21), pen(C(0x2f7fc4), 8)); c.drawPath(ov(905, 660 + dy, 14, 21), fill(C(0x9fe0ff)))


def u4(c, q):
    f = q.f
    c.save(); cam(c, 1330, 690, 1.75)
    m_gol(c, q.g)
    golde(c, q, 1330, .75 + .2 * f / q.n, dict(look=(-.7, -.1), wind=.1, hn=(0, 130 + 34 * math.sin(f * .6)), hf=(0, 56 + 20 * math.sin(f * .6)), brow=-8))
    c.restore()


def u5(c, q):
    f = q.f
    c.drawRect(R_(0, 0, W, H), grad(0, 1080, 0x9fc4ea, 0xe0f0fa))
    A(c, q, "T", 820, 1470, 2.8, "merak", dans=False, look=(.9, 0), golge=False, hn=(4, 0), sq=wob(f, 2, -.05, 10, 8))
    A(c, q, "B", 1500, 1060, 1.7, "gul" if f > 18 else "merak", look=(-.6, -.4), golge=False)


def u6(c, q):
    f = q.f
    c.save(); cam(c, 1330, 690, lerp(1.5, 1.9, f / q.n), 3 * math.sin(f * .2))
    m_gol(c, q.g)
    golde(c, q, 1330, 1, dict(look=(-.7, -.2), wind=.3, hn=(0, 130 + 34 * math.sin(f * .7)), hf=(0, 56 + 20 * math.sin(f * .7)), y=-20 * abs(math.sin(f * .3))))
    c.restore()


def u7(c, q):
    """gulumser, kararli olur; Blip alkislar"""
    f = q.f
    k = k_(f, 8, 24)
    hiz_zemin(c, f, 0x4fbf8a, 0x68cf9d)
    A(c, q, "T", 760, 1470, 2.7, blend(E["uzgun"], E["kararli"], k), dans=False, look=(.7, lerp(.6, 0, k)), golge=False, hn=lerp2((0, 10), (-14, 0), k), hf=lerp2((0, 0), (40, -60), k), sq=wob(f, 24, -.08, 9, 7))
    A(c, q, "B", 1480, 1050, 1.8, "cosku", look=(-.5, -.3), golge=False, h=40 * abs(math.sin(f * .35)), **J("B", "kalk", f))


def dalga(c, x, y, w_, h, f):
    p = skia.Path(); p.moveTo(x - w_, H + 300)
    p.cubicTo(x - w_ * .6, y + h, x - w_ * .5, y + 20, x, y); p.cubicTo(x + w_ * .5, y + 20, x + w_ * .6, y + h, x + w_, H + 300); p.close()
    c.drawPath(p, pen(C(0x1f6f9f), 20)); c.drawPath(p, grad(y, H, 0x8fe4f7, 0x2f90c4))
    for k in range(9):
        c.drawCircle(x + (k - 4) * w_ * .085, y + 6 + 5 * abs(k - 4) ** 1.6 + 6 * math.sin(f * .5 + k), 46 - 3 * abs(k - 4), fill(C(0xffffff)))
    for k in range(5):
        xx = x + (k - 2) * w_ * .16
        c.drawPath(path(("M", xx, y + 120 + 40 * abs(k - 2)), ("Q", xx + 14 * math.sin(f * .4 + k), y + 300, xx * 1.0 + (k - 2) * 30, y + 560), close=False), pen(C(0xffffff, 140), 12))


def u8(c, q):
    f = q.f
    up = out(seg(f, 4, 40), 2)
    yy = lerp(940, 250, up)
    c.save(); cam(c, 1060, lerp(600, 440, up), 1.0, 0, 12 * math.exp(-f / 9), f)
    m_gol(c, q.g)
    dalga(c, 1330, yy, 620, 500, f)
    ride(c, 1330, yy - 10, .85, f, pipk={**F.pip_in_cake(f), "wind": .8}, top=False, rot=6 * math.sin(f * .4))
    A(c, q, "T", 330, 940, 1.1, "cosku", look=(.8, -.9), sq=wob(f, 0, .18, 9, 7), **J("T", "kalk", f)); A(c, q, "B", 570, 950, .85, "sok", look=(.6, -.9), h=50 * abs(math.sin(f * .2)))
    for k in range(20):
        d = (f + 5 * rnd(k, 3)) % 26
        c.drawPath(ov(1330 + 34 * d * (rnd(k, 1) - .5) * 1.6, yy - 26 * d * rnd(k, 2) + 1.4 * d * d, 10, 14), fill(C(0xdff7ff)))
    c.restore()


def u9(c, q):
    """bulutlarin ustunde ucus"""
    f = q.f
    sky(c, 0x4fb4f5, 0xbfe9ff); sun(c, 1560, 210, 110, t=f)
    for k, x in strip(f * 26, .5, 480):
        cloud(c, x, 330 + 160 * rnd(k, 1), 1.0)
    y = 560 - 130 * math.sin(f / q.n * math.pi)
    ride(c, 900 + 60 * math.sin(f * .1), y + 190, 1.25, f, pipk={**pasta_pip(q), "wind": 1, "look": (.6, .1), "hn": (0, 130 + 30 * math.sin(f * .7)), "hf": (0, 60 + 30 * math.sin(f * .7))}, top=False, rot=lerp(-10, 14, f / q.n), roll=f * 9)
    for k in range(3):
        bx = (200 + 700 * k - f * 9) % 2200 - 100
        by = 260 + 50 * k
        for s_ in (-1, 1):
            c.drawPath(path(("M", bx, by), ("Q", bx + s_ * 24, by - 26 * math.sin(f * .6 + k), bx + s_ * 52, by - 6), close=False), pen(C(0x3f6f9f), 9))
    for k, x in strip(f * 60, 1, 560):
        cloud(c, x, 960 + 60 * rnd(k, 2), 2.0)


S(l1, 62, [], [(14, "sicra", .9), (30, "tek", .4)], m="-")
S(l2, 48, [], [(6, "kopuk", .6), (22, "kopuk", .6)])
S(u1, 66, [], [], m="uzgun")
S(u2, 84, [], [(40, "pat", .5), (55, "pat", .5), (70, "pat", .5)])
S(u3, 72, [(10, 21)])
S(u4, 66, [(4, 22)], [(0, "kopuk", .5)])
S(u5, 38, [(8, 23)], [(2, "tek", .4)])
S(u6, 90, [(5, 24)], [(20, "kopuk", .5)], m="gergin")
S(u7, 60, [(8, 25)])
S(lambda c, q: F.s2(c, q.f, 50), 48, [], [(0, "titre", .6), (29, "firla", .7)])
S(lambda c, q: F.s3(c, q.f, 20), 20, [], [(5, "thump", 1.35)], m="-")
S(u8, 64, [], [(0, "sicra", 1.2), (4, "dalga", .8)], m="ruya")
S(u9, 80, [(20, 0)], [(0, "vuhu", .5)])


# =============================================== MOMO'NUN BAHCESI
def bah(c, q, z, cx, cy, mess=True):
    cam(c, cx, cy, z)
    w_momo(c, q.g); flowerbed(c, 99, 1130, 7, 0)
    if mess:
        for k in range(9):
            T.splat(c, 500 + 130 * k, 990 + 40 * rnd(k, 2), 34 + 30 * rnd(k, 3), k, (0xffb3d1, 0xffffff)[k % 2], 0xc45f8f)
        c.save(); c.translate(1480, 900); c.rotate(118); T.wagon(c, 0, 0, .9, roll=q.f * 10); c.restore()


def krema(c, f):
    if f < 14:
        u = ease(seg(f, 0, 13)); p = skia.Path(); p.moveTo(0, H + 50)
        for k in range(25):
            x = k * 80; yy = -120 + (H + 300) * u * (.8 + .5 * rnd(k // 2, 5)) - 60 * (k % 2)
            p.lineTo(x, yy) if k == 0 else p.quadTo(x - 40, yy - 40, x, yy)
        p.lineTo(W, H + 50); p.close(); c.drawPath(p, fill(C(0xffb3d1)))


def mm(c, q, e, look=(.1, 0), kiraz=1, **kw):
    """krema icinde Momo + basinda kiraz"""
    MX, MY = 900, 975
    h = kw.pop("h", 0)
    A(c, q, "M", MX, MY, 1.25, {**(E[e] if isinstance(e, str) else e), "mess": 1}, h=h, look=look, **kw)
    if kiraz:
        T.cherry(c, MX + 66, MY - h - 1.25 * 344 * (1 - kw.get("sq", 0)), 1.25)


def n1(c, q):
    """uzun sessizlik; kiraz duser"""
    f = q.f
    ch = 52
    c.save(); bah(c, q, 1.6, 930, 700)
    e = dict(E["sakin"], lid=.2, smile=0)
    if f in (18, 19, 30, 31, 32, 64, 65):
        e["lid"] = .98
    mm(c, q, e, (.1, -1 if ch <= f < ch + 7 else 0), 0, sq=wob(f, ch, .12, 8, 6))
    hy0 = 975 - 1.25 * 344 * (1 - wob(f, ch, .12, 8, 6))
    if f > ch - 9:
        T.cherry(c, 966, lerp(100, hy0, seg(f, ch - 9, ch) ** 1.5) if f < ch else hy0, 1.25)
    c.restore(); krema(c, f)


def n2(c, q):
    """Pip yunden cikar"""
    f = q.f
    c.save(); bah(c, q, 1.6, 880, 660)
    k = back(seg(f, 4, 10), 2.4)
    A(c, q, "P", 768, 805 - 135 * k, 1.12, "cosku", legs=False, golge=False, look=(.7, .2), sq=wob(f, 4, -.2, 8, 6), wind=.1, **J("P", "kalk", f))
    mm(c, q, dict(E["duz"], smile=0), (-.8, -.4), sq=wob(f, 4, .1, 8, 6))
    c.restore()


def n3(c, q):
    f = q.f
    c.save(); bah(c, q, 1.22, 760, 640)
    A(c, q, "P", 768, 670, 1.12, "eyvah", teeth=0, legs=False, golge=False, look=(-.4 if f < 50 else .8, .1), wind=.1)
    mm(c, q, dict(E["duz"], smile=0, lid=.15), (-.7 if f < 70 else .1, 0))
    u = out(seg(f, 0, 14), 2); tx = lerp(-420, 400, u)
    dust(c, tx + 60, 981, f - 4, 1.1, 3)
    A(c, q, "T", tx, 985, 1.15, "eyvah", look=(.9, 0) if f < 60 else (.4, .8), lean=-18 * (1 - seg(f, 10, 18)) + wob(f, 14, 8, 9, 7), hn=(20, -8), hf=(20, -40 + 10 * math.sin(f * .3)), tail=-.5)
    c.restore()


def n4(c, q):
    """yalar... begenir"""
    f = q.f
    c.save(); bah(c, q, lerp(2.0, 2.3, k_(f, 0, 24)), 950, 600)
    y = k_(f, 8, 14)
    e = dict(E["duz"], smile=0) if f < 22 else dict(E["cosku"] if f > 34 else E["mutlu"], clean=1)
    mm(c, q, e, (0, .7) if f < 26 else (.3, 0), hn=lerp2((0, 0), (44, -92), y) if f < 26 else lerp2((44, -92), (10, -30), k_(f, 26, 32)), hf=(20, -90 * k_(f, 34, 40)), sq=wob(f, 24, -.08, 9, 7))
    if f > 26:
        isik(c, 960, 520, f, 8, 260)
    c.restore()


def n5(c, q):
    f = q.f
    b = abs(math.sin(f * .314))
    c.save(); bah(c, q, 1.15, 790, 640)
    A(c, q, "P", 768, 670 - 20 * b, 1.12, "gul", legs=False, golge=False, op=.4 + .5 * b, look=(.4, 0), **J("P", "kalk", f))
    mm(c, q, dict(E["gul"], clean=1, op=.4 + .5 * b), (.2, 0), sq=.06 * b, h=10 * b)
    A(c, q, "T", 380, 985, 1.15, "gul", op=.4 + .5 * b, look=(.8, 0), h=50 * abs(math.sin(f * .157)), **J("T", "kalk", f))
    confetti(c, f); c.restore()


def gokk(c, q):
    """gokkusagindan kayis"""
    f = q.f
    sky(c, 0x6fcbff, 0xdff5ff); sun(c, 260, 200, 90, t=f)
    cx, cy, r = 960, 1250, 900
    for k, col in enumerate((0xff5f6e, 0xff9d3c, 0xffd83d, 0x6fd96a, 0x59b8ff, 0xa07bff)):
        c.drawPath(ov(cx, cy, 1.15 * (r - 34 * k), r - 34 * k), pen(C(col), 36))
    for x, y, s_ in ((60, 930, 2.0), (1860, 930, 2.0), (960, 1010, 1.8)):
        cloud(c, x, y, s_)
    a = math.radians(lerp(-151, -29, ease(seg(f, 0, q.n)) * .4 + .6 * f / q.n))
    x, y = cx + 1.15 * (r + 18) * math.cos(a), cy + (r + 18) * math.sin(a)
    ride(c, x, y, .85, f, pipk={**pasta_pip(q), "wind": 1, "look": (.6, .1)}, top=False, rot=math.degrees(math.atan2(math.cos(a), -1.15 * math.sin(a))) * 1.0)
    isik(c, x - 120, y - 60, f, 8, 160, 0xffffff)


S(gokk, 104, [], [(0, "parilti", .6), (40, "vuhu", .5)])
S(lambda c, q: F.s12(c, q.f, 60), 64, [], [(10, "sula", .4), (24, "dus", .5), (40, "sasir", .5)], m="mary")
S(lambda c, q: F.s13(c, q.f, 20), 20, [], [(1, "splat", 1.3), (2, "thump", .7)], m="-")
S(n1, 78, [], [(18, "tek", .3), (30, "tek", .3), (43, "dus2", .3), (52, "pop", .9)])
S(n2, 52, [(9, 26)], [(4, "pop", 1.0), (4, "boing", .5)])
S(n3, 112, [(22, 27)], [(0, "fren", .5)])
S(n4, 100, [(28, 28)], [(10, "yala", .5), (24, "can", .6)])
S(n5, 74, [], [(0, "parlak", .8)], m="coskulu")


# =============================================== BEGENI
def t1(c, q):
    f = q.f
    hiz_zemin(c, f, 0xffd34d, 0xffe27f)
    k = back(seg(f, 4, 12), 2.0)
    A(c, q, "T", 700, 1380, 2.4, "cosku", look=(.4, 0), golge=False, hn=(-10, 0), hf=(-20, 20))
    basparmak(c, 1370, lerp(1500, 700, k), 1.0 + .06 * math.sin(f * .4), -6 + 4 * math.sin(f * .4))
    if f > 14:
        for j in range(3):
            c.drawPath(ov(1370, 620, 300 + 90 * j + 10 * ((f * 3) % 30), 300 + 90 * j + 10 * ((f * 3) % 30)), pen(C(0xffffff, 110 - 30 * j), 12))


def t2(c, q):
    """parmak buyur; Pip ustunden kayar"""
    f = q.f
    hiz_zemin(c, f, 0x58c8f5, 0x7fd8fb)
    s_ = lerp(1.0, 2.7, k_(f, 0, 22))
    basparmak(c, lerp(1370, 900, k_(f, 0, 22)), lerp(700, 800, k_(f, 0, 22)), s_, -6)
    if f > 22:
        u = seg(f, 22, 58)
        x = lerp(890, 1980, u); y = 250 + 950 * (u ** 1.8)
        c.save(); c.translate(x, y); c.rotate(lerp(8, 52, u))
        for dx in (-30, 34):
            c.drawLine(dx - 90, 10, dx + 130, 10, pen(C(0x7a2342), 26)); c.drawLine(dx - 90, 10, dx + 130, 10, pen(C(0xff5f7e), 14))
        A(c, q, "P", 0, 0, 1.7, "cosku", golge=False, wind=1, look=(.7, 0), **J("P", "kalk", f)); c.restore()
        speed(c, f, 8, .5)


def t3(c, q):
    f = q.f
    hiz_zemin(c, f, 0xff8fbf, 0xffa6cc)
    A(c, q, "P", 960, 1060, 3.6, "cosku", look=(.3, 0), golge=False, h=30 * abs(math.sin(f * .3)), **J("P", "goster" if f < 36 else "kalk", f))
    confetti(c, f + 20, 50)
    if f > q.n - 12:
        iris(c, lerp(1300, 0, k_(f, q.n - 12, q.n - 1)), 960, 560, 0x9a7bf0)


S(t1, 60, [(12, 29)], [(4, "firla", .4), (12, "ding", .7)], m="coskulu")
S(t2, 62, [], [(0, "vuhu", .5), (24, "kay", .5)])
S(t3, 62, [(4, 30)], [(50, "vup", .5)])