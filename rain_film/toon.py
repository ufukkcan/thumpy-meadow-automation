"""Oynayabilen 2B karakterler: Thumpy, Pip, Momo + pasta arabasi (Skia).
Hepsi 3/4 yandan, saga bakar (face=-1 aynalar). Orijin = iki ayagin arasi, zemin. y yukari dogru eksi.
Poz = sozluk; blend(a, b, k) iki poz arasi gecis yapar. Kol/bacak iki kemikli IK."""
import math
import skia

P2 = 2 * math.pi


def C(h, a=255):
    return skia.ColorSetARGB(int(a), (h >> 16) & 255, (h >> 8) & 255, h & 255)


def fill(col, a=1.0):
    p = skia.Paint(AntiAlias=True, Color=col)
    if a < 1:
        p.setAlphaf(max(0, a) * p.getAlphaf())
    return p


def pen(col, w):
    return skia.Paint(AntiAlias=True, Color=col, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def ov(x, y, rx, ry, rot=0):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
    if rot:
        p.transform(skia.Matrix().setRotate(rot, x, y))
    return p


def path(*seg, close=True):
    """('M',x,y) ('L',x,y) ('Q',4) ('C',6)"""
    p = skia.Path()
    for s in seg:
        {"M": p.moveTo, "L": p.lineTo, "Q": p.quadTo, "C": p.cubicTo}[s[0]](*s[1:])
    if close:
        p.close()
    return p


def union(*ps):
    r = ps[0]
    for p in ps[1:]:
        r = skia.Op(r, p, skia.PathOp.kUnion_PathOp)
    return r


def lerp(a, b, k):
    return a + (b - a) * k


def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = cl(x)
    return x * x * (3 - 2 * x)


def out(x, p=3):
    return 1 - (1 - cl(x)) ** p


def back(x, k=1.9):
    x = cl(x) - 1
    return 1 + (k + 1) * x ** 3 + k * x ** 2


def seg(f, a, b):
    """f kare a..b arasinda 0..1"""
    return cl((f - a) / max(1e-6, b - a))


def wob(f, f0, amp=1.0, per=8, dec=10):
    """sonumlu sallanma: f0'dan sonra"""
    d = f - f0
    return 0 if d < 0 else amp * math.sin(d / per * P2) * math.exp(-d / dec)


def blend(a, b, k):
    r = dict(a)
    for n, v in b.items():
        u = a.get(n, D.get(n))
        if isinstance(v, (int, float)) and isinstance(u, (int, float)):
            r[n] = lerp(u, v, k)
        elif isinstance(v, tuple) and isinstance(u, tuple):
            r[n] = tuple(lerp(x, y, k) for x, y in zip(u, v))
        else:
            r[n] = v if k > 0.5 else u
    return r


def part(c, p, base, shade, line, w=7, d=(12, 10)):
    """kontur + golge hilali + duz renk"""
    c.drawPath(p, pen(line, w * 2))
    c.save()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawPath(p, fill(shade))
    c.translate(-d[0], -d[1])
    c.drawPath(p, fill(base))
    c.restore()


def ik(ax, ay, bx, by, l1, l2, bend):
    dx, dy = bx - ax, by - ay
    d = max(1e-3, math.hypot(dx, dy))
    if d >= l1 + l2:
        return ax + dx * l1 / (l1 + l2), ay + dy * l1 / (l1 + l2)
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0, l1 * l1 - a * a)) * bend
    return ax + dx * a / d - dy * h / d, ay + dy * a / d + dx * h / d


def limb(c, a, b, l1, l2, bend, w, col, line, lw=7):
    kx, ky = ik(*a, *b, l1, l2, bend)
    qx, qy = 2 * kx - (a[0] + b[0]) / 2, 2 * ky - (a[1] + b[1]) / 2
    qx, qy = lerp(kx, qx, .7), lerp(ky, qy, .7)
    p = path(("M", *a), ("Q", qx, qy, *b), close=False)
    c.drawPath(p, pen(line, w + 2 * lw))
    c.drawPath(p, pen(col, w))


# varsayilan poz (hepsi icin ortak adlar)
D = dict(x=0, y=0, s=1.0, face=1, rot=0, sq=0, hip=(0, 0), lean=0, head=(0, 0), hrot=0,
         fn=(0, 0), fnr=0, ff=(0, 0), ffr=0, hn=(0, 0), hf=(0, 0),
         look=(0.2, 0), lid=0.0, low=0.0, pup=1.0, big=1.0, brow=0.0, browh=0.0, op=0.0, smile=0.8, teeth=0,
         tail=0.0, wind=0.0, blush=0.6, mess=0.0, pij=0)

EXP = dict(
    mutlu=dict(smile=1, op=.35, low=.18, browh=6, brow=0),
    cosku=dict(lid=0, teeth=0, smile=1, op=.95, low=.0, big=1.12, browh=16, brow=0, pup=1.15),
    sok=dict(smile=-.5, op=.85, big=1.28, pup=.42, browh=26, brow=-8, low=0, lid=0),
    eyvah=dict(smile=-.75, op=.0, big=1.1, pup=.6, browh=12, brow=-16, teeth=1),
    kararli=dict(smile=.35, op=.0, lid=.24, brow=17, browh=-6),
    bagir=dict(lid=0, teeth=0, smile=.2, op=1, brow=12, browh=6, big=1.1, pup=.8),
    uzgun=dict(smile=-.8, op=0, lid=.28, brow=-18, browh=0, look=(0, .6)),
    sakin=dict(smile=.6, op=0, lid=.12, low=.05),
)


def eye(c, x, y, rx, ry, p, skin, line, side, w=6):
    rx, ry = rx * p["big"], ry * p["big"]
    e = ov(x, y, rx, ry)
    c.drawPath(e, pen(line, w * 2))
    c.drawPath(e, fill(C(0xffffff)))
    c.save()
    c.clipPath(e, skia.ClipOp.kIntersect, True)
    lx, ly = p["look"]
    r = min(rx, ry) * .66 * p["pup"]
    px, py = x + lx * (rx - r * .6), y + ly * (ry - r * .7)
    c.drawPath(ov(px, py, r, r * 1.12), fill(C(0x2b2140)))
    c.drawCircle(px + r * .32, py - r * .42, r * .34, fill(C(0xffffff)))
    c.drawCircle(px - r * .34, py + r * .42, r * .17, fill(C(0xffffff), .85))
    if p["lid"] > .01 or abs(p["brow"]) > 10 and p["lid"] > 0:
        yy = y - ry + 2 * ry * p["lid"]
        c.save()
        c.rotate(p["brow"] * .6, x, yy)
        c.drawRect(skia.Rect.MakeLTRB(x - rx * 2, y - ry * 3, x + rx * 2, yy), fill(skin))
        c.drawLine(x - rx * 2, yy, x + rx * 2, yy, pen(line, w))
        c.restore()
    if p["low"] > .01:
        yy = y + ry - 2 * ry * p["low"]
        c.drawPath(ov(x, yy + ry * 1.5, rx * 1.6, ry * 1.5), pen(line, w * 2))
        c.drawPath(ov(x, yy + ry * 1.5, rx * 1.6, ry * 1.5), fill(skin))
    c.restore()


def brow(c, x, y, w, p, line, side, th=9):
    c.save()
    c.translate(x, y - p["browh"])
    c.rotate(p["brow"] if side > 0 else p["brow"])
    c.drawPath(path(("M", -w, 4), ("Q", 0, -9, w, 4), close=False), pen(line, th))
    c.restore()


def mouth(c, ax, ay, bx, by, p, line, w=6):
    """ax,ay: agzin arka kosesi; bx,by: on kosesi. op acilir, smile kivrilir."""
    o, sm = p["op"], p["smile"]
    mx, my, L = (ax + bx) / 2, (ay + by) / 2, abs(bx - ax)
    if p["teeth"] > .5:
        q = path(("M", ax, ay + 3), ("Q", mx, my - 10 * -sm * 0 - 9, bx, by + 3), ("L", bx - 4, by + 24),
                 ("Q", mx, my + 14, ax + 4, ay + 24))
        c.drawPath(q, pen(line, w * 2))
        c.drawPath(q, fill(C(0xffffff)))
        c.save()
        c.clipPath(q, skia.ClipOp.kIntersect, True)
        for k in range(1, 5):
            xx = lerp(ax, bx, k / 5)
            c.drawLine(xx, my - 30, xx, my + 50, pen(line, 3))
        c.drawLine(ax, my + 11, bx, my + 11, pen(line, 3))
        c.restore()
        return
    if o < .06:
        c.drawPath(path(("M", ax, ay - 6 * sm), ("Q", mx, my + L * .42 * sm, bx, by - 4 * sm), close=False), pen(line, w + 1))
        return
    h = L * .95 * o
    q = path(("M", ax, ay - 5 * sm), ("Q", mx, my + 12 * sm, bx, by - 5 * sm),
             ("C", bx + 2, by + h * .9, ax + L * .12, ay + h * 1.15, ax, ay - 5 * sm))
    c.drawPath(q, pen(line, w * 2))
    c.drawPath(q, fill(C(0x7a2342)))
    c.save()
    c.clipPath(q, skia.ClipOp.kIntersect, True)
    c.drawPath(ov(mx - 2, my + h * .92, L * .34, h * .38), fill(C(0xff8196)))
    c.drawPath(path(("M", ax - 9, ay - 40), ("L", ax - 9, ay + 2), ("Q", mx, my + 12 * sm + 13, bx + 9, by + 2), ("L", bx + 9, by - 40)),
               fill(C(0xffffff)))
    c.restore()


def begin(c, p):
    c.save()
    c.translate(p["x"], p["y"])
    c.scale(p["s"] * p["face"] * (1 + .55 * p["sq"]), p["s"] * (1 - p["sq"]))
    if p["rot"]:
        c.rotate(p["rot"], 0, -120)


def shadow(c, x, y, rx, lift=0, a=.22):
    k = 1 / (1 + max(0, lift) / 300)
    c.drawPath(ov(x, y + 4, rx * k, rx * .15 * k), fill(C(0x1d3a3a), a * k))


# ------------------------------------------------ THUMPY
PJ, PJ2, PJS = C(0x6fb4ff), C(0xe8f4ff), C(0x4a8fe0)


def ayicik(c, x, y, s=1.0, rot=0):
    """Thumpy'nin minik ayicigi"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ln, a, b = C(0x5a3a22), C(0xc98a52), C(0xa86c3a)
    for k in (-1, 1):
        part(c, ov(k * 20, 44, 11, 13), a, b, ln, 4, (3, 3)); part(c, ov(k * 27, 14, 10, 14, k * -30), a, b, ln, 4, (3, 3)); part(c, ov(k * 20, -36, 11, 11), a, b, ln, 4, (3, 3))
    part(c, ov(0, 22, 25, 28), a, b, ln, 4, (5, 5)); part(c, ov(0, -18, 29, 25), a, b, ln, 4, (5, 5))
    c.drawPath(ov(2, -10, 13, 10), fill(C(0xffe3bd))); c.drawPath(ov(2, -15, 5, 4), fill(ln))
    for k in (-10, 12):
        c.drawCircle(k, -24, 3.6, fill(ln))
    c.restore()


TL, TB, TS, TH_ = C(0x1f5f4a), C(0x63d68a), C(0x3fb577), C(0xb9f5c0)
CREAM, CREAM_S, ORG, ORG_S = C(0xfff3c9), C(0xf2d99a), C(0xff9d3c), C(0xe87a24)


def bigfoot(c, x, y, rot, col, sh):
    """Kocaman ayak: bilek (x, y) = ayagin arka ustu; taban y+34"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    f = path(("M", -44, 34), ("C", -66, 4, -40, -26, -4, -26), ("C", 30, -30, 62, -26, 96, -10),
             ("C", 128, 6, 124, 34, 104, 34))
    part(c, f, col, sh, TL, 7, (8, 9))
    c.save()
    c.clipPath(f, skia.ClipOp.kIntersect, True)
    for k, (nx, ny) in enumerate(((104, 20), (76, 24), (46, 27))):
        c.drawPath(ov(nx, ny, 17, 14), pen(TL, 7))
        c.drawPath(ov(nx, ny, 17, 14), fill(CREAM))
    c.restore()
    c.drawPath(path(("M", -44, 34), ("L", 104, 34), close=False), pen(TL, 7))
    c.restore()


def spike(c, x, y, a, s):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    part(c, path(("M", -24 * s, 12), ("Q", -8 * s, -34 * s, 0, -46 * s), ("Q", 12 * s, -30 * s, 24 * s, 12)), ORG, ORG_S, TL, 6, (6, 0))
    c.restore()


_PIJ = ((PJ, PJ2, PJS), (C(0xffd23f), C(0xffd23f), C(0xeba91e)))


def bot(c, x, y, rot, s, col, sh, ln):
    """yagmur cizmesi; taban y + 34 * s"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -44, -62), ("L", 36, -62), ("L", 38, -22), ("C", 84, -20, 116, 0, 114, 26), ("L", 112, 34), ("L", -46, 34)), col, sh, ln, 6 / max(.55, s), (8, 7))
    c.drawLine(-42, -52, 34, -52, pen(C(0xffffff, 210), 9)); c.drawPath(ov(78, 2, 13, 6, 22), fill(C(0xffffff, 200))); c.restore()


def sapka(c, x, y, s, col, sh, ln, rot=0):
    """yagmur sapkasi"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -74, 6), ("C", -72, -92, 72, -92, 74, 6)), col, sh, ln, 6 / s, (9, 8))
    part(c, path(("M", -118, 26), ("Q", -96, -8, 0, -8), ("Q", 96, -8, 112, 14), ("Q", 60, 14, 0, 16), ("Q", -70, 20, -118, 26)), col, sh, ln, 6 / s, (2, 7))
    c.drawPath(ov(-34, -42, 9, 17, 28), fill(C(0xffffff, 200))); c.restore()


YAG = dict(T=(C(0xffd23f), C(0xeba91e), C(0xff5f6e), C(0xd93a50)), P=(C(0x59c1ff), C(0x2f9fe0), C(0x59c1ff), C(0x2f9fe0)), M=(C(0xff8fbf), C(0xe0689c), C(0xff8fbf), C(0xe0689c)))


def thumpy(c, **kw):
    p = {**D, "smile": .8, **kw}
    if p.get("yag"):
        p["pij"] = 2
    PJ, PJ2, PJS = _PIJ[p.get("pij", 0) == 2]
    begin(c, p)
    hx, hy = p["hip"][0], -118 + p["hip"][1]
    L = math.radians(p["lean"])

    def B(x, y):                                       # govde yerel -> karakter
        return hx + x * math.cos(L) - y * math.sin(L), hy + x * math.sin(L) + y * math.cos(L)
    near, far = (-34 + p["fn"][0], -34 + p["fn"][1]), (44 + p["ff"][0], -40 + p["ff"][1])
    # uzak kol, uzak bacak
    sx, sy = B(46, -112)
    limb(c, (sx, sy), (sx + 44 + p["hf"][0], sy + 34 + p["hf"][1]), 38, 34, -1, 26, PJS if p.get("pij", 1) else TS, TL)
    part(c, ov(sx + 46 + p["hf"][0], sy + 36 + p["hf"][1], 20, 18), TS, TS, TL, 6)
    limb(c, B(28, -4), far, 58, 56, -1, 46, TS, TL)
    if p.get("yag"): bot(c, *far, p["ffr"], 1.0, YAG["T"][3], YAG["T"][3], TL)
    else: bigfoot(c, *far, p["ffr"], TS, C(0x319a63))
    # kuyruk
    a0, tw = B(-48, -6), p["tail"]
    tx, ty = a0[0] - 176, a0[1] - 40 - 80 * tw
    tail = path(("M", *B(-30, -86)), ("C", a0[0] - 60, a0[1] - 40, a0[0] - 110, a0[1] + 10 - 20 * tw, tx, ty),
                ("C", a0[0] - 130, a0[1] + 60 - 20 * tw, a0[0] - 40, a0[1] + 62, *B(10, 30)))
    for k, (u, s) in enumerate(((.22, .62), (.5, .52), (.76, .4))):
        qx = lerp(lerp(B(-40, -80)[0], a0[0] - 85, u), lerp(a0[0] - 85, tx, u), u)
        qy = lerp(lerp(B(-40, -80)[1], a0[1] - 6 - 10 * tw, u), lerp(a0[1] - 6 - 10 * tw, ty, u), u)
        spike(c, qx, qy + 4, -38 + 14 * k * (1 - tw), s)
    part(c, tail, TB, TS, TL, 7, (4, 14))
    # govde (armut)
    c.save()
    c.translate(hx, hy)
    c.rotate(p["lean"])
    for sx_, sy_, a, s in ((-74, -66, -72, .72), (-62, -118, -62, .78)):
        spike(c, sx_, sy_, a, s)
    body = path(("M", -4, 40), ("C", -92, 42, -100, -40, -70, -100), ("C", -54, -160, 52, -168, 66, -108),
                ("C", 96, -46, 90, 38, -4, 40))
    part(c, body, TB, TS, TL, 7, (12, 10))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    belly = ov(38, -38, 56, 78, -6)
    c.drawPath(belly, fill(CREAM_S))
    c.translate(-6, -6)
    c.drawPath(belly, fill(CREAM))
    c.restore()
    if p.get("pij", 1):
        c.save()
        c.clipPath(body, skia.ClipOp.kIntersect, True)
        g = path(("M", -120, -190), ("L", 120, -190), ("L", 120, -52), ("Q", 40, -30, -20, -34), ("Q", -80, -38, -120, -56))
        c.drawPath(g, fill(PJ))
        c.save()
        c.clipPath(g, skia.ClipOp.kIntersect, True)
        for k in range(-5, 7):
            c.drawLine(k * 30, -200, k * 30 + 8, 0, pen(PJ2, 11))
        c.restore()
        c.drawPath(path(("M", 120, -52), ("Q", 40, -30, -20, -34), ("Q", -80, -38, -120, -56), close=False), pen(TL, 7))
        for k in (-126, -92, -58):
            c.drawPath(ov(70, k, 8, 8), fill(C(0xffd83d)))
        c.restore()
    c.restore()
    # yakin bacak
    limb(c, B(-26, 2), near, 60, 56, -1, 52, TB, TL)
    c.drawPath(ov(*B(-32, -2), 34, 30), fill(TB))
    if p.get("yag"): bot(c, *near, p["fnr"], 1.08, YAG["T"][2], YAG["T"][3], TL)
    else: bigfoot(c, *near, p["fnr"], TB, TS)
    # bas
    hdx, hdy = B(16 + p["head"][0], -182 + p["head"][1])
    c.save()
    c.translate(hdx, hdy)
    c.rotate(p["hrot"] + p["lean"] * .35)
    for x, y, a, s in ((-84, 6, -78, .8), (-74, -48, -52, 1.0), (-34, -88, -22, 1.05)):
        spike(c, x, y, a, s)
    o = p["op"]
    head = union(ov(-8, -14, 84, 82), ov(62, 26, 80, 50), ov(58, 34 + 46 * o, 56, 34 + 16 * o))
    part(c, head, TB, TS, TL, 7, (12, 11))
    c.drawPath(ov(-38, -52, 20, 11, -38), fill(TH_, .9))
    c.drawPath(ov(124, 4, 6, 8, 15), fill(TL))
    c.drawPath(ov(100, 0, 6, 8, 15), fill(TL))
    mouth(c, 22, 40, 124, 34, p, TL)
    c.drawPath(ov(4, 38, 22, 14), fill(C(0xff9db0), min(1, p["blush"] + .3)))
    eye(c, 66, -34, 32, 38, p, TB, TL, 1)
    eye(c, 6, -34, 37, 43, p, TB, TL, -1)
    brow(c, 68, -86, 24, p, TL, 1)
    brow(c, 2, -92, 27, p, TL, -1)
    if p.get("yag"): sapka(c, -14, -74, 1.02, YAG["T"][0], YAG["T"][1], TL, -10)
    if p["mess"]:
        splat(c, -20, -92, 46 * p["mess"], 3)
    c.restore()
    # yakin kol
    sx, sy = B(-26, -106)
    hx2, hy2 = sx + 40 + p["hn"][0], sy + 48 + p["hn"][1]
    limb(c, (sx, sy), (hx2, hy2), 42, 38, 1 if p["hn"][1] > -60 else -1, 30, PJ if p.get("pij", 1) else TB, TL)
    c.drawPath(ov(sx, sy, 17, 17), fill(PJ if p.get("pij", 1) else TB))
    part(c, ov(hx2, hy2, 23, 21), TB, TS, TL, 6, (5, 5))
    c.drawPath(path(("M", sx, sy), ("L", lerp(sx, hx2, .3), lerp(sy, hy2, .3)), close=False), pen(TB, 0.1))
    if p.get("ayicik"):
        ayicik(c, hx2 + 26, hy2 + 16, p["ayicik"], -8)
    c.restore()


# ------------------------------------------------ PIP
PL, PB, PS, BK, BKS, RED, REDS = C(0x8a4b12), C(0xffd83d), C(0xf7b01e), C(0xff8a2a), C(0xe0641a), C(0xf2404f), C(0xc42743)


def pip(c, legs=True, cape=True, **kw):
    p = {**D, "smile": .6, **kw}
    begin(c, p)
    cx, cy, R = p["hip"][0], -108 + p["hip"][1], 62
    w = p["wind"]
    if cape:                                            # pelerin: ruzgar arkaya acar
        f = p.get("t", 0)
        a = path(("M", cx - 22, cy + 4), ("C", cx - 60 - 60 * w, cy + 8, cx - 78 - 80 * w, cy + 50 - 46 * w,
                  cx - 84 - 100 * w, cy + 84 - 78 * w + 12 * math.sin(f * .9)),
                 ("C", cx - 50 - 60 * w, cy + 96 - 62 * w - 10 * math.sin(f * .9 + 1), cx - 20 - 30 * w, cy + 78 - 20 * w, cx + 14, cy + 46))
        part(c, a, RED, REDS, C(0x7d1730), 6, (4, 10))
    if legs:
        for fx, fy, fr, hx, col in ((26 + p["ff"][0], -8 + p["ff"][1], p["ffr"], 16, BKS), (-16 + p["fn"][0], -8 + p["fn"][1], p["fnr"], -14, BK)):
            limb(c, (cx + hx, cy + R - 14), (fx, fy), 28, 26, -1, 9, col, PL, 5)
            c.save()
            c.translate(fx, fy)
            c.rotate(fr)
            if p.get("yag"): bot(c, 0, 0, 0, .4, YAG["P"][2], YAG["P"][3], PL)
            for a in () if p.get("yag") else (-4, 13, 30):
                q = path(("M", 0, 0), ("L", 36 - abs(a) * .3, -9 + a * .55), close=False)
                c.drawPath(q, pen(PL, 19))
            for a in () if p.get("yag") else (-4, 13, 30):
                c.drawPath(path(("M", 0, 0), ("L", 36 - abs(a) * .3, -9 + a * .55), close=False), pen(col, 9))
            c.restore()
    c.save()
    c.translate(cx, cy)
    c.rotate(p["lean"] + p["hrot"])
    # uzak kanat
    c.save()
    c.translate(30, 26)
    c.rotate(8 - p["hf"][1])
    part(c, path(("M", 0, -14), ("C", 30, -26, 66, -10, 72, 6), ("C", 50, 22, 16, 22, 0, 14)), PS, PS, PL, 6)
    c.restore()
    for a, h in ((-30, 34), (-6, 46), (18, 34)):        # percem
        c.save()
        c.translate(-6, -56)
        c.rotate(a - 34 * w + 7 * math.sin(p.get("t", 0) * .5 + a))
        part(c, path(("M", -9, 4), ("Q", -10, -h * .7, 3, -h), ("Q", 12, -h * .4, 9, 4)), PB, PS, PL, 5, (4, 0))
        c.restore()
    body = union(ov(0, 0, R, R - 2), ov(-6, 18, R + 2, R - 14), path(("M", -40, 0), ("Q", -84, -6, -92, -26), ("Q", -84, 34, -36, 48)))
    part(c, body, PB, PS, PL, 6, (10, 10))
    c.drawPath(ov(-26, -34, 14, 8, -38), fill(C(0xfff3a8), .95))
    # boyun bagi
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    b = path(("M", -80, 18), ("Q", 0, 58, 80, 22), ("L", 80, 36), ("Q", 0, 74, -80, 34))
    if cape:
        c.drawPath(b, pen(C(0x7d1730), 8))
        c.drawPath(b, fill(RED))
    c.restore()
    if p.get("pij", 1):
        c.save()
        c.clipPath(body, skia.ClipOp.kIntersect, True)
        g = path(("M", -90, 44), ("Q", 0, 74, 90, 42), ("L", 90, 90), ("L", -90, 90))
        c.drawPath(g, fill(C(0x9a7bf0)))
        for xx, yy in ((-34, 58), (2, 66), (34, 57)):
            c.drawCircle(xx, yy, 6, fill(C(0xfff3a8)))
        c.restore()
    o = p["op"]
    c.drawPath(ov(-6, 12, 13, 9), fill(C(0xff8a6a), p["blush"]))
    eye(c, 44, -16, 19, 23, p, PB, PL, 1, 5)
    eye(c, 6, -16, 23, 27, p, PB, PL, -1, 5)
    if o > .05:                                          # gaga
        low = path(("M", 24, 14), ("Q", 48, 26 + 42 * o, 66, 16 + 20 * o), ("Q", 74, 12, 56, 8))
        part(c, low, C(0x7a2342), C(0x7a2342), PL, 5)
        c.drawPath(ov(48, 22 + 16 * o, 10, 8 * o), fill(C(0xff8196)))
    up = path(("M", 22, 8), ("Q", 40, -8 - 6 * o, 62, 0 - 4 * o), ("Q", 86, 6, 82, 14 - 4 * o), ("Q", 54, 22 - 2 * o, 22, 16 + 4 * p["smile"]))
    part(c, up, BK, BKS, PL, 5, (2, 6))
    brow(c, 46, -46, 14, p, PL, 1, 7)
    brow(c, 2, -50, 16, p, PL, -1, 7)
    if p.get("yag"): sapka(c, -4, -44, .68, YAG["P"][0], YAG["P"][1], PL, -6)
    # yakin kanat
    c.save()
    c.translate(-22, 12)
    c.rotate(100 + p["hn"][1])
    part(c, path(("M", -4, -16), ("C", 26, -30, 66, -14, 74, 4), ("C", 56, 24, 18, 26, -4, 16)), PB, PS, PL, 6, (4, 8))
    c.restore()
    c.restore()
    c.restore()


# ------------------------------------------------ MOMO
ML, MW, MS, MF, MFS, MD = C(0x5a4a78), C(0xffffff), C(0xd9d2f2), C(0xf9cfc0), C(0xe9ad9f), C(0x7d6a9c)
BLUE, BLUES = C(0x46b4f0), C(0x2a88cc)
_WB = [(math.cos(k / 11 * P2) * 74, math.sin(k / 11 * P2) * 58, 34) for k in range(11)] + [(0, 0, 74)]
_WH = [(-58, 6, 25), (-60, -28, 27), (-38, -58, 29), (-2, -72, 30), (34, -62, 25)]


def puff(c, bl, base, sh, line, w=6, j=0.0, t=0):
    pp = [(x + j * math.sin(t * 1.7 + k * 2), y + j * math.cos(t * 1.9 + k), r) for k, (x, y, r) in enumerate(bl)]
    for x, y, r in pp:
        c.drawCircle(x, y, r + w, fill(line))
    for x, y, r in pp:
        c.drawCircle(x, y, r, fill(sh))
    for x, y, r in pp:
        c.drawCircle(x - r * .12, y - r * .18, r * .88, fill(base))


def splat(c, x, y, r, seed=0, col=0xffb3d1, line=0xc45f8f):
    import random
    rn = random.Random(seed)
    ps = [ov(x, y, r, r * .62)] + [ov(x + r * math.cos(a) * 1.0, y + r * math.sin(a) * .62, r * rn.uniform(.24, .42), r * rn.uniform(.24, .4))
                                   for a in [k / 7 * P2 + rn.uniform(-.3, .3) for k in range(7)]]
    for q in ps:
        c.drawPath(q, pen(C(line), 8))
    for q in ps:
        c.drawPath(q, fill(C(col)))
    c.drawPath(ov(x - r * .3, y - r * .2, r * .3, r * .12, -15), fill(C(0xffe3ef)))


def momo(c, **kw):
    p = {**D, "smile": .6, "lid": .1, **kw}
    t = p.get("t", 0)
    begin(c, p)
    cx, cy = p["hip"][0], -140 + p["hip"][1]
    L = math.radians(p["lean"])
    B = lambda x, y: (cx + x * math.cos(L) - y * math.sin(L), cy + x * math.sin(L) + y * math.cos(L))
    sx, sy = B(46, -22)
    limb(c, (sx, sy), (sx + 42 + p["hf"][0], sy + 40 + p["hf"][1]), 38, 36, -1, 15, MD, ML, 5)
    for hx, fx, fy, fr in ((26, 28 + p["ff"][0], -14 + p["ff"][1], p["ffr"]), (-24, -24 + p["fn"][0], -10 + p["fn"][1], p["fnr"])):
        limb(c, B(hx, 48), (fx, fy), 42, 40, -1, 16, MD, ML, 5)
        c.save()
        c.translate(fx, fy)
        c.rotate(fr)
        if p.get("yag"): bot(c, 0, -6, 0, .48, YAG["M"][2], YAG["M"][3], ML)
        else: part(c, path(("M", -14, 10), ("Q", -18, -14, 4, -14), ("Q", 34, -10, 34, 10)), C(0x3f73c4), C(0x2f57a0), ML, 5, (4, 5))  # ayakkabi
        c.restore()
    c.save()
    c.translate(cx, cy)
    c.rotate(p["lean"])
    puff(c, [(-92, 4, 24), (-104, -10, 17)], MW, MS, ML, 6)
    ka = 1 + .5 * p.get("kabar", 0) if p.get("kabar", 0) > 0 else 1 + .28 * p.get("kabar", 0)
    puff(c, [(x * ka, y * ka, r * ka) for x, y, r in _WB], MW, MS, ML, 6, 1.5, t)
    if p.get("pij", 1):
        g = ov(0, 12, 70, 50)
        part(c, g, C(0xffb3d6), C(0xf08fbd), ML, 5, (8, 8))
        for xx, yy in ((-40, 4), (-12, 30), (14, -6), (40, 22), (-14, -10)):
            c.drawPath(path(("M", xx, yy + 10), ("C", xx - 16, yy - 2, xx - 8, yy - 13, xx, yy - 4), ("C", xx + 8, yy - 13, xx + 16, yy - 2, xx, yy + 10)), fill(C(0xffffff, 230)))
    if p["mess"]:
        splat(c, -20, 4, 52 * p["mess"], 5)
        splat(c, 46, 38, 26 * p["mess"], 6)
    c.restore()
    hx, hy = B(48 + p["head"][0], -104 + p["head"][1])
    c.save()
    c.translate(hx, hy)
    c.rotate(p["hrot"])
    ear = p.get("ear", 0)
    c.save()
    c.translate(-44, 0)
    c.rotate(150 - ear)
    part(c, path(("M", 0, -13), ("C", 30, -26, 62, -14, 66, 2), ("C", 50, 18, 20, 18, 0, 12)), MF, MFS, ML, 6, (4, 5))
    c.restore()
    face = union(ov(4, 0, 54, 58), ov(26, 26, 46, 34 + 14 * p["op"]))
    part(c, face, MF, MFS, ML, 6, (9, 9))
    puff(c, _WH, MW, MS, ML, 6, 1.2, t)
    c.save()                                              # fiyonk
    c.translate(-32, -80)
    c.rotate(-18)
    for s in (-1, 1):
        part(c, path(("M", 0, 0), ("Q", s * 26, -30, s * 44, -18), ("Q", s * 48, 8, s * 40, 20), ("Q", s * 20, 18, 0, 0)), BLUE, BLUES, ML, 5, (3, 5))
    part(c, ov(0, 0, 11, 11), BLUE, BLUES, ML, 5, (3, 3))
    c.restore()
    c.drawPath(ov(62, 12, 9, 7), fill(C(0xb0587a)))
    mouth(c, 20, 32, 62, 30, p, ML, 5)
    c.drawPath(ov(-6, 26, 15, 10), fill(C(0xff7f94), p["blush"]))
    eye(c, 48, -14, 18, 23, p, MF, ML, 1, 5)
    eye(c, 8, -14, 22, 27, p, MF, ML, -1, 5)
    for k, a in ((0, -52), (1, -30)):                      # kirpik
        if p["lid"] < .8:
            c.save()
            c.translate(8 - 19 * p["big"], -24)
            c.rotate(a)
            c.drawLine(0, 0, -13, 0, pen(ML, 6))
            c.restore()
    brow(c, 50, -46, 13, p, ML, 1, 6)
    brow(c, 6, -50, 15, p, ML, -1, 6)
    if p.get("yag"): sapka(c, -6, -66, .84, YAG["M"][0], YAG["M"][1], ML, -8)
    if p["mess"]:
        splat(c, -4, -70, 48 * p["mess"], 9)
        if not p.get("clean"):
            splat(c, 34, 54, 15 * p["mess"], 2)
    c.restore()
    sx, sy = B(-20, -16)
    hx, hy = sx + 34 + p["hn"][0], sy + 50 + p["hn"][1]
    limb(c, (sx, sy), (hx, hy), 40, 38, 1, 16, MD, ML, 5)
    part(c, ov(hx, hy, 13, 13), MD, C(0x66548a), ML, 5, (3, 3))
    c.restore()


# ------------------------------------------------ PASTA + ARABA
def cherry(c, x, y, s=1.0):
    c.drawPath(path(("M", x, y - 14 * s), ("Q", x + 6 * s, y - 40 * s, x + 24 * s, y - 46 * s), close=False), pen(C(0x4d7a2a), 6 * s))
    part(c, ov(x, y, 20 * s, 19 * s), C(0xf0263e), C(0xb8122f), C(0x6d0d24), 5 * s, (5 * s, 5 * s))
    c.drawPath(ov(x - 7 * s, y - 7 * s, 5 * s, 4 * s), fill(C(0xffd5da)))


def _tier(c, w, h, y, shear, base, sh, line, drip, dsh, seed):
    x0 = shear * (-y)
    c.save()
    c.translate(x0, y)
    b = skia.Path()
    b.addRoundRect(skia.Rect.MakeLTRB(-w, -h, w, 0), 26, 26)
    part(c, b, base, sh, line, 6, (22, 4))
    c.save()
    c.clipPath(b, skia.ClipOp.kIntersect, True)
    d, n = [("M", -w - 10, -h - 20), ("L", -w - 10, -h * .5)], int(w / 24)
    st = (2 * w + 20) / n
    for k in range(n):
        xa = -w - 10 + k * st
        ln = -h * .5 + (h * (.30 if (k + seed) % 3 == 0 else .12 if (k + seed) % 3 == 1 else .0))
        d += [("C", xa + 3, ln + 18, xa + st - 6, ln + 18, xa + st, -h * .55)]
    d += [("L", w + 10, -h - 20)]
    dp = path(*d)
    c.drawPath(dp, pen(line, 9))
    c.drawPath(dp, fill(drip))
    for k in range(int(w / 9)):                             # sekerler
        xx, yy = -w + 14 + (k * 47 + seed * 31) % (2 * w - 28), -h + 12 + (k * 29) % (h * .32)
        c.save()
        c.translate(xx, yy)
        c.rotate(k * 67)
        c.drawLine(-6, 0, 6, 0, pen(C((0x46b4f0, 0xffd83d, 0xffffff, 0x7ddf6a)[k % 4]), 6))
        c.restore()
    c.restore()
    c.drawPath(ov(-w * .45, -h + 12, w * .22, 5), fill(C(0xffffff), .75))
    c.restore()


def cake(c, x, y, s=1.0, shear=0.0, sq=0.0, top=True, rot=0, candle=True, hole=False):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s * (1 + .5 * sq), s * (1 - sq))
    ln = C(0x8d3b67)
    _tier(c, 132, 92, 0, shear, C(0xfff0d2), C(0xf1cfa0), ln, C(0xff8fbf), C(0xe96aa3), 0)
    if not hole:
        _tier(c, 88, 78, -90, shear, C(0xfff0d2), C(0xf1cfa0), ln, C(0xffffff), C(0xe8e0f5), 1)
        for k in range(-3, 4):
            xx = shear * 172 + k * 25
            part(c, ov(xx, -170 + abs(k) * 1.5, 15, 13), C(0xffb3d1), C(0xff8fbf), ln, 4, (3, 4))
        if top:
            cherry(c, shear * 196, -194)
    c.restore()


def wagon(c, x, y, s=1.0, roll=0.0, rot=0.0, handle=30, hop=0):
    """y: zemin. kasa ustu y-92."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(rot)
    c.translate(0, -hop)
    ln = C(0x6b1730)
    c.save()
    c.translate(160, -66)
    c.rotate(-handle)
    c.drawLine(0, 0, 118, 0, pen(ln, 20))
    c.drawLine(0, 0, 118, 0, pen(C(0x9aa4b8), 9))
    c.drawLine(118, -24, 118, 24, pen(ln, 24))
    c.drawLine(118, -24, 118, 24, pen(C(0x3a3550), 12))
    c.restore()
    t = path(("M", -172, -96), ("L", 172, -96), ("Q", 176, -40, 150, -38), ("L", -150, -38), ("Q", -176, -40, -172, -96))
    part(c, t, C(0xf5404f), C(0xc42743), ln, 7, (10, 12))
    c.drawLine(-150, -78, 60, -78, pen(C(0xff9aa0), 8))
    for wx in (-104, 104):
        c.save()
        c.translate(wx, -36 + hop * .4)
        c.rotate(roll)
        part(c, ov(0, 0, 36, 36), C(0x3a3550), C(0x3a3550), C(0x211c33), 5)
        c.drawPath(ov(0, 0, 21, 21), fill(C(0xffd83d)))
        for a in range(0, 180, 60):
            c.save()
            c.rotate(a)
            c.drawLine(-19, 0, 19, 0, pen(C(0xc98a12), 6))
            c.restore()
        c.drawCircle(0, 0, 7, fill(C(0xffffff)))
        c.restore()
    c.restore()


def run(ph, stride=70, lift=62, roll=34):
    """Kosu dongusu: ph tur sayisi. Donus: ayak konumlari + kalca sekmesi"""
    def foot(q):
        a = q * P2
        s = math.sin(a)
        return (stride * math.cos(a), -lift * max(0, s) - 6 * max(0, s)), (roll * max(0, s) * (1.2 if math.cos(a) < 0 else -.6)) + (12 * max(0, -math.cos(a)))
    (fn, r1), (ff, r2) = foot(ph), foot(ph + .5)
    return dict(fn=fn, fnr=r1, ff=ff, ffr=r2, hip=(0, -16 * abs(math.sin(ph * P2)) - 4))
