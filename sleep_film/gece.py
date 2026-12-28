"""H22 'I Can't Sleep': gece isigi, yeni mekanlar ve esyalar."""
from dekor import *
E["uyku"] = dict(lid=.97, op=0, smile=.55, browh=2, low=0)
E["korku"] = dict(smile=-.6, op=.12, big=1.2, pup=.55, browh=20, brow=-14)
E["huzur"] = dict(smile=.9, op=0, lid=.35, low=.15, browh=4)
E["mahcup"] = dict(smile=.3, op=0, lid=.15, brow=-10, browh=6, look=(-.3, .5))
AH = C(0x7a4a22); ILIK = 0xfff0c8


# ------------------------------------------------ isik
def _hex(a, b, k):
    return sum(int(lerp((a >> s) & 255, (b >> s) & 255, k)) << s for s in (16, 8, 0))


def isikli(c, ortam=0x7a84d8, L=(), k=1.0):
    """sahnenin uzerine isik haritasi (carpma). L: ('r', x, y, r, renk) yuvarlak | ('k', x, y, aci, boy, yari_aci, renk) fener huzmesi"""
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply))
    c.drawRect(R_(-4000, -4000, 6000, 6000), fill(C(_hex(0xffffff, ortam, k))))
    for l in L:
        if l[0] == "r":
            _, x, y, r, col = l
            if r > 1:
                c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(col), C(col, 190), C(col, 0)], [0, .45, 1])))
        else:
            _, x, y, a, boy, w, col = l
            if boy > 1:
                c.drawPath(huzme(x, y, a, boy, w), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16),
                           Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), boy, [C(col), C(col, 235), C(col, 0)], [0, .7, 1])))
    c.restore()


def huzme(x, y, a, boy, w):
    p = skia.Path(); p.moveTo(x, y)
    for k in range(13):
        q = math.radians(a - w + 2 * w * k / 12)
        p.lineTo(x + boy * math.cos(q), y + boy * math.sin(q))
    p.close(); return p


def isin(c, x, y, a, boy, w, al=.16):
    """gorunur huzme (sari toz)"""
    c.drawPath(huzme(x, y, a, boy, w), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), boy, [C(0xfff6c0, 255 * al * 1.6), C(0xfff6c0, 0)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))


def fener(c, x, y, a, s=1.0, on=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    ln = C(0x7d1730)
    part(c, rr(-62, -15, 18, 15, 8), C(0xff5f6e), C(0xd93a50), ln, 5, (0, 6)); part(c, path(("M", 14, -15), ("L", 44, -27), ("L", 44, 27), ("L", 14, 15)), C(0xffc93c), C(0xe8a91e), ln, 5, (0, 6))
    c.drawPath(ov(46, 0, 8, 25), fill(C(0xfffbe0 if on else 0x9a92a8))); c.drawPath(ov(46, 0, 8, 25), pen(ln, 5)); c.drawCircle(-24, -10, 5, fill(C(0xffffff)))
    c.restore()


def golge_kat(c, al=.62, col=0x1a1c4e):
    """bu katmanda cizilen her sey tek renk golge olur; ...; c.restore()"""
    p = skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(col), skia.BlendMode.kSrcIn), MaskFilter=None); p.setAlphaf(al)
    c.saveLayer(None, p)


def horul(c, x, y, g, s=1.0, z=True):
    """burundan balon + Z harfleri; 60 karelik nefes"""
    u = (g % 60) / 60; r = (10 + 34 * math.sin(math.pi * u) ** 1.0) * s
    c.drawCircle(x + r * .7, y + r * .3, r, fill(C(0xd8f4ff), .55)); c.drawCircle(x + r * .7, y + r * .3, r, pen(C(0x6fb0d8), 4 * s)); c.drawPath(ov(x + r * .4, y - r * .1, r * .2, r * .28, 30), fill(C(0xffffff), .9))
    if z:
        for k in range(3):
            v = (g / 70 + k / 3) % 1
            c.save(); c.setMatrix(c.getTotalMatrix())
            word(c, "Z", x + (40 + 130 * v + 14 * math.sin(v * 7 + k)) * s, y - (50 + 210 * v) * s, (44 + 52 * v) * s * min(1, 6 * v) * min(1, 5 * (1 - v)), 0xffffff, 0x43276e, 10, 12 * s); c.restore()


def ates(c, f, n=40, x0=-100, x1=2020, y0=100, y1=1000, s=1.0, k0=0, al=1.0):
    """uzak ates bocekleri: suzulen isik noktalari"""
    for k in range(n):
        x = x0 + (x1 - x0) * rnd(k + k0, 1) + 60 * math.sin(f * .02 * (1 + rnd(k, 2)) + k); y = y0 + (y1 - y0) * rnd(k + k0, 3) + 40 * math.sin(f * .03 + k * 1.7)
        z = (.45 + .55 * math.sin(f * .11 + k * 2.1) ** 2) * al; r = (5 + 6 * rnd(k, 4)) * s
        c.drawCircle(x, y, r * 5, fill(C(0xffe97a), .10 * z)); c.drawCircle(x, y, r * 2.6, fill(C(0xffef9a), .28 * z)); c.drawCircle(x, y, r, fill(C(0xfffbd8), z))


# ------------------------------------------------ esyalar
def takla_yildiz(c, x, y, r, col=0xffffff, a=1.0):
    p = skia.Path()
    for k in range(10):
        q = -math.pi / 2 + k * math.pi / 5; R = r if k % 2 == 0 else r * .46
        (p.lineTo if k else p.moveTo)(x + R * math.cos(q), y + R * math.sin(q))
    p.close(); c.drawPath(p, fill(C(col), a))


YT = {"B": (0xa8ec6a, 0x7cc944), "P": (0xffd83d, 0xf0b01e), "M": (0xffa3cc, 0xe87aae), "T": (0x7fb4ff, 0x4f8de0)}


def yatak_arka(c, x, y, s=1.0, bos=False, kirik_=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x6a4228)
    part(c, path(("M", -170, 0), ("L", -170, -270), ("Q", -170, -300, -140, -300), ("Q", 0, -370, 140, -300), ("Q", 170, -300, 170, -270), ("L", 170, 0)), C(0xd99a5a), C(0xb97a3c), ln, 7, (14, 10))
    c.drawPath(path(("M", 0, -250), ("C", -40, -284, -30, -322, 0, -298), ("C", 30, -322, 40, -284, 0, -250)), fill(C(0xfff0d0)))
    part(c, rr(-158, -170, 158, -20, 26), C(0xffffff), C(0xdfe3f5), ln, 6, (10, 8)); part(c, rr(-122, -236, 122, -150, 40), C(0xffffff), C(0xdfe6fb), C(0x8a86b0), 6, (8, 12))
    c.restore()


def yatak_on(c, x, y, w, s=1.0, sis=0.0, f=0):
    """battaniye + ayaklar; oyuncunun onunde. sis: altinda titreyen tumsek"""
    a, b = YT[w]
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x5a3f7a)
    for k in (-150, 150):
        c.drawLine(k, -30, k, 0, pen(C(0x6a4228), 34)); c.drawLine(k, -30, k, 0, pen(C(0xb97a3c), 20))
    t = -166 - 70 * sis + 4 * sis * math.sin(f * 2.3)
    q = path(("M", -174, -22), ("L", -174, -150), ("Q", -120, t - 14, 0, t), ("Q", 120, t - 14, 174, -150), ("L", 174, -22), ("Q", 87, -8, 0, -22), ("Q", -87, -8, -174, -22))
    part(c, q, C(a), C(b), ln, 7, (12, 12))
    c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for i in range(-3, 4):
        for j in range(2):
            takla_yildiz(c, i * 58 + 29 * j, -98 + 48 * j, 14, 0xffffff, .75)
    c.drawPath(path(("M", -180, -150), ("Q", -120, t - 14, 0, t), ("Q", 120, t - 14, 180, -150), ("L", 180, -118), ("Q", 120, t + 20, 0, t + 34), ("Q", -120, t + 20, -180, -118)), fill(C(0xffffff)))
    c.restore(); c.restore()


def bardak(c, x, y, s, yas=99, sig=0):
    """su bardagi; yas: gumburtuden beri kare (halkalar)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x4a78a8); v = 5 * math.exp(-yas / 6) * math.sin(yas * 2.4)
    q = path(("M", -46, -130 + v), ("L", -36, 0), ("L", 36, 0), ("L", 46, -130 - v))
    c.drawPath(q, fill(C(0xe6f7ff), .55)); w = path(("M", -43, -92 + v), ("L", -36, -4), ("L", 36, -4), ("L", 43, -92 - v)); c.drawPath(w, fill(C(0x7fd0f5), .85))
    c.drawPath(ov(0, -92, 43, 11), fill(C(0xb8ecff)))
    if yas < 26:
        c.save(); c.clipPath(ov(0, -92, 42, 11), skia.ClipOp.kIntersect, True)
        for k in range(3):
            u = yas / 14 - .28 * k
            if 0 < u < 1.4:
                c.drawPath(ov(0, -92, 44 * u, 11 * u), pen(C(0xffffff, 255 * cl(1.5 - u)), 4))
        c.restore()
        for k in range(4):
            h = 60 * math.sin(math.pi * cl(yas / 14)) * (.5 + rnd(k, 3))
            if 0 < yas < 14:
                c.drawCircle(-24 + 16 * k, -98 - h, 6, fill(C(0x9fe2ff)))
    c.drawPath(q, pen(ln, 6)); c.drawPath(ov(0, -130, 46, 12), pen(ln, 6)); c.drawLine(-26, -108, -20, -22, pen(C(0xffffff, 210), 7))
    c.restore()


def komodin(c, x, y, s=1.0, yas=99, lamba=1.0, bar=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x6a4228)
    part(c, rr(-92, -186, 92, 0, 14), C(0xe8b07c), C(0xc98a58), ln, 6, (10, 8)); c.drawRect(R_(-104, -198, 104, -178), fill(C(0xf5cfa0))); c.drawPath(rr(-104, -198, 104, -178, 6), pen(ln, 6))
    c.drawPath(rr(-70, -150, 70, -88, 8), pen(C(0xb97a3c), 7)); c.drawCircle(0, -118, 9, fill(C(0xffd83d))); c.drawPath(rr(-70, -72, 70, -18, 8), pen(C(0xb97a3c), 7)); c.drawCircle(0, -44, 9, fill(C(0xffd83d)))
    c.drawLine(-46, -200, -46, -262, pen(ln, 16)); part(c, path(("M", -100, -256), ("L", -76, -346), ("L", -16, -346), ("L", 8, -256)), C(_hex(0xb9a26a, 0xfff0a0, lamba)), C(_hex(0x9a8656, 0xffd86a, lamba)), ln, 6, (8, 0))
    if bar:
        bardak(c, 48, -200, .78, yas)
    c.restore()


def mont(c, x, y, s=1.0, f=0, dus=0.0):
    """askidaki tuylu mont: iki kanca boynuz gibi"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x4a2f22)
    c.drawLine(0, 0, 0, -520, pen(ln, 30)); c.drawLine(0, 0, 0, -520, pen(C(0xb97a3c), 16))
    for k in (-1, 1):
        q = path(("M", 0, -470), ("Q", k * 70, -480, k * 78, -560), close=False); c.drawPath(q, pen(ln, 28)); c.drawPath(q, pen(C(0xb97a3c), 14)); c.drawLine(k * 4, -10, k * 74, 0, pen(ln, 26)); c.drawLine(k * 4, -10, k * 74, 0, pen(C(0xb97a3c), 13))
    if not dus:
        mont_govde(c, 0, -480, 1, f)
    c.restore()


def mont_govde(c, x, y, s=1.0, f=0, kol=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x4a2f22)
    tuy = lambda L: puff(c, L, C(0xa8703f), C(0x8a5530), ln, 6, 1.5, f)
    puff = T.puff
    for k in (-1, 1):
        a = k * (.45 + kol)
        tuy([(k * 84 + math.sin(a) * 46 * j, 60 + math.cos(a) * 46 * j, 38 - 2 * j) for j in range(5)])
    tuy([(dx, dy, 56) for dy in (60, 130, 200, 270, 330) for dx in (-58, 0, 58)])
    tuy([(dx, 12 + abs(dx) * .1, 30) for dx in (-70, -35, 0, 35, 70)])
    for yy in (110, 180, 250):
        part(c, ov(6, yy, 14, 14), C(0xffd83d), C(0xe8a91e), ln, 5, (3, 3))
    c.restore()


def terlik(c, x, y, s=1.0, f=0, goz=1.0, face=1):
    """tavsan terlik (pembe, uzun kulak, dugme goz)"""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    ln = C(0x7a3f66)
    for k, a in ((-6, -16), (22, 10)):
        c.save(); c.translate(k, -58); c.rotate(a + 5 * math.sin(f * .2 + k)); part(c, ov(0, -44, 15, 46), C(0xffc4dd), C(0xf09fc4), ln, 6, (4, 4)); c.drawPath(ov(1, -40, 6, 30), fill(C(0xff8fbf))); c.restore()
    part(c, path(("M", -92, 0), ("C", -108, -40, -70, -60, -46, -44), ("C", -30, -90, 50, -92, 74, -44), ("C", 92, -20, 80, 0, 70, 0)), C(0xffc4dd), C(0xf09fc4), ln, 6, (6, 8))
    c.drawPath(ov(-62, -42, 24, 10, -8), fill(C(0x9a4f7a)))
    for k in (12, 48):
        c.drawCircle(k, -42, 12, fill(C(0x2b2140))); c.drawCircle(k + 4, -47, 5 * goz, fill(C(0xffffff)))
    c.drawPath(ov(34, -26, 7, 5), fill(C(0xff5f8f))); c.drawLine(34, -20, 34, -12, pen(ln, 4))
    c.restore()


def tencere(c, x, y, s=1.0, f=0, kasik_=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x2b4a78)
    c.drawPath(ov(0, -104, 104, 22), fill(C(0x2f6fb0))); c.drawPath(ov(0, -104, 104, 22), pen(ln, 10))
    if kasik_:
        kasik(c, 46 * math.cos(f * .2), -96, 24 * math.cos(f * .2), .82)
    part(c, path(("M", -104, -104), ("L", -94, -14), ("Q", -90, 0, -70, 0), ("L", 70, 0), ("Q", 90, 0, 94, -14), ("L", 104, -104), ("Q", 0, -66, -104, -104)), C(0x59a8f0), C(0x2f7fd0), ln, 6, (12, 6))
    for k in (-1, 1):
        c.drawPath(path(("M", k * 102, -76), ("Q", k * 140, -76, k * 134, -52), ("Q", k * 126, -40, k * 98, -46), close=False), pen(ln, 16))
    c.restore()


def kopuk(c, x, y, r, n=9, seed=0, f=0, al=1.0):
    for k in range(n):
        a = k * 2.4; d = r * (k / n) ** .5; z = r * (.30 + .28 * rnd(k, seed)); px, py = x + d * math.cos(a) * 1.25 + 3 * math.sin(f * .2 + k), y + d * math.sin(a) * .8
        c.drawCircle(px, py, z, fill(C(0xffffff), al)); c.drawCircle(px, py, z, pen(C(0xa8cff0, 170 * al), 4)); c.drawPath(ov(px - z * .35, py - z * .35, z * .2, z * .13, -30), fill(C(0xffffff)))


def firca(c, x, y, rot, s=1.0, col=0xff6f91):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ln = C(0x5a3f7a)
    c.drawLine(0, 0, 0, 190, pen(ln, 28)); c.drawLine(0, 0, 0, 190, pen(C(col), 15)); part(c, rr(-13, -70, 13, 10, 10), C(col), C(col, 200), ln, 5); part(c, rr(-42, -66, -13, 2, 6), C(0xffffff), C(0xdfe6fb), ln, 5, (4, 4))
    c.restore()


def damla(c, x, y, f, n=14, r=300, col=0x8fe0ff):
    for k in range(n):
        u = (f / 16 + rnd(k, 2)) % 1; a = rnd(k, 1) * P2
        c.drawPath(ov(x + r * u * math.cos(a), y + r * .7 * u * math.sin(a) + 90 * u * u, 13 * (1 - u * .6), 9 * (1 - u * .6), math.degrees(a)), fill(C(col), 1 - u * .6))


def kalp(c, x, y, s, col=0xff5f8f, a=1.0):
    c.drawPath(path(("M", x, y + 34 * s), ("C", x - 62 * s, y - 6 * s, x - 34 * s, y - 54 * s, x, y - 18 * s), ("C", x + 34 * s, y - 54 * s, x + 62 * s, y - 6 * s, x, y + 34 * s)), fill(C(col), a))


# ------------------------------------------------ mekanlar
def gecepencere(c, x, y, w, h, f, perde=.0, col=0x9fd0ff, mr=62, ax=.16, ay_=-.12, ic=None):
    """aylı pencere"""
    def d():
        c.drawRect(R_(x - w, y - h, x + w, y + h), grad(y - h / 2, y + h / 2, 0x2c2f86, 0x7a63c4))
        for k in range(16):
            c.drawCircle(x - w / 2 + w * rnd(k, 21), y - h / 2 + h * .7 * rnd(k, 22), 2.4 + 2.6 * rnd(k, 23), fill(C(0xfff6d0), .5 + .5 * abs(math.sin(f * .07 + k))))
        ay(c, x + w * ax, y + h * ay_, mr); c.drawPath(ov(x - w * .2, y + h * .62, w * .7, h * .36), fill(C(0x3f6f8f))); c.drawPath(ov(x + w * .4, y + h * .66, w * .6, h * .34), fill(C(0x355f82)))
        if ic: ic()
    pencere(c, x, y, w, h, f, d, perde, col, True)


def m_oda(c, f, kapi=0.0, kapida=None, askı=1, ay_=1.0, yas=99, lamba=0.0, alt=0.0):
    """Momo'nun yatak odasi; zemin 900. kapi x 1600-1860. alt: kapi altindaki isik"""
    c.drawRect(R_(-900, -900, W + 900, 860), grad(0, 860, 0xbfd4ff, 0xe6dcff))
    for i in range(-6, 21):
        for j in range(-5, 7):
            takla_yildiz(c, i * 150 + 75 * (j % 2), j * 130 + 30, 17, 0xffffff, .55)
    c.drawRect(R_(-900, 850, W + 900, H + 900), grad(850, 1080, 0xe8b890, 0xc99468))
    for k in range(12):
        c.drawLine(-900, 880 + k * k * 9, W + 900, 880 + k * k * 9, pen(C(0xc08a5c), 5))
    c.drawRect(R_(-900, 836, W + 900, 858), fill(C(0xffffff)))
    gecepencere(c, 620, 300, 360, 300, f)
    c.drawPath(ov(900, 1010, 720, 66), fill(C(0xb79cf5))); c.drawPath(ov(900, 1010, 620, 50), fill(C(0xd9caff)))
    x0, x1, yt = 1600, 1860, 320                               # kapi
    c.drawRect(R_(x0 - 26, yt - 26, x1 + 26, 858), fill(C(0xffffff)))
    c.save(); c.clipRect(R_(x0, yt, x1, 858)); c.drawRect(R_(x0, yt, x1, 858), grad(yt, 858, 0xffe6a8, 0xffcf86))
    if kapida: kapida()
    c.restore()
    w = (x1 - x0) * (1 - .84 * kapi)
    part(c, rr(x1 - w, yt, x1, 850 if alt else 858, 6), C(0xff9d8a), C(0xe87a6a), C(0x8a3a50), 6, (0, 0))
    if kapi < .5:
        for yy in (yt + 44, yt + 280):
            c.drawPath(rr(x1 - w + 36, yy, x1 - 36, yy + 190, 14), pen(C(0xe87a6a), 9))
    c.drawCircle(x1 - w + 26, 610, 15, fill(C(0xffd83d))); c.drawCircle(x1 - w + 26, 610, 15, pen(C(0x8a3a50), 5))
    if alt:
        c.drawRect(R_(x0 + 4, 846, x1 - 4, 860), fill(C(0xfff0a0), alt))
    if askı:
        mont(c, 130, 900, 1.0, f)


YX = dict(B=390, P=760, M=1130)                                # yatak yerleri


def yk_kes(c, y):
    """yatagin altindan ayak sarkmasin; ...; c.restore()"""
    c.save(); c.clipRect(R_(-4000, -4000, 6000, y - 26))


def yatakta(c, q, w, e, s=1.1, x=None, y=930, h=0, dy=0, sis=0.0, ys=1.0, **kw):
    """oyuncu yatakta: arka + oyuncu + battaniye"""
    x = YX[w] if x is None else x
    yatak_arka(c, x, y - h, ys)
    if e:
        yk_kes(c, y - h); A(c, q, w, x - (30 if w == "M" else 0), y - h + {"P": -100, "M": 0, "B": -128, "T": 0}[w] + dy, s, e, golge=False, **kw); c.restore()
    yatak_on(c, x, y - h, w, ys, sis, q.f)


def m_banyo(c, f):
    c.drawRect(R_(-900, -900, W + 900, 880), grad(0, 860, 0xc9f3f0, 0xe9fbff))
    for x in range(-900, W + 900, 110):
        c.drawLine(x, -900, x, 880, pen(C(0xa8dfe0), 5))
    for y in range(-880, 880, 110):
        c.drawLine(-900, y, W + 900, y, pen(C(0xa8dfe0), 5))
    c.drawRect(R_(-900, 440, W + 900, 474), fill(C(0xff9ec4)))
    c.drawRect(R_(-900, 870, W + 900, H + 900), grad(870, 1080, 0x9fd0f5, 0x6fa8dd))
    for k in range(-14, 30):
        c.drawLine(960 + (k * 150 - 960), 870, 960 + (k * 150 - 960) * 1.7, H + 200, pen(C(0x86bce8), 5))
    gecepencere(c, 330, 250, 260, 220, f, None)
    ln = C(0x6a5a9c)                                           # kuvet
    part(c, path(("M", 1330, 640), ("Q", 1340, 890, 1430, 890), ("L", 1800, 890), ("Q", 1890, 890, 1900, 640)), C(0xffffff), C(0xd9e2f7), ln, 7, (14, 10)); c.drawLine(1316, 640, 1914, 640, pen(ln, 40)); c.drawLine(1316, 640, 1914, 640, pen(C(0xffffff), 26))
    for k in (1430, 1800):
        part(c, ov(k, 906, 24, 20), C(0xffd83d), C(0xe8a91e), ln, 5)
    kopuk(c, 1610, 620, 190, 13, 3, f)
    part(c, ov(1500, 560, 40, 32), C(0xffd83d), C(0xf0b01e), ln, 5, (6, 6)); part(c, ov(1528, 526, 24, 23), C(0xffd83d), C(0xf0b01e), ln, 5, (4, 4)); c.drawCircle(1536, 520, 4, fill(ln)); part(c, ov(1554, 530, 13, 7), C(0xff8a2a), C(0xe0641a), ln, 4)
    part(c, rr(690, 130, 1190, 500, 40), C(0xffc93c), C(0xe8a91e), ln, 7, (10, 10)); c.drawPath(rr(716, 156, 1164, 474, 26), grad(156, 474, 0xe6faff, 0xb8e6fa)); c.drawPath(path(("M", 770, 440), ("L", 900, 170), ("L", 950, 170), ("L", 820, 440)), fill(C(0xffffff), .5))


def lavabo(c, x, y, su=0.0, f=0):
    ln = C(0x6a5a9c)
    part(c, path(("M", x - 60, y), ("L", x - 44, y - 200), ("L", x + 44, y - 200), ("L", x + 60, y)), C(0xffffff), C(0xd9e2f7), ln, 7, (12, 4))
    if su:
        c.drawLine(x, y - 340, x, y - 270, pen(C(0x7fd0f5), 18))
    part(c, path(("M", x - 190, y - 290), ("Q", x - 160, y - 180, x - 60, y - 180), ("L", x + 60, y - 180), ("Q", x + 160, y - 180, x + 190, y - 290)), C(0xffffff), C(0xd9e2f7), ln, 7, (14, 10))
    c.drawLine(x - 200, y - 290, x + 200, y - 290, pen(ln, 34)); c.drawLine(x - 200, y - 290, x + 200, y - 290, pen(C(0xffffff), 21))
    q = path(("M", x + 90, y - 300), ("L", x + 90, y - 350), ("Q", x + 90, y - 390, x + 40, y - 390), ("Q", x, y - 390, x, y - 350), close=False); c.drawPath(q, pen(ln, 32)); c.drawPath(q, pen(C(0xc7cede), 19))


def m_gece(c, cm, f, ayx=1500, ayy=210, ayr=110, ev=None, patika=True, aydin=1.0, agac=True):
    """gece cayiri / patika; cm kamera kaymasi"""
    sky(c, 0x1f2266, 0x3f3f9c, 0x7a63c4); yildiz(c, f, 90, 560); ay(c, ayx, ayy, ayr)
    for k, x in strip(cm, .05, 620):
        cloud(c, x, 130 + 160 * rnd(k, 1), .7 + .4 * rnd(k, 2), 0x8a86d8, .5, 0x6f6cc0)
    hills(c, cm * .15, 660, 200, 430, 0x4d56a8, 0x3f4796); hills(c, cm * .35, 770, 150, 320, 0x3a6a90, 0x2f5a7f, 1)
    if agac:
        for k, x in strip(cm, .35, 270):
            tree(c, x, hy(x, cm * .35, 770, 150, 320, 1) + 22, .75 + .35 * rnd(k, 5), 0x3f7f96, 0x2f6580, 0x3f3a66, kind=0 if rnd(k, 4) < .6 else 1)
    if ev: ev()
    grass(c, cm, 800, 0x5aa58c, 0x35706f, (0xffb3dd, 0xe8e0ff, 0xfff0a8))
    if patika:
        path_road(c, 862, cam=cm, col=0xb9a8d8, dk=0x9a88c0)


def thev_dis(c, x, y, s=1.0, isikv=1.0):
    """Thumpy'nin kocaman evi (yesil cati, ayak seklinde paspas)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ln = C(0x3a3560)
    part(c, path(("M", -330, 0), ("L", -330, -430), ("L", 330, -430), ("L", 330, 0)), C(0xf5dcae), C(0xd9b882), ln, 7, (30, 0))
    part(c, path(("M", -410, -400), ("Q", -200, -480, -110, -680), ("Q", 0, -730, 110, -680), ("Q", 200, -480, 410, -400)), T.TB, T.TS, ln, 7, (28, 10))
    for k, (px, py) in enumerate(((-190, -560), (0, -712), (190, -560))):
        T.spike(c, px, py, (-34, 0, 34)[k], 1.7)
    part(c, path(("M", -110, 0), ("L", -110, -240), ("Q", 0, -370, 110, -240), ("L", 110, 0)), C(0xff9d3c), C(0xe87a24), ln, 7, (10, 8)); c.drawCircle(70, -130, 13, fill(C(0xffd83d)))
    for wx in (-226, 226):
        part(c, rr(wx - 62, -300, wx + 62, -160, 16), C(_hex(0x54609c, 0xffe88a, isikv)), C(_hex(0x46508a, 0xffd45a, isikv)), ln, 7); c.drawLine(wx, -300, wx, -160, pen(ln, 7)); c.drawLine(wx - 62, -230, wx + 62, -230, pen(ln, 7))
    c.restore()


def m_thev(c, f, perde=1.0, disari=None, golge=None):
    """Thumpy'nin odasi: her sey dev. pencere ortada (960, 380), 620x440"""
    c.drawRect(R_(-900, -900, W + 900, 860), grad(0, 860, 0xffdba0, 0xffeccb))
    for i in range(-5, 16):
        c.save(); c.translate(i * 190 + 40, 120 + 210 * (i % 3)); c.rotate(-20 + 30 * (i % 2)); c.scale(.62, .62)
        c.drawPath(ov(0, 20, 40, 54), fill(C(0xffc98a), .8))
        for k in (-1, 0, 1):
            c.drawPath(ov(k * 28, -46 + 8 * abs(k), 13, 17), fill(C(0xffc98a), .8))
        c.restore()
    c.drawRect(R_(-900, 860, W + 900, H + 900), grad(860, 1080, 0xb98a68, 0x94684c)); c.drawRect(R_(-900, 842, W + 900, 866), fill(C(0xfff6e0)))
    for k in range(12):
        c.drawLine(-900, 890 + k * k * 9, W + 900, 890 + k * k * 9, pen(C(0x94684c), 5))
    x, y, w, h = 960, 380, 620, 440
    def d():
        c.drawRect(R_(x - w, y - h, x + w, y + h), grad(y - h / 2, y + h / 2, 0x2c2f86, 0x8a6fd0))
        for k in range(30):
            c.drawCircle(x - w / 2 + w * rnd(k, 31), y - h / 2 + h * .75 * rnd(k, 32), 2.6 + 3 * rnd(k, 33), fill(C(0xfff6d0), .5 + .5 * abs(math.sin(f * .07 + k))))
        ay(c, x + 170, y - 90, 66); c.drawPath(ov(x - 120, y + 270, 420, 150), fill(C(0x3f7f8a))); c.drawPath(ov(x + 260, y + 280, 380, 150), fill(C(0x35707f)))
        if disari: disari()
    pencere(c, x, y, w, h, f, d, None, 0, True)
    ln = C(0x8a3a50)
    for s in (-1, 1):                                          # perde: kapaliyken tek duz yuzey
        xa, xb = x + s * (w / 2 + 70), x + s * lerp(w / 2 - 10, 0, perde)
        q = path(("M", xa, y - h / 2 - 50), ("L", xb, y - h / 2 - 50), ("L", xb, y + h / 2 + 54), ("L", xa, y + h / 2 + 54))
        part(c, q, C(0xffe0a0), C(0xf0c070), ln, 6, (6 * s, 0))
        c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
        for k in range(6):
            xx = lerp(xa, xb, (k + .5) / 6); c.drawLine(xx, y - h, xx + 5 * math.sin(f * .06 + k), y + h, pen(C(0xf0c070), 6))
        c.restore()
    if golge: golge()
    c.drawLine(x - w / 2 - 110, y - h / 2 - 56, x + w / 2 + 110, y - h / 2 - 56, pen(C(0x6a4228), 26))


def dev_yatak_arka(c, x=430, y=980):
    ln = C(0x6a4228)
    part(c, path(("M", x - 420, y), ("L", x - 420, y - 470), ("Q", x - 400, y - 560, x - 200, y - 560), ("L", x + 200, y - 560), ("Q", x + 400, y - 560, x + 420, y - 470), ("L", x + 420, y)), C(0xb97a4a), C(0x99602f), ln, 9, (20, 16))
    part(c, rr(x - 390, y - 300, x + 390, y - 40, 40), C(0xffffff), C(0xdfe3f5), ln, 8, (14, 12)); part(c, rr(x - 340, y - 430, x + 340, y - 260, 70), C(0xffffff), C(0xdfe6fb), C(0x8a86b0), 7, (12, 16))


def dev_yatak_on(c, x=430, y=980, sis=0.0, f=0, ust=-250):
    ln = C(0x2f4f8a); t = ust + 6 * math.sin(f * .06)
    q = path(("M", x - 430, y - 30), ("L", x - 430, y + ust + 40), ("Q", x - 220, y + t - 40, x, y + t), ("Q", x + 220, y + t - 40, x + 430, y + ust + 40), ("L", x + 430, y - 30), ("Q", x + 215, y - 6, x, y - 30), ("Q", x - 215, y - 6, x - 430, y - 30))
    part(c, q, C(0x7fb4ff), C(0x4f8de0), ln, 8, (16, 14))
    c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for i in range(-4, 5):
        for j in range(3):
            takla_yildiz(c, x + i * 104 + 52 * (j % 2), y + ust + 100 + 62 * j, 21, 0xffffff, .7)
    c.drawPath(path(("M", x - 440, y + ust + 40), ("Q", x - 220, y + t - 40, x, y + t), ("Q", x + 220, y + t - 40, x + 440, y + ust + 40), ("L", x + 440, y + ust + 84), ("Q", x + 220, y + t + 8, x, y + t + 46), ("Q", x - 220, y + t + 8, x - 440, y + ust + 84)), fill(C(0xffffff)))
    c.restore()
