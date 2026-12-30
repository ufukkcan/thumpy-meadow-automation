"""Tam bolum: yeni mekanlar, esyalar, kurbaga Blip ve ortak oyuncu yardimcisi A()."""
import math
import numpy as np
import skia
import toon as T
from toon import C, fill, pen, ov, path, part, lerp, cl, ease, out, back, seg, wob, blend, EXP as E
from film import (W, H, FPS, rnd, grad, sky, sun, cloud, hills, hy, tree, strip, grass, path_road, fence, flags, balloon, cottage,
                  dust, speed, burst, rays, word, confetti, cam, ride, w_yol, w_tepe, w_momo, flowerbed, fg, BAHCE, TARLA, CAMAS, lerp2, sock, shorts, TF, Yazi)

P2 = math.pi * 2
E = {**E, "duz": dict(smile=.35, op=0, low=0, lid=0), "gul": dict(smile=1, op=.7, low=.3, browh=10), "merak": dict(smile=.15, op=0, big=1.08, browh=14, brow=-6),
     "kurnaz": dict(smile=.7, op=0, lid=.3, brow=8, browh=2)}
R_ = lambda x0, y0, x1, y1: skia.Rect.MakeLTRB(x0, y0, x1, y1)
k_ = lambda f, a, b: ease(seg(f, a, b))
MOR = C(0x6b5a7a)


def rr(x0, y0, x1, y1, r):
    p = skia.Path()
    p.addRoundRect(R_(x0, y0, x1, y1), r, r)
    return p


# ------------------------------------------------ zaman baglami + oyuncu
ENV = {}                                                    # kim -> genel kare basina konusma agiz acikligi
NOTA = None                                                 # genel kare basina sarki agiz acikligi


class Q:
    """f: cekim karesi, n: cekim boyu, g: genel kare, b: sarki vurusu (kita ici; -4..0 giris), v: kita bilgisi"""
    def __init__(s, f, n, g, b=None, soyle=""):
        s.f, s.n, s.g, s.b, s.soyle = f, n, g, b, soyle
        s.vur = g / 10.0 if b is None else b                # her zaman ilerleyen vurus

    def ses(s, w):
        return float(ENV[w][s.g]) if w in ENV and s.g < len(ENV[w]) else 0.0

    def konusan(s):
        return [w for w in ENV if s.ses(w) > .04]


def A(c, q, w, x, y, s=1.0, e="mutlu", h=0, golge=True, dans=True, **kw):
    """Oyuncu: konusma/sarki agzi, goz kirpma, nefes, sarkida sekme otomatik. h: yerden yukseklik."""
    g, sd = q.g, ord(w)
    p = dict(E[e]) if isinstance(e, str) else dict(e)
    kap = p.get("lid", 0) > .6
    o = q.ses(w)
    if q.b is not None and w in q.soyle and q.b >= 0:
        o = max(o, float(NOTA[g]))
    if o > .04:
        p.update(op=max(.14, .92 * o), teeth=0, smile=max(p.get("smile", .5), -.2))
    elif q.konusan() and w not in q.konusan():
        p["op"] = p.get("op", 0) * .35
    elif q.soyle and w in q.soyle and q.b is not None:
        p["op"] = 0
    if not kap and p.get("big", 1) < 1.2 and (g + sd * 13) % (61 + sd % 19) < 3:
        p["lid"] = .98
    sq = kw.pop("sq", 0) + .012 * math.sin(g * .17 + sd)
    if dans and q.b is not None:
        sq += .035 * math.cos(q.b * P2)
        h = h + 12 * s * abs(math.sin(q.b * math.pi))
        kw["hrot"] = kw.get("hrot", 0) + 4 * math.sin(q.b * math.pi)
    p.update(kw)
    p["sq"] = sq
    if golge:
        T.shadow(c, x, y, {"T": 170, "P": 62, "M": 105, "B": 92, "D": 20}[w] * s, h)
    if w in "PMBD":
        p.setdefault("t", g)
    if w == "T":
        p.setdefault("tail", .45 * math.sin(g * .22))
    {"T": T.thumpy, "P": T.pip, "M": T.momo, "B": blip, "D": dot}[w](c, **{**p, "x": x, "y": y - h, "s": s})


def dot(c, **kw):
    """minik ates bocegi. parla 0..1 kuyruk isigi"""
    p = {**T.D, "smile": .7, **kw}
    T.begin(c, p)
    t, z = p.get("t", 0), p.get("parla", 0)
    ln = C(0x5a3f7a)
    if z > .02:
        for r, a in ((190, .10), (130, .16), (84, .26)):
            c.drawCircle(-26, -34, r * (.7 + .3 * z), fill(C(0xfff08a), a * z))
    for k in (-1, 1):                                       # kanatlar
        c.save(); c.translate(-10, -74); c.rotate(-58 + k * 20 + (24 * math.sin(t * 2.4 + k) if p.get("uc") else 5 * math.sin(t * .3)))
        q = ov(0, -40, 19, 42); c.drawPath(q, pen(ln, 7)); c.drawPath(q, fill(C(0xdff2ff))); c.restore()
    k = (int(0x9a + (0xff - 0x9a) * z) << 16) | (int(0x92 + (0xec - 0x92) * z) << 8) | int(0xa8 - (0xa8 - 0x5a) * z)
    part(c, ov(-26, -34, 34, 28, 24), C(k), C(k, 215), ln, 6, (6, 6))
    c.drawLine(-40, -56, -48, -18, pen(ln, 4)); c.drawLine(-22, -61, -26, -8, pen(ln, 4))
    for x in (6, 22):
        c.drawLine(x, -20, x + 3, -2, pen(ln, 6))
    part(c, ov(16, -40, 24, 24), C(0xff9d6a), C(0xe87a48), ln, 6, (5, 5))
    c.save(); c.rotate(p["hrot"], 24, -80)
    for k, a in ((14, -14), (38, 12)):                      # antenler
        c.drawPath(path(("M", k, -112), ("Q", k + a * .3, -140, k + a, -148 + 3 * math.sin(t * .3 + k)), close=False), pen(ln, 5)); c.drawCircle(k + a, -150 + 3 * math.sin(t * .3 + k), 7, fill(ln))
    part(c, ov(26, -82, 42, 38), C(0xffb487), C(0xf0935f), ln, 6, (6, 6))
    c.drawPath(ov(2, -66, 9, 6), fill(C(0xff6f7e), .8))
    T.mouth(c, 20, -62, 52, -63, p, ln, 4)
    T.eye(c, 46, -88, 14, 18, p, C(0xffb487), ln, 1, 4); T.eye(c, 16, -88, 17, 21, p, C(0xffb487), ln, -1, 4)
    T.brow(c, 47, -112, 9, p, ln, 1, 5); T.brow(c, 14, -115, 11, p, ln, -1, 5)
    c.restore(); c.restore()


def J(w, ad, f=0, k=1.0):
    """hazir jestler"""
    sn = math.sin(f * .45)
    t = {
        "T": dict(kalk=((-62, -100 + 8 * sn), (44, -126 - 8 * sn)), salla=((0, 0), (52 + 20 * sn, -132)), goster=((26, -16), (62, -44)), tut=((72, -26), (58, -46)),
                  dans=((-40 + 30 * sn, -60 - 40 * sn), (40 - 10 * sn, -70 + 50 * sn)), bel=((-10, 4), (0, 0)), asagi=((8, 14), (0, 10))),
        "P": dict(kalk=((0, 140 + 12 * sn), (0, 62)), salla=((0, 110 + 34 * sn), (0, 10)), goster=((0, 40), (0, 26)), tut=((0, 70), (0, 14)),
                  dans=((0, 80 + 50 * sn), (0, 30 - 40 * sn)), bel=((0, 0), (0, 0)), asagi=((0, -8), (0, -10))),
        "M": dict(kalk=((-14, -92 + 8 * sn), (22, -122 - 8 * sn)), salla=((0, 0), (34 + 16 * sn, -126)), goster=((26, -20), (52, -54)), tut=((46, -26), (34, -24)),
                  dans=((10 + 20 * sn, -40 - 40 * sn), (20, -60 + 50 * sn)), bel=((0, 0), (0, 0)), asagi=((4, 6), (0, 6))),
        "B": dict(kalk=((-22, -62), (22, -62 - 6 * sn)), salla=((0, 0), (34 + 12 * sn, -66)), goster=((0, 0), (46, -30)), tut=((16, -14), (-6, -14)),
                  dans=((-20, -30 - 30 * sn), (20, -30 + 30 * sn)), bel=((0, 0), (0, 0)), asagi=((0, 0), (0, 0)))}[w][ad]
    return dict(hn=tuple(v * k for v in t[0]) if w != "P" else (0, t[0][1] * k), hf=tuple(v * k for v in t[1]) if w != "P" else (0, t[1][1] * k))


# ------------------------------------------------ BLIP (kurbaga)
GL, GB, GS = C(0x2f6b3a), C(0x9be04f), C(0x6fb93a)


def fiyonk(c, x, y, s, col=0xffc93c, sh=0xe8a91e, ln=0x7a4a12):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in (-1, 1):
        part(c, path(("M", 0, 0), ("Q", k * 26, -30, k * 44, -18), ("Q", k * 48, 8, k * 40, 20), ("Q", k * 20, 18, 0, 0)), C(col), C(sh), C(ln), 5, (3, 5))
    part(c, ov(0, 0, 11, 11), C(col), C(sh), C(ln), 5, (3, 3))
    c.restore()


def cicek(c, x, y, s, col=0xff6f91):
    c.drawPath(path(("M", x, y), ("Q", x + 4 * s, y - 24 * s, x, y - 46 * s), close=False), pen(C(0x3f9a4c), 6 * s))
    for q in range(6):
        a = q / 6 * P2
        c.drawCircle(x + 13 * s * math.cos(a), y - 54 * s + 13 * s * math.sin(a), 9 * s, fill(C(col)))
    c.drawCircle(x, y - 54 * s, 8 * s, fill(C(0xffe27a)))


def blip(c, **kw):
    p = {**T.D, "smile": .8, **kw}
    T.begin(c, p)
    hx, hy_ = p["hip"]
    u = p.get("uzun", 0)                                   # ziplarken arka bacaklar uzar
    for s in (-1, 1):
        if u > .1:
            T.limb(c, (hx + s * 44, -34 + hy_), (hx + s * (60 + 20 * u), 30 * u), 34, 34, s, 22, GS, GL, 5)
        else:
            part(c, ov(hx + s * 62, -30 + hy_ * .5, 32, 28, s * 18), GS, C(0x5aa030), GL, 5, (4, 4))
        fy = 30 * u
        part(c, path(("M", hx + s * 46, fy), ("Q", hx + s * 56, fy - 20, hx + s * 84, fy - 14), ("Q", hx + s * 108, fy - 10, hx + s * 106, fy)), GB, GS, GL, 5, (0, 5))
    body = T.union(ov(hx, -58 + hy_, 78, 52), ov(hx - 36, -114 + hy_, 28, 29), ov(hx + 36, -114 + hy_, 28, 29))
    part(c, body, GB, GS, GL, 6, (8, 9))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    c.drawPath(ov(hx, -18 + hy_, 50, 28), fill(C(0xe9f8b8)))
    c.restore()
    for s in (-1, 1):
        T.eye(c, hx + s * 36, -116 + hy_, 21, 22, p, GB, GL, 1, 5)
        c.drawPath(ov(hx + s * 60, -64 + hy_, 12, 8), fill(C(0xff9db0), .7))
    m = dict(p); m["op"] = p["op"] * .62
    T.mouth(c, hx - 40, -76 + hy_, hx + 40, -76 + hy_, m, GL, 5)
    if p.get("dil"):
        dx, dy = p["dil"]
        q = path(("M", hx, -66 + hy_), ("Q", hx + dx * .5, -66 + hy_ + dy * .5 - 18, hx + dx, -66 + hy_ + dy), close=False)
        c.drawPath(q, pen(C(0xa83a58), 30)); c.drawPath(q, pen(C(0xff8196), 18))
        part(c, ov(hx + dx, -66 + hy_ + dy, 20, 17), C(0xff8196), C(0xe8607c), C(0xa83a58), 5, (3, 4))
    for s, k in ((-1, "hn"), (1, "hf")):
        a = (hx + s * 34, -40 + hy_)
        b = (a[0] + s * 8 + p[k][0], a[1] + 32 + p[k][1])
        T.limb(c, a, b, 26, 24, -s, 13, GB, GL, 5)
        part(c, ov(*b, 12, 11), GB, GS, GL, 5, (2, 3))
        if k == "hf" and p.get("cicek"):
            cicek(c, b[0], b[1] + 8, .9)
    if p.get("bas") == "takke":
        a = path(("M", hx - 58, -132 + hy_), ("Q", hx, -168 + hy_, hx + 58, -132 + hy_), ("Q", hx + 40, -200 + hy_, hx - 30, -222 + hy_), ("Q", hx - 90, -226 + hy_, hx - 116, -176 + hy_), ("Q", hx - 80, -196 + hy_, hx - 58, -132 + hy_))
        part(c, a, C(0xff7f9f), C(0xe05a80), GL, 5, (6, 6))
        c.drawPath(path(("M", hx - 62, -130 + hy_), ("Q", hx, -166 + hy_, hx + 62, -130 + hy_), close=False), pen(GL, 27)); c.drawPath(path(("M", hx - 62, -130 + hy_), ("Q", hx, -166 + hy_, hx + 62, -130 + hy_), close=False), pen(C(0xffffff), 16))
        part(c, ov(hx - 116, -166 + hy_, 17, 17), C(0xffffff), C(0xdfe3f5), GL, 5, (3, 3))
    if p.get("bas") == "suzgec":
        a = path(("M", hx - 84, -128 + hy_), ("C", hx - 80, -214 + hy_, hx + 80, -214 + hy_, hx + 84, -128 + hy_))
        part(c, a, C(0xc9d3ea), C(0x9aa8c8), C(0x4a5478), 6, (10, 8))
        for i in range(-2, 3):
            for j in range(2 if abs(i) == 2 else 3):
                c.drawCircle(hx + i * 25 + 6 * (j % 2), -146 - 19 * j + hy_, 4.6, fill(C(0x4a5478)))
        c.drawLine(hx - 98, -128 + hy_, hx + 98, -128 + hy_, pen(C(0x4a5478), 20)); c.drawLine(hx - 98, -128 + hy_, hx + 98, -128 + hy_, pen(C(0xdfe6f5), 9))
    if p.get("fiyonk"):
        fiyonk(c, hx, -146 + hy_, .85)
    c.restore()


# ------------------------------------------------ esyalar
def abone(c, x, y, s=1.0, bas=0.0, parla=0):
    """kirmizi SUBSCRIBE dugmesi (cerceveli, 3B kenarli)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x6d0d24)
    part(c, rr(-182, -30, 182, 62, 40), C(0xa8142c), C(0x860c22), ln, 8)
    d = 30 * bas
    c.save(); c.translate(0, d - 14)
    if parla:
        c.drawPath(rr(-196, -62, 196, 50, 52), fill(C(0xfff3a8), .5 * parla))
    part(c, rr(-182, -48, 182, 36, 40), C(0xff2d3f), C(0xd8182e), ln, 8, (0, 10))
    c.drawPath(rr(-150, -38, 60, -26, 6), fill(C(0xffffff), .55))
    f = Yazi(TF, 48)
    t = "SUBSCRIBE"
    f.ciz(c, t, -f.measureText(t) / 2, 13, fill(C(0xffffff)))
    c.restore(); c.restore()


def kase(c, x, y, s=1.0, col=0x59c1ff, sh=0x2f9fe0, hamur=0xffe3a8, don=0.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ln = C(0x2b4a78)
    c.drawPath(ov(0, -120, 132, 30), pen(ln, 12)); c.drawPath(ov(0, -120, 132, 30), fill(C(sh)))
    c.drawPath(ov(0, -114, 116, 22), fill(C(hamur)))
    c.drawPath(path(("M", -70, -114), ("Q", -10 + 40 * math.sin(don), -130, 60, -112), close=False), pen(C(0xffffff, 150), 7))
    b = path(("M", -132, -120), ("C", -126, -20, -80, 0, -50, 0), ("L", 50, 0), ("C", 80, 0, 126, -20, 132, -120), ("Q", 0, -66, -132, -120))
    part(c, b, C(col), C(sh), ln, 6, (14, 6))
    for k in range(-2, 3):
        c.drawCircle(k * 44, -52 + abs(k) * 6, 10, fill(C(0xffffff), .85))
    c.restore()


def kasik(c, x, y, rot, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawLine(0, 0, 0, -210, pen(C(0x7a4a22), 26)); c.drawLine(0, 0, 0, -210, pen(C(0xd99a5a), 14))
    part(c, ov(0, 14, 28, 38), C(0xd99a5a), C(0xb97a3c), C(0x7a4a22), 6, (5, 5))
    c.restore()


def seker(c, x, y, rot=0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -44, 0), ("L", -36, -112), ("L", 36, -112), ("L", 44, 0)), C(0xffffff), C(0xd8e4f5), C(0x55507a), 6, (10, 4))
    part(c, path(("M", -38, -110), ("Q", 0, -164, 38, -110)), C(0xff9d3c), C(0xe87a24), C(0x55507a), 6, (6, 4))
    for dx in (-14, 0, 14):
        c.drawCircle(dx, -124 - (6 if dx == 0 else 0), 4, fill(C(0x55507a)))
    c.drawPath(path(("M", 0, -34), ("C", -36, -56, -20, -84, 0, -66), ("C", 20, -84, 36, -56, 0, -34)), fill(C(0xff6f91)))
    c.restore()


def yumurta(c, x, y, s=1.0, rot=0, yuz=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", 0, -52), ("C", 34, -52, 44, 6, 40, 20), ("C", 34, 52, -34, 52, -40, 20), ("C", -44, 6, -34, -52, 0, -52)), C(0xfff6e6), C(0xeed7b8), C(0x7a5a3a), 6, (6, 6))
    c.restore()


def kirik(c, x, y, s=1.0, ak=1.0):
    """kirik yumurta sicramasi: beyaz + sari"""
    T.splat(c, x, y, 62 * s * ak, 7, 0xffffff, 0xc9b48a)
    part(c, ov(x, y - 6 * s, 26 * s, 20 * s), C(0xffc02e), C(0xf09a1a), C(0xb06a12), 5 * s, (4, 4))
    c.drawPath(ov(x - 8 * s, y - 12 * s, 7 * s, 5 * s), fill(C(0xffffff), .85))


def un(c, x, y, s=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -60, 0), ("L", -66, -130), ("Q", -30, -146, 0, -132), ("Q", 30, -146, 66, -130), ("L", 60, 0)), C(0xf7e3bd), C(0xe0c391), C(0x7a5a3a), 6, (12, 4))
    f = Yazi(TF, 34)
    f.ciz(c, "FLOUR", -f.measureText("FLOUR") / 2, -54, fill(C(0x7a5a3a)))
    c.restore()


def mikser(c, x, y, s=1.0, f=0, hiz=0.0, bas=0.0, parla=0, dugme=True):
    """(x, y): kasenin alt ortasi, masa ustu"""
    v = 9 * hiz * math.sin(f * 2.6)
    c.save(); c.translate(x + v, y); c.rotate(2.2 * hiz * math.sin(f * 1.9)); c.scale(s, s)
    ln, a, b = C(0x7d1f4a), C(0xff8fbf), C(0xe0689c)
    part(c, rr(-140, -26, 236, 6, 14), a, b, ln, 7, (0, 8))
    part(c, path(("M", 150, -20), ("L", 156, -290), ("L", 232, -290), ("L", 236, -20)), a, b, ln, 7, (14, 0))
    c.save(); c.rotate(math.sin(f * 1.7) * 60 * hiz, 0, -120)
    for k in (-26, 0, 26):
        c.drawPath(path(("M", 0, -270), ("Q", k * 2.2, -180, 0, -118), close=False), pen(C(0x8a92a8), 8))
    c.restore()
    kase(c, 0, -20, 1.0, don=f * .5 * (hiz + .2))
    part(c, rr(-110, -372, 244, -262, 54), a, b, ln, 7, (0, 14))
    c.drawPath(rr(-80, -356, 90, -340, 8), fill(C(0xffffff), .6))
    part(c, ov(-6, -266, 26, 14), C(0xc7cede), C(0x9aa4b8), ln, 5)
    if dugme:
        abone(c, 70, -410, .92, bas, parla)
    c.restore()


def kutu(c, x, y, s=1.0, rot=0.0, sq=0.0, kapak=0.0, goz=False, f=0, h=0, golge=True):
    """mor hediye kutusu; hava delikli. kapak 0..1 acilir"""
    if golge:
        T.shadow(c, x, y, 150 * s, h)
    c.save(); c.translate(x, y - h); c.rotate(rot, 0, -90 * s); c.scale(s * (1 + .5 * sq), s * (1 - sq))
    ln, a, b, r1, r2 = C(0x43276e), C(0x9a6bff), C(0x7a4fe0), C(0xffd83d), C(0xf0b01e)
    if kapak > .02:
        c.drawRect(R_(-124, -176, 124, -140), fill(C(0x2d1850)))
    part(c, rr(-128, -168, 128, 0, 14), a, b, ln, 7, (20, 6))
    c.drawRect(R_(-22, -166, 22, -2), fill(r1)); c.drawRect(R_(12, -166, 22, -2), fill(r2))
    for hx, hy_ in ((-88, -118), (-56, -96), (-92, -72), (60, -96), (92, -118), (88, -72)):
        c.drawPath(ov(hx, hy_, 11, 11), fill(C(0x2d1850)))
        if goz and hx in (60, 92) and hy_ != -72 and (f // 9) % 6 != 0:
            c.drawPath(ov(hx + 2, hy_, 6, 7), fill(C(0xffffff))); c.drawCircle(hx + 3, hy_, 3.4, fill(C(0x2b2140)))
    c.save(); c.translate(0, -160); c.rotate(-62 * kapak, -140, 0)
    c.translate(0, -30 * math.sin(kapak * math.pi))
    part(c, rr(-146, -44, 146, 6, 14), a, b, ln, 7, (0, 10))
    c.drawRect(R_(-22, -42, 22, 4), fill(r1))
    fiyonk(c, 0, -58, 1.5, 0xffd83d, 0xf0b01e, 0x7a4a12)
    c.restore(); c.restore()


def kahkaha(c, x, y, f, s=1.0):
    """'hi hi' cizgileri: kutu kikirdar"""
    for k in range(3):
        a = -.9 + .9 * k
        u = (f * .09 + k * .33) % 1
        c.save(); c.translate(x + 150 * s * math.sin(a) * (1 + .5 * u), y - 210 * s - 90 * s * u * math.cos(a)); c.rotate(math.degrees(a) * .6)
        fo = Yazi(TF, 50 * s)
        fo.ciz(c, "hee!", -50 * s, 0, pen(C(0x43276e), 12 * s)); fo.ciz(c, "hee!", -50 * s, 0, fill(C(0xffffff)))
        c.restore()


BAL = ((0xff6f91, 0xe0527a), (0xffc93c, 0xe8a91e), (0x59c1ff, 0x2f9fe0), (0x8be36b, 0x66c24a), (0xb58bff, 0x9468e0), (0xff9d3c, 0xe87a24))


def balon(c, x, y, s, k, rot=0):
    a, b = BAL[k % 6]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", 0, 58), ("L", -10, 74), ("L", 10, 74)), C(b), C(b), MOR, 4)
    part(c, ov(0, 0, 50, 60), C(a), C(b), MOR, 5, (10, 10))
    c.drawPath(ov(-18, -24, 9, 15, 25), fill(C(0xffffff), .8))
    c.restore()


def kume(c, x, y, n, f, s=1.0, bosluk=()):
    """n balonluk demet; ipler (x, y)'de toplanir. bosluk: patlamis balon indeksleri"""
    pts = []
    for k in range(n):
        a, r = k * 2.39996, math.sqrt(k + .4)
        pts.append((x + r * 50 * s * math.cos(a) + 6 * math.sin(f * .09 + k), y - (250 + 18 * n ** .5) * s + r * 44 * s * math.sin(a) + 6 * math.cos(f * .11 + k)))
    for k, (px, py) in enumerate(pts):
        if k not in bosluk:
            c.drawPath(path(("M", px, py + 60 * s), ("Q", (px + x) / 2 + 8 * math.sin(f * .1 + k), (py + y) / 2 + 40 * s, x, y), close=False), pen(MOR, 3))
    for k, (px, py) in sorted(enumerate(pts), key=lambda z: z[1][1]):
        if k not in bosluk:
            balon(c, px, py, .92 * s, k, 5 * math.sin(f * .08 + k))
    return pts


def pompa(c, x, y, s, bas):
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x3a3550)
    c.drawPath(path(("M", 34, -20), ("Q", 110, -10, 130, -60), close=False), pen(ln, 20)); c.drawPath(path(("M", 34, -20), ("Q", 110, -10, 130, -60), close=False), pen(C(0x59c1ff), 10))
    d = 70 * bas
    c.drawLine(0, -150, 0, -236 + d, pen(ln, 22)); c.drawLine(0, -150, 0, -236 + d, pen(C(0xc7cede), 10))
    c.drawLine(-44, -236 + d, 44, -236 + d, pen(ln, 32)); c.drawLine(-44, -236 + d, 44, -236 + d, pen(C(0xff9d3c), 19))
    part(c, rr(-34, -160, 34, 0, 12), C(0xff5f7e), C(0xd93a60), ln, 6, (8, 0))
    part(c, rr(-60, -14, 60, 6, 8), C(0x59c1ff), C(0x2f9fe0), ln, 6)
    c.restore()


def basparmak(c, x, y, s, rot=0):
    """dev yesil 'thumps up' eli"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -300, 30), ("L", -80, 0), ("L", -80, 170), ("L", -300, 230)), T.TB, T.TS, T.TL, 9, (0, 20))
    part(c, path(("M", -84, 20), ("C", -60, -40, -34, -60, -30, -170), ("C", -28, -226, 44, -226, 48, -160), ("C", 50, -110, 34, -70, 30, -40), ("L", 90, 0), ("L", 90, 190), ("Q", -40, 214, -90, 180)), T.TB, T.TS, T.TL, 9, (16, 12))
    for k in range(4):
        part(c, rr(-6 - (6 if k in (0, 3) else 0), -40 + 60 * k, 118 - 10 * (k == 3) - 4 * k, 20 + 60 * k, 30), T.TB, T.TS, T.TL, 8, (10, 8))
    c.drawPath(ov(4, -178, 14, 22, 12), fill(T.TH_, .9))
    c.restore()


def nilufer(c, x, y, s, bat=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(ov(0, 10, 330 * (1 + .1 * bat), 52), fill(C(0xffffff), .35))
    q = path(("M", 0, 0), ("L", 250, -34), ("C", 330, 40, 160, 62, 0, 60), ("C", -200, 60, -300, 30, -290, 0), ("C", -280, -40, -120, -56, 60, -52), ("L", 180, -46))
    part(c, q, C(0x5cc05a), C(0x3f9a4c), C(0x24613a), 7, (6, 10))
    for a in (-200, -90, 60, 150):
        c.drawLine(0, 2, a, -26 if abs(a) > 100 else 40, pen(C(0x3f9a4c), 5))
    c.restore()


def unlu(c, k):
    """bu katmanda cizilenler k oraninda beyazlar (un). kullanim: unlu(c,k); ...; c.restore()"""
    a, r, g, b = 1 - k, .45 * k, .9 * k, .18 * k
    p = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([a + r, g, b, 0, .02 * k, r, a + g, b, 0, .01 * k, r, g, a + b, 0, -.02 * k, 0, 0, 0, 1, 0]))
    c.saveLayer(None, p)


def isik(c, x, y, f, n=6, r=90, col=0xfff3a8):
    """parilti yildizciklari"""
    for k in range(n):
        u = (f * .05 + rnd(k, 1)) % 1
        a = k / n * P2 + f * .02
        px, py, z = x + r * (.6 + .7 * rnd(k, 2)) * math.cos(a), y + r * (.6 + .5 * rnd(k, 3)) * math.sin(a), 20 * math.sin(u * math.pi)
        c.drawPath(path(("M", px, py - z), ("Q", px, py, px + z, py), ("Q", px, py, px, py + z), ("Q", px, py, px - z, py), ("Q", px, py, px, py - z)), fill(C(col)))


def iris(c, r, x=960, y=560, col=0xff8fbf):
    m = path(("M", -10, -10), ("L", W + 10, -10), ("L", W + 10, H + 10), ("L", -10, H + 10))
    c.drawPath(skia.Op(m, ov(x, y, max(.1, r), max(.1, r)), skia.PathOp.kDifference_PathOp), fill(C(col)))


def soru(c, x, y, s, rot=0, t="?", col=0xffd83d):
    word(c, t, x, y, 200 * s, col, 0x43276e, rot, 30 * s)


# ------------------------------------------------ mekanlar
def pencere(c, x, y, w, h, f, disari=None, perde=.0, col=0xff8f9f, gece=False):
    ln = C(0x8a5a3a)
    r = rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 18)
    c.drawPath(r, pen(ln, 40))
    c.save(); c.clipPath(r, skia.ClipOp.kIntersect, True)
    c.drawRect(R_(x - w, y - h, x + w, y + h), grad(y - h / 2, y + h / 2, *((0x2b2a6e, 0x7a5fc0) if gece else (0x7ed0ff, 0xe3f8ff))))
    if not gece:
        cloud(c, x - w * .2 + (f * .4) % 200, y - h * .22, .5)
    c.drawPath(ov(x - w * .2, y + h * .62, w * .7, h * .42), fill(C(0x8fdf8c))); c.drawPath(ov(x + w * .4, y + h * .66, w * .6, h * .4), fill(C(0x6cc873)))
    if disari:
        disari()
    c.restore()
    c.drawPath(r, pen(C(0xffffff), 24))
    c.drawLine(x, y - h / 2, x, y + h / 2, pen(C(0xffffff), 14))
    c.drawRect(R_(x - w / 2 - 40, y + h / 2 + 8, x + w / 2 + 40, y + h / 2 + 34), fill(C(0xffffff))); c.drawRect(R_(x - w / 2 - 40, y + h / 2 + 26, x + w / 2 + 40, y + h / 2 + 34), fill(C(0xe0c9a8)))
    if perde is not None:
        for s in (-1, 1):
            x0 = x + s * (w / 2 + 46); x1 = lerp(x + s * (w / 2 - 26), x + s * 4, perde)
            q = path(("M", x0, y - h / 2 - 34), ("L", x1, y - h / 2 - 34), ("Q", x1 + s * 6, y, lerp(x0 - s * 20, x1, perde), y + h / 2 + 10), ("L", x0, y + h / 2 + 10))
            part(c, q, C(col), C(0xe0687c), C(0x8a3a50), 5, (8 * s, 0))
        c.drawLine(x - w / 2 - 70, y - h / 2 - 38, x + w / 2 + 70, y - h / 2 - 38, pen(C(0x8a5a3a), 18))


def m_mutfak(c, f, disari=None, perde=0.0, kapi=0.0, kapida=None, sars=0, gece=False):
    c.drawRect(R_(-900, -900, W + 900, 900), grad(0, 860, 0xfff0c4, 0xffdba6))
    for x in range(-900, W + 900, 130):
        c.drawRect(R_(x, -900, x + 65, 900), fill(C(0xfff7dc), .55))
    c.drawRect(R_(-900, 640, W + 900, 880), fill(C(0xbfe6f5)))
    for x in range(-900, W + 900, 80):
        c.drawLine(x, 640, x, 880, pen(C(0x9fd2e8), 5))
    c.drawLine(-900, 760, W + 900, 760, pen(C(0x9fd2e8), 5)); c.drawRect(R_(-900, 628, W + 900, 646), fill(C(0xffffff)))
    c.drawRect(R_(-900, 880, W + 900, H + 900), grad(880, 1080, 0xe8b07c, 0xc98a58))
    for k in range(-12, 26):
        c.drawLine(960 + (k * 160 - 960) * 1.0, 880, 960 + (k * 160 - 960) * 1.7, H + 200, pen(C(0xc98a58), 5))
    c.drawRect(R_(-900, 866, W + 900, 886), fill(C(0xffffff)))
    pencere(c, 420, 320, 380, 290, f, disari, perde, gece=gece)
    # raf
    c.drawRect(R_(880, 356, 1330, 380), fill(C(0xa8703f))); c.drawRect(R_(880, 372, 1330, 380), fill(C(0x8a5a30)))
    for k, (col, h_) in enumerate(((0xff8f9f, 96), (0x8be36b, 74), (0x59c1ff, 108), (0xffc93c, 84), (0xb58bff, 98))):
        x = 930 + k * 86 + sars * 8 * math.sin(f * 2.2 + k)
        part(c, rr(x - 32, 356 - h_, x + 32, 354, 12), C(col), C(col, 200), MOR, 5, (8, 0))
        c.drawRect(R_(x - 24, 356 - h_ - 18, x + 24, 356 - h_), fill(MOR)); c.drawPath(ov(x, 356 - h_ * .45, 18, 16), fill(C(0xffffff), .85))
    # saat
    part(c, ov(1100, 150, 66, 66), C(0xffffff), C(0xe3e8f5), C(0xd1487a), 9, (8, 8))
    for a, L in ((f * 1.2, 44), (f * .1 + 130, 28)):
        c.drawLine(1100, 150, 1100 + L * math.sin(math.radians(a)), 150 - L * math.cos(math.radians(a)), pen(MOR, 8))
    # kapi
    x0, x1, yt = 1470, 1760, 330
    c.drawRect(R_(x0 - 26, yt - 26, x1 + 26, 880), fill(C(0xffffff)))
    c.save(); c.clipRect(R_(x0, yt, x1, 880))
    c.drawRect(R_(x0, yt, x1, 880), grad(yt, 880, *((0x2b2a6e, 0x7a5fc0) if gece else (0x7ed0ff, 0xe3f8ff)))); c.drawPath(ov(1560, 900, 260, 130), fill(C(0x4a8f7a if gece else 0x8fdf8c)))
    if kapida:
        kapida()
    c.restore()
    w = (x1 - x0) * (1 - .82 * kapi)
    c.save(); c.translate(sars * 9 * math.sin(f * 2.7), 0)
    part(c, path(("M", x1, yt), ("L", x1 - w, yt - 0 - 26 * kapi * 0), ("L", x1 - w, 880), ("L", x1, 880)), C(0x57b6e8), C(0x3a93c9), C(0x2b5a86), 7, (0, 0))
    if kapi < .5:
        for yy in (yt + 50, yt + 290):
            c.drawPath(rr(x1 - w + 40 * (1 - kapi), yy, x1 - 40 * (1 - kapi), yy + 200, 14), pen(C(0x3a93c9), 10))
    c.drawCircle(x1 - w + 24, 620, 13, fill(C(0xffd83d)))
    c.restore()


def masa(c, x0=240, x1=1400, y=750):
    ln = C(0x3a5a9c)
    p = path(("M", x0, y), ("L", x1, y), ("L", x1 + 24, y + 200), *[("Q", x1 + 24 - (k + .5) * (x1 - x0 + 48) / 9, y + 256, x1 + 24 - (k + 1) * (x1 - x0 + 48) / 9, y + 200) for k in range(9)])
    for lx in (x0 + 60, x1 - 60):
        c.drawLine(lx, y + 180, lx, y + 330, pen(C(0x7a4a22), 38)); c.drawLine(lx, y + 180, lx, y + 330, pen(C(0xb97a3c), 24))
    c.drawPath(p, pen(ln, 14)); c.drawPath(p, fill(C(0xffffff)))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for x in range(int(x0) - 60, int(x1) + 80, 76):
        c.drawRect(R_(x, y, x + 38, y + 300), fill(C(0x8fc8ff), .55))
    for yy in range(int(y) + 26, int(y) + 300, 76):
        c.drawRect(R_(x0 - 60, yy, x1 + 60, yy + 38), fill(C(0x8fc8ff), .55))
    c.drawRect(R_(x0 - 60, y, x1 + 60, y + 22), fill(C(0xffffff)))
    c.restore()


def m_salon(c, f, gece=False):
    c.drawRect(R_(-900, -900, W + 900, 900), grad(0, 860, 0xe2d4ff, 0xffdcef))
    for i, x in enumerate(range(-900, W + 900, 120)):
        for j in range(-6, 8):
            c.drawCircle(x + 60 * (j % 2), j * 110 + 40, 9, fill(C(0xffffff), .55))
    c.drawRect(R_(-900, 850, W + 900, H + 900), grad(850, 1080, 0xe0a878, 0xbf8452))
    for k in range(12):
        c.drawLine(-900, 880 + k * k * 9, W + 900, 880 + k * k * 9, pen(C(0xbf8452), 5))
    c.drawRect(R_(-900, 832, W + 900, 856), fill(C(0xffffff)))
    pencere(c, 1420, 330, 360, 280, f, None, 0.0, 0x9fd0ff, gece)
    for x, y, k in ((300, 250, 0), (620, 200, 1), (900, 290, 2)):
        part(c, rr(x - 90, y - 76, x + 90, y + 76, 10), C(0xffd98a), C(0xe8b85a), C(0x8a5a3a), 6)
        c.drawRect(R_(x - 70, y - 56, x + 70, y + 56), fill(C((0xbfeaff, 0xffe3f1, 0xdff7c4)[k])))
        c.save(); c.clipRect(R_(x - 70, y - 56, x + 70, y + 56))
        if k == 0:
            T.pip(c, x=x, y=y + 58, s=.55, smile=1)
        elif k == 1:
            T.momo(c, x=x - 10, y=y + 90, s=.42, smile=1)
        else:
            T.thumpy(c, x=x - 26, y=y + 100, s=.36, smile=1)
        c.restore()
    ln = C(0x8a3a50)                                          # koltuk
    part(c, rr(110, 560, 700, 860, 60), C(0xff8f9f), C(0xe0687c), ln, 8, (0, 16)); part(c, rr(150, 690, 660, 850, 34), C(0xffb0bb), C(0xf08a98), ln, 7, (0, 12))
    part(c, rr(70, 650, 180, 890, 46), C(0xff8f9f), C(0xe0687c), ln, 8, (10, 8)); part(c, rr(630, 650, 740, 890, 46), C(0xff8f9f), C(0xe0687c), ln, 8, (10, 8))
    c.drawLine(1740, 870, 1740, 470, pen(C(0x8a5a3a), 14)); part(c, path(("M", 1660, 480), ("L", 1700, 350), ("L", 1780, 350), ("L", 1820, 480)), C(0xffe27a), C(0xf0c04a), C(0x8a5a3a), 6, (12, 0))
    part(c, ov(1740, 874, 60, 14), C(0x8a5a3a), C(0x6a4228), C(0x5a3a22), 5)
    c.drawPath(ov(980, 985, 640, 74), fill(C(0x8fd0ff))); c.drawPath(ov(980, 985, 540, 56), fill(C(0xffffff))); c.drawPath(ov(980, 985, 440, 40), fill(C(0xffb3d1)))


def guverte(x, bend=0.0):
    """kopru tahtasinin y'si"""
    u = cl((x + 200) / 2320)
    return 800 + (46 + bend) * math.sin(u * math.pi)


def m_kopru(c, f, bend=0.0, cm=0):
    sky(c, 0x7fd6ff, 0xe8faff); sun(c, 360, 170, 78, t=f)
    for k, x in strip(cm, .06, 560):
        cloud(c, x, 120 + 130 * rnd(k, 1), .8 + .5 * rnd(k, 2))
    hills(c, cm * .1, 640, 240, 430, 0xb9b5f5, 0x9c9ee8); hills(c, cm * .2, 760, 170, 320, 0x8fdf8c, 0x5fbf70, 1)
    for k, x in strip(cm, .2, 300):
        tree(c, x, hy(x, cm * .2, 760, 170, 320, 1) + 22, .8 + .3 * rnd(k, 5), 0x5fc96b, 0x3faa5a, kind=k % 2)
    c.drawRect(R_(-900, 890, W + 900, H + 900), grad(890, 1080, 0x59c5e8, 0x2c86c0))
    for k in range(26):
        x, y = -200 + 2400 * rnd(k, 1), 910 + 160 * rnd(k, 2)
        c.drawLine(x + 18 * math.sin(f * .12 + k), y, x + 60 + 60 * rnd(k, 3) + 18 * math.sin(f * .12 + k), y, pen(C(0xffffff, 150), 6))
    for x in (260, 960, 1660):
        c.drawLine(x, guverte(x, bend) + 20, x, 1200, pen(C(0x6a4228), 48)); c.drawLine(x, guverte(x, bend) + 20, x, 1200, pen(C(0xa8703f), 32))


def tahtalar(c, bend=0.0, on=False, cm=0):
    """on=False: tahta + arka korkuluk, on=True: on korkuluk (oyuncularin onunde, alcak)"""
    if on:
        return
    ln = C(0x6a4228)
    p = skia.Path(); p.moveTo(-300, guverte(-300, bend) - 150)
    for x in range(-300, W + 301, 40):
        p.lineTo(x, guverte(x, bend) - 150 + 24 * abs(math.sin((x + cm) / 230 * math.pi)))
    c.drawPath(p, pen(ln, 20)); c.drawPath(p, pen(C(0xe8c48a), 10))
    o = cm % 230
    for x in range(-460, W + 460, 230):
        yy = guverte(x - o, bend)
        c.drawLine(x - o, yy, x - o, yy - 170, pen(ln, 34)); c.drawLine(x - o, yy, x - o, yy - 170, pen(C(0xb97a3c), 20))
    o = cm % 78
    for x in range(-390, W + 390, 78):
        y0, y1 = guverte(x - o, bend), guverte(x - o + 72, bend)
        part(c, path(("M", x - o, y0), ("L", x - o + 72, y1), ("L", x - o + 72, y1 + 40), ("L", x - o, y0 + 40)), C((0xd99a5a, 0xc98a4a)[(x + int(cm)) // 78 % 2]), C(0xa8703f), ln, 5, (0, 12))


def m_gol(c, f, aks=0.0):
    """golet kenari: sol kiyi x<700, su sagda"""
    if aks:
        sky(c, 0xff9e7e, 0xffd08b, 0xfff0a8); sun(c, 1300, 420, 150, 0xfffbe0, False)
    else:
        sky(c, 0x8fcdf0, 0xe4f3fb); cloud(c, 1000 + f * .3, 170, 1.2); cloud(c, 1700 + f * .3, 260, .9); cloud(c, 200 + f * .3, 130, .9)
    hills(c, 300, 690, 170, 380, 0xa9c8e8, 0x93b8dd); hills(c, 800, 750, 110, 300, 0x8fd6a0, 0x68bd85, 1)
    for k, x in enumerate((760, 960, 1240, 1500, 1790)):
        tree(c, x, 728, .6 + .2 * rnd(k, 2), 0x5fc08b, 0x3f9f70, kind=k % 2)
    c.drawRect(R_(-900, 720, W + 900, H + 900), grad(720, 1080, 0x7fd8ea, 0x2f90bb))
    for k in range(30):
        x, y = 500 + 1600 * rnd(k, 1), 750 + 320 * rnd(k, 2)
        c.drawLine(x + 16 * math.sin(f * .1 + k), y, x + 40 + 70 * rnd(k, 3) + 16 * math.sin(f * .1 + k), y, pen(C(0xffffff, 130), 6))
    for x, y in ((1560, 800), (1790, 900), (1050, 780)):
        c.drawPath(ov(x, y + 3 * math.sin(f * .08 + x), 74, 14), fill(C(0x5cc05a)))
    p = path(("M", -900, 800), ("L", 420, 800), ("C", 640, 806, 700, 850, 690, 930), ("C", 680, 1010, 620, 1100, 600, 2000), ("L", -900, 2000))
    c.drawPath(p, pen(C(0xe8d08a), 46)); c.drawPath(p, grad(800, 1080, 0x8fdc62, 0x4fa84c))
    for k in range(5):                                        # sazlar
        x = 60 + k * 34
        c.drawPath(path(("M", x, 830), ("Q", x + 6, 700, x + 14 + 6 * math.sin(f * .07 + k), 620 + 26 * (k % 3)), close=False), pen(C(0x3f8f4a), 9))
        c.drawPath(ov(x + 14 + 6 * math.sin(f * .07 + k), 616 + 26 * (k % 3), 9, 28), fill(C(0x8a5a34)))


def yildiz(c, f, n=70, ymax=800):
    for k in range(n):
        x, y = -100 + (W + 200) * rnd(k, 1), -60 + ymax * rnd(k, 2)
        c.drawCircle(x, y, 2.5 + 3.5 * rnd(k, 3), fill(C(0xfff6d0), .45 + .5 * abs(math.sin(f * .06 + k))))


def ay(c, x, y, r):
    c.drawPath(ov(x, y, r * 1.5, r * 1.5), fill(C(0xfff6d0), .14)); c.drawPath(ov(x, y, r * 1.22, r * 1.22), fill(C(0xfff6d0), .2))
    c.drawPath(ov(x, y, r, r), fill(C(0xfff3c4)))
    for dx, dy, q in ((-.35, -.2, .2), (.3, .3, .26), (.2, -.45, .13), (-.3, .45, .12)):
        c.drawPath(ov(x + dx * r, y + dy * r, q * r, q * r), fill(C(0xf0dc9a)))


def m_gok(c, f, yuk=1.0, mx=1500, my=240, mr=130):
    """aksamustu/gece gogu. yuk: yukseklik (asagidaki bulutlar kayar)"""
    sky(c, 0x231f5c, 0x5a3f9c, 0xc86fb0, 0xffa98a)
    yildiz(c, f); ay(c, mx, my, mr)


def mini(c, x, y, s, f, el=True):
    """yukaridan bakista minicik cayir"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(ov(0, 40, 760, 190), fill(C(0x3f8f5a))); c.drawPath(ov(0, 10, 740, 180), fill(C(0x78cf6a))); c.drawPath(ov(-120, -10, 520, 110), fill(C(0x92df78)))
    c.drawPath(path(("M", -700, 60), ("Q", -300, -30, -60, 60), ("Q", 180, 140, 560, 30), close=False), pen(C(0xf4dfae), 30))
    c.drawPath(ov(430, -50, 170, 46), fill(C(0x59c5e8))); c.drawPath(ov(400, -58, 60, 10), fill(C(0xffffff), .6))
    for k, (tx, ty) in enumerate(((-560, -10), (-460, -60), (-330, 110), (180, -90), (90, 150), (600, 90), (-20, -120))):
        tree(c, tx, ty, .42, *((0x5fc96b, 0x3faa5a) if k % 2 else (0xff9ec4, 0xe87aa8)), kind=0 if k % 3 else 1)
    cottage(c, -190, 20, .42)
    if el:
        T.thumpy(c, x=20, y=70, s=.34, **{**E["mutlu"], "look": (.2, -1), **J("T", "kalk", f)})
        T.pip(c, x=140, y=78, s=.38, t=f, **{**E["mutlu"], "look": (0, -1), **J("P", "kalk", f)})
        blip(c, x=220, y=80, s=.32, look=(0, -1))
    c.restore()


def ampul(c, f, x0, y0, x1, y1, sag, n=13):
    pt = lambda u: (lerp(x0, x1, u), lerp(y0, y1, u) + sag * 4 * u * (1 - u))
    p = skia.Path(); p.moveTo(*pt(0))
    for k in range(1, 31):
        p.lineTo(*pt(k / 30))
    c.drawPath(p, pen(C(0x3a2f66), 6))
    for k in range(n):
        x, y = pt((k + .5) / n); col = (0xffd83d, 0xff8fbf, 0x7fe0ff, 0xa8f07a)[k % 4]; on = .55 + .45 * ((k + f // 10) % 2)
        c.drawCircle(x, y + 20, 38, fill(C(col), .22 * on)); c.drawLine(x, y, x, y + 10, pen(C(0x3a2f66), 9)); c.drawPath(ov(x, y + 22, 13, 17), fill(C(col), .5 + .5 * on)); c.drawCircle(x - 4, y + 16, 4, fill(C(0xffffff), on))


def m_aksam(c, f, k=0.0):
    """Momo'nun bahcesi gun batimi (k=0) -> alacakaranlik (k=1)"""
    if k:
        sky(c, 0x3f3590, 0xa85fb0, 0xffa98a); yildiz(c, f, 50, 420); ay(c, 1420, 170, 74)
    else:
        sky(c, 0xff9a86, 0xffc98a, 0xffecb8); sun(c, 1240, 560, 170, 0xfff0b8, False)
    for x, y, s in ((300, 200, 1.2), (900, 130, .9), (1600, 260, 1.1)):
        cloud(c, x + f * .4, y, s, *((0xffe1cf, .95, 0xffb79a) if not k else (0xc9a0e0, .8, 0xa880d0)))
    hills(c, 200, 760, 190, 420, 0xd99ac4, 0xc282b4); hills(c, 900, 830, 130, 330, 0xb5d88a, 0x93c274, 1)
    cottage(c, 330, 850, 1.25); tree(c, 1730, 850, 1.7, 0xff8fb0, 0xd9689a)
    fence(c, 0, 846, col=0xfff3e6, sh=0xe8c4c0); flags(c, 560, 420, 1700, 480, 60, f, 9)
    grass(c, 0, 846, *((0xb5dc6a, 0x6fb055) if not k else (0x8fcf7a, 0x55986a)))



def m_parti(c, f, yan=0.0, renk=0):
    sky(c, 0x27215f, 0x6a479f, 0xe07fa8); yildiz(c, f, 50, 460); ay(c, 1660, 170, 78)
    hills(c, 200, 760, 190, 420, 0x5d4f9c, 0x51458c); hills(c, 900, 830, 130, 330, 0x4a7f7c, 0x3d6f6c, 1)
    c.save(); c.translate(330, 850); c.rotate(yan, 190, 0)
    c.drawPath(ov(0, -118, 330, 240), fill(C(0xffe27a), .12))
    cottage(c, 0, 0, 1.25)
    for wx in (-122, 122):
        c.drawPath(ov(wx * 1.25, -118 * 1.25, 42, 42), fill(C(0xffe88a), .75))
    c.restore()
    tree(c, 1790, 850, 1.6, 0x8a5fb5, 0x6f489c, 0x5a3a5a)
    fence(c, 0, 846, col=0xd9cdf5, sh=0xa796d0)
    grass(c, 0, 846, 0x5fae78, 0x3a7f62, (0xff9fc4, 0xe8e0ff, 0xffe08a))
    ampul(c, f, -40, 190, 960, 150, 110); ampul(c, f, 960, 150, 1960, 210, 110)
    col = (0xff8fbf, 0xffd83d, 0x7fe0ff, 0xb5f07a)[renk % 4]
    c.drawPath(ov(960, 985, 620, 84), fill(C(col), .28)); c.drawPath(ov(960, 985, 430, 56), fill(C(col), .3))


def tatli_masa(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    masa(c, -230, 230, -190); T.wagon
    T.cake(c, 0, -190, .92, hole=True); T.splat(c, 0, -190 - 90, 84, 4, 0xffffff, 0xb9a7d6); T.cherry(c, 0, -300)
    c.restore()


def hiz_zemin(c, f, a, b, n=26):
    rays(c, 960, 560, a, b, f * .015, n)