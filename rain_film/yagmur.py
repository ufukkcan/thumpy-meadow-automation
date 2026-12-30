"""H23 yeni parcalar: Drizzle (minik yagmur bulutu), yagmur, saksi."""
from gece import *
import random
from toon import union


def karis(a, b, k):
    return sum(int(lerp((a >> s) & 255, (b >> s) & 255, cl(k))) << s for s in (16, 8, 0))


def _r(k, s):
    return random.Random(k * 7919 + s * 104729).random()


def dml(c, x, y, r, a=1.0, rot=0, kontur=True):
    """tek su damlasi (ucu yukari)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r / 10, r / 10)
    p = path(("M", 0, -17), ("C", 3, -8, 10, -3, 10, 4), ("C", 10, 14, -10, 14, -10, 4), ("C", -10, -3, -3, -8, 0, -17))
    if kontur:
        c.drawPath(p, pen(C(0x2f7fd0, 255 * a), 5))
    c.drawPath(p, fill(C(0x6fc6ff), a))
    c.drawPath(ov(-3.5, 4, 2.4, 3.6, 20), fill(C(0xffffff), .9 * a))
    c.restore()


def yagmur(c, x, y0, y1, w, f, n=16, r=9, hiz=26):
    """buluttan asagi dusen damla sutunu"""
    boy = max(1, y1 - y0)
    for k in range(n):
        v = k / n + .6 / n * _r(k, 2) + f * hiz / boy              # esit aralikli dusus, her turda yeni yer
        u, tur = v % 1.0, int(v)
        xx = x + w * (_r(k * 31 + tur, 1) * 2 - 1) * (.8 + .2 * u)
        dml(c, xx, y0 + boy * u, r * (.75 + .4 * ((k * .53) % 1)), a=cl((1 - u) * 6))


def sicra(c, x, y, f, n=9, r=60, k0=0):
    """carpma sicramasi: kucuk damlalar yay cizer"""
    for k in range(n):
        u = ((f + k * 3.7 + k0) % 14) / 14
        a = -math.pi * (.12 + .76 * ((k * .618) % 1))
        dml(c, x + math.cos(a) * r * u * 1.5, y + math.sin(a) * r * u + 70 * u * u, 5.5 * (1 - .5 * u), a=1 - u, rot=math.degrees(a) + 90)


# duygular: gri 0 beyaz .. 1 gri | dolu 0..1 su dolu alt | kol: eller | boy: olcek
DE = dict(
    mutlu=dict(smile=1, op=.8, low=0, browh=5),
    sevinc=dict(smile=1, op=.95, low=.16, browh=12, big=1.05, kol=((-10, -46), (10, -46))),
    merak=dict(smile=.25, op=0, big=1.12, browh=16, brow=-8, look=(.55, .35), hrot=9),
    sok=dict(smile=-.4, op=.6, big=1.25, pup=.5, browh=20, kol=((-6, -30), (6, -30)), diken=1, agizo=1),
    gayret=dict(smile=.55, op=0, lid=0, low=.3, brow=0, browh=12, look=(.1, .3), big=1.02, dolu=1, sis=.12, yanak=1),
    uzgun=dict(smile=-.9, op=0, lid=.3, brow=-20, look=(-.1, .7), gri=1, boy=.62, kol=((14, 6), (-14, 6)), yas=1),
    huzur=dict(smile=1, op=0, lid=.97, boy=1.0),
)


def drizzle(c, x=0, y=0, s=1.0, e="mutlu", f=0, face=1, rot=0, sq=0.0, kay=0.0, golge=None, **kw):
    """Merkez (x, y). kay: firenlerken yana yatma (shear). Konusmaz."""
    p = {**T.D, "smile": .8, "gri": 0, "dolu": 0, "kol": ((0, 0), (0, 0)), "boy": 1.0, "sis": 0, "yanak": 0, "yas": 0, "diken": 0, "agizo": 0,
         **(DE[e] if isinstance(e, str) else e), **kw}
    g = p["gri"]
    ln = C(karis(0x3f5bb5, 0x46507a, g)); bs = C(karis(0xffffff, 0xaab4cf, g)); sh = C(karis(0xc3dcff, 0x808db2, g))
    if golge is not None:
        T.shadow(c, x, golge, 78 * s * p["boy"], golge - y, .16)
    c.save(); c.translate(x, y + 6 * s * math.sin(f * .13))
    z = s * p["boy"]; c.scale(z * face * (1 + .5 * sq), z * (1 - sq)); c.rotate(rot + p["hrot"]); c.skew(kay, 0)
    q = 1 + p["sis"]; j = lambda k: 1.6 * math.sin(f * .16 + k * 1.9)
    # eller (govdenin arkasindan cikan iki pofuduk)
    for i, sx in ((0, -1), (1, 1)):
        hx, hy = sx * 116 * q + p["kol"][i][0], 26 + p["kol"][i][1] + 3 * math.sin(f * .2 + i * 2)
        part(c, union(ov(hx, hy, 19, 17), ov(hx - sx * 16, hy + 3, 15, 13)), bs, sh, ln, 6, (4, 5))
    # govde: tek parca pofuduk siluet
    top = [(-80, 18, 38), (-50, -20, 44), (6, -36, 52), (58, -14, 44), (86, 20, 34), (34, 34, 38), (-28, 36, 38)]
    body = union(ov(2, 6, 84 * q, 48 * q), *[ov(a * q, b * q + j(k), r * q, r * q) for k, (a, b, r) in enumerate(top)])
    # tepede su damlasi percem (kivrim degil: siluet baska seye benziyordu)
    c.save(); c.translate(-4, -94 * q); c.rotate(-16 + 7 * math.sin(f * .17) - 60 * kay + 62 * g); c.scale(1, 1.3 if p["diken"] else 1)
    dm = path(("M", 0, -50), ("C", 6, -30, 23, -20, 23, -1), ("C", 23, 21, -23, 21, -23, -1), ("C", -23, -20, -6, -30, 0, -50))
    part(c, dm, C(karis(0x7ccbff, 0x8fa6cc, g)), C(karis(0x4ba6f0, 0x7088b4, g)), ln, 6, (5, 4))
    c.drawPath(ov(-8, -6, 4, 7, 20), fill(C(0xffffff), .9)); c.restore()
    part(c, body, bs, sh, ln, 7, (9, 13))
    c.save(); c.clipPath(body, skia.ClipOp.kIntersect, True)
    if p["dolu"] > .01:                                       # su dolunca alti mavilesir
        h = 92 - 78 * p["dolu"]
        w = path(("M", -170, 140), ("L", -170, h), *[("Q", -170 + 42.5 * (2 * k + 1), h + (9 if k % 2 else -9) + 3 * math.sin(f * .3 + k), -170 + 85 * (k + 1), h) for k in range(4)], ("L", 170, 140))
        c.drawPath(w, fill(C(0x7cc4ff), .75))
    for a, b, r in ((-60, -34, 20), (14, -66, 20)):             # yumusak isik
        c.drawPath(ov(a * q, b * q, r, r * .62, -28), fill(C(0xffffff), .85 * (1 - .6 * g)))
    c.restore()
    # yuz
    yk = 14 if not p["yanak"] else 21
    for xx in (-64, 72):
        c.drawPath(ov(xx * q, 26, yk, yk * .68), fill(C(karis(0xff9db8, 0x9a90b8, g)), .85))
    if p["agizo"]:
        c.drawPath(ov(5, 39, 11, 14), pen(ln, 10)); c.drawPath(ov(5, 39, 11, 14), fill(C(0x7a2342)))
    else:
        T.mouth(c, -11, 31, 21, 31, p, ln, 5)
    skin = bs
    T.eye(c, 38, -9, 18, 23, p, skin, ln, 1, 5); T.eye(c, -28, -9, 20, 25, p, skin, ln, -1, 5)
    T.brow(c, 40, -40, 10, p, ln, 1, 5); T.brow(c, -30, -42, 11, p, ln, -1, 5)
    if p["yas"]:
        for xx in (-38, 50):
            dml(c, xx, 20 + 3 * math.sin(f * .2), 7)
        u = (f % 40) / 40
        dml(c, 8, 74 + 150 * u * u, 11, a=cl((1 - u) * 5))
    c.restore()


def saksi(c, x, y, s=1.0, k=0.0, f=0, rot=0, egik=0.0, acik=0.0):
    """k: 0 tohum, 1 filiz, 2 iki yaprak, 3 tomurcuk; egik: boyun bukme; acik 0..1 cicek. Orijin saksinin alti."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ln = C(0x7a3f22); yl, yd, yg = C(0x2f7a3a), C(karis(0x7fdc5a, 0xb9c05a, egik)), C(karis(0x55b844, 0x93a044, egik))
    c.drawPath(ov(0, -62, 40, 12), pen(ln, 12)); c.drawPath(ov(0, -62, 40, 12), fill(C(0x6b4630)))
    m1, m2, m3 = cl(k), cl(k - 1), cl(k - 2)
    if k > .02:
        b = 34 * m1 + 30 * m2 + 34 * m3; sw = 4 * math.sin(f * .1) + 46 * egik * m3; tx, ty = sw, -62 - b + 58 * egik * m3
        g = path(("M", 0, -62), ("Q", 2 - 6 * egik, -66 - b * (1 + .25 * egik), tx, ty), close=False)
        c.drawPath(g, pen(yl, 16)); c.drawPath(g, pen(yg, 7))
        for sx in (-1, 1):                                    # yapraklar
            m = m1 * (.5 + .5 * m2); lx, ly = (tx, ty) if m3 <= 0 else (lerp(tx, 0, m3), lerp(ty, -84, m3)); d = 34 * egik
            part(c, path(("M", lx, ly), ("Q", lx + sx * 14 * m, ly - 30 * m + d, lx + sx * 46 * m, ly - 22 * m + d * 1.3), ("Q", lx + sx * 34 * m, ly + 6 * m + d, lx, ly)), yd, yg, yl, 5, (2, 4))
        if m3 > .02 and acik < .02:                           # tomurcuk
            c.save(); c.translate(tx, ty); c.rotate(130 * egik); c.scale(m3, m3)
            part(c, path(("M", 0, 8), ("C", -26, 2, -20, -30, 0, -46), ("C", 20, -30, 26, 2, 0, 8)), C(karis(0xffd83d, 0xd0b060, egik)), C(0xf0a81e), ln, 5, (4, 4))
            part(c, path(("M", 0, 12), ("C", -28, 8, -24, -14, -14, -22), ("Q", -8, -8, 0, -16), ("Q", 8, -8, 14, -22), ("C", 24, -14, 28, 8, 0, 12)), yd, yg, yl, 5, (3, 4)); c.restore()
        if acik > .02:
            cicek_bas(c, tx, ty - 10, .5 * acik, f)
    elif k >= 0:
        c.drawCircle(4, -64, 6, fill(yd))
    part(c, path(("M", -40, -54), ("L", 40, -54), ("L", 30, 0), ("L", -30, 0)), C(0xff9a5c), C(0xe0743a), ln, 6, (7, 0))
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(-47, -66, 47, -46), 8, 8)
    part(c, p, C(0xffad74), C(0xe98648), ln, 6, (5, 4))
    c.restore()


def cicek_bas(c, x, y, s, f=0, yuz=False):
    """aycicegi basi"""
    c.save(); c.translate(x, y); c.rotate(4 * math.sin(f * .06)); c.scale(s, s); ln = C(0x9a5a12)
    for r, n, col, sh, o in ((100, 14, 0xffb82e, 0xf09a1a, .22), (84, 14, 0xffdc4a, 0xffc22e, 0)):
        for k in range(n):
            c.save(); c.rotate(360 * k / n + math.degrees(o)); part(c, path(("M", -14, -36), ("Q", -30, -r * .8, 0, -r), ("Q", 30, -r * .8, 14, -36)), C(col), C(sh), ln, 4, (4, 2)); c.restore()
    part(c, ov(0, 0, 48, 48), C(0xa8622a), C(0x86481c), C(0x5a2e12), 6, (7, 7))
    for k in range(26):
        a = k * 2.4; q = 40 * math.sqrt(k / 26); c.drawCircle(q * math.cos(a), q * math.sin(a), 3.2, fill(C(0x5a2e12), .75))
    c.restore()


# ================================================ oyuncu + saksi + bulut yardimcilari
E["bezgin"] = dict(smile=-.7, op=0, lid=.14, brow=12, browh=2, look=(.05, -.75), pup=.8)
E["saskin"] = dict(smile=-.2, op=.22, big=1.15, pup=.7, browh=18, brow=-6)
EL = dict(T=(115, -118, 1.0), P=(66, -30, .8), M=(92, -80, .85), B=(0, -4, .7))          # saksi alti + olcek
TEPE = dict(T=386, P=186, M=334, B=146)
AGZ = dict(T=(100, -262), P=(66, -98), M=(90, -206), B=(14, -74))


def el(w, x, y, s, face=1):
    a, b, z = EL[w]
    return x + face * a * s, y + b * s, z * s


def tut(c, q, w, x, y, s=1.0, e="mutlu", k=1.0, face=1, h=0, saks=True, egik=0.0, **kw):
    """oyuncu saksiyi onunde tutar"""
    pz = dict(T=dict(hn=(66, 8), hf=(44, 0)), P=dict(hn=(0, -58), hf=(0, 10)), M=J("M", "tut"), B=J("B", "tut"))[w]
    A(c, q, w, x, y, s, e, h=h, face=face, **{**pz, **kw})
    if saks:
        a, b, z = el(w, x, y - h, s, face); saksi(c, a, b, z, k, q.g, egik=egik)
        if w == "T":
            part(c, ov(x + face * 78 * s, y - h - 161 * s, 22 * s, 20 * s), T.TB, T.TS, T.TL, 6 * s, (4, 4))
        elif w == "M":
            part(c, ov(x + face * 58 * s, y - h - 128 * s, 13 * s, 13 * s), T.MD, C(0x66548a), T.ML, 5 * s, (3, 3))


def yagdir(c, f, x, y, yb, s=1.0, g=1.0, w=92):
    """bulutun alti y -> carpma yuksekligi yb; g: siddet (1.5+ = FOS)"""
    if g <= .02:
        return
    if g > 1.1:
        a = cl((g - 1.1) / .6); d = 8 * math.sin(f * .9)
        c.drawPath(path(("M", x - w * s, y), ("L", x + w * s, y), ("Q", x + w * s * 1.05 + d, (y + yb) / 2, x + w * s * 1.2, yb + 20), ("Q", x, yb - 34 + d, x - w * s * 1.2, yb + 20), ("Q", x - w * s * 1.05 + d, (y + yb) / 2, x - w * s, y)), fill(C(0x7cc8ff), .5 * a))
        for k in range(7):
            xx = x + w * s * (-0.85 + .283 * k); u = (f * .13 + rnd(k, 5)) % 1; yy = lerp(y, yb, u)
            c.drawLine(xx, yy, xx, min(yb, yy + 90 * s), pen(C(0xffffff, 200 * a), 6))
    yagmur(c, x, y, yb, w * s, f, int((8 + 12 * g) * max(.6, (yb - y) / 320)), 10.5 * s, 28)
    sicra(c, x, yb, f, int(6 + 7 * g), 92 * s)


def BY(c, q, x, y, yb, s=.95, e="mutlu", g=1.0, w=92, **kw):
    """bulut + yagmuru"""
    yagdir(c, q.f, x, y + 62 * s, yb, s, g, w)
    drizzle(c, x, y, s, e, q.g, **kw)


def islak(c, x, y, s, w, f, n=7):
    """sirilsiklam: govdeden suzulen damlalar + ayak dibinde minik birikinti"""
    c.drawPath(ov(x, y + 6, 120 * s, 17 * s), fill(C(0x9adcff), .55))
    for k in range(n):
        u = (f / 26 + rnd(k, 8)) % 1; xx = x + (rnd(k, 9) - .5) * 150 * s
        dml(c, xx, y - TEPE[w] * s * .55 * (1 - u * u), 6.5 * s, a=cl((1 - u) * 5))


def snorkel(c, x, y, s, face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    ln = C(0x7a3a12)
    p = path(("M", 62, -112), ("Q", 104, -112, 102, -150), ("L", 100, -222), close=False)
    c.drawPath(p, pen(ln, 27)); c.drawPath(p, pen(C(0xff9d3c), 14)); c.drawLine(100, -222, 100, -204, pen(ln, 27)); c.drawLine(100, -220, 100, -206, pen(C(0xffffff), 14))
    m = rr(-68, -146, 68, -86, 28); c.drawPath(m, fill(C(0xbfeaff), .30)); c.drawPath(m, pen(ln, 17)); c.drawPath(m, pen(C(0xff9d3c), 7))
    c.drawLine(-46, -132, -28, -104, pen(C(0xffffff, 170), 7)); c.restore()


def cizme(c, x, y, s=1.0, col=0xffd83d, sh=0xe8a91e, rot=0, su_=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x6a4a18)
    if su_ > 0:
        c.drawPath(ov(0, -128, 44, 12), fill(C(0x6fc6ff)))
    c.drawPath(ov(0, -128, 46, 13), pen(ln, 9))
    part(c, path(("M", -46, -128), ("Q", 0, -108, 46, -128), ("L", 44, -58), ("C", 86, -56, 112, -36, 110, -6), ("L", 110, 0), ("L", -46, 0)), C(col), C(sh), ln, 6, (9, 7))
    c.drawLine(-46, -8, 110, -8, pen(ln, 8)); c.drawPath(ov(74, -38, 14, 7, 20), fill(C(0xffffff), .8)); c.restore()


def fincan(c, x, y, s=1.0, col=0xff8fbf, sh=0xe0689c):
    c.save(); c.translate(x, y); c.scale(s, s); ln = C(0x7d1f4a)
    c.drawPath(ov(66, -52, 26, 24), pen(ln, 22)); c.drawPath(ov(66, -52, 26, 24), pen(C(col), 10))
    c.drawPath(ov(0, -96, 60, 14), pen(ln, 10)); c.drawPath(ov(0, -96, 60, 14), fill(C(0x6fc6ff)))
    part(c, path(("M", -60, -96), ("Q", 0, -70, 60, -96), ("Q", 60, -6, 26, 0), ("L", -26, 0), ("Q", -60, -6, -60, -96)), C(col), C(sh), ln, 6, (9, 6))
    c.drawCircle(-12, -42, 11, fill(C(0xffffff), .85)); c.restore()


def kova(c, x, y, s=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x3a5a9c)
    c.drawPath(path(("M", -66, -120), ("Q", 0, -210, 66, -120), close=False), pen(ln, 9)); c.drawPath(ov(0, -120, 68, 15), pen(ln, 10)); c.drawPath(ov(0, -120, 68, 15), fill(C(0x6fc6ff)))
    part(c, path(("M", -68, -120), ("Q", 0, -92, 68, -120), ("L", 50, 0), ("L", -50, 0)), C(0xff6f7e), C(0xd94a60), ln, 6, (12, 4)); c.drawLine(-60, -70, 60, -70, pen(C(0xffffff, 220), 9)); c.restore()


def sandvic(c, x, y, s=1.0, rot=0, yum=0.0):
    """yum 0..1: su cekip sisen ekmek"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (1 + .12 * yum), s * (1 - .1 * yum)); ln = C(0x8a5426)
    part(c, rr(-120, -34, 120, 4, 18), C(0xf5cf8e), C(0xdba75c), ln, 6, (0, 8))
    c.drawPath(path(("M", -128, -40), *[("Q", -128 + 32 * k + 16, -22 if k % 2 else -58, -128 + 32 * (k + 1), -40) for k in range(8)], ("L", 118, -52), ("L", -118, -52)), pen(C(0x3f8a3a), 12))
    c.drawPath(path(("M", -128, -40), *[("Q", -128 + 32 * k + 16, -22 if k % 2 else -58, -128 + 32 * (k + 1), -40) for k in range(8)], ("L", 118, -52), ("L", -118, -52)), fill(C(0x8be36b)))
    for k in (-62, 0, 62):
        part(c, rr(k - 32, -66, k + 32, -48, 8), C(0xff5f5f), C(0xd93a48), ln, 4)
    part(c, path(("M", -114, -66), ("L", 114, -66), ("L", 134, -44), ("L", -96, -52)), C(0xffd83d), C(0xf0b01e), ln, 5)
    part(c, path(("M", -122, -72), ("C", -126, -146, 126, -146, 122, -72)), C(0xf5cf8e), C(0xdba75c), ln, 6, (6, 10))
    for a, b in ((-60, -108), (-16, -118), (32, -112), (72, -98)):
        c.drawPath(ov(a, b, 8, 4.5, 20), fill(C(0xfff6dc)))
    c.restore()


def ordek(c, x, y, s=1.0, rot=0, face=1):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * face, s); ln = C(0x8a5a12)
    part(c, path(("M", -70, -44), ("Q", -40, -30, -10, -44), ("C", 30, -52, 70, -30, 60, 0), ("Q", 0, 26, -50, 2), ("Q", -78, -14, -70, -44)), C(0xffe04a), C(0xf5b81e), ln, 6, (6, 8))
    part(c, ov(34, -68, 34, 32), C(0xffe04a), C(0xf5b81e), ln, 6, (5, 6)); part(c, ov(72, -62, 20, 9), C(0xff8a2a), C(0xe0641a), ln, 5); c.drawCircle(44, -76, 6.5, fill(C(0x2b2140))); c.drawCircle(46, -78, 2.4, fill(C(0xffffff))); c.restore()


def su_yuzey(c, y, f, al=.62, col=0x7cc8ff):
    """ekranin altindan yukselen su"""
    p = [("M", -60, H + 60), ("L", -60, y)]
    for k in range(18):
        p.append(("Q", -60 + 120 * k + 60, y + (16 if k % 2 else -16) * math.sin(f * .12 + 1), -60 + 120 * (k + 1), y))
    c.drawPath(path(*p, ("L", 2100, H + 60)), fill(C(col), al)); c.drawPath(path(*p, close=False), pen(C(0xffffff, 210), 8))


def cayir(c, cm, f, y=800, yol=True, gok=(0x6fcbff, 0xd9f4ff), gunes=True):
    """gunesli cayir; gokte baska beyaz bulut yok (Drizzle karismasin)"""
    sky(c, *gok)
    if gunes: sun(c, 1600, 170, 84, t=f)
    hills(c, 100 + cm * .12, 720, 200, 420, 0xa6e3df, 0x8fd6c4); hills(c, 700 + cm * .3, 800, 170, 330, 0x8fdf8c, 0x6cc873, 1)
    for k, x in strip(cm, .3, 270):
        tree(c, x, hy(x, 700 + cm * .3, 800, 170, 330, 1) + 24, .8 + .35 * rnd(k, 5), 0x5fc96b, 0x3faa5a, kind=0 if rnd(k, 4) < .6 else 1, fruit=0xff5a5f if rnd(k, 6) < .5 else None)
    grass(c, cm, y, 0x8fe07a, 0x4fb85f)
    if yol: path_road(c, y + 78, cam=cm)


def kosu(g):
    return dict(T.run(g / 11.0, 82, 84, 40), lean=16, hn=(104 + 16 * math.sin(g * .57), -34 + 14 * math.cos(g * .57)), hf=(92, -44 + 14 * math.sin(g * .57)), tail=.7 + .5 * math.sin(g * .57), look=(1, 0), dans=False)
def pkosu(g):
    return dict(T.run(g / 7.0, 40, 44, 50), lean=12, wind=1, hn=(0, 50 + 20 * math.sin(g * .6)), hf=(0, -10), look=(1, 0), dans=False)
def mkosu(g):
    return dict(T.run(g / 9.0, 52, 56, 40), lean=12, hn=(30 + 26 * math.sin(g * .7), -30), hf=(30 - 26 * math.sin(g * .7), -36), look=(1, 0), dans=False)
def yuru(g, k=1.0, w="T"):
    return dict(T.run(g / (18 if w == "T" else 12), 44 * k, 30 * k, 18), dans=False)
def zipla(f, per=16, h=70): return h * abs(math.sin(f / per * math.pi))
def sars_(f, L, k=12): return sum(k * math.exp(-(f - a) / 4) for a in L if f >= a)
def yas_(f, L):
    y = [f - a for a in L if f >= a]; return min(y) if y else 99
def yag_fx(n, v=.5, a=0): return [(k, "yagmur", v) for k in range(a, n, 22)]


def simit(c, q, x, y, s=1.0, face=1, e="huzur", **kw):
    """Blip can simidinde keyif yapar"""
    g = 4 * math.sin(q.g * .12); c.save(); c.translate(x, y + g); c.rotate(-10 * face + 2 * math.sin(q.g * .1)); ln = C(0x8a2a4a)
    c.drawPath(ov(0, 14, 190 * s, 26 * s), fill(C(0x9adcff), .8)); r = ov(0, -20 * s, 128 * s, 42 * s); c.drawPath(r, pen(ln, 62 * s)); c.drawPath(r, pen(C(0xff6f91), 48 * s))
    A(c, q, "B", 0, 4, 1.05 * s, e, golge=False, dans=False, hn=(-34, -52), hf=(34, -52), **kw); snorkel(c, 0, 4, 1.05 * s, face)
    f = path(("M", -128 * s, -20 * s), ("C", -128 * s, 36 * s, 128 * s, 36 * s, 128 * s, -20 * s), close=False); c.drawPath(f, pen(ln, 62 * s)); c.drawPath(f, pen(C(0xff6f91), 48 * s))
    for k in (-.78, -.28, .28, .78): c.save(); c.translate(128 * s * k, (22 - 26 * k * k) * s); c.rotate(-30 * k); c.drawLine(0, -22 * s, 0, 22 * s, pen(C(0xffffff), 26 * s)); c.restore()
    c.restore()


def yuksek_masa(c, x0, x1, y, alt=1010):
    ln = C(0x3a5a9c); n = 9; w = (x1 - x0 + 40) / n
    for lx in (x0 + 50, x1 - 50): c.drawLine(lx, y + 60, lx, alt, pen(C(0x7a4a22), 38)); c.drawLine(lx, y + 60, lx, alt, pen(C(0xb97a3c), 24))
    p = path(("M", x0, y), ("L", x1, y), ("L", x1 + 20, y + 74), *[("Q", x1 + 20 - (k + .5) * w, y + 122, x1 + 20 - (k + 1) * w, y + 74) for k in range(n)])
    c.drawPath(p, pen(ln, 14)); c.drawPath(p, fill(C(0xffffff))); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for x in range(int(x0) - 60, int(x1) + 80, 76): c.drawRect(R_(x, y, x + 38, y + 300), fill(C(0x8fc8ff), .55))
    c.drawRect(R_(x0 - 60, y + 30, x1 + 60, y + 66), fill(C(0x8fc8ff), .55)); c.restore()


def yastik(c, x, y, s=1.0, rot=0, col=0xffffff, sh=0xdfe3f5):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -92, -48), ("Q", 0, -66, 92, -48), ("Q", 104, 0, 92, 48), ("Q", 0, 66, -92, 48), ("Q", -104, 0, -92, -48)), C(col), C(sh), C(0x6a5a9c), 6, (8, 8)); c.restore()


def tuyler(c, f, n=36, k0=0):
    for k in range(n):
        x = W * rnd(k + k0, 1) + 60 * math.sin(f * .07 + k); y = -100 + (f * (3 + 4 * rnd(k, 2)) + 1100 * rnd(k, 3)) % 1250
        c.save(); c.translate(x, y); c.rotate(40 * math.sin(f * .1 + k)); q = path(("M", -26, 0), ("Q", 0, -16, 28, 0), ("Q", 0, 12, -26, 0)); c.drawPath(q, pen(C(0x9a94c8), 5)); c.drawPath(q, fill(C(0xffffff))); c.restore()


def yelpaze(c, x, y, s=1.0, rot=0):
    """dev yaprak; sap (x, y)'de"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x24613a)
    c.drawLine(0, 20, 0, -120, pen(ln, 24)); c.drawLine(0, 20, 0, -120, pen(C(0x8fcf5a), 12))
    part(c, path(("M", 0, -90), ("C", -190, -130, -210, -330, 0, -470), ("C", 210, -330, 190, -130, 0, -90)), C(0x7fdc5a), C(0x55b844), ln, 8, (16, 10))
    c.drawLine(0, -100, 0, -430, pen(C(0x3f9a4c), 8)); [c.drawLine(0, -150 - 62 * k, sx * (104 - 12 * abs(k - 1.5)), -205 - 62 * k, pen(C(0x3f9a4c), 6)) for k in range(4) for sx in (-1, 1)]; c.restore()


def semsiye(c, x, y, s=1.0, ac=0.0, ters=0.0, rot=0, su_=0.0, f=0, bas=0.0, dugme=True, parla=0, dy=-330):
    """(x, y): sapin alti. ac 0 kapali 1 acik; ters 1: kase gibi ters donmus; su_: icindeki su"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x5a3f7a); H_ = -640
    c.drawPath(path(("M", 0, H_), ("L", 0, -20), ("Q", 0, 46, -44, 46), ("Q", -82, 46, -80, 6), close=False), pen(ln, 36)); c.drawPath(path(("M", 0, H_), ("L", 0, -20), ("Q", 0, 46, -44, 46), ("Q", -82, 46, -80, 6), close=False), pen(C(0xffc93c), 20))
    R = lerp(60, 430, ac); K = lerp(-290, 230, ac) if ters < .5 else -250; cols = (0xff6f91, 0xffc93c, 0x59c1ff, 0x8be36b, 0xb58bff, 0xff9d3c); n = 6
    tip = H_ - 10 if ters < .5 else H_ + 40; kn = tip + (K if ters < .5 else K)
    if ac < .05: kn = tip + 330
    if ters >= .5 and su_ > 0: c.drawPath(ov(0, kn + 30 * (1 - su_), R * (.96 - .1 * (1 - su_)), 46), fill(C(0x6fc6ff)))
    for k in range(n):
        a, b = -R + 2 * R * k / n, -R + 2 * R * (k + 1) / n; m = (a + b) / 2; ky = 26 if ac > .05 else 8
        if ters < .5: q = path(("M", 0, tip), ("Q", a * (.95 if ac > .05 else 1.2), tip + 20 if ac > .05 else tip + 90, a, kn), ("Q", m, kn - ky, b, kn), ("Q", b * (.95 if ac > .05 else 1.2), tip + 20 if ac > .05 else tip + 90, 0, tip))
        else: q = path(("M", 0, tip), ("Q", a * .95, tip - 20, a, kn), ("Q", m, kn + 22 + 10 * (1 - abs(m) / R), b, kn), ("Q", b * .95, tip - 20, 0, tip))
        part(c, q, C(cols[k]), C(cols[k], 215), ln, 7, (6, 6))
    if ters < .5: part(c, ov(0, tip - 12, 11, 20), C(0xffc93c), C(0xe8a91e), ln, 5)
    if dugme: abone(c, 0, dy, .95, bas, parla)
    c.restore()


def sulama(c, x, y, s=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x2b4a78)
    c.drawPath(path(("M", -60, -110), ("C", -160, -130, -160, -10, -62, -24), close=False), pen(ln, 26)); c.drawPath(path(("M", -60, -110), ("C", -160, -130, -160, -10, -62, -24), close=False), pen(C(0x59c1ff), 12))
    part(c, path(("M", 60, -50), ("L", 172, -146), ("L", 190, -126), ("L", 66, -10)), C(0x59c1ff), C(0x2f9fe0), ln, 6); c.save(); c.translate(186, -140); c.rotate(50); part(c, rr(-34, -20, 34, 8, 8), C(0xffc93c), C(0xe8a91e), ln, 6); c.restore()
    part(c, path(("M", -66, -130), ("L", 66, -130), ("L", 74, 0), ("L", -74, 0)), C(0x59c1ff), C(0x2f9fe0), ln, 7, (14, 0)); c.drawPath(ov(-10, -64, 26, 26), fill(C(0xffffff), .85)); c.restore()


GZ = dict(T=((82, -334, 40), (22, -334, 44)), P=((44, -124, 24), (6, -124, 28)), M=((96, -258, 24), (56, -258, 28)), B=((36, -116, 27), (-36, -116, 27)))
def gozluk(c, w, x, y, s, face=1, col=0xff5f8f):
    c.save(); c.translate(x, y); c.scale(s * face, s); (a, b, r), (a2, b2, r2) = GZ[w]; ln = C(0x3a2450); c.drawLine(a2, b2, a, b, pen(ln, 16))
    for u, v, z in ((a, b, r), (a2, b2, r2)): q = rr(u - z, v - z * .8, u + z, v + z * .8, z * .5); c.drawPath(q, pen(ln, 13)); c.drawPath(q, fill(C(0x3a3f6a))); c.drawPath(q, pen(C(col), 6)); c.drawLine(u - z * .4, v - z * .4, u - z * .05, v + z * .2, pen(C(0xffffff, 190), 7))
    c.restore()


def top_(c, x, y, r, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); m = ov(0, 0, r, r); c.drawPath(m, pen(C(0x3a3560), 13)); c.save(); c.clipPath(m, skia.ClipOp.kIntersect, True)
    for k in range(6):
        a0, a1 = k * math.pi / 3, (k + 1) * math.pi / 3; c.drawPath(path(("M", 0, 0), ("L", 2 * r * math.cos(a0), 2 * r * math.sin(a0)), ("L", 2 * r * math.cos(a1), 2 * r * math.sin(a1))), fill(C((0xff5f6e, 0xffffff, 0x59c1ff, 0xffffff, 0xffc93c, 0xffffff)[k])))
    c.restore(); c.drawCircle(0, 0, r * .16, fill(C(0xffffff))); c.restore()


def sicak(c, f, k=1.0):
    """sicak dalgasi: sari ortu + titresen cizgiler"""
    for j in range(9):
        x = -40 + 250 * j; p = [("M", x, 1000)] + [("Q", x + (26 if i % 2 else -26) * math.sin(f * .1 + j), 1000 - 62 * i - 31, x, 1000 - 62 * (i + 1)) for i in range(4)]; c.drawPath(path(*p, close=False), pen(C(0xffffff, 70 * k), 12))


def ter(c, x, y, s, f, n=4):
    for k in range(n): u = (f / 30 + k / n) % 1; dml(c, x + (rnd(k, 3) - .5) * 190 * s, y - 60 * s + 230 * s * u * u, 10 * s, a=cl((1 - u) * 4))


SICAK = (0xffc46a, 0xfff0c0)


def file_(c, x, y, s=1.0, rot=0, f=0):
    """kelebek agi: sap (x, y)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x7a4a22); sw = 10 * math.sin(f * .4)
    c.drawLine(0, 0, 0, -250, pen(ln, 24)); c.drawLine(0, 0, 0, -250, pen(C(0xd99a5a), 12)); q = path(("M", -92, -330), ("C", -110 + sw, -170, 60 + sw, -90, 92, -330)); c.drawPath(q, fill(C(0xffffff), .45))
    c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True); [c.drawLine(k * 26 - 200, -400, k * 26 + 60, -60, pen(C(0xffffff, 230), 5)) or c.drawLine(k * 26 + 60, -400, k * 26 - 200, -60, pen(C(0xffffff, 230), 5)) for k in range(-6, 14)]; c.restore()
    c.drawPath(q, pen(C(0xc9c4e8), 6)); m = ov(0, -330, 94, 30); c.drawPath(m, pen(ln, 22)); c.drawPath(m, pen(C(0xff6f91), 11)); c.restore()


def cali(c, x, y, s=1.0, sal=0.0):
    c.save(); c.translate(x, y); c.rotate(sal); c.scale(s, s); ln = C(0x24613a)
    b = union(ov(0, -40, 190, 60), *[ov(a, b_, r, r) for a, b_, r in ((-150, -70, 72), (-70, -130, 88), (40, -140, 94), (140, -84, 80))]); part(c, b, C(0x6fd06a), C(0x4aae55), ln, 8, (14, 14))
    for a, b_ in ((-120, -80), (-30, -150), (60, -90), (120, -120), (-60, -50), (20, -40)): c.drawCircle(a, b_, 10, fill(C(0xff6f91)))
    c.restore()


def kutuk(c, x, y, s=1.0, on=False):
    """ici bos kutuk; on=True: on yuz (oyuncularin onune)"""
    c.save(); c.translate(x, y); c.scale(s, s); ln = C(0x5a3a22)
    if not on: part(c, ov(-330, -130, 60, 130), C(0x96603a), C(0x7d4e2e), ln, 9)
    else:
        part(c, path(("M", -330, -260), ("L", 330, -260), ("C", 420, -250, 420, -10, 330, 0), ("L", -330, 0), ("C", -262, -20, -262, -240, -330, -260)), C(0xb97a4a), C(0x96603a), ln, 9, (0, 26))
        for yy, a, b_ in ((-210, -200, 40), (-150, -60, 240), (-90, -220, 60), (-46, 20, 260)): c.drawLine(a, yy, b_, yy, pen(C(0x8a5632), 9))
        part(c, ov(330, -130, 72, 130), C(0xe8c08a), C(0xd0a46c), ln, 9); part(c, ov(334, -130, 50, 100), C(0x3a2416), C(0x2a180e), ln, 6); c.drawPath(ov(60, -262, 120, 16), fill(C(0x7fd66c)))
    c.restore()


def dondurma(c, x, y, s=1.0, eri=0.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x8a4a2a); part(c, path(("M", -34, -90), ("L", 34, -90), ("L", 0, 10)), C(0xf5c47a), C(0xdba050), ln, 6, (8, 0)); z = 1 - .85 * eri
    part(c, union(ov(0, -100, 48, 30 * z + 8), *([ov(0, -132, 40 * z, 40 * z)] if z > .3 else [])), C(0xffa3cc), C(0xf080b0), ln, 6, (6, 7))
    for k, xx in enumerate((-30, -4, 26)): h = 90 * cl(eri * 1.6 - .2 * k); c.drawLine(xx, -88, xx, -88 + h, pen(C(0xffa3cc), 15)) if h > 4 else None
    c.restore()


def saman(c, x, y, s=1.0, sq=0.0):
    c.save(); c.translate(x, y); c.scale(s * (1 + .4 * sq), s * (1 - sq)); ln = C(0x9a6a12); part(c, path(("M", -230, 0), ("C", -250, -170, -120, -350, 0, -356), ("C", 130, -350, 250, -170, 230, 0)), C(0xffd95a), C(0xeab33a), ln, 8, (18, 14))
    for k in range(34): a = -200 + 400 * rnd(k, 61); b = -330 * rnd(k, 62) * (1 - (a / 235) ** 2) - 12; r = -1.57 + 1.6 * (rnd(k, 63) - .5); c.drawLine(a, b, a + 50 * math.cos(r), b + 50 * math.sin(r) + 20, pen(C(0xd99a24), 6))
    for k in range(9): a = -210 + 52 * k; c.drawLine(a, -330 * (1 - (a / 250) ** 2) + 10, a + 22 * math.sin(k * 2), -330 * (1 - (a / 250) ** 2) - 36, pen(C(0xeab33a), 9))
    c.restore()


def dal(c, x, y, rot, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawLine(0, 20, 0, -150, pen(C(0x5a3a22), 26)); c.drawLine(0, 20, 0, -150, pen(C(0xa8703f), 13)); part(c, union(*[ov(a, b, r, r) for a, b, r in ((-52, -170, 56), (48, -176, 58), (0, -232, 64), (0, -150, 50))]), C(0x5fc96b), C(0x3faa5a), C(0x24613a), 7, (10, 10)); [c.drawCircle(a, b, 11, fill(C(0xff5a5f))) for a, b in ((-40, -170), (34, -210), (10, -140))]; c.restore()


def papatya(c, x, y, s=1.0, k=1.0, f=0):
    if k <= .02: return
    sw = 5 * math.sin(f * .1 + x); c.save(); c.translate(x, y); c.scale(s * k, s * k); c.drawPath(path(("M", 0, 0), ("Q", 6, -40, sw, -78), close=False), pen(C(0x3f9a4c), 9)); part(c, path(("M", 2, -16), ("Q", 30, -44, 50, -28), ("Q", 34, -6, 2, -10)), C(0x7fdc5a), C(0x55b844), C(0x2f7a3a), 4)
    for j in range(9): c.save(); c.translate(sw, -84); c.rotate(40 * j); q = ov(0, -25, 9, 17); c.drawPath(q, pen(C(0xb9b0d8), 6)); c.restore()
    for j in range(9): c.save(); c.translate(sw, -84); c.rotate(40 * j); c.drawPath(ov(0, -25, 9, 17), fill(C(0xffffff))); c.restore()
    c.drawCircle(sw, -84, 14, fill(C(0xffc93c))); c.restore()


def gokkusagi(c, x, y, r, k=1.0, w=40, al=.9):
    for j, col in enumerate((0xff5f6e, 0xff9d3c, 0xffd83d, 0x6fdc6a, 0x59b8ff, 0xa884ff)):
        q = r - j * w; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - q, y - q, x + q, y + q), 180, 180 * k); n = pen(C(col, 255 * al), w + 2); n.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(p, n)


def dev_cicek(c, x, y, h, acik=1.0, f=0, s=1.0):
    """dev aycicegi: sap h boyunda"""
    sw = 14 * math.sin(f * .05) * h / 700; p = path(("M", x, y), ("Q", x - 30, y - h * .5, x + sw, y - h), close=False); c.drawPath(p, pen(C(0x2f7a3a), 40 * s)); c.drawPath(p, pen(C(0x55b844), 24 * s))
    for k, sx in ((.3, 1), (.48, -1), (.66, 1)):
        z = s * cl(h / 260); a, b = x - 14, y - h * k; part(c, path(("M", a, b), ("Q", a + sx * 60 * z, b - 110 * z, a + sx * 190 * z, b - 60 * z), ("Q", a + sx * 130 * z, b + 40 * z, a, b)), C(0x7fdc5a), C(0x55b844), C(0x2f7a3a), 6, (6, 10))
    if acik > .02: cicek_bas(c, x + sw, y - h, 2.3 * s * acik, f)
    else: c.save(); c.translate(x + sw, y - h); part(c, ov(0, 0, 40 * s, 54 * s), C(0xffd83d), C(0xf0a81e), C(0x2f7a3a), 6, (5, 5)); c.restore()


def kovuk(c, x, y, s=1.0):
    """tepedeki yasli agac, govdesinde kovuk (merkez x, y - 230 s)"""
    c.save(); c.translate(x, y); c.scale(s, s); ln = C(0x5a3a22)
    for a, b, r in ((-250, -560, 150), (250, -570, 160), (0, -690, 190), (-120, -640, 150), (130, -650, 150)): c.drawCircle(a, b, r + 9, fill(C(0x24613a)))
    for a, b, r in ((-250, -560, 150), (250, -570, 160), (0, -690, 190), (-120, -640, 150), (130, -650, 150)): c.drawCircle(a, b, r, fill(C(0x3faa5a))); 
    for a, b, r in ((-250, -560, 150), (250, -570, 160), (0, -690, 190), (-120, -640, 150), (130, -650, 150)): c.drawCircle(a - 16, b - 18, r * .88, fill(C(0x5fc96b)))
    part(c, path(("M", -230, 20), ("C", -130, -40, -150, -260, -190, -500), ("L", 190, -500), ("C", 150, -260, 130, -40, 240, 20)), C(0xb97a4a), C(0x96603a), ln, 9, (26, 0)); part(c, ov(0, -230, 104, 124), C(0x3a2416), C(0x2a180e), ln, 12); c.drawPath(ov(0, -230, 116, 136), pen(C(0xd99a5a), 10)); c.restore()


def ani(c, k=1.0):
    """geri donus cercevesi: krem kenar"""
    m = path(("M", -10, -10), ("L", W + 10, -10), ("L", W + 10, H + 10), ("L", -10, H + 10)); q = skia.Op(m, rr(70, 56, W - 70, H - 56, 110), skia.PathOp.kDifference_PathOp); c.drawPath(q, fill(C(0xfff3d6), k)); c.drawPath(rr(70, 56, W - 70, H - 56, 110), pen(C(0xe8c98a, 255 * k), 10))


def tac(c, x, y, k, r=300, h=360, n=9, al=.85):
    """su taci: disa acilan yuvarlak uclu su parmaklari"""
    if k <= .02 or k >= .99: return
    a = math.sin(k * math.pi) ** .8; R = r * (.55 + .6 * k); w = 1.25 * R / n; L = [ov(x, y, R * 1.04, max(6, R * .15))]
    for j in range(n):
        u = 2 * (j + .5) / n - 1; hh = h * a * (1 - .35 * u * u) * (.72 + .4 * rnd(j, 91)); bx, tx = x + u * R * .92, x + u * R * (1.12 + .45 * k); ty = y - hh; w1 = w * .42; my = y - hh * .55; mx = bx + (tx - bx) * .35
        L += [path(("M", bx - w, y + 4), ("Q", mx - w * .5, my, tx - w1, ty), ("L", tx + w1, ty), ("Q", mx + w * .5, my, bx + w, y + 4)), ov(tx, ty, w1 * 1.45, w1 * 1.6)]
    q = union(*L); c.drawPath(q, pen(C(0x2f7fd0), 11)); c.drawPath(q, fill(C(0x8fd4ff), al))
    for j in range(n): u = 2 * (j + .5) / n - 1; hh = h * a * (1 - .35 * u * u) * (.72 + .4 * rnd(j, 91)); c.drawPath(ov(x + u * R * (1.08 + .4 * k) - w * .12, y - hh * .93, w * .14, w * .3, 14 * u), fill(C(0xffffff), .85))
    for j in range(n * 2): g = -math.pi * (.08 + .84 * rnd(j, 92)); d = (R * 1.2 + h * .8 * rnd(j, 93)) * (.4 + k); dml(c, x + d * math.cos(g), y + d * math.sin(g) * .95 + 420 * k * k, 18 * (1 - k) + 8, a=1 - k * k, rot=math.degrees(g) + 90)
