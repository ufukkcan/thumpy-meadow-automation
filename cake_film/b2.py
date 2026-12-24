"""Bolum 2: The Giggling Present + Bolum 3: Too Many Balloons + parti + veda"""
import math
import film as F
from b1 import *

YON = {"T": "bel", "P": "bel", "M": "bel", "B": "bel"}


def on(c, q, z=1.0, cx=960, cy=540, rot=0, sars=0):
    """Momo'nun evinin onu, gunduz"""
    cam(c, cx, cy, z, rot, sars, q.f); w_momo(c, q.g); flowerbed(c, 99, 1330, 6, 0)


def grup(c, q, L):
    for w, x, y, s, e, kw in L:
        A(c, q, w, x, y, s, e, **kw)


# =============================================== HEDIYE
def p1(c, q):
    f = q.f
    c.save(); on(c, q, lerp(1.5, 1.05, k_(f, 6, 40)), lerp(760, 960, k_(f, 6, 40)), lerp(700, 560, k_(f, 6, 40)))
    kutu(c, 740, 965, 1.05, f=f, goz=f > 60)
    grup(c, q, [("M", 1090, 968, 1.2, "cosku" if f > 10 else "merak", dict(face=-1, look=(.8, .1), **J("M", "kalk" if f > 44 else "bel", f))), ("T", 330, 985, 1.15, "mutlu", dict(look=(.9, 0))), ("P", 1370, 985, 1.2, "mutlu", dict(face=-1, look=(.9, 0)))])
    c.restore()
    if f < 14:
        iris(c, lerp(0, 1300, ease(f / 13)), 960, 560, 0x9a7bf0)


def p2(c, q, sag=False):
    """Thumpy <-> Pip karsilikli"""
    f = q.f
    c.save(); on(c, q, 1.5, 800, 690)
    kutu(c, 800, 975, 1.0, f=f, goz=True, rot=3 * math.sin(f * .9) * (f % 40 > 30))
    A(c, q, "T", 460, 985, 1.15, "merak", look=(.9, .1), hn=(0, 0), hf=(30 * sag, -30 * sag)); A(c, q, "P", 1130, 985, 1.3, "merak", face=-1, look=(.9, -.3), **J("P", "goster" if not sag else "bel", f))
    c.restore()


def p3(c, q):
    """'No...' — ucu birden kutuya doner"""
    f = q.f
    c.save(); on(c, q, lerp(1.15, 1.4, k_(f, 16, 34)), 860, 640)
    b = seg(f, 0, 6)
    kutu(c, 840, 975, 1.0, f=f, goz=True, sq=.06 * abs(math.sin(f * .5)) * (f > 20))
    if f > 20:
        kahkaha(c, 840, 975, f, 1)
    e = "duz" if f < 14 else "merak"
    A(c, q, "T", 440, 985, 1.15, e, look=(.9, .4 * (f > 14))); A(c, q, "M", 1210, 970, 1.2, e, face=-1, look=(.9, .4 * (f > 14))); A(c, q, "P", 1010, 1000, 1.05, e, face=-1, look=(.9, .2))
    c.restore()


def p4(c, q):
    """kutu hoplar; ucu sarilir: Aaah!"""
    f = q.f
    hop = 260 * max(0, math.sin(seg(f, 2, 18) * math.pi))
    sar = out(seg(f, 6, 13))
    c.save(); on(c, q, 1.15, 960, 600, 0, 10 * math.exp(-max(0, f - 18) / 4) * (f >= 18))
    kutu(c, 1080, 975, 1.05, f=f, h=hop, sq=wob(f, 18, .3, 8, 6) - .15 * (2 < f < 10), rot=10 * math.sin(f * .7) * (hop > 0), goz=True)
    v = 6 * math.sin(f * 2.7) * (f > 14)
    A(c, q, "M", lerp(700, 610, sar) + v, 975, 1.2, "sok", look=(.9, 0), hn=(-14, -92), hf=(20, -120))
    A(c, q, "T", lerp(300, 420, sar) - v, 985, 1.15, "sok", look=(.9, 0), hn=(70, -40), hf=(90, -30))
    A(c, q, "P", lerp(860, 540, sar), lerp(985, 985 - 440, sar), 1.15, "sok", look=(.9, .3), golge=False, **J("P", "kalk", f))
    c.restore()


S(p1, 100, [(26, 31)], [(2, "vuhu", .4), (20, "can", .5)], m="mary")
S(lambda c, q: p2(c, q), 48, [(6, 32)])
S(lambda c, q: p2(c, q, True), 62, [(5, 33)])
S(p3, 62, [(3, 34)], [(22, "kikir", .9)], m="sinsi")
S(p4, 50, [(9, 35)], [(2, "boing", .9), (18, "tak", .8), (28, "kikir", .7)], m="-")


def kac(q, k=1.0):
    """vurusa kilitli ziplama: h, sq"""
    u = q.b % 1
    return 130 * k * math.sin(u * math.pi), .22 * k * math.exp(-u * 9) - .08 * math.sin(u * math.pi)


def kv(c, q, z=1.05, cx=960, cy=560, x0=300, x1=1700, W_="TPM", ters=False):
    """bahcede kutu kovalamaca"""
    f = q.f; h, sq = kac(q); u = f / q.n
    x = lerp(x0, x1, u)
    c.save()
    if ters:
        c.translate(W, 0); c.scale(-1, 1)
    on(c, q, z, cx, cy)
    for w, dx, s in (("M", -520, 1.1), ("T", -820, 1.1), ("P", -330, 1.15)):
        if w in W_:
            pz = kosu(q.g) if w == "T" else pkosu(q.g) if w == "P" else dict(T.run(q.g / 9, 34, 30, 30), look=(1, 0), dans=False, hf=(60, -70), hn=(50, -40))
            A(c, q, w, x + dx, 985, s, "cosku", **pz)
    kutu(c, x, 975, 1.0, f=q.g, h=h, sq=sq, rot=8 * math.sin(q.b * math.pi), goz=True)
    c.restore()


def q1a(c, q): kv(c, q)
def q1b(c, q):
    """hop hop hop: yakin, renk degisen fon"""
    j = int(q.b) % 3
    hiz_zemin(c, q.f, (0xffc93c, 0x7fe0c0, 0xff9ec4)[j], (0xffd86a, 0x9aead0, 0xffb3d1)[j])
    h, sq = kac(q, 1.3)
    kutu(c, 960, 960, 2.2, f=q.g, h=h, sq=sq, rot=9 * math.sin(q.b * math.pi), goz=True)
    for k, bb in enumerate((8, 9, 10, 12, 13, 14)):
        d = q.b - bb
        if 0 <= d < .9:
            word(c, "HOP!", (380, 1540)[k % 2], 420 - 60 * d, 150 * back(cl(d * 5)), 0xffffff, 0x43276e, (-9, 9)[k % 2], 30)


def q1c(c, q):
    """evin icine girer, koltukta ziplar"""
    f = q.f; h, sq = kac(q); u = f / q.n
    c.save(); cam(c, 960, 560, 1.05); m_salon(c, q.g)
    x = lerp(1650, 420, seg(u, 0, .6)); ko = seg(u, .5, .62)
    A(c, q, "M", 1330, 985, 1.15, "merak", face=-1, look=(.8, 0), **J("M", "goster", f)); A(c, q, "P", 1560, 990, 1.15, "merak", face=-1, look=(.8, 0))
    kutu(c, x, lerp(975, 760, ko), 1.0, f=q.g, h=h, sq=sq, rot=8 * math.sin(q.b * math.pi), goz=True, golge=ko < .5)
    A(c, q, "T", 990, 990, 1.1, "merak", face=-1 if u > .3 else 1, look=(.8, 0))
    c.restore()


def merakli(c, q, a, b, ek=None):
    """'What is in the box?' uc yakin yuz + soru isaretleri"""
    f = q.f
    hiz_zemin(c, f, a, b)
    egim = 7 * math.sin(q.b * math.pi * .5)
    A(c, q, "T", 420, 1330, 2.0, "merak", look=(.7, .5), hrot=egim, golge=False); A(c, q, "M", 1500, 1330, 2.2, "merak", face=-1, look=(.7, .5), hrot=-egim, golge=False); A(c, q, "P", 950, 1250, 2.2, "merak", look=(.2, .9), lean=egim, golge=False)
    for k in range(3):
        d = q.b - 24 - 1.6 * k
        if d > 0:
            soru(c, 480 + 480 * k, 170 + 24 * math.sin(f * .2 + k), back(cl(d * 3)), 10 * math.sin(f * .16 + k), col=(0xffd83d, 0xffffff, 0x8be36b)[k])


V("box", 1, "TPM", [(q1a, 12, [(b, "hop", .5) for b in range(4, 12)]), (q1b, 8, [(b, "hop", .7) for b in (0, 1, 2, 4, 5, 6)]), (q1c, 8, [(b, "hop", .4) for b in range(8)]), (lambda c, q: merakli(c, q, 0x7a6ff0, 0x8f85f7), 8, [(0, "pop", .5), (1.6, "pop", .5), (3.2, "pop", .5)])])


# ---- 1. deneme: Thumpy ustune oturur
def r1(c, q):
    f = q.f
    c.save(); cam(c, 960, 600, 1.2, 0, 10 * math.exp(-max(0, f - 22) / 4) * (f >= 22), f); m_salon(c, q.g)
    A(c, q, "M", 1500, 985, 1.15, "merak", face=-1, look=(.8, 0)); A(c, q, "P", 1700, 990, 1.1, "merak", face=-1, look=(.8, 0))
    u = seg(f, 8, 22)
    kutu(c, 980, 975, 1.0, f=f, sq=.22 * (f >= 22) * math.exp(-(f - 22) / 8 if f >= 22 else 0) + .05 * (f >= 22), goz=True)
    A(c, q, "T", lerp(560, 960, u), lerp(985, 850, u) - 220 * math.sin(u * math.pi), 1.1, "kararli" if f < 22 else "mutlu", look=(.5, .3 if f < 22 else 0), golge=u < .1, sq=wob(f, 22, .15, 8, 6), hip=(0, 26 * (f >= 22)), fn=(34 * (f >= 22), -10 * (f >= 22)), ff=(40 * (f >= 22), -10 * (f >= 22)), tail=.2, **J("T", "bel"))
    c.restore()


def r2(c, q):
    """kutu Thumpy'yi evin icinde gezdirir"""
    f = q.f; g = q.g
    u = f / q.n
    x = 960 + 620 * math.sin(u * P2 * 1.25)
    d = math.cos(u * P2 * 1.25)
    h = 90 * abs(math.sin(f * .42))
    c.save(); cam(c, 960, 580, 1.08, 2 * math.sin(f * .2)); m_salon(c, g)
    A(c, q, "M", 1560, 985, 1.1, "gul", face=-1, look=(.8, 0), h=20 * abs(math.sin(f * .3))); A(c, q, "P", 300, 1000, 1.1, "gul", look=(.8, -.2), h=30 * abs(math.sin(f * .35)), **J("P", "kalk", f))
    kutu(c, x, 1000, 1.05, f=f, h=h, sq=.1 * math.cos(f * .84), rot=7 * math.sin(f * .42), goz=True)
    A(c, q, "T", x - 10, 872 - h, 1.1, "sok" if (f // 24) % 2 == 0 else "cosku", face=1 if d > 0 else -1, look=(.6, 0), golge=False, hip=(0, 26), fn=(34, -20), ff=(44, -16), lean=-10 + 12 * math.sin(f * .42), tail=math.sin(f * .42), **J("T", "kalk", f))
    speed(c, g, 6, .35, ymin=100, ymax=700)
    c.restore()


def r3(c, q):
    """kapidan firlar, bahceye savrulur"""
    f = q.f
    c.save(); on(c, q, 1.1, 860, 600)
    k = seg(f, 6, 26)
    A(c, q, "T", lerp(420, 1080, k), lerp(900, 985, k) - 330 * math.sin(k * math.pi), 1.1, "sok" if f < 28 else ("duz" if f < 44 else "gul"), rot=360 * k if k < 1 else 0, golge=k >= 1, sq=wob(f, 26, .25, 9, 7), look=(-.5 if f > 28 else .6, 0), **J("T", "kalk" if f < 28 else "bel", f))
    hh = 120 * abs(math.sin(f * .3)) * (f > 14)
    kutu(c, lerp(420, 1950, seg(f, 24, 62)), 975, 1.0, f=f, h=hh, goz=True, golge=f > 14) if f > 12 else None
    if 26 <= f < 42:
        dust(c, 1080, 985, f - 26, 1.4, 2)
    c.restore()


S(r1, 46, [], [(8, "vup", .5), (22, "boing", .8)], m="hafif")
S(r2, 124, [], [(2, "kikir", .6), (10, "boing", .5), (40, "boing", .5), (62, "kikir", .6), (80, "boing", .5), (110, "boing", .5)], m="kovala")
S(r3, 62, [], [(4, "firla", .6), (26, "thump", .7), (40, "kikir", .5)])


def taklit(c, q):
    """kutu yapar, uclu taklit eder: ziplama, egilme, donme, titreme"""
    f = q.f
    k = min(3, f // 70); d = f % 70
    kb, uc = seg(d, 2, 30), seg(d, 36, 64)
    def har(u):
        """(h, rot, face, dx)"""
        if k == 0: return 170 * abs(math.sin(u * P2)), 0, 1, 0
        if k == 1: return 0, 22 * math.sin(u * P2 * 2), 1, 0
        if k == 2: return 40 * abs(math.sin(u * P2)), 0, 1 if math.cos(u * P2 * 2) >= 0 else -1, 0
        return 0, 0, 1, 26 * math.sin(u * 60) * (0 < u < 1)
    j = (0xffc93c, 0x7fe0c0, 0xff9ec4, 0x8fc8ff)[k]
    c.save(); on(c, q, 1.05, 960, 580); 
    c.drawPath(ov(420, 985, 260, 40), fill(C(j), .55 if d < 34 else .15)); c.drawPath(ov(1300, 995, 560, 48), fill(C(j), .55 if d >= 34 else .15))
    h, r, fc, dx = har(kb)
    kutu(c, 420 + dx, 975, 1.1, f=f, h=h, rot=r + (360 * kb if k == 2 else 0), goz=True, sq=.1 * math.sin(kb * P2 * 2) * (k == 0))
    h, r, fc, dx = har(uc)
    for w, x in (("M", 980), ("P", 1260), ("T", 1600)):
        A(c, q, w, x + dx, 985, 1.15, "cosku" if d >= 34 else "merak", h=h, rot=r, face=-1 * fc, look=(.8, 0), golge=True, **J(w, "kalk" if d >= 34 else "bel", f))
    c.restore()
    if d < 12:
        word(c, ("HOP!", "WIGGLE!", "SPIN!", "SHAKE!")[k], 960, 190, 150 * back(seg(d, 0, 6), 2.2), 0xffffff, 0x43276e, (-4, 4)[k % 2], 32)
    elif 36 <= d < 60:
        word(c, ("HOP!", "WIGGLE!", "SPIN!", "SHAKE!")[k], 960, 190, 150 + 14 * math.sin(d), 0xffd83d, 0x43276e, (-4, 4)[k % 2], 32)


S(taklit, 280, [], [e for k in range(4) for e in ((70 * k, "pop", .6), (70 * k + 4, "hop", .6), (70 * k + 16, "hop", .6), (70 * k + 36, "ding", .5), (70 * k + 38, "hop", .8), (70 * k + 50, "hop", .8))] + [(272, "kikir", .6)], m="oyun")


# ---- 2. kita: agac
def q2a(c, q):
    """agacin tepesine ziplar"""
    f = q.f; h, sq = kac(q, .7)
    c.save(); on(c, q, lerp(1.0, 1.25, k_(q.b, 0, 3)), lerp(960, 1420, k_(q.b, 0, 3)), lerp(560, 480, k_(q.b, 0, 3)))
    k = seg(q.b, -2.5, -.5)
    kutu(c, lerp(1300, 1720, k), lerp(975, 470, k) - 260 * math.sin(k * math.pi), .9, f=q.g, h=h * (k >= 1), sq=sq, goz=True, golge=k < .1, rot=6 * math.sin(q.b * math.pi))
    for dx, dy, r in ((-90, 500, 74), (80, 510, 78), (0, 540, 70)):
        c.drawCircle(1730 + dx, dy, r, fill(C(0xff9ec4)))
    A(c, q, "T", 1050, 985, 1.1, "merak", look=(.8, -.9), **J("T", "goster", f)); A(c, q, "M", 1360, 970, 1.1, "merak", look=(.7, -.9)); A(c, q, "P", 1220, 1000, 1.05, "merak", look=(.8, -.9), **J("P", "kalk", f))
    c.restore()


def q2b(c, q):
    """hop hop hop: agaclarin tepesinde"""
    j = q.b - 8; k = int(cl(j, 0, 7)); u = cl(j - k)
    xs = [260, 560, 860, 860, 1160, 1460, 1760, 1760, 1760]
    sky(c, 0x8fd8ff, 0xf2fbff); sun(c, 960, 200, 90, t=q.f)
    for i, x in enumerate((100, 760, 1500)):
        cloud(c, x + q.f, 200 + 60 * i, .9)
    grass(c, 0, 900, 0x9fe57f, 0x62bf62)
    for i, x in enumerate((260, 560, 860, 1160, 1460, 1760)):
        tree(c, x, 940, 1.9, *((0xff9ec4, 0xe87aa8) if i % 2 else (0x74cf7a, 0x4bb060)), sq=.12 * math.exp(-u * 5) * (abs(xs[k] - x) < 5))
    x = lerp(xs[k], xs[k + 1], u)
    kutu(c, x, 520 - 200 * math.sin(u * math.pi) * (xs[k] != xs[k + 1] or .3), .95, f=q.g, sq=.2 * math.exp(-u * 8), rot=12 * math.sin(u * math.pi), goz=True, golge=False)
    for w, x_, s in (("T", 380, 1.0), ("P", 960, 1.05), ("M", 1330, 1.05)):
        A(c, q, w, x_, 1040, s, "cosku", look=((x - x_) / 900, -.9), **J(w, "dans", q.f))


def q2c(c, q):
    """saklaniyor, zipliyor: calinin ardindan ce-ee"""
    f = q.f
    c.save(); on(c, q, 1.2, 900, 620)
    j = int((q.b - 16) // 2) % 4; u = ((q.b - 16) % 2) / 2
    bx = (420, 820, 1220, 820)[j]
    kutu(c, bx, 990 - 230 * math.sin(u * math.pi), .95, f=q.g, goz=True, golge=False, rot=8 * math.sin(u * P2))
    for x in (420, 820, 1220):
        for dx, dy, r in ((-90, 0, 78), (0, -34, 92), (90, 0, 78)):
            c.drawCircle(x + dx, 980 + dy + 40, r + 7, fill(C(0x2f7f4a)))
        for dx, dy, r in ((-90, 0, 78), (0, -34, 92), (90, 0, 78)):
            c.drawCircle(x + dx, 980 + dy + 40, r, fill(C(0x5cc06a)))
        for k in range(5):
            c.drawCircle(x - 90 + 45 * k, 985 + 26 * (k % 2), 10, fill(C((0xffffff, 0xffc93c)[k % 2])))
    c.restore()
    A(c, q, "T", 230, 1190, 1.5, "cosku", look=((bx - 500) / 700, -.2), golge=False); A(c, q, "M", 1740, 1190, 1.5, "cosku", face=-1, look=((1100 - bx) / 700, -.2), golge=False)


def r4(c, q):
    """Pip dener, sonra yardim ister"""
    f = q.f
    c.save(); on(c, q, 1.6, 900, 720)
    v = 4 * math.sin(f * 2.4) * (24 < f < 48)
    kutu(c, 1010 + v, 975, 1.05, f=f, goz=True, sq=-.03 * (24 < f < 48))
    ex = "kararli" if f < 24 else ("eyvah" if f < 50 else "merak")
    A(c, q, "P", 800 + v, 985, 1.5, ex, teeth=0, look=(.8, 0) if f < 50 else (-.7, -.2), lean=12 * (24 < f < 48), **(J("P", "kalk", f) if f < 22 else J("P", "tut", f) if f < 50 else J("P", "bel")))
    if 28 < f < 50:
        for k in range(3):
            d = (f + 5 * k) % 14
            c.drawPath(ov(740 - 6 * d, 760 - 5 * d + d * d * .5 + 20 * k, 7, 11), fill(C(0x7fd8ff)))
    c.restore()


def r5(c, q):
    """kule: Thumpy + Momo + Pip; kutu catiya atlar, kule yikilir"""
    f = q.f
    yk = seg(f, 74, 92)
    c.save(); on(c, q, 1.0, 900, 520)
    eg = 5 * math.sin(f * .16) * (1 + f / 40) * (1 - yk)
    u = seg(f, 50, 66)
    kutu(c, lerp(760, 330, u), lerp(975, 372, u) - 300 * math.sin(u * math.pi), .85, f=f, goz=True, golge=u < .05, rot=-14 * math.sin(u * P2), sq=wob(f, 66, .2, 8, 6))
    T_ = seg(f, 0, 10); M_ = back(seg(f, 10, 20), 1.2); P_ = back(seg(f, 22, 32), 1.2)
    bx = 1020
    ang = math.radians(eg)
    A(c, q, "T", bx, 985, 1.15, "kararli" if f < 60 else "sok", face=-1, look=(.7, -.6), sq=.05 * (M_ > .9), **J("T", "bel"))
    mx, my = bx + 30 + 420 * math.sin(ang), 985 - 430
    A(c, q, "M", lerp(1400, mx, M_) + 420 * yk, lerp(970, my, M_) + 420 * yk ** 2 - 130 * math.sin(yk * math.pi), 1.0, "eyvah" if f < 74 else "sok", teeth=0, face=-1, look=(.7, -.4), rot=eg * 1.5 + 200 * yk * (yk < 1), golge=False, **J("M", "kalk" if f > 40 else "bel", f))
    px, py = bx + 20 + 800 * math.sin(ang), 985 - 430 - 330
    A(c, q, "P", lerp(1560, px, P_) + 700 * yk, lerp(985, py, P_) + 760 * yk ** 2 - 90 * math.sin(yk * math.pi), 1.05, "kararli" if f < 60 else "sok", face=-1, look=(.8, 0), wind=.2 + yk, golge=False, **J("P", "goster" if f < 60 else "kalk", f))
    if f > 90:
        dust(c, 1440, 985, f - 90, 1.6, 2); dust(c, 1720, 985, f - 91, 1.2, 3)
    c.restore()


V("box", 2, "TPM", [(q2a, 12, [(1.6, "vup", .6)]), (q2b, 8, [(b, "hop", .7) for b in (0, 1, 2, 4, 5, 6)]), (q2c, 8, [(b, "vup", .35) for b in (0, 2, 4, 6)]), (lambda c, q: merakli(c, q, 0xff9d5c, 0xffb07a), 8, [(0, "pop", .5), (1.6, "pop", .5), (3.2, "pop", .5)])])
S(r4, 104, [(4, 36)], [(26, "gicir", .4)], m="hafif")
S(r5, 112, [], [(10, "pop", .5), (22, "pop", .5), (50, "vup", .7), (66, "tak", .6), (74, "firla", .5), (92, "thump", .6), (96, "kikir", .6)])


# ---- 3. kita: cati
def cati(c, q, z, cx, cy, x, h, sq, rot):
    cam(c, cx, cy, z); w_momo(c, q.g)
    kutu(c, x, 372 + abs(x - 330) * .9, .85, f=q.g, h=h, sq=sq, rot=rot, goz=True, golge=False)


def q3a(c, q):
    h, sq = kac(q, .8)
    c.save(); cati(c, q, lerp(1.0, 1.35, k_(q.b, -4, 1)), lerp(860, 560, k_(q.b, -4, 1)), lerp(540, 430, k_(q.b, -4, 1)), 330 + 46 * math.sin(q.b * math.pi * .5), h, sq, 14 * math.sin(q.b * math.pi))
    A(c, q, "T", 860, 985, 1.1, "cosku", face=-1, look=(.8, -.9), **J("T", "dans", q.f)); A(c, q, "P", 1060, 1000, 1.1, "cosku", face=-1, look=(.8, -.9), **J("P", "dans", q.f)); A(c, q, "M", 1240, 970, 1.1, "cosku", face=-1, look=(.8, -.9), **J("M", "dans", q.f))
    c.restore()


def q3b(c, q):
    """gunes onunde siluet dansi"""
    f = q.f; h, sq = kac(q, 1.2)
    sky(c, 0xffa25c, 0xffd98a); c.drawPath(ov(960, 500, 470, 470), fill(C(0xfff0b0), .5)); c.drawPath(ov(960, 500, 390, 390), fill(C(0xfffbe0)))
    part(c, path(("M", 260, 1200), ("Q", 700, 900, 860, 760), ("Q", 960, 700, 1060, 760), ("Q", 1220, 900, 1660, 1200)), C(0xff7f8f), C(0xdd5f78), C(0x6a4b6e), 12, (30, 16))
    kutu(c, 960, 748, 1.7, f=q.g, h=h, sq=sq, rot=(12 if int(q.b) % 2 else -12) * math.sin((q.b % 1) * math.pi), goz=True, golge=False)
    for k, bb in enumerate((8, 9, 10, 12, 13, 14)):
        d = q.b - bb
        if 0 <= d < .9:
            word(c, "HOP!", (360, 1560)[k % 2], 380 - 60 * d, 150 * back(cl(d * 5)), 0xffffff, 0x8a1f4a, (-9, 9)[k % 2], 30)


def q3c(c, q):
    """'Catch it, Thumpy! Catch it, Momo!'"""
    f = q.f; g = q.g
    m = q.b >= 20
    c.save(); on(c, q, 1.15, 960, 600)
    u = ((q.b - 16) % 4) / 4
    w = "M" if m else "T"
    x = lerp(500, 1350, u) if not m else lerp(1400, 480, u)
    A(c, q, w, x, 985, 1.2, "bagir", face=-1 if m else 1, **{**(kosu(g) if w == "T" else dict(T.run(g / 9, 34, 30, 30), dans=False)), "look": (.5, -.9), **J(w, "kalk", f)})
    bx = x + (180 if not m else -160) + 60 * math.sin(f * .3)
    kutu(c, bx, 600 - 160 * abs(math.sin(q.b * math.pi * .5)), .95, f=g, rot=20 * math.sin(f * .3), goz=True, golge=False)
    A(c, q, "P", 960, 700 - 20 * math.sin(f * .3), 1.1, "cosku", golge=False, dans=False, wind=.6, look=((bx - 960) / 500, .1), hn=(0, 90 + 60 * math.sin(f * 1.4)), hf=(0, 20 + 40 * math.sin(f * 1.4)))
    c.restore()


V("box", 3, "TPM", [(q3a, 12, [(b, "hop", .4) for b in range(4, 12)]), (q3b, 8, [(b, "hop", .7) for b in (0, 1, 2, 4, 5, 6)]), (q3c, 8, [(0, "vup", .5), (4, "vup", .5)]), (lambda c, q: merakli(c, q, 0x59b8e8, 0x78c8f0), 8, [(0, "pop", .5), (1.6, "pop", .5), (3.2, "pop", .5)])])


# ---- 3. deneme: kirinti yolu
def kirinti(c, x, y, k):
    part(c, ov(x, y, 24, 15), C((0xffb3d1, 0xfff0d2)[k % 2]), C((0xff8fbf, 0xf1cfa0)[k % 2]), C(0x8d3b67), 4, (4, 4))


def r6(c, q):
    """Momo kirinti dizer, parmak ucunda"""
    f = q.f
    c.save(); on(c, q, 1.15, 900, 620)
    x = lerp(1250, 560, f / q.n)
    kutu(c, 1560, 975, 1.0, f=f, goz=True, sq=.02 * math.sin(f * .3))
    for k in range(7):
        kx = 1360 - 130 * k
        if kx > x - 60:
            kirinti(c, kx, 990, k)
    A(c, q, "M", x, 975, 1.2, "kurnaz", face=-1, look=(.6, .5), dans=False, **T.run(f / 18, 26, 22, 20), hn=(50, -10), hf=(56, 6))
    A(c, q, "T", 250, 985, 1.1, "merak", look=(.9, 0)); A(c, q, "P", 420, 1000, 1.05, "merak", look=(.9, 0))
    c.restore()


def r7(c, q):
    """kutu kirintilari takip eder; dil: slup!"""
    f = q.f
    c.save(); on(c, q, 1.5, lerp(1200, 860, k_(f, 0, 70)), 740)
    adim = [0, 16, 32, 48, 64]
    x = 1380 - 130 * sum(k_(f, a, a + 8) for a in adim)
    h = 60 * sum(math.sin(seg(f, a, a + 8) * math.pi) for a in adim)
    for k in range(7):
        kx = 1230 - 130 * k
        a = k * 16 + 9
        if f < a + 3:
            kirinti(c, lerp(kx, x - 110, seg(f, a, a + 3)), lerp(990, 900, seg(f, a, a + 3)), k)
        if a <= f < a + 4:                                   # dil
            c.drawPath(path(("M", x - 104, 900), ("Q", x - 130, 930, kx, 985), close=False), pen(C(0xa83a58), 34)); c.drawPath(path(("M", x - 104, 900), ("Q", x - 130, 930, kx, 985), close=False), pen(C(0xff8196), 20))
    kutu(c, x, 975, 1.05, f=f, h=h, goz=False)
    A(c, q, "T", 330, 985, 1.1, "sok" if 9 < f < 40 else "gul", look=(.9, 0)); A(c, q, "P", 500, 1000, 1.05, "merak", look=(.9, 0))
    c.restore()


def r8(c, q):
    f = q.f
    c.save(); on(c, q, 1.6, 860, 700)
    kutu(c, 1080, 975, 1.05, f=f, goz=True, sq=.05 * abs(math.sin(f * .5)))
    A(c, q, "M", 740, 972, 1.25, "cosku", look=(.8 if f > 30 else .1, .1), **J("M", "goster", f)); A(c, q, "P", 560, 1000, 1.05, "cosku", look=(.8, -.1), **J("P", "kalk", f))
    if 4 < f < 60:
        kahkaha(c, 1100, 965, f, .9)
    c.restore()


def r9(c, q):
    """Momo yavasca acar: isik"""
    f = q.f
    ac = ease(seg(f, 24, 62))
    c.save(); on(c, q, lerp(1.3, 1.6, k_(f, 0, 60)), 900, 700)
    if ac > 0:
        for k in range(9):
            a = -math.pi / 2 + (k - 4) * .22 + .05 * math.sin(f * .1)
            c.drawPath(path(("M", 900, 800), ("L", 900 + 1500 * math.cos(a - .05), 800 + 1500 * math.sin(a - .05)), ("L", 900 + 1500 * math.cos(a + .05), 800 + 1500 * math.sin(a + .05))), fill(C(0xfff3a8), .5 * ac))
    kutu(c, 900, 975, 1.1, kapak=ac, f=f, goz=ac < .1)
    A(c, q, "M", 1230, 972, 1.25, "merak" if f < 50 else "sok", face=-1, look=(.8, .4), hf=(70 - 10 * ac, -30 - 60 * ac), hn=(40, -30 - 30 * ac))
    A(c, q, "T", 520, 985, 1.15, "merak" if f < 50 else "sok", look=(.8, .3), hn=(0, 0)); A(c, q, "P", 690, 1040, 1.0, "merak" if f < 50 else "sok", look=(.8, -.2), golge=False)
    c.restore()


def kbk(c, q, z, cx, cy, e, h=0, **kw):
    """kutudan cikmis Blip"""
    on(c, q, z, cx, cy)
    c.save(); A(c, q, "B", 960, 812 - h, 1.35, e, golge=False, fiyonk=1, cicek=1, **kw); c.restore()
    c.save(); c.clipRect(R_(700, 806, 1230, 1100)); kutu(c, 960, 975, 1.1, f=q.f); c.restore()
    c.drawPath(rr(960 - 146 * 1.1, 795, 960 + 146 * 1.1, 832, 12), pen(C(0x43276e), 14)); c.drawPath(rr(960 - 146 * 1.1, 795, 960 + 146 * 1.1, 832, 12), fill(C(0x9a6bff)))
    c.drawRect(R_(936, 797, 984, 830), fill(C(0xffd83d)))


def r10(c, q):
    """Blip: Happy birthday! + gegirme"""
    f = q.f
    k = back(seg(f, 0, 7), 2.4)
    bur = seg(f, 44, 48) * (1 - seg(f, 62, 66))
    c.save(); kbk(c, q, 1.7, 960, 720, "cosku" if f < 38 else ("duz" if f < 44 else "bagir") if f < 66 else "eyvah", h=-190 * (1 - k), look=(0, 0) if f < 66 else (.4 * math.sin(f * .4), .2), sq=wob(f, 6, -.15, 9, 7) + .10 * seg(f, 38, 44) * (f < 44) - .10 * bur, teeth=0, **({"op": 1.0 * bur} if 44 <= f < 66 else {}), hf=(20, -40))
    c.restore()
    if f < 40:
        confetti(c, f + 14, 40)
    if 44 <= f < 70:
        word(c, "BUUURP!", 960, 210, 190 * back(seg(f, 44, 50), 2.4), 0x9be04f, 0x2f6b3a, -4 + 2 * math.sin(f * 1.6), 40)
        for j in range(3):
            c.drawPath(ov(960, 700, 180 + (f - 44) * 30 + 70 * j, 90 + (f - 44) * 18 + 40 * j), pen(C(0xffffff, max(0, 150 - 6 * (f - 44))), 10))


def r11(c, q):
    """uclu saskin -> kahkaha"""
    f = q.f
    c.save(); on(c, q, 1.35, 860, 660)
    g = f > 22
    b = abs(math.sin(f * .33)) * g
    A(c, q, "T", 480, 985, 1.2, "gul" if g else "sok", look=(.8, 0), h=20 * b, op=.35 + .5 * b if g else .8); A(c, q, "P", 800, 1000, 1.25, "gul" if g else "sok", look=(.8, 0), h=36 * b, op=.35 + .5 * b if g else .8, **J("P", "kalk" if g else "bel", f)); A(c, q, "M", 1160, 972, 1.25, "gul" if g else "sok", look=(.6, 0), h=14 * b, op=.35 + .5 * b if g else .8)
    c.restore()


def r12(c, q):
    """'A new friend!' sarilma"""
    f = q.f
    u = out(seg(f, 34, 48))
    c.save(); on(c, q, lerp(1.25, 1.55, k_(f, 30, 60)), 930, 660)
    A(c, q, "T", 420 + 70 * u, 985, 1.15, "mutlu", look=(.8, 0), **J("T", "kalk" if f > 50 else "bel", f)); A(c, q, "P", 1380 - 90 * u, 1000, 1.2, "mutlu", face=-1, look=(.8, 0), **J("P", "kalk", f))
    A(c, q, "M", 830, 972, 1.25, "gul", look=(.6, .2), hf=lerp2((22, -110), (70, 20), u), hn=lerp2((0, 0), (76, 8), u), lean=8 * u)
    A(c, q, "B", lerp(1170, 1010, u), 985, 1.2, "gul", fiyonk=1, cicek=1, look=(-.6, -.3), hn=lerp2((0, 0), (-30, -30), u), hf=(10, -30))
    if f > 46:
        for k in range(5):
            d = f - 46 - 6 * k
            if d > 0:
                x, y = 760 + 110 * k, 520 - 5 * d
                c.save(); c.translate(x + 14 * math.sin(d * .2), y); c.scale(.6, .6); hp = path(("M", 0, 40), ("C", -90, -20, -50, -90, 0, -46), ("C", 50, -90, 90, -20, 0, 40)); c.drawPath(hp, pen(C(0x9a1f4a), 14)); c.drawPath(hp, fill(C(0xff4f6f))); c.restore()
    c.restore()
    if f > q.n - 14:
        iris(c, lerp(1300, 0, k_(f, q.n - 14, q.n - 1)), 960, 560, 0xff9d5c)


S(r6, 84, [], [(12, "parmak", .4), (30, "parmak", .4), (48, "parmak", .4), (66, "parmak", .4)], m="sinsi")
S(r7, 84, [], [(b, "yala", .7) for b in (9, 25, 41, 57, 73)] + [(b, "hop", .4) for b in (0, 16, 32, 48, 64)])
S(r8, 66, [(18, 37)], [(2, "kikir", .8)])
S(r9, 76, [], [(24, "gicir", .3), (40, "parilti", .8)], m="gergin")
S(r10, 92, [(8, 38), (70, 39)], [(1, "tada", .8), (1, "pop", .8), (44, "gegir", 1.0)], m="-")
S(r11, 58, [], [(22, "kikir", .8)], m="hafif")
S(r12, 104, [(6, 40)], [(48, "can", .6), (92, "vup", .4)])


# =============================================== BALONLAR
def ak(c, q, z=1.0, cx=960, cy=540, rot=0, sars=0, k=0):
    cam(c, cx, cy, z, rot, sars, q.f); m_aksam(c, q.g, k)


def momo_bal(c, q, x, y, n, e, s=1.15, h=0, **kw):
    kume(c, x - 10, y - h - 150 * s, n, q.g, .86)
    A(c, q, "M", x, y, s, e, h=h, **kw)


def o1(c, q):
    """Thumpy pompalar; balonlar Momo'nun yunune yapisir"""
    f = q.f
    p = .5 + .5 * math.sin(f * .6)
    c.save(); ak(c, q, lerp(1.0, 1.1, f / q.n), 980, 550)
    A(c, q, "T", 560, 975, 1.2, "cosku", look=(.6, .2), hn=el(560, 975, 1.2, 740, 760 + 60 * p), hf=elf(560, 975, 1.2, 790, 760 + 60 * p), sq=.05 * p)
    pompa(c, 770, 985, 1.05, p)
    n0 = 2 + int(f > 34) + int(f > 60)
    for k, a in enumerate((8, 34)):
        u = seg(f, a, a + 26)
        if 0 < u < 1:
            balon(c, lerp(910, 1290, u), lerp(860, 560, u) - 120 * math.sin(u * math.pi), .35 + .6 * cl(u * 3), k + 2, 10 * math.sin(f * .2))
    momo_bal(c, q, 1300, 975, n0, "mutlu" if f < 40 else "merak", look=(-.2, -.9 if f > 36 else 0), sq=wob(f, 34, .08, 8, 6) + wob(f, 60, .08, 8, 6))
    A(c, q, "P", 1600, 990, 1.1, "cosku", face=-1, look=(.7, -.6), **J("P", "kalk", f)); A(c, q, "B", 1080, 1010, .8, "cosku", look=(.4, -.6))
    c.restore()
    if f < 12:
        iris(c, lerp(0, 1300, ease(f / 11)), 960, 560, 0xff9d5c)


def o2(c, q):
    f = q.f
    c.save(); ak(c, q, 1.6, 1190, 650)
    momo_bal(c, q, 1200, 975, 5, "merak", look=(-.8, 0), hf=(20, -60), hrot=-5, face=1); c.restore()


def o3(c, q):
    """One more! x3: her birinde demet buyur, kesme gibi atlayan kamera"""
    f = q.f
    k = 0 if f < 32 else 1 if f < 64 else 2
    d = f - (0, 32, 64)[k]
    c.save(); ak(c, q, (1.15, 1.35, 1.0)[k], (900, 760, 960)[k], (580, 640, 470)[k], (0, -4, 3)[k])
    p = .5 + .5 * math.sin(f * 1.1)
    A(c, q, "T", 560, 975, 1.2, "cosku", look=(.6, 0), hn=el(560, 975, 1.2, 740, 760 + 60 * p), hf=elf(560, 975, 1.2, 790, 760 + 60 * p), sq=.06 * p)
    pompa(c, 770, 985, 1.05, p)
    kald = 14 * k + 26 * (k == 2) * abs(math.sin(f * .3))
    momo_bal(c, q, 1300, 975, (7, 11, 16)[k] + int(d > 16) * 2, ("merak", "eyvah", "sok")[k], look=(-.5, -.8), h=kald, sq=wob(d, 16, .08, 8, 6) - .04 * k, teeth=0, **J("M", "bel" if k < 2 else "kalk", f))
    u = seg(d, 0, 16)
    if 0 < u < 1:
        balon(c, lerp(910, 1290, u), lerp(860, 480, u) - 80 * math.sin(u * math.pi), .35 + .6 * cl(u * 3), k, 0)
    A(c, q, "P", 1620, 990, 1.1, "merak" if k < 2 else "sok", face=-1, look=(.7, -.8))
    c.restore()


def o4(c, q):
    """ayaklar yerden kesilir"""
    f = q.f
    h = 330 * ease(seg(f, 10, q.n))
    c.save(); ak(c, q, 1.25, 1160, lerp(640, 400, k_(f, 14, q.n)))
    momo_bal(c, q, 1200, 975, 18, "eyvah" if f < 74 else "sok", h=h, look=(-.4 if f < 60 else .2, .8), teeth=0, fn=(10 * math.sin(f * .5), 12), ff=(-10 * math.sin(f * .5), 12), rot=4 * math.sin(f * .14), **J("M", "kalk", f))
    A(c, q, "T", 760, 985, 1.15, "merak" if f < 30 else "sok", look=(.7, -.9 * seg(f, 24, 50))); A(c, q, "P", 1560, 1000, 1.15, "sok" if f > 34 else "merak", face=-1, look=(.7, -.9 * seg(f, 24, 50)))
    c.restore()


S(o1, 84, [(14, 41)], [(8, "sis", .5), (28, "sis", .5), (34, "pop", .5), (60, "pop", .5)], m="hafif")
def voley(c, q):
    """Pip ve Blip kafa topu oynar; balon Momo'nun yunune yapisir"""
    f = q.f
    c.save(); ak(c, q, 1.35, 1160, 650)
    u = (f % 28) / 28; tur = f // 28
    son = f >= 84
    if not son:
        a, b = ((820, 740), (1080, 780)) if tur % 2 == 0 else ((1080, 780), (820, 740))
        bx, by = lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 230 * math.sin(u * math.pi)
    else:
        v = seg(f, 84, 98); bx, by = lerp(1080, 1330, v), lerp(780, 560, v) - 90 * math.sin(v * math.pi)
    ry = lambda t0: 40 * max(0, math.sin((f - t0) / 28 * math.pi)) if 0 <= f - t0 else 0
    vu = lambda ter: .2 * math.exp(-(((f - ter) % 56) / 3)) if f >= ter else 0
    A(c, q, "P", 820, 985, 1.25, "cosku", look=((bx - 820) / 260, -.9), sq=vu(0), wind=.2, **J("P", "kalk", f)); A(c, q, "B", 1080, 995, 1.15, "cosku", look=((bx - 1080) / 260, -.9), sq=vu(28), **J("B", "kalk", f))
    momo_bal(c, q, 1360, 975, 4 + (f >= 98), "mutlu" if f < 84 else "merak", look=(-.8, -.2 if f < 90 else -.9), sq=wob(f, 98, .1, 8, 6))
    if f < 98:
        balon(c, bx, by, .9, 4, 10 * math.sin(f * .3))
    c.restore()


S(voley, 124, [], [(0, "hop", .5), (28, "hop", .5), (56, "hop", .5), (84, "hop", .6), (98, "pop", .8)])
S(o2, 54, [(6, 42)])
S(o3, 100, [(3, 43)], [(2, "sis", .5), (16, "pop", .5), (34, "sis", .5), (48, "pop", .5), (66, "sis", .5), (80, "pop", .5)])
S(o4, 118, [(6, 44)], [(10, "yuksel", .4)], m="sinsi")


def yuks(c, q, z, h, ek):
    """Momo havada; asagidakiler"""
    c.save(); ak(c, q, z, 1000, 535 - .8 * max(0, h - 300))
    momo_bal(c, q, 1080, 975, 18, ek.get("e", "eyvah"), h=h, look=ek.get("look", (.1, .9)), teeth=0, rot=5 * math.sin(q.f * .14), fn=(8 * math.sin(q.f * .4), 10), ff=(-8 * math.sin(q.f * .4), 10), **J("M", "kalk", q.f))


def v1(c, q):
    """Blip'in dili ayakkabiyi yakalar; yalniz ayakkabi gelir"""
    f = q.f
    yuks(c, q, 1.0, 300, dict(e="eyvah" if f < 40 else "sok"))
    ext = seg(f, 14, 22) * (1 - seg(f, 44, 52))
    A(c, q, "T", 560, 985, 1.15, "merak", look=(.6, -.9)); A(c, q, "P", 1500, 1000, 1.15, "merak", face=-1, look=(.6, -.9))
    bx, by = 1080, 1000
    A(c, q, "B", bx, by, 1.1, "kararli" if f < 14 else "bagir" if f < 52 else "duz", look=(0, -.9 if f < 52 else .2), sq=.08 * math.sin(f * .8) * (22 < f < 44), dil=(10 * ext, -225 * ext) if ext > .02 else None)
    if f >= 44:
        ay = lerp(690, by - 118, seg(f, 44, 54) ** 1.4) if f < 54 else by - 118 * 1.1
        c.save(); c.translate(1080, ay); c.rotate(10); c.scale(1.5, 1.5)
        part(c, path(("M", -14, 10), ("Q", -18, -14, 4, -14), ("Q", 34, -10, 34, 10)), C(0x3f73c4), C(0x2f57a0), T.ML, 5, (4, 5)); c.restore()
    c.restore()


def v2(c, q):
    """THUMP -> Momo daha da yukselir"""
    f = q.f
    h = 300 + 1100 * seg(f, 4, 44) ** 1.8
    yuks(c, q, 1.0, min(h, 1500), dict(e="sok"))
    A(c, q, "T", 560, 985, 1.15, "cosku" if f < 14 else "eyvah", look=(.5, -.9), sq=wob(f, 0, .2, 9, 7), **J("T", "kalk", f)); A(c, q, "P", 1500, 1000, 1.15, "sok", face=-1, look=(.6, -.9), h=160 * abs(math.sin(seg(f, 2, 18) * math.pi))); A(c, q, "B", 1080, 1000, 1.1, "sok", look=(0, -.9), h=130 * abs(math.sin(seg(f, 2, 18) * math.pi)))
    c.restore()


def v3(c, q):
    """'I can't fly that high' / 'But I can jump that big!'"""
    f = q.f
    t = f >= 46
    if not t:
        c.save(); ak(c, q, 1.9, 1010, 780)
        A(c, q, "P", 1000, 990, 1.5, "uzgun", look=(.1, -.9 if f < 20 else .5), hn=(0, 20), hf=(0, 10)); A(c, q, "B", 1240, 1000, .95, "merak", look=(-.7, -.2)); A(c, q, "T", 640, 985, 1.2, "merak", look=(.8, .1)); c.restore()
    else:
        hiz_zemin(c, f, 0x4fbf8a, 0x68cf9d)
        A(c, q, "T", 760, 1470, 2.7, "kararli", look=(.7, 0), hn=(-14, 0), hf=(30, -60), golge=False, sq=wob(f, 46, -.08, 9, 7)); A(c, q, "P", 1500, 1090, 2.3, "cosku" if f > 64 else "merak", face=-1, look=(.8, -.2), golge=False, **J("P", "kalk" if f > 64 else "bel", f))


def v4(c, q):
    """one, two, three: Pip Thumpy'nin ayaginda, Blip sayar"""
    f = q.f
    k = 0 if f < 16 else 1 if f < 30 else 2
    ck = .26 * k_(f, 34, 50)
    c.save(); ak(c, q, 1.35 + .07 * k, 900, 690)
    A(c, q, "T", 760, 985, 1.25, "kararli", look=(.4, -.5), sq=ck, hn=(-14, 0), hf=(30, -50)); A(c, q, "P", 960, 960, 1.1, "kararli", look=(.3, -.9), sq=ck, golge=False, **J("P", "tut")); A(c, q, "B", 1240, 1000, 1.05, "cosku", look=(-.3, 0), **J("B", "kalk", f))
    c.restore()
    t0 = (0, 16, 30)[k]
    word(c, ("1", "2", "3")[k], 1420, 260, 300 * back(seg(f, t0, t0 + 5), 2.4), (0xffd83d, 0x8be36b, 0xff8fbf)[k], 0x5a1f4a, (-8, 6, -4)[k], 46)


def v5(c, q):
    """Pip firlar, pelerin acilir"""
    f = q.f
    u = f / q.n
    y = -f * 60
    c.drawRect(R_(0, 0, W, H), grad(0, 1080, *((0x5a3f9c, 0xc86fb0, 0xffa98a) if u > .35 else (0xc86fb0, 0xffa98a, 0xffd9a0))))
    if u > .3:
        yildiz(c, f, 40, 700)
    for k in range(9):
        x = W * rnd(k, 1); yy = (300 * k + f * 70 * (.6 + .5 * rnd(k, 2))) % 1500 - 200
        cloud(c, x, yy, .8 + .8 * rnd(k, 3), 0xffd9e6, .85, 0xe8a9c9)
    for k in range(12):
        x = W * rnd(k, 5); yy = (240 * k + f * 120) % 1500 - 200
        c.drawLine(x, yy, x, yy + 190, pen(C(0xffffff, 130), 8))
    A(c, q, "P", 960 + 30 * math.sin(f * .3), 720 + 40 * math.sin(f * .2), 2.3, "sok" if f < 20 else "cosku", golge=False, rot=-58, wind=1, look=(.7, -.3), hn=(0, 10 + 10 * math.sin(f)), hf=(0, -10), fn=(-20, 30), ff=(-20, 30))


S(v1, 82, [], [(14, "yala", .9), (44, "firla", .4), (54, "plop", .8)], m="hafif")
S(lambda c, q: F.s3(c, q.f, 20), 20, [], [(5, "thump", 1.1)], m="-")
S(v2, 50, [], [(4, "yuksel", .6)], m="sinsi")
def ucd(c, q):
    """Pip ucmayi dener: cirpar, yukselir, puf"""
    f = q.f
    c.save(); ak(c, q, 1.1, 960, 580)
    h = 420 * ease(seg(f, 14, 50)) if f < 56 else 420 * (1 - seg(f, 56, 68) ** 2)
    e = "kararli" if f < 46 else "sok" if f < 70 else "eyvah"
    A(c, q, "T", 480, 985, 1.15, "merak", look=(.7, -.9 * seg(f, 20, 40) * (1 - seg(f, 60, 68)))); A(c, q, "B", 1400, 1000, 1.05, "merak", look=(-.7, -.9 * seg(f, 20, 40) * (1 - seg(f, 60, 68))))
    A(c, q, "P", 960, 985, 1.4, e, teeth=0, h=h, look=(.2, -.8 if f < 56 else .4), wind=.3, sq=wob(f, 68, .4, 10, 8) + .1 * (f < 12), hn=(0, 80 + 90 * math.sin(f * (1.2 + .02 * f))) if f < 56 else (0, 150), hf=(0, 20 + 60 * math.sin(f * (1.2 + .02 * f))) if f < 56 else (0, 66), dans=False)
    if 6 < f < 56:
        for k in range(4):
            d = (f + 4 * k) % 16
            c.drawCircle(960 + (-1) ** k * (100 + 12 * d), 985 - h - 60 + 6 * d, 18 * (1 - d / 16), fill(C(0xffffff), .8))
    if f >= 68:
        dust(c, 960, 985, f - 68, 1.5, 4)
        for k in range(4):
            a = f * .16 + k * P2 / 4
            isik(c, 990 + 80 * math.cos(a), 720 + 22 * math.sin(a), f, 1, 6, 0xffd83d)
    c.restore()


S(ucd, 100, [], [(6, "titre", .5), (56, "dus2", .5), (68, "plop", .9), (70, "boing", .4)], m="hafif")
S(v3, 98, [(5, 45), (54, 46)])
S(v4, 54, [(2, 47)], [(34, "titre", .5)], m="gergin")
S(lambda c, q: F.s3(c, q.f, 20), 20, [], [(5, "thump", 1.35)], m="-")
S(v5, 62, [], [(0, "firla", .9), (20, "vuhu", .5)], m="ruya")


def gok(c, q, yuk=0, **kw):
    m_gok(c, q.g, **kw)
    for k, x in strip(q.g * 2.0, 1, 620):
        cloud(c, x, 900 + 60 * rnd(k, 1) + yuk, 1.6, 0xc9a0e0, .9, 0xa880d0)


def w1(c, q):
    """tek gozunu acar -> guzel"""
    f = q.f
    gok(c, q)
    e = dict(E["eyvah"], teeth=0, lid=1.0) if f < 26 else dict(E["eyvah"], teeth=0, lid=lerp(1, 0, k_(f, 26, 36))) if f < 40 else E["cosku"]
    kume(c, 830, 760, 18, q.g, 1.5)
    A(c, q, "M", 850, 1190, 2.4, e, golge=False, look=(.7 * math.sin(max(0, f - 40) * .09), -.4), hf=(20, -110) if f < 40 else (30, -60), hn=(-14, -92) if f < 40 else (0, 0))


def goky(c, q, x, y, s, e, n=18, rot=0, bos=(), **kw):
    kume(c, x - 10, y - 150 * s, n, q.g, .8 * s, bos)
    A(c, q, "M", x, y, s, e, golge=False, dans=False, rot=rot + 4 * math.sin(q.g * .08), fn=(8 * math.sin(q.g * .12), 12), ff=(-8 * math.sin(q.g * .12), 12), **kw)


def x1(c, q):
    gok(c, q); goky(c, q, lerp(500, 900, q.f / q.n), lerp(1050, 800, ease(q.f / q.n)), 1.1, "cosku", look=(.3, -.3), **J("M", "kalk", q.f))


def x2(c, q):
    gok(c, q, 400); mini(c, 960, lerp(830, 790, q.f / q.n), lerp(1.15, .95, q.f / q.n), q.f, False); goky(c, q, 960, 520, .9, "cosku", look=(.1, .9), hf=(50, -30), hn=(0, 0))


def x3(c, q):
    """kucuk ev, kucuk agac"""
    f = q.f
    c.save(); cam(c, lerp(560, 1080, ease(f / q.n)), 620, 1.7); c.drawRect(R_(-900, -900, 3000, 2000), fill(C(0x5a3f9c)))
    mini(c, 960, 700, 1.7, f, False); c.restore()
    for k in range(3):
        cloud(c, 300 + 700 * k - f * 3, 180 + 760 * (k % 2), 1.3, 0xe9d0f5, .75, 0xc9a8e0)


def x4(c, q):
    """el sallayan arkadaslar"""
    f = q.f
    c.save(); ak(c, q, 1.15, 900, 600, k=1)
    A(c, q, "T", 760, 985, 1.2, "cosku", look=(.2, -.9), **J("T", "kalk", f)); A(c, q, "B", 1130, 1000, 1.1, "cosku", look=(0, -.9), h=30 * abs(math.sin(q.b * math.pi * .5)), **J("B", "kalk", f)); c.restore()


def x5(c, q):
    """yildizlar arasinda dans"""
    f = q.f
    gok(c, q, 200, mx=960, my=460, mr=300)
    goky(c, q, 960 + 200 * math.sin(q.b * math.pi / 4), 800, 1.2, "gul", rot=12 * math.sin(q.b * math.pi / 4), look=(.2, 0), **J("M", "dans", f))
    for k in range(6):
        a = q.b * .5 + k * P2 / 6
        isik(c, 960 + 520 * math.cos(a), 480 + 330 * math.sin(a), f, 3, 50)


def x6(c, q):
    f = q.f
    gok(c, q, 0); goky(c, q, 760, 960, 1.1, "sakin", look=(.6, -.2), **J("M", "bel"))
    u = k_(f, q.n * .45, q.n)
    A(c, q, "P", lerp(1960, 1330, u), lerp(1000, 760, u), 1.15, "cosku", face=-1, golge=False, dans=False, wind=.9, look=(.8, 0), lean=10, hn=(0, 90 + 70 * math.sin(f * 1.1)), hf=(0, 20 + 50 * math.sin(f * 1.1)))


def kus(c, x, y, s, f, e=0):
    c.save(); c.translate(x, y); c.scale(s, s); ln = C(0x2b4a86)
    part(c, path(("M", -40, -20), ("L", -84, -34), ("L", -76, -4)), C(0x3a93d9), C(0x2f7fc4), ln, 5)
    part(c, ov(0, -30, 46, 38), C(0x6fc3ff), C(0x3a93d9), ln, 6, (6, 8)); part(c, path(("M", 40, -40), ("L", 72, -28), ("L", 40, -20)), C(0xffb02e), C(0xe8901e), ln, 5)
    T.eye(c, 18, -42, 13, 15, {**T.D, "big": 1 + .3 * e, "pup": 1 - .5 * e, "look": (-.3, .6)}, C(0x6fc3ff), ln, 1, 4)
    c.save(); c.translate(-6, -34); c.rotate(-30 + 40 * math.sin(f * .9)); part(c, path(("M", 0, -10), ("Q", -34, -30, -60, 4), ("Q", -24, 14, 0, 10)), C(0x8fd4ff), C(0x59b0f0), ln, 5); c.restore(); c.restore()


def w0(c, q):
    """gozleri kapali Momo bulutun icinden gecer: bulut sakal; kus basina konar"""
    f = q.f
    gok(c, q)
    kume(c, 830, 700, 18, q.g, 1.4)
    v = 5 * math.sin(f * 2.4) * (f > 40)
    A(c, q, "M", 850 + v, 1130, 2.3, dict(E["eyvah"], teeth=0, lid=1.0), golge=False, look=(0, 0), hn=(-14, -92), hf=(20, -110), ear=20 * math.sin(f * .3))
    cx = lerp(2300, -500, seg(f, 0, 62))
    cloud(c, cx, 600, 2.3, 0xe9d9f7, 1, 0xc9a8e0)
    if f > 34:                                                 # bulut sakal
        for dx, dy, r in ((-40, 0, 40), (10, 16, 46), (58, 4, 38), (8, 50, 34)):
            c.drawCircle(1040 + dx + v, 690 + dy, r + 5, fill(C(0xb79ad0)))
        for dx, dy, r in ((-40, 0, 40), (10, 16, 46), (58, 4, 38), (8, 50, 34)):
            c.drawCircle(1040 + dx + v, 690 + dy, r, fill(C(0xffffff)))
    u = out(seg(f, 56, 76))
    if f > 54:
        kus(c, lerp(2050, 1470, u), lerp(260, 560 + 8 * math.sin(f * .2), u), -1.0 if False else 1.5, f, 1 if f > 84 else 0) if False else None
        c.save(); c.translate(lerp(2050, 1400, u), lerp(260, 640, u) + 8 * math.sin(f * .3)); c.scale(-1, 1); kus(c, 0, 0, 1.7, f, seg(f, 80, 86)); c.restore()


S(w0, 108, [], [(8, "vuhu", .3), (34, "puf", .4), (76, "civ", .6), (88, "civ", .6)])
S(w1, 104, [(44, 48)], [(40, "parilti", .8)])
V("up", 1, "M", [(x1, 12), (x2, 8), (x3, 8), (x4, 8), (x5, 8), (x6, 8)])


def ucar(f): return dict(golge=False, dans=False, wind=.8, hn=(0, 90 + 70 * math.sin(f * 1.1)), hf=(0, 20 + 50 * math.sin(f * 1.1)))


def w2(c, q):
    """Hello / You're flying / I'm flying"""
    f = q.f
    gok(c, q)
    goky(c, q, 700, 1080, 1.7, "cosku" if f > 32 else "mutlu", look=(.8, -.1), **J("M", "kalk" if f > 34 else "bel", f))
    y = 760 - (120 * math.sin(seg(f, 92, 120) * math.pi)); r = -360 * seg(f, 94, 118)
    A(c, q, "P", 1360, y, 1.9, "cosku" if f < 86 or f > 92 else "sok", face=-1, look=(.8, .1) if f < 84 else (.1, .8), rot=r, **ucar(f))


S(w2, 126, [(4, 49), (34, 50), (90, 51)], [(94, "vuhu", .5)], m="ruya")


def pat(c, x, y, d, k):
    """balon patlamasi: konfeti"""
    if 0 <= d < 16:
        if d < 4:
            burst(c, x, y, 40 + 16 * d, 90 + 26 * d, 9, 0xffffff)
        for j in range(12):
            a = j / 12 * P2; r = 16 * d * (.6 + .6 * rnd(j, k))
            c.save(); c.translate(x + r * math.cos(a), y + r * math.sin(a) + .9 * d * d); c.rotate(40 * d + 30 * j)
            c.drawRect(R_(-10, -7, 10, 7), fill(C(BAL[(j + k) % 6][0]))); c.restore()


POPB = [0, 1, 2]


def x7(c, q, bas=0, taban=0):
    """pop pop pop: her 'pop' bir balon"""
    f = q.f
    gok(c, q)
    n = 18
    pops = [bas + b for b in (0, 1, 2, 3, 4, 5)]
    olu = set(range(taban)) | {taban + i for i, b in enumerate(pops) if q.b >= b}
    c.save(); cam(c, 960, 520, 1.15)
    mx, my = 860, 960
    goky(c, q, mx, my, 1.15, "cosku", bos=tuple(olu), n=n, look=(.1, -.8), **J("M", "bel"))
    sc = .8 * 1.15
    pts = [(mx - 10 + math.sqrt(k + .4) * 50 * sc * math.cos(k * 2.39996), my - 150 * 1.15 - (250 + 18 * n ** .5) * sc + math.sqrt(k + .4) * 44 * sc * math.sin(k * 2.39996)) for k in range(n)]
    i = max(0, min(5, int(math.floor(q.b - bas + .5))))
    a, b = pts[taban + max(0, i - 1)], pts[taban + i]
    u = ease(cl((q.b - bas + .5) % 1 * 2)) if 0 < q.b - bas + .5 < 6 else 1
    px, py = lerp(a[0], b[0], u), lerp(a[1], b[1], u)
    for k, bb in enumerate(pops):
        pat(c, *pts[taban + k], (q.b - bb) * 14.4, k)
    A(c, q, "P", px + 150, py + 130, 1.15, "kararli", face=-1, look=(.8, 0), lean=10, **ucar(f))
    c.restore()


def in_(c, q, zemin, x, y, n, pe="mutlu", el_=True, tb=12):
    goky(c, q, x, y, 1.15, "sakin" if el_ else "gul", bos=tuple(range(tb)), look=(.5, .1), hf=(56, -66) if el_ else (0, 0))
    A(c, q, "P", x + 260, y - 40, 1.2, pe, face=-1, look=(.6, 0), **ucar(q.f))


def x8(c, q):
    gok(c, q, lerp(0, -200, q.f / q.n), my=lerp(240, 100, q.f / q.n)); in_(c, q, 0, lerp(700, 860, q.f / q.n), lerp(700, 940, q.f / q.n), 18, tb=6)


def x9(c, q):
    """kanadimi tut: yakin"""
    f = q.f
    gok(c, q, mx=960, my=300, mr=210)
    A(c, q, "M", 640, 1230, 2.1, "gul", golge=False, look=(.8, 0), hf=(66, -60), rot=3 * math.sin(f * .08)); A(c, q, "P", 1330, 1010, 2.2, "mutlu", face=-1, golge=False, dans=False, look=(.8, 0), wind=.4, hf=(0, 16), hn=(0, 60 + 30 * math.sin(f * .5)))
    for k in range(4):
        u = (f * .012 + k / 4) % 1
        c.save(); c.translate(980 + 40 * math.sin(f * .06 + k), 640 - 420 * u); c.scale(.5, .5); hp = path(("M", 0, 40), ("C", -90, -20, -50, -90, 0, -46), ("C", 50, -90, 90, -20, 0, 40)); c.drawPath(hp, fill(C(0xff8fbf), 1 - u)); c.restore()


def x10(c, q):
    f = q.f; u = f / q.n
    gok(c, q, 500, my=120); mini(c, 960, lerp(980, 860, u), lerp(.7, 1.1, u), f); in_(c, q, 0, lerp(700, 860, u), lerp(420, 560, u), 18, tb=8)


def x12(c, q):
    f = q.f; u = f / q.n
    c.save(); ak(c, q, 1.05, 960, 560, k=1)
    A(c, q, "T", 860, 985, 1.2, "cosku", look=(.1, -.9), **J("T", "kalk", f)); A(c, q, "B", 480, 1000, 1.1, "cosku", look=(.4, -.9), **J("B", "kalk", f))
    in_(c, q, 0, 940, lerp(60, 470, u), 18, tb=16); c.restore()


def w3(c, q):
    """BOING! yumusak gobek"""
    f = q.f
    hit = 8
    h = [0, 260, 120, 0]
    if f < hit:
        y = lerp(470, 720, seg(f, 0, hit) ** 1.5)
    else:
        d = f - hit
        y = 720 - 190 * abs(math.sin(d * .16)) * math.exp(-d / 34)
    ez = .18 * math.exp(-((f - hit) % 19.6) / 4) if f >= hit else 0
    c.save(); ak(c, q, 1.3, 900, 680, 0, 10 * math.exp(-max(0, f - hit) / 4) * (f >= hit), k=1)
    T.shadow(c, 860, 1000, 280)
    c.save(); c.translate(860, 1000); c.scale(1 + ez * .5, 1 - ez); c.rotate(-82, 0, -70)
    A(c, q, "T", -30, 30, 1.25, "gul", look=(0, 0), golge=False, dans=False, hrot=70, hn=(-60, -60), hf=(60, -60), fn=(0, 0), ff=(10, 0)); c.restore()
    A(c, q, "M", 880, y, 1.1, "gul" if f > 12 else "sok", golge=False, look=(.4, .3), sq=ez, **J("M", "kalk", f))
    A(c, q, "P", 1330, 1000, 1.2, "cosku", face=-1, look=(.7, -.4), **J("P", "kalk", f)); A(c, q, "B", 400, 1005, 1.0, "cosku", look=(.7, -.4), h=60 * abs(math.sin(f * .25)))
    if hit <= f < hit + 24:
        word(c, "BOING!", 1230, 430, 150 * back(seg(f, hit, hit + 5), 2.4), 0xffd83d, 0x8a1f4a, 7, 36)
    c.restore()
    if f > q.n - 14:
        iris(c, lerp(1300, 0, k_(f, q.n - 14, q.n - 1)), 960, 560, 0x5a3f9c)


V("up", 2, "MP", [(lambda c, q: x7(c, q, 0, 0), 12, [(4 + b, "patlat", .8) for b in range(6)]), (x8, 8), (x9, 8), (x10, 8), (lambda c, q: x7(c, q, 32, 6), 8, [(b, "patlat", .8) for b in range(6)]), (x12, 8)])
S(w3, 116, [(34, 52)], [(8, "boing", 1.2), (8, "thump", .4), (28, "boing", .7), (48, "boing", .5), (104, "vup", .4)], m="hafif")


# =============================================== PARTI
def pt(c, q, z=1.0, cx=960, cy=540, yan=0.0, rot=0, sars=0, masa_=True):
    cam(c, cx, cy, z, rot, sars, q.f); m_parti(c, q.g, yan, int(q.vur) // 2 if q.b is not None else q.g // 20)
    if masa_:
        tatli_masa(c, 1660, 905, .9)


def y0(c, q):
    f = q.f
    c.save(); pt(c, q, lerp(1.35, 1.0, k_(f, 0, 50)), lerp(1300, 960, k_(f, 0, 50)), lerp(640, 540, k_(f, 0, 50)))
    for w, x, d in (("T", 560, 14), ("P", 860, 20), ("M", 1090, 26), ("B", 1350, 32)):
        u = back(seg(f, d, d + 9), 1.6)
        A(c, q, w, x, 985, 1.12 if w != "B" else 1.0, "cosku", h=200 * (1 - u) + 50 * abs(math.sin(f * .2 + d)) * (f > d + 10), look=(.2, -.1), **J(w, "kalk", f))
    c.restore()
    if f < 14:
        iris(c, lerp(0, 1300, ease(f / 13)), 960, 560, 0x5a3f9c)


def foto(c, q):
    """hatira fotografi: uc poz, uc flas"""
    f = q.f
    k = min(2, f // 28); d = f - 28 * k
    c.drawRect(R_(0, 0, W, H), grad(0, 1080, 0x3b2f7a, 0x7a5fc0)); yildiz(c, f, 40, 1000)
    c.save(); c.translate(960, 540); c.rotate((-4, 3, -2)[k]); s_ = 1 + .14 * (1 - out(seg(d, 0, 7))); c.scale(s_, s_)
    part(c, rr(-700, -440, 700, 440, 18), C(0xffffff), C(0xe6e0f2), C(0x2d2360), 8, (0, 10))
    c.save(); c.clipRect(R_(-650, -395, 650, 330)); c.translate(-960, -600)
    m_parti(c, q.g, 0, k); L = (("mutlu", "gul", "sakin", "kurnaz"), ("sok", "bagir", "gul", "cosku"), ("gul", "cosku", "gul", "bagir"))[k]
    ps = (("T", 620), ("M", 900), ("P", 1110), ("B", 1320))
    for i, (w, x) in enumerate(ps):
        h = (0, 0, 130 + 40 * (i % 2))[k]
        A(c, q, w, x, 930, 1.15, L[i], h=h, look=((.1, 0), (.9 if i < 2 else -.9, 0), (0, 0))[k], hrot=(0, (-1) ** i * 12, 0)[k], **J(w, ("bel", "tut", "kalk")[k], f))
    if k == 1:
        kume(c, 900, 560, 5, q.g, .7)
    c.restore(); c.restore()
    if d < 7:
        c.drawRect(R_(0, 0, W, H), fill(C(0xffffff), 1 - d / 7))


def solo(c, q, w, e="cosku", renk=(0x7a5fe0, 0x8d74ea), **kw):
    """yakin solo dans"""
    f = q.f; g = q.g
    hiz_zemin(c, f, *renk)
    for k in range(10):
        a = k * .63 + f * .02
        c.drawCircle(960 + 820 * math.cos(a), 540 + 480 * math.sin(a), 16 + 8 * math.sin(f * .2 + k), fill(C(BAL[k % 6][0]), .8))
    s, y = {"T": (2.0, 1060), "P": (3.0, 1010), "M": (2.4, 1060), "B": (3.0, 1000)}[w]
    A(c, q, w, 960 + kw.pop("dx", 0), y, s, e, look=kw.pop("look", (.2, 0)), **kw)


def sahne(c, q, one, hareket, z=1.0, cx=960, yan=0):
    """dortlu dans; one: ondeki, hareket(w) -> kw"""
    c.save(); pt(c, q, z, cx, 560 if z < 1.2 else 640, yan)
    for w, x in (("T", 400), ("M", 1360), ("B", 1160), ("P", 800 if one == "P" else 640)):
        o = w == one
        kw = hareket(w)
        A(c, q, w, x if not o else 900, (960 if not o else 1010), (1.0 if not o else 1.3) * (1.0 if w != "B" else .95), "cosku" if o else "mutlu", **{"look": (.3, 0) if x < 900 else (-.4, 0), **kw})
    c.restore(); confetti(c, q.g % 200, 26)


def zip(q, k=1.0): return 190 * k * abs(math.sin(q.b * math.pi * .5))


def tz(q): return lambda w: dict(h=zip(q) if w == "T" else 0, sq=.14 * math.exp(-((q.b % 2) * 5)) if w == "T" else 0, **J(w, "kalk" if w == "T" else "dans", q.f))
def pz(q): return lambda w: dict(h=(70 + 40 * math.sin(q.b * math.pi)) if w == "P" else 0, wind=.5, **({"hn": (0, 80 + 70 * math.sin(q.b * P2)), "hf": (0, 20 + 60 * math.sin(q.b * P2))} if w == "P" else J(w, "dans", q.f))) if w == "P" else dict(J(w, "dans", q.f))
def don(q): return 1 if math.cos(q.b * math.pi * .5) >= 0 else -1
def dz(q): return lambda w: dict(face=don(q), **J(w, "kalk", q.f)) if w == "M" else dict(J(w, "dans", q.f))
def hz(q): return lambda w: dict(h=zip(q, .9), sq=.12 * math.exp(-((q.b % 2) * 5)), **J(w, "kalk", q.f))


def dnk(c, q):
    """Momo doner: genislik cos ile"""
    k = math.cos(q.b * math.pi * .5)
    hiz_zemin(c, q.f, 0x59b8e8, 0x78c8f0)
    c.save(); c.translate(960, 0); c.scale(max(.12, abs(k)) * (1 if k >= 0 else -1), 1); c.translate(-960, 0)
    A(c, q, "M", 960, 1060, 2.4, "gul", look=(.2, 0), **J("M", "kalk", q.f)); c.restore()


def ayak(c, q):
    """dev ayaklar yakin: ziplama"""
    h = zip(q, 1.6)
    c.save(); cam(c, 960, 700, 1.0, 0, 14 * math.exp(-((q.b % 2) * 6)), q.f)
    m_parti(c, q.g, 0, int(q.b)); 
    A(c, q, "T", 900, 1010, 1.95, "cosku", h=.75 * h, sq=.12 * math.exp(-((q.b % 2) * 5)), dans=False, **J("T", "kalk", q.f))
    if q.b % 2 < .8 and q.b > 0:
        dust(c, 960, 1000, (q.b % 2) * 14, 2.2, 3, 9, 0xe0d0ff)
    c.restore()


THMP = [(b, "thump", .5) for b in (0, 2, 4, 6)]
S(y0, 76, [], [(2, "vuhu", .4), (14, "pop", .5), (20, "pop", .5), (26, "pop", .5), (32, "pop", .5)], m="coskulu")
S(foto, 84, [], [(0, "kamera", .9), (28, "kamera", .9), (56, "kamera", .9)])
def pasta_ye(c, q):
    """Blip'in dili kirazi kapar; hepsi bakar; guler"""
    f = q.f
    c.save(); pt(c, q, 1.35, 960, 660, masa_=False)
    A(c, q, "M", 640, 975, 1.15, "mutlu" if f < 44 else "sok" if f < 70 else "gul", look=(.7, .1 if f < 44 else -.1), hf=(50, -40), hn=(0, 0)); A(c, q, "T", 380, 985, 1.15, "mutlu" if f < 44 else "sok" if f < 70 else "gul", look=(.8, 0)); A(c, q, "P", 1500, 1000, 1.3, "mutlu" if f < 44 else "sok" if f < 70 else "gul", face=-1, look=(.8, 0), **J("P", "bel" if f < 70 else "kalk", f))
    ext = seg(f, 32, 37) * (1 - seg(f, 41, 47))
    c.save(); c.translate(960, 985)
    masa(c, -210, 210, -170); T.cake(c, 0, -170, 1.0, hole=True); T.splat(c, 0, -268, 92, 4, 0xffffff, 0xb9a7d6)
    if f < 39:
        T.cherry(c, 0, -330 - 8 * abs(math.sin(f * .3)), 1.1)
    c.restore()
    e = "merak" if f < 28 else "duz" if f < 48 else ("mutlu" if f < 60 else "gul")
    A(c, q, "B", 1240, 1000, 1.2, e, look=(-.8, -.6) if f < 44 else (0, 0), dil=(-232 * ext, -205 * ext) if ext > .02 else None, sq=wob(f, 47, .12, 8, 6))
    if 38 <= f < 47:
        T.cherry(c, 1240 - 278 * ext, 1000 - 1.2 * (66 + 205 * ext), 1.1)
    if 48 <= f < 66:
        word(c, "GULP!", 1240, 640 - 2 * (f - 48), 110 * back(seg(f, 48, 53)), 0x9be04f, 0x2f6b3a, 5, 26)
    c.restore()


def kankan(c, q):
    """dortlu bacak sallama sirasi"""
    f = q.f; b = f / 10.0
    k = int(b) % 4; u = abs(math.sin(b * math.pi))
    pan = f >= 120
    c.save(); pt(c, q, 1.0 if not pan else 1.3, 900 + 60 * math.sin(f * .05), 560 if not pan else 640, masa_=False)
    fc = 1 if (f // 60) % 2 == 0 else -1
    for i, (w, x, s_) in enumerate((("T", 440, 1.1), ("M", 800, 1.15), ("P", 1110, 1.35), ("B", 1420, 1.15))):
        kk = -110 * u
        poz = dict(fn=(70 * u, kk), fnr=-46 * u) if k % 2 == 0 else dict(ff=(70 * u, kk), ffr=-46 * u)
        if w == "P":
            poz = {a: (tuple(v * .5 for v in z) if isinstance(z, tuple) else z) for a, z in poz.items()}
        if w == "B":
            poz = dict(uzun=u, h=70 * u)
        A(c, q, w, x, 985, s_, "cosku", face=fc, look=(.2, 0), **{**dict(h=26 * u), **poz}, **J(w, "kalk", f))
    c.restore(); confetti(c, f, 50)


S(pasta_ye, 100, [], [(32, "yala", .9), (48, "plop", .8), (70, "kikir", .7)], m="hafif")
V("best", 1, "TPMB", [(lambda c, q: sahne(c, q, "T", tz(q)), 12), (ayak, 8, THMP), (lambda c, q: solo(c, q, "T", h=.8 * zip(q), renk=(0xff9d5c, 0xffb07a), **J("T", "kalk", q.f)), 8), (lambda c, q: sahne(c, q, "T", tz(q), 1.25, 900), 8)])
V("best", 2, "TPMB", [(lambda c, q: sahne(c, q, "P", pz(q)), 12), (lambda c, q: solo(c, q, "P", h=60 + 40 * math.sin(q.b * math.pi), renk=(0xe0508a, 0xec6a9e), wind=.5, hn=(0, 80 + 70 * math.sin(q.b * P2)), hf=(0, 20 + 60 * math.sin(q.b * P2))), 8), (lambda c, q: sahne(c, q, "P", lambda w: {**J(w, "kalk", q.f), **({"hn": (0, 80 + 70 * math.sin(q.b * P2)), "h": 80} if w == "P" else {})}, 1.3, 860), 8), (lambda c, q: sahne(c, q, "P", pz(q), 1.05), 8)])
V("best", 3, "TPMB", [(lambda c, q: sahne(c, q, "M", dz(q)), 12), (dnk, 8), (lambda c, q: solo(c, q, "B", h=.6 * zip(q), renk=(0x4fbf8a, 0x68cf9d), face=don(q), fiyonk=1, **J("B", "dans", q.f)), 8), (lambda c, q: sahne(c, q, "M", lambda w: dict(face=don(q), **J(w, "dans", q.f)), 1.2, 900), 8)])
S(kankan, 240, [], [(0, "vuhu", .4), (120, "vuhu", .4)], m="kankan")
V("best", 4, "TPMB", [(lambda c, q: sahne(c, q, "B", hz(q)), 12, [(4 + b, "thump", .4) for b in (0, 2, 4, 6)]), (ayak, 8, THMP), (lambda c, q: solo(c, q, "M" if q.b < 20 else "P", h=.8 * zip(q), renk=(0x7a5fe0, 0x8d74ea), **J("M" if q.b < 20 else "P", "kalk", q.f)), 8), (lambda c, q: sahne(c, q, "T", hz(q), 1.1), 8, THMP)])


# ---- son THUMP: ev yan yatar
def z6(c, q):
    f = q.f
    yan = 13 * back(seg(f, 6, 18), 1.4)
    c.save(); pt(c, q, 1.0, 900, 540, yan, 0, 16 * math.exp(-f / 6))
    for w, x in (("T", 800), ("P", 1060), ("M", 1270), ("B", 1480)):
        A(c, q, w, x, 985, 1.12, "cosku" if f < 10 else "eyvah" if f > 24 else "sok", face=-1 if f > 12 else 1, look=(.8, -.2) if f > 12 else (0, 0), h=120 * abs(math.sin(seg(f, 0, 10) * math.pi)), teeth=1 if w == "T" and f > 24 else 0, **J(w, "kalk" if f < 24 else "bel", f))
    c.restore()


S(lambda c, q: F.s3(c, q.f, 20), 22, [], [(5, "thump", 1.4)], m="-")
S(z6, 56, [(28, 53)], [(2, "gicir", .9), (18, "tak", .8)])


def veda(c, q, z, cx, cy, dug, hop=None, T_="salla"):
    f = q.f
    pt(c, q, z, cx, cy, 13, masa_=False)
    for w, x in (("T", 700), ("M", 1330), ("P", 960)):
        A(c, q, w, x, 960, 1.15, "mutlu", look=(.1, 0), **J(w, T_, f + x))
    abone(c, *dug)


def z7(c, q):
    """dugme catidan kayar, Blip ustune ziplar: konfeti"""
    f = q.f
    u = seg(f, 4, 30)
    dx = lerp(330, 1000, u); dy = lerp(330, 985, u ** 1.6) - 60 * math.sin(seg(f, 30, 40) * math.pi)
    bas = seg(f, 60, 63) * (1 - .5 * seg(f, 70, 76))
    c.save(); pt(c, q, 1.0, 900, 560, 13, masa_=False)
    for w, x in (("T", 1370), ("M", 1610), ("P", 1790)):
        A(c, q, w, x, 960, 1.15, "merak" if f < 60 else "cosku", face=1 if x < 1000 else -1, look=(.8, .2), **J(w, "bel" if f < 60 else "kalk", f))
    c.save(); c.translate(dx, dy); c.rotate(26 * math.sin(seg(f, 4, 30) * math.pi)); abone(c, 0, 0, 1.5, bas, .4 + .4 * math.sin(f * .4)); c.restore()
    v = seg(f, 46, 60)
    A(c, q, "B", lerp(520, 1000, v), lerp(1000, 900 + 26 * bas, v) - 330 * math.sin(v * math.pi), 1.05, "kararli" if f < 60 else "cosku", golge=v < .05, uzun=1 if 0 < v < 1 else 0, sq=wob(f, 60, .25, 9, 7), look=(.4, .1) if f < 60 else (0, 0), **J("B", "bel" if f < 60 else "kalk", f))
    c.restore()
    if f > 60:
        confetti(c, f - 40, 80)
        if f < 72:
            for j in range(12):
                a = j / 12 * P2; r = 40 * (f - 60)
                c.drawLine(960 + (260 + r) * math.cos(a), 900 + (120 + r) * math.sin(a), 960 + (320 + r) * math.cos(a), 900 + (170 + r) * math.sin(a), pen(C(0xfff3a8), 14))


def z8(c, q):
    """Pip yetiskinlere konusur; dugme yaninda"""
    f = q.f
    hiz_zemin(c, f, 0x7a5fe0, 0x8d74ea)
    A(c, q, "P", 480, 1010, 2.9, "cosku", look=(.4, 0), golge=False, h=24 * abs(math.sin(f * .3)), **J("P", "goster" if f > 24 else "salla", f))
    b = max(0, math.sin((f - 30) * .28)) ** 3 if f > 30 else 0
    abone(c, 1360, 560, 2.0 * (1 + .03 * math.sin(f * .3)), b, .5 + .5 * math.sin(f * .3))
    A(c, q, "B", 1360, 412 + 50 * b, 1.3, "cosku", golge=False, look=(-.4, 0), sq=.12 * b, **J("B", "kalk", f))
    confetti(c, f + 30, 40)


def z9(c, q):
    f = q.f
    c.save(); veda(c, q, lerp(1.25, 1.0, k_(f, 0, 70)), 960, lerp(640, 560, k_(f, 0, 70)), (1560, 700, .001))
    A(c, q, "B", 1130, 985, 1.05, "cosku", look=(0, 0), **J("B", "salla", f)); c.restore()
    abone(c, 960, 170, 1.5, 0, .4 + .4 * math.sin(f * .2))
    confetti(c, f + 60, 60)
    if f > q.n - 20:
        iris(c, lerp(1300, 0, k_(f, q.n - 20, q.n - 3)), 960, 620, 0xff8fbf)


S(z7, 96, [], [(4, "kay", .6), (30, "tak", .6), (46, "vup", .6), (60, "tik", 1.0), (60, "tada", .9)], m="hafif")
S(z8, 108, [(6, 54)], [(36, "tik", .5), (58, "tik", .5), (81, "tik", .5)], m="coskulu")
S(z9, 110, [(20, 55)], [(92, "vup", .5)])