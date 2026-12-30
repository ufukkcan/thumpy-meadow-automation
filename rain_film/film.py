"""The Runaway Cake - 35 sn deneme sahnesi. 24 kare/sn, vurus = 10 kare (144 BPM).
Kullanim: film.py izgara CIKTI.jpg [cekim ...]  |  film.py render KLASOR"""
import math
import random
import sys
import skia
import toon as T
from toon import C, fill, pen, ov, path, part, lerp, cl, ease, out, back, seg, wob, blend, EXP as E

W, H, FPS, VR = 1920, 1080, 24, 10
rnd = lambda k, s=0: random.Random(k * 7919 + s * 104729).random()
TF = None
import json
from pathlib import Path
_Y = {k: (w, path(*[tuple(q) for q in p if q[0] != "Z"], close=False)) for k, (w, p) in json.loads((Path(__file__).parent / "yazilar.json").read_text(encoding="utf-8")).items()}


class Yazi:
    """hazir yazi sekilleri (yazi tipi gerekmez)"""
    def __init__(s, _, z): s.z = z
    def measureText(s, x): return _Y[x][0] * s.z / 100

    def ciz(s, c, x, X, Y, p):
        q = skia.Path(_Y[x][1]); q.transform(skia.Matrix().setScale(s.z / 100, s.z / 100)); q.offset(X, Y); c.drawPath(q, p)


def grad(y0, y1, *cols):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [C(x) for x in cols]))


# ------------------------------------------------ mekanlar
def sky(c, *cols):
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, W + 900, H + 900), grad(0, 800, *cols))


def sun(c, x, y, r, col=0xfff2a8, rays=True, t=0):
    if rays:
        for k in range(12):
            a = k / 12 * T.P2 + t * .01
            p = path(("M", x + math.cos(a - .1) * r * 1.2, y + math.sin(a - .1) * r * 1.2), ("L", x + math.cos(a) * r * 1.62, y + math.sin(a) * r * 1.62),
                     ("L", x + math.cos(a + .1) * r * 1.2, y + math.sin(a + .1) * r * 1.2))
            c.drawPath(p, fill(C(col), .7))
    c.drawPath(ov(x, y, r * 1.35, r * 1.35), fill(C(col), .28))
    c.drawPath(ov(x, y, r, r), fill(C(col)))


def cloud(c, x, y, s, col=0xffffff, a=.95, sh=0xdcecff):
    for q, dy in ((sh, 10 * s), (col, 0)):
        for dx, ddy, r in ((-90, 14, 42), (-40, -10, 58), (30, -26, 70), (92, 4, 50), (0, 20, 60)):
            c.drawCircle(x + dx * s, y + ddy * s + dy, r * s, fill(C(q), a))


def hills(c, off, base, amp, wl, c1, c2, seed=0):
    p = skia.Path()
    p.moveTo(-900, H + 900)
    for x in range(-900, W + 901, 30):
        u = (x + off) / wl
        p.lineTo(x, base - amp * (.5 + .32 * math.sin(u + seed) + .18 * math.sin(u * 2.3 + seed * 2)))
    p.lineTo(W + 900, H + 900)
    p.close()
    c.drawPath(p, grad(base - amp, base + 260, c1, c2))


def hy(x, off, base, amp, wl, seed=0):
    u = (x + off) / wl
    return base - amp * (.5 + .32 * math.sin(u + seed) + .18 * math.sin(u * 2.3 + seed * 2))


def tree(c, x, y, s, a, b, tr=0x9a6a45, kind=0, sq=0.0, fruit=None):
    c.save()
    c.translate(x, y)
    c.scale(s * (1 + .5 * sq), s * (1 - sq))
    c.drawPath(path(("M", -14, 0), ("L", -9, -110), ("L", 9, -110), ("L", 14, 0)), fill(C(tr)))
    if kind == 0:
        for q, o in ((b, 0), (a, -14)):
            for dx, dy, r in ((-52, -130, 52), (50, -126, 54), (0, -176, 66), (0, -122, 56)):
                c.drawCircle(dx + o, dy + o, r, fill(C(q)))
        if fruit:
            for dx, dy in ((-50, -140), (10, -190), (44, -130), (-6, -120), (-24, -170)):
                c.drawCircle(dx, dy, 11, fill(C(fruit)))
    else:
        for q, o in ((b, 0), (a, -10)):
            c.drawPath(ov(o, -170 + o, 56, 104), fill(C(q)))
    c.restore()


def strip(cam, par, sp, m=500):
    """tekrarlayan oge konumlari: (indeks, ekran_x)"""
    o = cam * par
    k = int((o - m) // sp)
    while k * sp - o < W + m:
        yield k, k * sp - o + (rnd(k, 3) - .5) * sp * .5
        k += 1


def grass(c, cam, y, a, b, flowers=(0xff7fa8, 0xffffff, 0xffd23f), edge=True):
    c.drawRect(skia.Rect.MakeLTRB(-900, y, W + 900, H + 900), grad(y, y + 260, a, b))
    if edge:
        for k, x in strip(cam, 1, 46, 900):
            h = 16 + 16 * rnd(k, 1)
            c.drawPath(path(("M", x - 14, y + 4), ("Q", x - 6, y - h * .5, x - 9 + 14 * rnd(k, 2), y - h), ("Q", x + 8, y - h * .4, x + 14, y + 4)), fill(C(a)))
    for k, x in strip(cam, 1, 150, 900):
        yy = y + 50 + 170 * rnd(k, 5)
        if rnd(k, 6) < .55:
            col = flowers[int(rnd(k, 7) * len(flowers))]
            for j in range(5):
                q = j / 5 * T.P2
                c.drawCircle(x + 10 * math.cos(q), yy + 8 * math.sin(q), 8, fill(C(col)))
            c.drawCircle(x, yy, 6, fill(C(0xffc02e)))
        else:
            for j in (-1, 0, 1):
                c.drawLine(x + j * 5, yy, x + j * 12, yy - 20, pen(C(b), 5))


def path_road(c, y, col=0xf0d9a0, dk=0xdcbb78, cam=0):
    c.drawRect(skia.Rect.MakeLTRB(-900, y, W + 900, y + 92), fill(C(col)))
    c.drawRect(skia.Rect.MakeLTRB(-900, y + 78, W + 900, y + 92), fill(C(dk)))
    for k, x in strip(cam, 1, 170, 900):
        c.drawPath(ov(x, y + 20 + 44 * rnd(k, 8), 18 + 14 * rnd(k, 9), 7), fill(C(dk)))


def fence(c, cam, y, par=1.0, col=0xffffff, sh=0xcfd8ea, sq=0):
    for yy in (-78, -40):
        c.drawRect(skia.Rect.MakeLTRB(-900, y + yy, W + 900, y + yy + 16), fill(C(sh)))
    o = cam * par
    k = int((o - 900) // 92)
    while k * 92 - o < W + 900:
        x = k * 92 - o
        c.drawPath(path(("M", x - 16, y), ("L", x - 16, y - 92), ("L", x, y - 114), ("L", x + 16, y - 92), ("L", x + 16, y)), fill(C(col)))
        c.drawRect(skia.Rect.MakeLTRB(x + 7, y - 96, x + 16, y), fill(C(sh)))
        k += 1


def flags(c, x0, y0, x1, y1, sag, t=0, n=11):
    pt = lambda u: (lerp(x0, x1, u), lerp(y0, y1, u) + sag * 4 * u * (1 - u))
    p = skia.Path()
    p.moveTo(*pt(0))
    for k in range(1, 31):
        p.lineTo(*pt(k / 30))
    c.drawPath(p, pen(C(0x6b5a7a), 5))
    for k in range(n):
        x, y = pt((k + .5) / n)
        c.save()
        c.translate(x, y)
        c.rotate(6 * math.sin(t * .15 + k))
        part(c, path(("M", -34, 0), ("L", 34, 0), ("L", 0, 66)), C((0xff6f91, 0xffc93c, 0x59c1ff, 0x8be36b, 0xb58bff)[k % 5]),
             C((0xe0527a, 0xe8a91e, 0x2f9fe0, 0x66c24a, 0x9468e0)[k % 5]), C(0x6b5a7a), 4, (8, 0))
        c.restore()


def balloon(c, x, y, s, col, sh, t=0):
    c.drawPath(path(("M", x, y + 60 * s), ("Q", x + 14 * math.sin(t * .1), y + 130 * s, x, y + 220 * s), close=False), pen(C(0x6b5a7a), 4))
    part(c, ov(x, y, 50 * s, 60 * s), C(col), C(sh), C(0x6b5a7a), 5, (10, 10))
    c.drawPath(ov(x - 18 * s, y - 24 * s, 9 * s, 15 * s, 25), fill(C(0xffffff), .8))


def cottage(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ln = C(0x6a4b6e)
    part(c, path(("M", -190, 0), ("L", -190, -210), ("L", 190, -210), ("L", 190, 0)), C(0xfff1d8), C(0xf0d6b0), ln, 6, (26, 0))
    part(c, path(("M", 90, -400), ("L", 90, -260), ("L", 146, -260), ("L", 146, -400)), C(0xe98a78), C(0xc96a60), ln, 6)
    part(c, path(("M", -250, -190), ("Q", -120, -250, -60, -390), ("Q", 0, -420, 60, -390), ("Q", 120, -250, 250, -190)), C(0xff7f8f), C(0xdd5f78), ln, 6, (24, 8))
    part(c, path(("M", -46, 0), ("L", -46, -100), ("Q", 0, -170, 46, -100), ("L", 46, 0)), C(0x57b6e8), C(0x3a93c9), ln, 6)
    c.drawCircle(28, -56, 7, fill(C(0xffd83d)))
    for wx in (-122, 122):
        part(c, ov(wx, -118, 36, 36), C(0xbfeaff), C(0x97d2f2), ln, 6)
        c.drawLine(wx - 36, -118, wx + 36, -118, pen(ln, 5))
        c.drawLine(wx, -154, wx, -82, pen(ln, 5))
        for j in range(-2, 3):
            c.drawCircle(wx + j * 16, -72, 10, fill(C((0xff6f91, 0xffc93c, 0xffffff)[j % 3])))
    c.restore()


# ------------------------------------------------ efektler
def dust(c, x, y, age, s=1.0, seed=0, n=7, col=0xfff6dc):
    if not 0 <= age < 16:
        return
    u = age / 16
    for k in range(n):
        a = math.pi * (k + .5) / n
        d = (50 + 150 * out(u)) * s * (.7 + .6 * rnd(k, seed))
        r = 44 * s * (1 - u) * (.6 + .6 * rnd(k, seed + 1))
        c.drawCircle(x + math.cos(a) * d * 1.3, y - math.sin(a) * d * .45, r, fill(C(col), .9))


def speed(c, f, n=16, a=.55, col=0xffffff, ymin=80, ymax=900):
    for k in range(n):
        q = (f // 2) * 31 + k
        y, L = ymin + (ymax - ymin) * rnd(q, 1), 200 + 420 * rnd(q, 2)
        x = -200 + (W + 200) * rnd(q, 4)
        c.drawPath(path(("M", x, y), ("L", x + L, y - 4 - 5 * rnd(q, 3)), ("L", x + L, y + 4)), fill(C(col), a))


def burst(c, x, y, r1, r2, n, col, rot=0):
    p = skia.Path()
    for k in range(2 * n):
        a = k / (2 * n) * T.P2 + rot
        r = (r2 if k % 2 == 0 else r1) * (1 + .12 * rnd(k, 9))
        (p.moveTo if k == 0 else p.lineTo)(x + r * math.cos(a) * 1.25, y + r * math.sin(a))
    p.close()
    c.drawPath(p, fill(C(col)))


def rays(c, x, y, a, b, rot, n=14):
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, W + 900, H + 900), fill(C(a)))
    for k in range(n):
        q = k / n * T.P2 + rot
        c.drawPath(path(("M", x, y), ("L", x + 2600 * math.cos(q), y + 2600 * math.sin(q)),
                        ("L", x + 2600 * math.cos(q + math.pi / n), y + 2600 * math.sin(q + math.pi / n))), fill(C(b)))


def word(c, s, x, y, size, col, line=0x5a1f4a, rot=0, w=26):
    if size < 24:
        return
    w = min(w, size * .3)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    f = Yazi(TF, size)
    tw = f.measureText(s)
    f.ciz(c, s, -tw / 2 + 8, size * .36 + 10, pen(C(line), w))
    f.ciz(c, s, -tw / 2, size * .36, pen(C(line), w))
    f.ciz(c, s, -tw / 2, size * .36, fill(C(col)))
    c.restore()


def confetti(c, f, n=70):
    for k in range(n):
        x = W * rnd(k, 1) + 40 * math.sin(f * .1 + k)
        y = -80 - 500 * rnd(k, 2) + f * (13 + 9 * rnd(k, 3))
        c.save()
        c.translate(x, y)
        c.rotate(f * (6 + 10 * rnd(k, 4)))
        c.scale(1, abs(math.cos(f * .2 + k)) + .15)
        c.drawRect(skia.Rect.MakeLTRB(-13, -9, 13, 9), fill(C((0xff6f91, 0xffc93c, 0x59c1ff, 0x8be36b, 0xb58bff)[k % 5])))
        c.restore()


def cam(c, x, y, z=1.0, rot=0.0, sh=0.0, f=0):
    """(x, y) ekranin ortasina gelir"""
    c.translate(W / 2 + sh * math.sin(f * 2.9), H / 2 + sh * math.cos(f * 3.7))
    c.rotate(rot)
    c.scale(z, z)
    c.translate(-x, -y)


def rel(kwargs, **m):
    return {**kwargs, **m}


# ---- arac + pasta (+ icindeki Pip) tek parca
def ride(c, x, y, s, f, shear=0.0, hop=0.0, rot=0.0, roll=None, pipk=None, top=True, sq=0.0, handle=30):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    T.wagon(c, 0, 0, s, roll=f * 24 if roll is None else roll, hop=hop, handle=handle)
    yy = -(94 + hop) * s
    if pipk is None:
        T.cake(c, 0, yy, s, shear=shear, sq=sq, top=top)
    else:
        T.cake(c, 0, yy, s, shear=shear, sq=sq, hole=True)
        px = shear * 92 * s
        T.pip(c, legs=False, t=f, **{**pipk, "x": px + pipk.get("x", 0), "y": yy - 62 * s + pipk.get("y", 0), "s": s * 1.25})
        T.splat(c, px, yy - 98 * s, 92 * s, 4, 0xffffff, 0xb9a7d6)
        if top:
            T.cherry(c, px - 8 * s, yy - 292 * s + pipk.get("y", 0) - 26 * s, s)
    c.restore()


# ------------------------------------------------ mekan kurulumlari
def w_tepe(c, f, jig=None, cm=0):
    j = jig or (lambda x: 0)
    sky(c, 0x6fcbff, 0xd9f4ff)
    sun(c, 1600, 170 + j(1600) * .3, 84, t=f)
    for x, y, s in ((300, 190, 1.1), (980, 120, .8), (1420, 330, .7), (-250, 300, 1)):
        cloud(c, x + f * .5, y + j(x) * .5, s)
    hills(c, 100, 720, 200, 420, 0xa6e3df, 0x8fd6c4)
    hills(c, 700, 800, 170, 330, 0x8fdf8c, 0x6cc873, 1)
    for x, s, k in ((90, 1.0, 0), (330, .8, 1), (560, .9, 0), (1180, .8, 0), (1390, 1.0, 1), (1720, 1.1, 0), (1930, .9, 1)):
        y = hy(x, 700, 800, 170, 330, 1) + 26
        d = j(x)
        tree(c, x, y + d, s, 0x5fc96b, 0x3faa5a, kind=k, sq=cl(d / 260, -.25, .25), fruit=0xff5a5f if k == 0 else None)


def w_yol(c, cm, pal, f, extra=None):
    p = pal
    sky(c, *p["sky"])
    sun(c, 1500, 150, 76, p.get("sun", 0xfff2a8), t=f)
    for k, x in strip(cm, .06, 520):
        cloud(c, x, 90 + 170 * rnd(k, 1), .7 + .5 * rnd(k, 2), p.get("cl", 0xffffff), sh=p.get("cls", 0xdcecff))
    hills(c, cm * .15, 640, 220, 430, *p["h1"])
    hills(c, cm * .35, 760, 170, 320, *p["h2"], 1)
    for k, x in strip(cm, .35, 250):
        kd = 0 if rnd(k, 4) < .6 else 1
        tree(c, x, hy(x, cm * .35, 760, 170, 320, 1) + 22, .75 + .35 * rnd(k, 5), *p["t1"], kind=kd)
    if extra:
        extra()
    grass(c, cm, 800, *p["g"])
    path_road(c, 862, cam=cm, col=p.get("rd", 0xf4dfae), dk=p.get("rdd", 0xdfc083))


def fg(c, cm, col, y=1010, par=1.6):
    for k, x in strip(cm, par, 640):
        for j in range(-3, 4):
            c.drawPath(path(("M", x + j * 30 - 22, H + 260), ("Q", x + j * 34, y + 20, x + j * 52, y - 50 * rnd(k, 10 + j) - 20), ("Q", x + j * 38 + 16, y + 40, x + j * 30 + 22, H + 260)), fill(C(col)))


BAHCE = dict(sky=(0xffc7a8, 0xfff0cf), sun=0xffffff, h1=(0xffc4cf, 0xf7b3c4), h2=(0xc7e08a, 0xa6cf73), t1=(0xff9ec4, 0xe87aa8), g=(0x9bdc5f, 0x6fbf4a), cls=0xffe3d6)
TARLA = dict(sky=(0x55c4ff, 0xe3f8ff), h1=(0xffe48a, 0xf7cf5e), h2=(0xffd35a, 0xf0b53a), t1=(0x74cf7a, 0x4bb060), g=(0xbfe45a, 0x8cc63f))
CAMAS = dict(sky=(0x8fd8ff, 0xf2fbff), h1=(0xb9b5f5, 0xa3a5ea), h2=(0x9fe0b0, 0x78cb95), t1=(0x59c08a, 0x3a9f70), g=(0x86dd6e, 0x57b858))


# ------------------------------------------------ CEKIMLER
def s1(c, f, n):
    """Kirazi koyma: Pip, Thumpy'nin basinin ustunde"""
    z = lerp(1.0, 1.10, ease(f / 60))
    cam(c, 960, lerp(540, 510, ease(f / 60)), z)
    w_tepe(c, f)
    flags(c, 40, 60, 1880, 90, 90, f, 13)
    grass(c, 0, 850, 0x86dc62, 0x57b84f)
    balloon(c, 1690, 480 + 8 * math.sin(f * .1), 1.3, 0xffc93c, 0xe8a91e, f)
    balloon(c, 1800, 560 + 8 * math.sin(f * .1 + 1), 1.2, 0xff6f91, 0xe0527a, f)
    G, S = 960, 1.22
    fall, hit = 34, 41
    sq = wob(f, hit, .16, 9, 7)
    T.shadow(c, 1130, G, 250)
    T.wagon(c, 1130, G, S * 1.05)
    T.cake(c, 1130, G - 94 * S * 1.05, S * 1.05, sq=sq, top=f >= hit)
    cakeTop = G - 94 * S * 1.05 - 200 * S * 1.05
    # Thumpy
    tr = f > 52
    look = (1, -.5) if f < hit else ((.9, .2) if f < 54 else (-.15, .1))
    ex = blend(E["sakin"], E["mutlu"], ease(seg(f, hit, hit + 4)))
    if f > 54:
        ex = blend(E["mutlu"], E["cosku"], ease(seg(f, 54, 60)))
    vib = 5 * math.sin(f * 2.6) * seg(f, 56, 78)
    hd = dict(hrot=lerp(0, 6, ease(seg(f, 8, 22))) - 6 * ease(seg(f, 42, 48)), sq=wob(f, hit + 1, .05, 8, 6) + .04 * abs(math.sin(f * .62)) * seg(f, 56, 66))
    tx, ty = 610 + vib, G
    T.shadow(c, tx, G, 190)
    T.thumpy(c, x=tx, y=ty, s=S, **{**ex, **hd, "look": look, "tail": .4 * math.sin(f * .3) + .6 * seg(f, 54, 60), "big": 1,
                                   "hn": (lerp(0, 34, seg(f, 54, 60)), lerp(0, -14, seg(f, 54, 60))), "hf": (10, -20 * seg(f, 54, 60))})
    # Pip basin ustunde
    a = math.radians(hd["hrot"])
    st = ease(seg(f, 8, 24)) * (1 - ease(seg(f, 38, 44)))
    px, py = tx + (18 + 120 * a) * S, G - 392 * S * (1 - hd["sq"])
    pe = blend({**E["kararli"], "look": (1, .5)}, {**E["cosku"], "look": (-.1, .1)}, ease(seg(f, 42, 47)))
    jump = 60 * max(0, math.sin(seg(f, 46, 56) * math.pi)) + 34 * max(0, math.sin(seg(f, 58, 66) * math.pi))
    T.pip(c, x=px + 24 * st + (3 * math.sin(f * 2.2) * st), y=py - jump, s=S, t=f, **{**pe, "lean": 20 * st, "sq": -.10 * st + wob(f, 56, .1, 8, 6), "wind": .25 + .2 * math.sin(f * .3),
          "hf": (0, 26 + 20 * st + 60 * seg(f, 44, 48)), "hn": (0, 60 + 30 * st + 40 * seg(f, 44, 48))})
    hx, hyy = px + 24 * st + (80 + 16 * st) * S, py - (92 - 10 * st) * S
    if f < fall:
        T.cherry(c, hx, hyy, S)
    elif f < hit:
        u = seg(f, fall, hit)
        T.cherry(c, lerp(hx, 1130, u), lerp(hyy, cakeTop, u * u), S * 1.05)
    if hit <= f < hit + 12:
        u = (f - hit) / 12
        for k in range(8):
            q = k / 8 * T.P2
            r1, r2 = 60 + 90 * out(u), 60 + 90 * out(u) + 40 * (1 - u)
            c.drawLine(1130 + r1 * math.cos(q), cakeTop + r1 * math.sin(q), 1130 + r2 * math.cos(q), cakeTop + r2 * math.sin(q), pen(C(0xfff3a8), 10 * (1 - u) + 1))


def s2(c, f, n):
    """Heyecandan titriyor, comeliyor, firliyor"""
    rays(c, 960, 700, 0xffd34d, 0xffe27f, f * .012)
    cr = ease(seg(f, 0, 27))
    up = seg(f, 30, 39)
    vib = (4 + 12 * cr) * math.sin(f * 2.7) * (f < 30)
    y = 1010 - 1700 * up ** 1.4
    sq = .30 * cr if f < 28 else lerp(.30, -.32, ease(seg(f, 28, 31)))
    e = blend(E["mutlu"], E["cosku"], cr)
    h = 60 * cr
    if f < 31:
        T.shadow(c, 960, 1010, 300)
    T.thumpy(c, x=960 + vib, y=y, s=1.95, **{**e, "sq": sq, "hip": (0, h * .4), "look": (.15 + .1 * math.sin(f), -.1), "big": 1 + .16 * cr,
             "hn": lerp2((10, 0), (34, -14) if f < 30 else (-120, -150), ease(seg(f, 4, 20)) if f < 30 else 1),
             "hf": lerp2((0, 0), (20, -50) if f < 30 else (40, -150), ease(seg(f, 4, 20)) if f < 30 else 1), "tail": cr if f < 30 else -1.4})
    if f >= 30:
        dust(c, 960, 1000, f - 30, 2.2, 3, 9, 0xffffff)
        for k in range(7):
            x = 620 + k * 112
            L = 600 * (1 - seg(f, 34, 48))
            c.drawLine(x, 900 - 300 * seg(f, 30, 40), x, 900 - 300 * seg(f, 30, 40) - L, pen(C(0xffffff), 14))


def lerp2(a, b, k):
    return tuple(lerp(x, y, k) for x, y in zip(a, b))


def s3(c, f, n):
    """THUMP!"""
    hit = 5
    sh = 34 * math.exp(-max(0, f - hit) / 5) if f >= hit else 0
    cam(c, 960, 560, 1.04, 0, sh, f)
    sky(c, 0xff8a5c, 0xffd36b)
    if f >= hit:
        burst(c, 960, 700, 420 + 40 * (f - hit), 900 + 60 * (f - hit), 18, 0xfff0a0, .1)
        burst(c, 960, 700, 300 + 24 * (f - hit), 660 + 40 * (f - hit), 16, 0xffffff)
    c.drawRect(skia.Rect.MakeLTRB(-300, 880, W + 300, H + 300), grad(880, 1080, 0x86dc62, 0x4aa84c))
    y = 880 - 1000 * (1 - seg(f, 0, hit)) ** 1
    sq = 0 if f < hit else .22 * math.exp(-(f - hit) / 4) * math.cos((f - hit) * .9)
    for x, col, shd in ((1130, T.TS, C(0x319a63)), (690, T.TB, T.TS)):
        c.save()
        c.translate(x, y)
        c.scale(4.3 * (1 + sq), 4.3 * (1 - sq))
        T.limb(c, (-14, -190), (-6, -40), 80, 80, -1, 50, col, T.TL)
        T.bigfoot(c, -20, -34, 0, col, shd)
        c.restore()
    if f >= hit:
        d = f - hit
        for k in range(16):                                  # topraklar
            a = -math.pi * (.08 + .84 * k / 15)
            v = 40 + 34 * rnd(k, 2)
            c.drawCircle(960 + 560 * (math.cos(a)) + v * math.cos(a) * d, 880 + v * math.sin(a) * d + 2.6 * d * d, 12 + 14 * rnd(k, 3), fill(C((0x5cc05a, 0x9a6a45, 0xb9f08a)[k % 3])))
        dust(c, 360, 900, d, 2.2, 5, 7, 0xfff6dc)
        dust(c, 1560, 900, d, 2.2, 6, 7, 0xfff6dc)
        word(c, "THUMP!", 960, 250, 230 * back(seg(d, 0, 5), 2.6), 0xffffff, 0x8a1f4a, -5, 44)


def s4(c, f, n):
    """Butun cayir ziplar, tas kayar, araba yola cikar"""
    j = lambda x: -150 * math.exp(-max(0, f - 1 - x / 420) / 6) * abs(math.sin(max(0, f - 1 - x / 420) * .42)) if f > 1 + x / 420 else 0
    go = max(0, f - 26)
    cx = lerp(0, 160, ease(seg(f, 26, 50)))
    cam(c, 960 + cx, 540, 1, 0, 16 * math.exp(-f / 5), f)
    w_tepe(c, f, j)
    flags(c, -40, 60 + j(100) * .6, 1980, 40 + j(1900) * .6, 90, f * 3, 13)
    p = path(("M", -900, 860), ("L", 1100, 860), ("C", 1400, 860, 1700, 1000, 2700, 1480), ("L", 2700, 2000), ("L", -900, 2000))
    c.drawPath(p, grad(860, 1120, 0x86dc62, 0x4fb04c))
    for k in range(24):
        x = -40 + k * 50
        c.drawPath(path(("M", x - 12, 864), ("Q", x, 850, x + 4, 836 + j(x) * .3), ("Q", x + 8, 850, x + 14, 864)), fill(C(0x86dc62)))
    T.thumpy(c, x=330, y=870, s=.92, **{**E["cosku"], "sq": wob(f, 0, .16, 9, 7), "hn": (-120, -140) if f < 22 else (10, -10), "hf": (40, -130) if f < 22 else (10, -30),
             "tail": wob(f, 0, 1, 12, 14), "look": (.8 if f > 26 else 0, 0)})
    py = 870 - 420 * max(0, math.sin(seg(f, 0, 24) * math.pi)) if f < 24 else 870
    T.pip(c, x=570, y=py, s=.92, t=f, rot=-360 * seg(f, 2, 22), **{**(E["sok"] if f < 24 else E["sakin"]), "sq": wob(f, 24, .3, 9, 6), "wind": .8 * (f < 24),
          "hn": (0, 150 if f < 24 else 0), "hf": (0, 60 if f < 24 else 0), "look": (1, 0)})
    d = go * go * 1.05
    x = 940 + d
    ang = 0 if x < 1080 else cl((x - 1080) / 500) * 25
    y = 866 if x < 1080 else 866 + (x - 1080) ** 2 * .00052
    hop = max(0, -j(940)) * .8 if f < 26 else 0
    dust(c, x - 150, y, (f - 28) % 9 if f > 28 else -1, .7, 2)
    ride(c, x, y, .92, f, shear=wob(f, 4, .22, 13, 18) - .12 * seg(f, 26, 32), hop=hop, rot=ang, roll=d * .9, sq=wob(f, 3, .12, 9, 9))
    sx = 1078 + 20 * seg(f, 4, 26) ** 2 + max(0, f - 10) * 16      # takoz tas firlar
    sy = 852 - 300 * math.sin(seg(f, 4, 22) * math.pi) if f < 22 else 852 + 30 * (f - 22)
    if f < 24:
        part(c, ov(sx, sy, 30, 22, f * 20), C(0xb5b8cc), C(0x8f92ad), C(0x55587a), 5, (6, 6))


def s5(c, f, n):
    """Yakin yuz: gulumseme -> eyvah"""
    cam(c, 960, 540, 1 + .10 * back(seg(f, 17, 22)) + .001 * f, 0, 10 * math.exp(-max(0, f - 18) / 4) * (f >= 18), f)
    if f < 18:
        sky(c, 0x8fd8ff, 0xdaf5ff)
        cloud(c, 260, 260, 1.8)
        cloud(c, 1600, 180, 1.6)
    else:
        rays(c, 960, 560, 0xb48cf5, 0xc6a5fb, f * .01)
    lk = lerp(-.2, 1, ease(seg(f, 2, 14)))
    e = blend({**E["mutlu"]}, {**E["eyvah"], "teeth": 0, "smile": .3}, seg(f, 12, 16))
    pe = blend({**E["mutlu"]}, {**E["eyvah"], "teeth": 0, "smile": .1}, seg(f, 13, 17))
    if f >= 18:
        e = pe = E["sok"]
    if f >= 30:
        e, pe = {**E["eyvah"], "big": 1.15}, {**E["eyvah"], "teeth": 0, "op": .2, "smile": -.8}
    sq = .14 * seg(f, 14, 18) if f < 18 else lerp(.14, -.10, back(seg(f, 18, 22))) * (1 - seg(f, 26, 32))
    fl = -1.0 if f >= 30 else 0
    vib = 5 * math.sin(f * 2.9) * (f >= 30)
    T.thumpy(c, x=640 + vib, y=1560, s=3.0, **{**e, "sq": sq, "look": (lk if f < 30 else (-.7 if f < 35 else .9), .1), "hn": (0, 0) if f < 18 else (-70, -70), "hf": (20, -90 * (f >= 18)), "tail": 0})
    T.pip(c, x=1440 - vib, y=1070, s=3.0, t=f, face=1 if f < 30 else -1, **{**pe, "sq": sq, "look": (lk if f < 30 else .8, -.1 if f < 30 else -.5), "wind": .1, "hn": (0, 0 if f < 18 else 110), "hf": (0, 0 if f < 18 else 60)})


def s6(c, f, n):
    """Yokus asagi kovalamaca (cicekli bahce)"""
    v = 40
    cm = f * v
    cam(c, 960, 545, 1.17, 9)
    w_yol(c, cm, BAHCE, f)
    b = abs(math.sin(f * .55))
    hop = 26 * max(0, math.sin(f * .42)) ** 2
    pk = seg(f, 40, 74)
    T.shadow(c, 1330, 930, 230)
    ride(c, 1330 + 40 * math.sin(f * .09), 930, 1.0, f, shear=.10 * math.sin(f * .42) + .05, hop=hop, rot=2 * math.sin(f * .42), sq=.04 * math.sin(f * .84))
    R = T.run(f / 11.0, 82, 84, 40)
    T.shadow(c, 560, 938, 170)
    T.thumpy(c, x=560 + 50 * math.sin(f * .06), y=938, s=1.02, **{**R, **(E["bagir"] if (f // 20) % 2 == 0 else E["sok"]), "big": 1.1, "look": (1, 0), "lean": 16, "hrot": 4 * math.sin(f * 1.14),
             "hn": (104 + 16 * math.sin(f * .57), -34 + 14 * math.cos(f * .57)), "hf": (92, -44 + 14 * math.sin(f * .57)), "tail": .7 + .5 * math.sin(f * .57)})
    px = lerp(830, 830 + 1250, ease(pk) ** 1.6) - 70 * seg(f, 26, 40) * (1 - seg(f, 40, 46))
    R = T.run(f / (7 if f < 40 else 5), 40, 44, 50)
    T.shadow(c, px, 960, 60)
    T.pip(c, x=px, y=965, s=1.05, t=f, **{**R, **(E["bagir"] if f > 26 else E["kararli"]), "look": (1, 0), "lean": 12 + 14 * pk, "wind": 1, "hn": (0, 30 + 50 * pk), "hf": (0, -10)})
    if 40 <= f < 56:
        dust(c, 770, 960, f - 40, .9, 4)
    speed(c, f, 9, .5, ymin=-60, ymax=760)
    fg(c, cm, 0x4d9e4a)


def s7(c, f, n):
    """I can do it! -> SPLAT"""
    hit = 42
    z = lerp(2.0, 1.0, ease(seg(f, 15, 30)))
    fx = lerp(1330, 960, ease(seg(f, 15, 30)))
    cam(c, fx, lerp(800, 540, ease(seg(f, 15, 30))), z, 0, 22 * math.exp(-max(0, f - hit) / 4) * (f >= hit), f)
    w_yol(c, 900, TARLA, f)
    for k in range(9):                                       # aycicekleri
        x, y = 60 + k * 230, 812
        c.drawLine(x, y, x, y - 190 - 30 * rnd(k, 1), pen(C(0x5cae4a), 12))
        yy = y - 200 - 30 * rnd(k, 1)
        for q in range(12):
            a = q / 12 * T.P2
            c.drawPath(ov(x + 44 * math.cos(a), yy + 44 * math.sin(a), 22, 12, math.degrees(a)), fill(C(0xffc02e)))
        c.drawCircle(x, yy, 32, fill(C(0x8a5a34)))
    skid = 1330 + 160 * (1 - out(seg(f, 0, 9)))
    wx = lerp(-520, 1090, seg(f, 16, hit) ** 1.15) if f < hit else 1090 + (f - hit) * 58
    if f < hit:
        dust(c, skid - 60, 940, f, .8, 2)
        hero = back(seg(f, 9, 14))
        e = blend(E["kararli"], {**E["bagir"], "smile": .9}, hero) if f < 31 else E["sok"]
        if 26 <= f < 31:
            e = {**E["kararli"], "lid": 0, "pup": .8}
        sq = .16 * (1 - hero) if f < 31 else lerp(.12, -.18, back(seg(f, 31, 35)))
        T.shadow(c, skid, 938, 62)
        T.pip(c, x=skid, y=940, s=1.3, face=-1, t=f, **{**e, "sq": sq, "lean": -14 * (1 - seg(f, 0, 9)) - 8 * hero * (f < 31), "wind": .3 + .15 * math.sin(f * .5), "look": (1, -.1),
              "hn": (0, 40 + 90 * hero), "hf": (0, 60 * hero), "ff": (14, 0), "fn": (-10, 0)})
    if f < hit:
        T.shadow(c, wx, 940, 230)
        ride(c, wx, 938, 1.0, f, shear=.08 * math.sin(f * .5) - .05, hop=16 * max(0, math.sin(f * .5)))
        R = T.run(f / 11.0, 82, 84, 40)
        T.thumpy(c, x=wx - 720, y=942, s=1, **{**R, **E["bagir"], "look": (1, 0), "lean": 16, "hn": (104 + 14 * math.sin(f * .57), -34 + 12 * math.cos(f * .57)), "hf": (92 - 14 * math.sin(f * .57), -44), "tail": .7})
    else:
        d = f - hit
        R = T.run(f / 11.0, 82, 84, 40)
        T.thumpy(c, x=wx - 720, y=942, s=1, **{**R, **E["sok"], "look": (1, 0), "lean": 16, "hn": (104 + 14 * math.sin(f * .57), -34 + 12 * math.cos(f * .57)), "hf": (92 - 14 * math.sin(f * .57), -44), "tail": .7})
        ride(c, wx, 938, 1.0, f, pipk={**E["sok"], "face": 1, "wind": .6, "hn": (0, 130), "hf": (0, 60)}, top=False, shear=wob(f, hit, .3, 10, 10), sq=wob(f, hit, .2, 9, 8))
        if d < 7:
            burst(c, wx, 640, 200 + 30 * d, 420 + 60 * d, 12, 0xffffff)
            burst(c, wx, 640, 120 + 30 * d, 280 + 50 * d, 11, 0xffb3d1, .2)
        for k in range(14):
            a = -math.pi * (.05 + .9 * k / 13)
            v = 34 + 26 * rnd(k, 1)
            T.splat(c, 1120 + v * math.cos(a) * d, 640 + v * math.sin(a) * d + 1.7 * d * d, 18 + 20 * rnd(k, 2), k, (0xffb3d1, 0xffffff)[k % 2], 0xc45f8f)
        T.cherry(c, 1120 + 10 * d, 420 - 40 * d + 1.3 * d * d, 1.1)


def s8(c, f, n):
    """Pip pastada: sasirir, yalar, bayilir"""
    rays(c, 900, 600, 0x58c8f5, 0x7fd8fb, f * .02)
    speed(c, f, 14, .6)
    bob = 14 * math.sin(f * .55)
    e = {**E["eyvah"], "teeth": 0, "smile": -.3, "op": .0, "mess": 1}
    look = (-.2, .1)
    if f in (8, 9, 14, 15):
        e = {**e, "lid": .98}
    ch = f >= 18
    if 18 <= f < 28:
        look, e = (.2, -1), {**e, "big": 1.15, "op": .25}
    if f >= 28:
        k = back(seg(f, 28, 33))
        e, look = blend(e, {**E["cosku"], "op": .9 if (f // 6) % 2 else .6}, cl(k, 0, 1)), (.3, 0)
    fall = 1 - seg(f, 12, 18)
    # arkada kosan Thumpy
    R = T.run(f / 11.0, 82, 84, 40)
    T.thumpy(c, x=270 + 20 * math.sin(f * .1), y=900 + bob * .4, s=.95, **{**R, **E["bagir"], "look": (1, 0), "lean": 16, "hn": (104 + 14 * math.sin(f * .57), -34 + 12 * math.cos(f * .57)), "hf": (92 - 14 * math.sin(f * .57), -44), "tail": .7 + .5 * math.sin(f * .57)})
    s = 2.3
    y = 1180 + bob
    sh = .05 * math.sin(f * .55)
    T.cake(c, 1010, y, s, shear=sh, hole=True)
    sq = wob(f, 18, .2, 9, 7) + (wob(f, 28, -.18, 10, 9))
    up = 40 * ease(seg(f, 28, 34))
    T.pip(c, legs=False, x=1010, y=y - 140 - up, s=2.9, t=f, **{**e, "look": look, "sq": sq, "wind": .55 + .3 * seg(f, 28, 34), "lean": 5 * math.sin(f * .55),
          "hn": (0, lerp(20, 128 + 14 * math.sin(f * .9), seg(f, 28, 34))), "hf": (0, lerp(0, 56 + 14 * math.sin(f * .9), seg(f, 28, 34)))})
    T.splat(c, 1010, y - 215, 215, 4, 0xffffff, 0xb9a7d6)
    cy = y - 140 - up - (108 + 62) * 2.9 * (1 - sq) - 30
    T.cherry(c, 992, lerp(cy, -200, fall), 2.4)


def item(c, kind, x, y, f, k):
    ln = C(0x55507a)
    c.save()
    c.translate(x, y)
    c.rotate(7 * math.sin(f * .3 + k))
    if kind == "sock":
        sock(c, 0, 0, 1)
    elif kind == "shorts":
        shorts(c, 1)
    elif kind == "shirt":
        part(c, path(("M", -60, 0), ("L", 60, 0), ("L", 106, 54), ("L", 74, 82), ("L", 60, 64), ("L", 60, 170), ("L", -60, 170), ("L", -60, 64), ("L", -74, 82), ("L", -106, 54)),
             C(0xffc93c), C(0xe8a91e), ln, 5, (10, 0))
    else:
        part(c, path(("M", -130, 0), ("L", 130, 0), ("Q", 140 + 16 * math.sin(f * .3), 120, 124, 230), ("Q", 0, 250 + 10 * math.sin(f * .3), -124, 230)), C(0xffffff), C(0xdfe6fa), ln, 5, (14, 0))
        for i in range(8):
            c.drawCircle(-90 + (i % 4) * 60, 60 + (i // 4) * 90, 16, fill(C(0x8fd0ff)))
    c.restore()


def sock(c, x, y, s, rot=0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    q = path(("M", -26, 0), ("L", 26, 0), ("L", 28, 84), ("C", 30, 104, 92, 96, 92, 124), ("C", 92, 150, 8, 150, -14, 136), ("C", -30, 124, -26, 90, -26, 0))
    part(c, q, C(0xffffff), C(0xe0e0f2), C(0x55507a), 5, (4, 4))
    c.save()
    c.clipPath(q, skia.ClipOp.kIntersect, True)
    for k in range(4):
        c.drawRect(skia.Rect.MakeLTRB(-60, 14 + k * 36, 120, 32 + k * 36), fill(C(0xff5f7e)))
    c.restore()
    c.restore()


def shorts(c, s):
    q = path(("M", -78, 0), ("L", 78, 0), ("L", 98, 116), ("L", 16, 122), ("L", 0, 62), ("L", -16, 122), ("L", -98, 116))
    part(c, q, C(0x59a8ff), C(0x3a82dd), C(0x2b3a7a), 5, (8, 4))
    c.save()
    c.clipPath(q, skia.ClipOp.kIntersect, True)
    for i in range(12):
        c.drawCircle(-84 + (i % 4) * 54 + 20 * (i // 4 % 2), 30 + (i // 4) * 40, 12, fill(C(0xffffff)))
    c.drawRect(skia.Rect.MakeLTRB(-90, -4, 90, 14), fill(C(0xff5f7e)))
    c.restore()


def pip_in_cake(f, sockon=False):
    return {**E["cosku"], "op": .9 if (f // 6) % 2 else .55, "look": (.6, 0), "wind": .7 + .1 * math.sin(f), "hn": (0, 126 + 14 * math.sin(f * .9)), "hf": (0, 56)}


ITEMS = [("shirt", 900), ("sheet", 1240), ("sock", 1700), ("shirt", 2020), ("shorts", 2440), ("sheet", 2830), ("shirt", 3260), ("sheet", 3700), ("shorts", 4100)]


def s9(c, f, n):
    """Camasir ipi: corap Pip'e, sort Thumpy'ye"""
    v = 34
    cm = f * v
    cam(c, 960, 545, 1.08, 2.5)
    w_yol(c, cm, CAMAS, f, lambda: fence(c, cm * .6, 806))
    hop = 22 * max(0, math.sin(f * .42)) ** 2
    wx = 1240
    tsock = (1700 - wx) / v
    tsh = (2440 - 600) / v
    R = T.run(f / 11.0, 82, 84, 40)
    has = f >= tsh
    so = f >= tsock
    c.drawLine(-900, 330, W + 900, 330, pen(C(0x6b5a7a), 7))
    for k, x in enumerate(range(520, 5200, 1500)):
        c.drawLine(x - cm, 300, x - cm, 860, pen(C(0x9a6a45), 24))
    for k, (kd, x) in enumerate(ITEMS):
        if (kd == "sock" and so) or (k == 4 and has):
            continue
        sx = x - cm
        if -300 < sx < W + 300:
            yy = 330
            item(c, kd, sx, yy, f, k)
            c.drawLine(sx - 40, 322, sx - 40, 346, pen(C(0xff9d3c), 10))
            c.drawLine(sx + 40, 322, sx + 40, 346, pen(C(0xff9d3c), 10))
    blind = seg(f, tsh, tsh + 2)
    ty = 940
    T.shadow(c, 600, ty, 170)
    tw = 60 * math.sin(max(0, f - tsh) * .35) * blind
    T.thumpy(c, x=600 + tw, y=ty, s=1.0, **{**R, **(E["bagir"] if not has else E["sok"]), "look": (1, 0), "lean": 16 - 14 * blind,
             "hn": lerp2((104, -34), (112 + 30 * math.sin(f * .8), -30 + 34 * math.cos(f * .8)), blind), "hf": lerp2((60, -60), (80 - 30 * math.sin(f * .8), -90), blind), "tail": .7 + .5 * math.sin(f * .57)})
    if has:                                                   # sort basa gecti
        d = f - tsh
        c.save()
        hb = R["hip"][1]
        c.translate(600 + tw + 44 - 30 * blind, ty - 446 + hb + wob(f, tsh, 16, 8, 8))
        c.rotate(2 + 6 * math.sin(f * .57))
        c.scale(1.28, 1.36)
        shorts(c, 1)
        c.restore()
    T.shadow(c, wx, 940, 230)
    so = f >= tsock
    ride(c, wx, 938, 1.0, f, pipk={**pip_in_cake(f), **(E["sok"] if 0 <= f - tsock < 10 else {}), "sq": wob(f, tsock, .2, 8, 7)}, hop=hop, shear=.07 * math.sin(f * .42), rot=1.5 * math.sin(f * .42), top=False)
    if so:
        sock(c, wx - 34 + .07 * math.sin(f * .42) * 90, 938 - 94 - hop - 62 - 262 + wob(f, tsock, 14, 8, 7), .8, 14 + 6 * math.sin(f * .5))
    speed(c, f, 7, .4, ymin=-60, ymax=760)
    fg(c, cm, 0x3f9450)


def s10(c, f, n):
    """Teker tasa carpar"""
    hit = 9
    sh = 26 * math.exp(-max(0, f - hit) / 4) if f >= hit else 0
    cam(c, 960, 540, 1, 0, sh, f)
    sky(c, 0xff9e6b, 0xffd98a)
    for k, x in strip(f * 60, .5, 420):
        cloud(c, x, 260 + 100 * rnd(k, 1), 1.5, 0xffe7c4, sh=0xffc9a0)
    c.drawRect(skia.Rect.MakeLTRB(-300, 850, W + 300, H + 300), grad(850, 1080, 0xd9a566, 0xb57f45))
    x = lerp(-900, 560, seg(f, 0, hit)) if f < hit else 560 + 70 * (f - hit)
    d = max(0, f - hit)
    if f >= hit:
        burst(c, 1130, 740, 160 + 40 * d, 380 + 80 * d, 12, 0xffffff)
    part(c, path(("M", 1010, 862), ("Q", 1030, 690, 1140, 680), ("Q", 1280, 690, 1300, 862)), C(0xb5b8cc), C(0x8a8dab), C(0x474a6b), 9, (22, 18))
    c.save()
    c.translate(x, 850 - 90 * d + 2 * d * d)
    c.rotate(-3.6 * d)
    T.wagon(c, 0, 0, 3.4, roll=f * 40)
    T.cake(c, 0, -94 * 3.4, 3.4, hole=True)
    c.restore()
    for k in range(9):
        if f >= hit:
            a = -math.pi * (.1 + .8 * k / 8)
            c.drawPath(T.ov(1130 + 70 * d * math.cos(a), 740 + 70 * d * math.sin(a), 14, 14), fill(C(0xffd83d)))


def s11(c, f, n):
    """Agir cekim ucus: gun batimi, golet"""
    u = f / n
    cam(c, 960, 540, lerp(1.0, 1.12, ease(u)))
    sky(c, 0xff7f6e, 0xffc56b, 0xfff0a8)
    c.drawPath(ov(1000, 520, 430, 430), fill(C(0xfff6c4), .45))
    c.drawPath(ov(1000, 520, 350, 350), fill(C(0xfffbe0)))
    for x, y, s in ((160, 240, 1.2), (1720, 200, 1.4), (1500, 560, .9), (420, 600, .8)):
        cloud(c, x - f * .8, y, s, 0xffe1c9, .95, 0xffb79a)
    hills(c, 300, 850, 150, 380, 0xd97fa8, 0xb9689c)
    c.drawRect(skia.Rect.MakeLTRB(-300, 850, W + 300, H + 300), grad(850, 1080, 0x59c5d8, 0x2c86b0))
    c.drawPath(ov(1000, 868, 330, 16), fill(C(0xfff6c4), .8))
    for k in range(16):
        x, y = 1000 + (rnd(k, 1) - .5) * 620, 890 + 12 * k
        c.drawPath(ov(x + 14 * math.sin(f * .12 + k), y, 60 + 40 * rnd(k, 2), 5), fill(C(0xfff6c4), .55))
    c.drawPath(path(("M", -300, 800), ("L", 260, 806), ("Q", 330, 820, 320, 900), ("L", 300, 1400), ("L", -300, 1400)), grad(800, 1080, 0x7ecf5c, 0x3f8f4a))
    # kurbaga: agzi acik bakakalir
    fx = 1000
    c.drawPath(ov(fx, 1000, 150, 26), fill(C(0x3fae6a)))
    part(c, union_frog(fx, 975), C(0x9be04f), C(0x6fb93a), C(0x2f6b3a), 6, (8, 8))
    q = lerp(-1, 1, cl((f - 10) / 58))
    P = {**T.D, "look": (q, -.8), "big": 1}
    for dx in (-34, 34):
        T.eye(c, fx + dx, 916, 21, 22, P, C(0x9be04f), C(0x2f6b3a), 1, 5)
    c.drawPath(ov(fx, 972, 20, 6 + 14 * ease(seg(f, 14, 26))), fill(C(0x7a2342)))
    # Thumpy kiyida fren
    st = seg(f, 0, 12)
    tt = 11 * math.sin(max(0, f - 12) * .42) * math.exp(-max(0, f - 12) / 40)
    tx = lerp(-260, 170, out(st))
    T.thumpy(c, x=tx, y=808, s=.92, **{**E["sok"], "look": (1, -.9), "lean": (-16 * (1 - seg(f, 9, 14)) if f < 14 else tt), "hn": (-70 + 50 * math.sin(f * .8), -90 + 50 * math.cos(f * .8)), "hf": (60 - 50 * math.sin(f * .8), -90 - 50 * math.cos(f * .8)), "tail": math.sin(f * .42)})
    x = lerp(240, 1900, u)
    y = 860 - 430 * 4 * u * (1 - u) - 20
    ride(c, x, y, .88, f, pipk={**pip_in_cake(f), "wind": .9, "look": (.5, .3), "hn": (0, 130 + 30 * math.sin(f * .7)), "hf": (0, 60 + 30 * math.sin(f * .7))}, rot=lerp(-24, 26, u), top=False, roll=f * 9, sq=-.05)
    for k in range(6):                                        # arkadan savrulan krema
        d = f - 6 - k * 9
        if d > 0:
            uu = (6 + k * 9) / n
            T.splat(c, lerp(240, 1900, uu) - 60 + 4 * d, 860 - 430 * 4 * uu * (1 - uu) - 200 + .5 * d * d, 15 + 8 * rnd(k, 1), k, 0xffffff, 0xd08a9a)


def union_frog(x, y):
    return T.union(ov(x, y, 74, 50), ov(x - 34, y - 58, 27, 28), ov(x + 34, y - 58, 27, 28))


def w_momo(c, f, cx=0):
    sky(c, 0xc9b6ff, 0xffe3f1)
    cloud(c, 420 + f * .4, 170, 1.1, sh=0xe9d6ff)
    cloud(c, 1500 + f * .4, 240, 1.3, sh=0xe9d6ff)
    hills(c, 200, 760, 190, 420, 0xb8d7f5, 0xa0c4ea)
    hills(c, 900, 830, 130, 330, 0xa9e39a, 0x83cf85, 1)
    cottage(c, 330, 850, 1.25)
    tree(c, 1730, 850, 1.7, 0xff9ec4, 0xe87aa8)
    fence(c, 0, 846, col=0xffffff, sh=0xd7cdf0)
    flags(c, 560, 420, 1700, 480, 60, f, 9)
    grass(c, 0, 846, 0x9fe57f, 0x62bf62, (0xff7fa8, 0xffffff, 0xffd23f, 0xb58bff))


def flowerbed(c, f, x0, n, wet):
    for k in range(n):
        x = x0 + k * 74
        g = 1 + .18 * wet * back(seg(f, 6 + k * 4, 16 + k * 4))
        y = 968
        sw = 6 * math.sin(f * .15 + k)
        c.drawPath(path(("M", x, y), ("Q", x, y - 60 * g, x + sw, y - 110 * g), close=False), pen(C(0x3f9a4c), 9))
        for q in range(7):
            a = q / 7 * T.P2
            c.drawCircle(x + sw + 24 * math.cos(a), y - 122 * g + 24 * math.sin(a), 16, fill(C((0xff6f91, 0xffb02e, 0xb58bff)[k % 3])))
        c.drawCircle(x + sw, y - 122 * g, 15, fill(C(0xfff3a8)))


def s12(c, f, n):
    """Momo sakin; ustune golge duser; yukari bakar"""
    look = seg(f, 30, 36)
    z = 1.28 + .5 * back(seg(f, 40, 46), 1.2)
    cam(c, lerp(1010, 960, seg(f, 40, 46)), lerp(640, 600, seg(f, 40, 46)), z, 0, 6 * (f > 44), f)
    w_momo(c, f)
    flowerbed(c, f, 1130, 7, 1)
    sg = ease(seg(f, 22, 56))
    c.drawPath(ov(900, 962, 60 + 520 * sg, 14 + 64 * sg), fill(C(0x2c1d55), .15 + .33 * sg))
    e = {**E["sakin"], "lid": .42 if f < 26 else .1, "smile": .8, "op": .25 if (f // 7) % 2 and f < 24 else 0}
    if f >= 30:
        e = blend(e, {**E["sakin"], "lid": 0, "smile": 0}, look)
    if f >= 40:
        e = blend(E["eyvah"] | {"teeth": 0}, E["sok"], back(seg(f, 40, 45)))
    lk = (.5, .4) if f < 26 else ((.6, -.2) if f < 30 else (.25, -1))
    sq = .03 * math.sin(f * .31) if f < 30 else lerp(.12, -.12, back(seg(f, 40, 45))) if f >= 38 else .12 * seg(f, 34, 38)
    T.momo(c, x=870, y=968, s=1.25, t=f, **{**e, "look": lk, "sq": sq, "hrot": (4 * math.sin(f * .2) if f < 26 else -20 * look), "ear": 40 * seg(f, 40, 44),
           "hn": (46, -26) if f < 40 else (-14, -92), "hf": (30, -20) if f < 40 else (20, -120)})
    # sulama kabi
    kx, ky = 870 + 150, 968 - 190
    if f >= 40:
        d = f - 40
        kx, ky = kx + 5 * d, min(ky + 2.4 * d * d - 10 * d, 940)
    c.save()
    c.translate(kx, ky)
    c.rotate(24 if f < 40 else 24 + min(66, 9 * (f - 40)))
    ln = C(0x2b5a86)
    c.drawPath(path(("M", -40, -20), ("Q", -86, 0, -40, 36), close=False), pen(ln, 18))
    c.drawPath(path(("M", -40, -20), ("Q", -86, 0, -40, 36), close=False), pen(C(0x8fe0ff), 8))
    part(c, path(("M", 30, 26), ("L", 104, -26), ("L", 112, -14), ("L", 40, 44)), C(0x5cc4f0), C(0x3a9fd0), ln, 5)
    part(c, path(("M", -44, -36), ("L", 40, -36), ("L", 48, 46), ("L", -50, 46)), C(0x8fe0ff), C(0x5cc4f0), ln, 6, (10, 0))
    c.restore()
    if f < 38:
        for k in range(12):
            d = (f * 1.0 + k * 1.7) % 14
            c.drawPath(ov(kx + 108 + d * 9 + 12 * rnd(k, 1), ky + 20 + d * d * .8 + 10 * rnd(k, 2), 5, 9), fill(C(0x4fb4f0)))
    # kelebek
    bx, by = 1330 + 90 * math.sin(f * .08), 640 + 40 * math.sin(f * .17)
    fl = abs(math.sin(f * .8))
    for sx in (-1, 1):
        c.drawPath(ov(bx + sx * 20 * fl, by - 8, 20 * fl + 2, 22), fill(C(0xff8fbf)))
    c.drawPath(ov(bx, by, 4, 16), fill(C(0x5a4a78)))


def s13(c, f, n):
    """Ekran kremayla kaplanir"""
    s14(c, 0, 1)
    k = seg(f, 0, 5)
    for i in range(18):
        x, y = W * rnd(i, 1), H * rnd(i, 2)
        T.splat(c, x, y, 60 + 460 * out(cl(k * 1.5 - rnd(i, 3) * .5)), i, (0xffb3d1, 0xffffff, 0xff8fbf)[i % 3], 0xe08ab0)
    if f >= 3:
        c.drawRect(skia.Rect.MakeWH(W, H), fill(C(0xffb3d1), seg(f, 3, 5)))
        word(c, "SPLAT!", 960, 540, 260 * back(seg(f, 4, 10), 2.6), 0xffffff, 0xd1387a, 4, 44)


def s14(c, f, n):
    """Sessizlik, kiraz, Pip, Thumpy; Momo yalar -> kahkaha"""
    c.save()
    z = 1.6 - .38 * ease(seg(f, 38, 58))
    cam(c, lerp(930, 790, ease(seg(f, 38, 58))), lerp(700, 640, ease(seg(f, 38, 58))), z)
    w_momo(c, f)
    flowerbed(c, 99, 1130, 7, 0)
    for k in range(9):
        T.splat(c, 500 + 130 * k, 990 + 40 * rnd(k, 2), 34 + 30 * rnd(k, 3), k, (0xffb3d1, 0xffffff)[k % 2], 0xc45f8f)
    ch, pp, th, lick, fun = 26, 44, 62, 78, 90
    laugh = f >= fun
    b = abs(math.sin((f - fun) * .314)) if laugh else 0
    # araba devrik
    c.save()
    c.translate(1480, 900)
    c.rotate(118)
    T.wagon(c, 0, 0, .9, roll=f * 14 * math.exp(-f / 60))
    c.restore()
    # Momo
    e = {**E["sakin"], "lid": .2, "smile": 0, "mess": 1}
    look = (.1, 0)
    if f in (9, 10, 17, 18, 34, 35):
        e = {**e, "lid": .98}
    if ch <= f < ch + 6:
        look = (.1, -1)
    if pp <= f < lick:
        look = (-.7, -.3)
    if lick <= f < fun:
        look, e = (0, .7), {**e, "smile": .9 * seg(f, 82, 86), "op": .3 * (f < 84), "lid": 0, "clean": 1}
    if laugh:
        e = {**E["mutlu"], "mess": 1, "clean": 1, "op": .5 + .45 * b, "low": .3}
    msq = wob(f, ch, .12, 8, 6) + wob(f, pp, .10, 8, 6) + .07 * b
    MX, MY = 900, 975
    # Pip yunun icinden cikar (arkada kalan parca once)
    k = back(seg(f, pp, pp + 6), 2.4)
    if f >= pp:
        pe = {**E["cosku"], "look": (.6, .2)} if not (th + 4 < f < fun) else {**E["eyvah"], "teeth": 0, "look": (.8, .1)}
        T.pip(c, legs=False, x=MX - 122, y=MY - 170 - 125 * k - 26 * b, s=1.08, t=f, **{**pe, "wind": .1, "sq": wob(f, pp, -.2, 8, 6), "hn": (0, 60 + 80 * (laugh or f < th)), "hf": (0, 20 + 40 * (laugh or f < th))})
        sock(c, MX - 152, MY - 170 - 125 * k - 26 * b - 222, .72, 8 + 6 * math.sin(f * .5))
    T.momo(c, x=MX, y=MY - 10 * b, s=1.25, t=f, **{**e, "look": look, "sq": msq, "hrot": -6 * b, "ear": wob(f, 0, 30, 9, 8) + 20 * b,
           "hn": (0, 0) if f < lick else lerp2((0, 0), (44, -92) if f < 88 else (20, -30), ease(seg(f, lick, lick + 4))), "hf": (0, 0) if not laugh else (20, -60 - 30 * b)})
    hy0 = MY - 10 * b - 1.25 * (140 + 104 + 100) * (1 - msq)
    if f >= ch - 9:
        yy = lerp(-120, hy0, seg(f, ch - 9, ch) ** 1.5) if f < ch else hy0
        T.cherry(c, MX + 66, yy, 1.25)
    # Thumpy kayarak gelir, basinda sort
    if f >= th - 12:
        u = out(seg(f, th - 12, th), 2)
        tx = lerp(-420, 420, u)
        off = f >= fun - 4
        te = E["eyvah"] if not laugh else {**E["mutlu"], "op": .5 + .45 * b}
        T.shadow(c, tx, MY + 10, 190)
        dust(c, tx + 60, MY + 6, f - th + 3, 1.1, 3)
        hp = 70 * abs(math.sin((f - fun) * .157)) * laugh if laugh else 0
        T.thumpy(c, x=tx, y=MY + 12 - hp, s=1.12, **{**te, "look": (.9, 0), "lean": -18 * (1 - seg(f, th - 2, th + 4)) + wob(f, th, 8, 9, 7), "sq": .06 * b, "tail": .8 * math.sin(f * .5) * laugh - .5 * (not laugh),
                 "hn": (20, -8) if not laugh else (-60, -60 - 50 * b), "hf": (20, -40) if not laugh else (50, -80 - 40 * b)})
        c.save()
        c.translate(tx - 6 + (0 if not off else -200 * seg(f, fun - 4, fun + 8)), MY + 12 - hp - 1.12 * 412 * (1 - .06 * b) - (300 * math.sin(seg(f, fun - 4, fun + 10) * math.pi) if off else 0) + (900 * seg(f, fun + 4, fun + 18) ** 2 if off else 0))
        c.rotate(-8 - (300 * seg(f, fun - 4, fun + 14) if off else 0))
        c.scale(1.3, .95)
        shorts(c, 1)
        c.restore()
    if laugh:
        confetti(c, f - fun)
    c.restore()
    if f < 14 and n > 1:                                       # krema asagi akar
        u = ease(seg(f, 0, 13))
        p = skia.Path()
        p.moveTo(0, H + 50)
        for k in range(25):
            x = k * 80
            yy = -120 + (H + 300) * u * (.8 + .5 * rnd(k // 2, 5)) - 60 * (k % 2)
            p.lineTo(x, yy) if k == 0 else p.quadTo(x - 40, yy - 40, x, yy)
        p.lineTo(W, H + 50)
        p.close()
        c.drawPath(p, fill(C(0xffb3d1)))
    e0 = n - 14
    if f >= e0 and n > 1:                                       # iris kapanis
        r = lerp(1250, 0, ease(seg(f, e0, n - 3)))
        m = T.path(("M", -10, -10), ("L", W + 10, -10), ("L", W + 10, H + 10), ("L", -10, H + 10))
        c.drawPath(skia.Op(m, ov(960, 560, r + .1, r + .1), skia.PathOp.kDifference_PathOp), fill(C(0xff8fbf)))


SHOTS = [(s1, 80), (s2, 50), (s3, 20), (s4, 50), (s5, 40), (s6, 80), (s7, 60), (s8, 60), (s9, 80), (s10, 20), (s11, 80), (s12, 60), (s13, 20), (s14, 150)]
START = [sum(n for _, n in SHOTS[:i]) for i in range(len(SHOTS))]
TOTAL = sum(n for _, n in SHOTS)


def frame(i, f, surf):
    c = surf.getCanvas()
    c.save()
    c.scale(surf.width() / W, surf.height() / H)
    c.clear(C(0xffffff))
    SHOTS[i][0](c, f, SHOTS[i][1])
    c.restore()
    return surf


def chunks(i, k=40):
    n = SHOTS[i][1]
    return [(a, min(n, a + k)) for a in range(0, n, k)]


def render_shot(a):
    i, f0, f1, folder = a
    import av
    import numpy as np
    sf = skia.Surface(W, H)
    o = av.open(f"{folder}/c{i:02d}_{f0:03d}.mp4", "w")
    st = o.add_stream("libx264", rate=FPS)
    st.width, st.height, st.pix_fmt = W, H, "yuv420p"
    st.options = {"crf": "17", "preset": "veryfast"}
    st.thread_count = 2
    for f in range(f0, f1):
        frame(i, f, sf)
        x = sf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        for p in st.encode(av.VideoFrame.from_ndarray(np.ascontiguousarray(x), format="rgb24")):
            o.mux(p)
    for p in st.encode():
        o.mux(p)
    o.close()
    return i


if __name__ == "__main__":
    if sys.argv[1] == "izgara":
        from PIL import Image
        want = [int(x) - 1 for x in sys.argv[3:]] or range(len(SHOTS))
        per = 4 if len(want) > 4 else 12 // len(want)
        th, k = [], (480 if per == 4 else 640)
        sf = skia.Surface(k, k * 9 // 16)
        for i in want:
            n = SHOTS[i][1]
            for j in range(per):
                frame(i, min(n - 1, int((j + .5) * n / per)), sf)
                th.append(Image.fromarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].copy()))
        cols = 4 if per == 4 else 3
        g = Image.new("RGB", (cols * k, -(-len(th) // cols) * (k * 9 // 16)))
        for q, im in enumerate(th):
            g.paste(im, (q % cols * k, q // cols * (k * 9 // 16)))
        g.save(sys.argv[2], quality=88)
    else:
        import multiprocessing as mp
        with mp.Pool(6) as p:
            want = [int(x) - 1 for x in sys.argv[3:]] or range(len(SHOTS))
            print("parca", len(p.map(render_shot, [(i, *r, sys.argv[2]) for i in want for r in chunks(i)], 1)))
