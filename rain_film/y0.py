"""Acilis + 1. sarki: Rain, Rain, Go Away + agacin cevresinde kovalamaca"""
from yagmur import *
from zaman import S, V
KG = 985                                                        # y1'den alinmaz: y1 once yuklenirse cekim sirasi bozulur


def ustu(w, x, y, s, face=1):
    return x + face * {"T": 62, "P": 24, "M": 48, "B": 0}[w] * s, y - TEPE[w] * s + 14, y - TEPE[w] * s - 205


def vur(b, per=1.0): return math.exp(-((b % per) / per) * 5)


def sezlong(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); ln = C(0x7a4a22)
    for a, b in ((-110, -80), (120, 90)): c.drawLine(a, -70, b, 0, pen(ln, 24)); c.drawLine(a, -70, b, 0, pen(C(0xd99a5a), 12))
    part(c, path(("M", -190, -250), ("L", -150, -262), ("L", -84, -96), ("L", 190, -96), ("L", 190, -58), ("L", -120, -58)), C(0xffffff), C(0xdfe3f5), ln, 7, (4, 8))
    for k in range(4): c.drawLine(-50 + 60 * k, -90, -50 + 60 * k, -64, pen(C(0xff6f91), 20))
    for k in range(3): c.drawLine(-172 + 25 * k, -228 + 60 * k, -146 + 25 * k, -236 + 60 * k, pen(C(0xff6f91), 20))
    c.restore()


def gunes_pip(c, q, x, y, s=1.0, e="huzur", **kw):
    """Pip kupkuru, sezlongda gunesleniyor"""
    c.drawPath(ov(x, y + 6, 210 * s, 24 * s), fill(C(0x2f7a4a), .22)); sezlong(c, x, y, s)
    A(c, q, "P", x + 10 * s, y - 92 * s, 1.15 * s, e, golge=False, lean=-12, hrot=-6, **{"dans": False, **kw}); gozluk(c, "P", x - 8 * s, y - 92 * s, 1.15 * s)


def mantar(c, x, y, s=1.0, on=False, sq=0.0):
    """dev mantar: once sap (arka), sonra on=True ile sapka"""
    c.save(); c.translate(x, y); c.scale(s * (1 + .5 * sq), s * (1 - sq)); ln = C(0x8a2a3a)
    if not on:
        part(c, path(("M", -62, -300), ("Q", -40, -120, -84, 0), ("Q", 0, 26, 84, 0), ("Q", 40, -120, 62, -300)), C(0xfff3dc), C(0xe8d2ac), C(0x8a6a42), 8, (16, 0))
    else:
        q = path(("M", -290, -262), ("C", -300, -470, -130, -540, 0, -540), ("C", 130, -540, 300, -470, 290, -262), ("Q", 0, -206, -290, -262)); part(c, q, C(0xff5f6e), C(0xd93a50), ln, 9, (16, 20))
        c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
        for a, b, r in ((-170, -370, 44), (-30, -450, 52), (120, -370, 46), (230, -300, 34), (-250, -290, 28), (-60, -310, 30)): c.drawPath(ov(a, b, r, r * .82), fill(C(0xffffff)))
        c.restore()
    c.restore()


def bul(c, q, x, y, s, e, g, k, face=1, ce="mutlu", cs=.95, saks=True, h=0, dx=0, dy=0, ckw=None, wet=True, **kw):
    """Thumpy + saksi + tepesindeki bulut"""
    a, yb, by = ustu("T", x, y, s, face)
    if wet: islak(c, x, y, s, "T", q.f)
    tut(c, q, "T", x, y, s, e, k, face, h=h, saks=saks, **kw)
    BY(c, q, a + dx, max(125, by + dy), yb - h, cs, ce, g, 92, **{"look": (.1, .85), **(ckw or {})})


# ================================================ ACILIS
def o1(c, q):
    """gunesli cayir; Thumpy yurur, minik bulut pesinde. Plop: burnuna tek damla"""
    f = q.f; D1 = 44; yur = min(f, D1); c.save(); cam(c, 1000, 590, lerp(1.1, 1.22, k_(f, 0, 60))); cayir(c, 14 * yur, q.g); X = 960; s = 1.2
    a, yb, by = ustu("T", X, KG, s); u = ease(seg(f, 0, 26)); kw = yuru(q.g) if f < D1 else {}
    tut(c, q, "T", X, KG, s, "mutlu" if f < D1 else "saskin", -1, h=0 if f >= D1 else 10 * abs(math.sin(f * .35)), look=(.5, 0) if f < D1 else (.75, -.35), **kw)
    drizzle(c, lerp(420, a, u) + 10 * math.sin(f * .2), max(125, by) + 26 * (1 - u), .95, "mutlu", q.g, look=(.5, .6), kay=.1 * (1 - u)); nx, ny = X + 146 * s, KG - 292 * s
    if 30 < f < D1: v = seg(f, 30, D1); dml(c, lerp(a + 30, nx, v), lerp(by + 70, ny, v * v), 17)
    if D1 <= f < D1 + 13: sicra(c, nx, ny, f - D1, 8, 90); word(c, "plop", nx + 170, ny - 60, 96 * back(seg(f, D1, D1 + 5)), 0xffffff, 0x3f5bb5, 8, 22)
    c.restore()


def o2(c, q):
    """yukari bakar: gunesli gokte tek minik bulut, el sallar"""
    f = q.f; X = 960; s = 1.2; a, yb, by = ustu("T", X, KG, s); by = max(125, by); c.save(); cam(c, 1010, 430, lerp(1.5, 1.62, f / q.n)); cayir(c, 616, q.g)
    tut(c, q, "T", X, KG, s, "saskin" if f < 34 else "merak", -1, look=(.2, lerp(-.2, -1, k_(f, 2, 10))), hrot=-8 * k_(f, 2, 10)); sl = 10 * math.sin(f * .7) * (f > 16)
    drizzle(c, a, by, .95, "sevinc" if f > 14 else "mutlu", q.g, look=(0, .8), kol=((-6, -20), (16 + sl, -62)) if f > 14 else ((0, 0), (0, 0)), hrot=6 * math.sin(f * .35) * (f > 14)); c.restore()


def o3(c, q):
    """sola gider, bulut sola; saga gider, bulut saga"""
    f = q.f; P = lambda t: lerp(lerp(960, 560, ease(seg(t, 4, 30))), 1330, ease(seg(t, 44, 80))); X, Xb = P(f), P(f - 7); v = P(f + 1) - P(f - 1); fc = -1 if f < 40 else 1; s = 1.12
    c.save(); cam(c, 960, 570, 1.0); cayir(c, 616, q.g); gunes_pip(c, q, 1690, KG + 16, 1.05)
    a, yb, by = ustu("T", X, KG, s, fc); ab = Xb + fc * 62 * s; dur = abs(v) < 2
    tut(c, q, "T", X, KG, s, "merak" if f < 84 else "bezgin", -1, fc, look=(-.5, -.8) if dur else (.8, -.1), **({} if dur else yuru(q.g, 1.5)))
    drizzle(c, ab, max(125, by), .95, "mutlu", q.g, face=fc, kay=.010 * (P(f - 6) - P(f - 8)) * fc, look=(.3, .8)); c.restore()


def o4(c, q):
    """parmak ucunda: bulut da parmak ucunda"""
    f = q.f; ph = f / 26 ; ph = (int(ph * 2) + ease(cl((ph * 2 % 1) * 1.7))) / 2; adim = abs(math.sin(ph * P2)); cm = 616 + 190 * ph; s = 1.2; X = 900; c.save(); cam(c, 980, 600, 1.16); cayir(c, cm, q.g)
    tut(c, q, "T", X, KG, s, "kurnaz", -1, look=(.6 * math.sin(f * .09), -.35), dans=False, sq=-.07 - .03 * adim, lean=9, **{k: v for k, v in T.run(ph, 48, 74, 34).items()})
    a, yb, by = ustu("T", X, KG, s); drizzle(c, a - 60 + 24 * adim, max(150, by - 20) - 34 * adim, .92, dict(DE["mutlu"], op=0, lid=.35, low=.1, kol=((36, -14 - 20 * adim), (-36, -34 + 20 * adim))), q.g, look=(.8, .7), hrot=5 * math.sin(ph * P2)); c.restore()


def o5(c, q):
    """kosar, birden durur; bulut gec fren yapar, kayar, geri gelir"""
    f = q.f; F0 = 40; d = min(f, F0) + 5 * (1 - math.exp(-max(0, f - F0) / 4)); cm = 1000 + 30 * d; s = 1.12; X = 760; c.save(); cam(c, 960, 580, 1.03, 0, 3 if f < F0 else 0, f); cayir(c, cm, q.g)
    if f < F0: kw = {**kosu(q.g), "hn": (66, 2 + 5 * math.sin(q.g * .57)), "hf": (44, 0), "lean": 10}
    else: kw = dict(lean=-13 * math.exp(-(f - F0) / 7), fn=(30 * math.exp(-(f - F0) / 9), 0), ff=(44 * math.exp(-(f - F0) / 9), 0), look=(.9, -.55), dans=False)
    tut(c, q, "T", X, KG, s, "eyvah" if f < F0 else "kurnaz" if f < F0 + 22 else "eyvah", -1, **kw); a, yb, by = ustu("T", X, KG, s); by = max(125, by)
    if f < F0: x, kay, e, fc = a - 230 + 30 * math.sin(f * .2), .28, "gayret", 1
    elif f < F0 + 20: u = out(seg(f, F0, F0 + 20)); x, kay, e, fc = lerp(a - 230, 1640, u), -.5 * (1 - u), "sok", 1
    else: u = ease(seg(f, F0 + 26, F0 + 46)); x, kay, e, fc = lerp(1640, a, u), .3 * math.sin(u * math.pi), "gayret", -1
    drizzle(c, x, by, .95, e, q.g, face=fc, kay=kay, look=(.7, .4), dolu=.4 + .6 * seg(f, F0 + 20, q.n))
    if F0 <= f < F0 + 16: [dust(c, X + 60 + 50 * j, KG, f - F0, 1.2, j) for j in range(2)]; dust(c, x - 90, by + 40, f - F0, 1.3, 7, 8, 0xffffff)
    if f < F0: speed(c, f, 9, .4)
    c.restore()


def o6(c, q):
    """FOS! yalniz Thumpy sirilsiklam; bir adim otede Pip kupkuru"""
    f = q.f; F0 = 10; u = k_(f, 26, 44); c.save(); cam(c, lerp(840, 1040, u), lerp(560, 585, u), lerp(1.4, 1.16, u), 0, sars_(f, (F0,), 12), f); cayir(c, 2350, q.g); gunes_pip(c, q, 1420, KG + 14, 1.15, "huzur"); X = 760; s = 1.2
    if f < F0: bul(c, q, X, KG, s, "eyvah", 0, -1, ce="gayret", ckw=dict(sis=.1 + .2 * f / F0, sq=.16 * f / F0), wet=False, look=(.1, -1))
    else: bul(c, q, X, KG, s, "bezgin" if f < 32 else "bagir", 2.0 if f < 32 else 1.1, 0, ce="sevinc", look=(.1, -.8) if f < 28 else (.85, -.1) if f > 60 else (.1, -.8))
    c.restore()


def o7(c, q):
    """IPUCU 1: damlalar saksiya duser, toprakta minik yesil nokta"""
    f = q.f; c.save(); cam(c, 960, 540, lerp(1.0, 1.12, f / q.n)); c.drawRect(R_(-200, -200, 2200, 1300), grad(0, H, 0x8fd8ff, 0xd9f4ff)); c.drawPath(ov(960, 1230, 1500, 420), fill(C(0x8fe07a))); s = 6.2; y = 960
    ty = y - 62 * s; saksi(c, 960, y, s, -1, f)
    if f >= 26:
        m = back(seg(f, 26, 40), 1.6); c.save(); c.translate(960, ty - 40); c.rotate(5 * math.sin(f * .16)); c.scale(m, m); yl = C(0x2f7a3a)
        g = path(("M", 0, 0), ("Q", 8, -50, 0, -104), close=False); c.drawPath(g, pen(yl, 34)); c.drawPath(g, pen(C(0x7fdc5a), 18))
        for sx in (-1, 1): part(c, path(("M", 0, -98), ("C", sx * 20, -170, sx * 90, -190, sx * 132, -168), ("C", sx * 120, -110, sx * 60, -78, 0, -98)), C(0x7fdc5a), C(0x55b844), yl, 9, (6, 8))
        c.restore()
    part(c, ov(690, 830, 84, 74), T.TB, T.TS, T.TL, 11, (10, 12)); part(c, ov(1232, 838, 80, 72), T.TB, T.TS, T.TL, 11, (10, 12))
    for j in range(5):
        v = ((f + 9 * j) % 22) / 22; xx = 960 + (-130, 90, -40, 150, 20)[j]
        dml(c, xx, lerp(-120, ty - 40, v), 26, a=cl((1 - v) * 9))
        if v < .4 and f > 6: sicra(c, xx, ty - 44, v * 22, 6, 90)
    if f >= 26: isik(c, 960, ty - 160, f, 8, 230)
    c.restore()


S(o1, 74, [], [*[(k, "hop", .22) for k in (0, 9, 18, 27, 36)], (30, "dus2", .4), (44, "plop", 1.0)], m="hafif")
S(o2, 56, [], [(6, "sasir", .4), (16, "ding", .6)])
S(o3, 100, [], [*[(k, "pat", .3) for k in (*range(6, 30, 7), *range(46, 80, 7))], (12, "kay", .25), (52, "kay", .25), (88, "boing", .3)])
S(o4, 78, [], [(k, "parmak", .7) for k in range(2, 78, 13)], m="sinsi")
S(o5, 90, [], [*[(k, "pat", .3) for k in range(0, 40, 6)], (40, "fren", .7), (44, "kay", .5), (68, "vup", .5)], m="kovala")
S(o6, 100, [(38, 0)], [(0, "yuksel", .2), (10, "fos", 1.2), (32, "yagmur", .5), (54, "yagmur", .4), (76, "yagmur", .4)], m="-")
S(o7, 54, [], [(2, "d1", .8), (11, "d2", .8), (20, "d3", .8), (27, "parilti", .6), (28, "pop", .5)], m="hafif")


# =============================================== RAIN, RAIN, GO AWAY (vurus = 11.4 kare)
def ra1(c, q):
    """kovmaya calisir; bulut dansa davet sanir"""
    b, f = q.b, q.f; cm = 2600 + 11 * f; c.save(); cam(c, 960, 590, 1.1); cayir(c, cm, q.g); s = 1.18; X = 900 + 40 * math.sin(b * math.pi / 4); sl = 26 * math.sin(b * math.pi)
    bul(c, q, X, KG, s, "bezgin" if b < 0 else "kararli", 1.0, .3, ce="sevinc", dx=60 * math.sin(b * math.pi / 2), ckw=dict(hrot=10 * math.sin(b * math.pi / 2), look=(.2, .8)), **{**yuru(q.g), "hf": (52 + sl, -128)}, look=(.3, -.7))
    u = (b + 4) / 12; A(c, q, "B", 2250 - 2700 * u, KG + 64, 1.1, "cosku", face=-1, h=zipla(f, 11.4, 34)); c.restore()


def ra2(c, q):
    """mantari gorur, altina dalar: yalniz burnu disarida"""
    b, f = q.b - 8, q.f; MX, s = 1180, 1.15; u = seg(b, 0, 2.6); G = 2.7; c.save(); cam(c, lerp(1040, 1180, k_(b, 1, 4)), 600, lerp(1.05, 1.18, k_(b, 1, 4))); cayir(c, 5200, q.g, yol=False); mantar(c, MX, KG - 6, .98)
    if b < G: X = lerp(280, MX + 120, u); sq = .30 * seg(b, 2.0, G); T_ = {**kosu(q.g), "hn": (66, 0), "hf": (44, 0)}
    else: X = MX + 120; sq = .42 + .02 * math.sin(b * P2); T_ = {}
    if b < G: a, yb, by = ustu("T", X, KG, s); yagdir(c, f, X, 300, KG - 386 * s * (1 - sq), .95, .9, 92)
    if b >= G: saksi(c, MX + 460, KG + 8, 1.05, .35, q.g)
    A(c, q, "T", X, KG, s * (1 if b < G else .92), "eyvah" if b < G else "kurnaz", sq=sq, **{**T_, "dans": False, "look": (.7, -.2) if b < G else (.5 * math.sin(b * 1.6), -.6)})
    if b < G: aa = el("T", X, KG, s); saksi(c, aa[0], aa[1], aa[2], .3, q.g)
    mantar(c, MX, KG - 6, .98, True, .06 * vur(b) if b > G else 0); bx = lerp(X, MX + 40 + 240 * seg(b, 5.4, 7), ease(seg(b, G, 5))); drizzle(c, bx if b >= G else X, lerp(230, 260, k_(b, G, 5)), .95, "gayret" if b < G else "merak", q.g, look=(.5 * math.sin(b * 2), .9)); c.restore()


def ra3(c, q):
    """yakin: bulut iner, mantarin altina bakar: ce-e!"""
    b, f = q.b - 16, q.f; c.save(); cam(c, 1290, 740, 1.7); cayir(c, 5200, q.g, yol=False); MX = 1180; mantar(c, MX, KG - 6, .98); saksi(c, MX + 460, KG + 8, 1.05, .4, q.g); bul_ = b > 4
    u = back(seg(b, .6, 2.2), 1.1) if not bul_ else 1; A(c, q, "T", MX + 120, KG, 1.06, "kurnaz" if not bul_ else "sok", look=(-.6, -.2) if not bul_ else (.95, -.1), sq=.42, dans=False); mantar(c, MX, KG - 6, .98, True)
    drizzle(c, lerp(1500, 1610, u), lerp(250, 560, u), .8, "merak" if not bul_ else "sevinc", q.g, face=-1, look=(.8, .3), hrot=lerp(0, 22, u) * (1 - .6 * bul_)); c.restore()


def ra4(c, q):
    """FOS: burnuna, saksiya; mantar kapagi da kase gibi bosalir"""
    b, f = q.b - 24, q.f; F1, F2 = 1.0, 4.4; f1, f2 = F1 * 11.43, F2 * 11.43; c.save(); cam(c, 1200, 600, 1.14, 0, sars_(f, (f1, f2), 9), f); cayir(c, 5200, q.g, yol=False); MX = 1180; mantar(c, MX, KG - 6, .98, sq=.2 * seg(b, 3.4, F2)); s = 1.06
    bas_ = b < F2; A(c, q, "T", MX + 120, KG, s, "sok" if b < 2.4 else "bezgin", look=(.6, -.8), sq=.42 + .05 * seg(b, 3.4, F2), dans=False); islak(c, MX + 150, KG, 1.0, "T", f)
    mantar(c, MX, KG - 6, .98, True, .2 * seg(b, 3.4, F2) if bas_ else .10 * math.sin((b - F2) * 7) * math.exp(-(b - F2)))
    g = 0 if b < F1 else 1.9 if b < F1 + 2.4 else 1.0; saksi(c, MX + 460, KG + 8, 1.05, lerp(.4, .55, seg(b, 1, 5)), q.g); yagdir(c, f, MX + 385, 330, KG - 110, 1.0, g, 105)
    drizzle(c, MX + 385, 270, 1.05, "gayret" if b < F1 else "sevinc", q.g, look=(-.3, .9), sis=.1 if b < F1 else 0)
    if b > F2:                                                # sapkadaki su Thumpy'nin burnuna devrilir
        v = b - F2; k = cl(v * 3) * (1 - cl((v - 1.8) * 1.5)); yagdir(c, f, MX + 268, KG - 268, KG - 96, .62, 1.1 + .9 * k if k > .02 else 0, 92); sicra(c, MX + 305, KG - 30, f, 12, 170)
    c.restore()


V("rain", 1, "TP", [(ra1, 12, [(b, "yagmur", .3) for b in range(0, 12, 2)]), (ra2, 8, [(2.6, "vicik", .7), (5, "sasir", .3)]), (ra3, 8, [(.8, "kay", .3), (4, "ding", .7)]), (ra4, 8, [(1, "fos", .8), (4.4, "splash_", .5), (6, "boing", .3)])])


def ayakli(c, x, y, s, f, yur, sq=0.0, goz=None, sal=0.0):
    """saman yigini: altindan iki dev yesil ayak"""
    for sx, ph in ((-1, 0), (1, math.pi)): T.bigfoot(c, x + sx * 92 * s + (22 * math.cos(f * .5 + ph) if yur else 0), y - 30 * s - (34 * max(0, math.sin(f * .5 + ph)) if yur else 0), 0, T.TB, T.TS)
    c.save(); c.translate(x, y - 30 * s); c.rotate(sal); saman(c, 0, 0, s, sq); c.restore()
    if goz: [T.eye(c, x + d * s, y - 220 * s * (1 - sq), 27 * s, 32 * s, {**T.D, "look": goz}, C(0xffd95a), C(0x9a6a12), 1, 6) for d in (-34, 36)]


def rb1(c, q):
    """yuruyen saman yigini; bulut bir yukarida bir asagida arar"""
    b, f = q.b, q.f; cm = 7000 + 9 * f; c.save(); cam(c, 960, 590, 1.08); cayir(c, cm, q.g); X = 860
    for j in range(2): saman(c, 2350 - 2000 * (b + 4) / 12 + 900 * j, KG - 150, .5)
    saksi(c, X + 10, KG - 385 * 1.2, .95, .55, q.g); ayakli(c, X, KG + 10, 1.2, f, True, .04 * math.cos(b * P2), (.8, .1), 2.5 * math.sin(b * math.pi))
    drizzle(c, X + 420 * math.sin(b * math.pi / 6 + .6), 240 + 46 * math.sin(b * math.pi / 3), 1.0, "merak", q.g, face=1 if math.cos(b * math.pi / 6 + .6) > 0 else -1, look=(.8 * math.sin(b * 1.3), .5))
    c.restore()


def rb2(c, q):
    """yigin cayirdaki yiginlarin arasina oturur: hangisi?"""
    b, f = q.b - 8, q.f; c.save(); cam(c, 960, 600, 1.05); cayir(c, 9000, q.g, yol=False); [saman(c, x, KG - 10, 1.05, .04 * vur(b + j * .5)) for j, x in enumerate((330, 1590))]; X = 960
    saksi(c, X + 10, KG - 372 * 1.15, .95, .6, q.g); ayakli(c, X, KG + 10, 1.15, f, False, .05 * vur(b), (.9 * math.sin(b * 1.57), -.3), 3 * math.sin(b * math.pi)); XS = (330, 1590, 330); j = min(2, int(b // 2.67)); x = lerp(XS[j - 1] if j else -200, XS[j], ease(cl((b - 2.67 * j) / 1.4)))
    drizzle(c, x, 420 + 20 * math.sin(b * 3), 1.0, "merak", q.g, face=1 if j == 1 else -1, look=(.3, .95), hrot=12 * math.sin(b * 2.2)); c.restore()


def rb3(c, q):
    """Can you see me? No? Hooray! -> kafa samandan firlar; bulut tam arkasinda"""
    b, f = q.b - 16, q.f; H0 = 5.0; u = back(seg(b, H0 - .3, H0 + .5), 1.6); X = 860; c.save(); cam(c, 920, 560, lerp(1.45, 1.3, k_(b, H0, H0 + 1)), 0); cayir(c, 9000, q.g, yol=False)
    drizzle(c, lerp(1750, 1330, ease(seg(b, H0 + .4, 7))), lerp(330, 290, seg(b, 5, 7)), 1.0, "merak" if b < 6 else "sevinc", q.g, face=1 if b < H0 + .4 else -1, look=(.8, .4))
    if b < H0: saksi(c, X + 10, KG - 385 * 1.2, .95, .6, q.g); ayakli(c, X, KG + 10, 1.2, f, False, .04 * vur(b) + .1 * seg(b, H0 - .8, H0), (.9 * math.sin(b * 2.2), -.2) if b < 4 else (0, -.9))
    else:
        A(c, q, "T", X - 20, lerp(KG + 260, KG - 60, u), 1.3, "cosku", golge=False, dans=False, hn=(-62, -100), hf=(44, -126), look=(-.6, -.1)); saksi(c, X - 34, lerp(KG + 260, KG - 60, u) - 388 * 1.3, .95, .6, q.g); saman(c, X, KG - 20, 1.2, .22 - .06 * u)
        for j in range(16): v = seg(b, H0 - .1, H0 + 2.2); a = -math.pi * (.1 + .8 * rnd(j, 71)); r = (260 + 380 * rnd(j, 72)) * out(v); xx, yy = X + r * math.cos(a), KG - 380 + r * math.sin(a) + 520 * v * v; c.drawLine(xx, yy, xx + 34 * math.cos(j + f * .2), yy + 34 * math.sin(j + f * .2), pen(C(0xffd95a, 255 * (1 - v)), 10))
    c.restore()


def rb4(c, q):
    """FOS: saman lapa olur, Thumpy'nin basinda saman peruk"""
    b, f = q.b - 24, q.f; F1 = 1.0; u = ease(seg(b, F1, F1 + 2)); X = 880; s = 1.28; c.save(); cam(c, 940, 580, 1.2, 0, sars_(f, (F1 * 11.43,), 12), f); cayir(c, 9000, q.g, yol=False)
    c.drawPath(ov(X, KG + 4, lerp(240, 430, u), lerp(20, 54, u)), pen(C(0x9a6a12), 12)); c.drawPath(ov(X, KG + 4, lerp(240, 430, u), lerp(20, 54, u)), fill(C(0xeab33a)))
    A(c, q, "T", X - 20, KG - 14, s, "sok" if b < F1 + 1 else "bezgin", look=(.1, -.8) if b < 5 else (.1, .1), golge=False, hn=(-6, 14), hf=(0, 16)); hx, hy_ = X + 4, KG - 14 - 372 * s
    if u < 1: saman(c, X, KG - 20 + 40 * u, 1.2 * (1 + .3 * u), .22 + .7 * u) if u < .8 else None
    if b > F1: part(c, path(("M", hx - 120, hy_ + 26), ("C", hx - 140, hy_ - 94, hx + 110, hy_ - 104, hx + 104, hy_ + 6), *[("Q", hx + 104 - 37 * j - 18, hy_ + (52 if j % 2 else 28), hx + 104 - 37 * (j + 1), hy_ + 16) for j in range(6)]), C(0xffd95a), C(0xeab33a), C(0x9a6a12), 7, (8, 8))
    saksi(c, hx - 4, hy_ - 52 if b > F1 else hy_ - 14, .95, lerp(.6, .72, u), q.g); islak(c, X, KG, 1.28, "T", f, 9) if b > F1 else None
    BY(c, q, X + 10, 210, hy_ - 60, 1.0, "gayret" if b < F1 else "sevinc", 0 if b < F1 else 2.0 if b < F1 + 2.6 else 1.0, 100, look=(0, .9)); c.restore()


V("rain", 2, "TP", [(rb1, 12, [(b, "sil", .3) for b in range(0, 12)]), (rb2, 8, [(0, "puf", .3), (2.7, "sasir", .25), (5.3, "sasir", .25)]), (rb3, 8, [(4.9, "tada", .5), (6, "ding", .4)]), (rb4, 8, [(1, "fos", .9), (2, "vicik", .5)])])


def agac_t(c, q, x, y, s, e, sal, k, dallar=1.0, **kw):
    """Thumpy agac kiliginda: iki dal, basinda saksi, belinde yaprak"""
    hn, hf = (-104, -70), (34, -84); c.save(); c.translate(x, y); c.rotate(sal); c.translate(-x, -y)
    if dallar > .3: dal(c, x + (92 + hf[0]) * s, y + (-194 + hf[1]) * s, 40, .98 * s * dallar)
    A(c, q, "T", x, y, s, e, hn=hn, hf=hf, dans=False, **kw)
    if dallar > .3: dal(c, x + (12 + hn[0]) * s, y + (-169 + hn[1]) * s, -38, .98 * s * dallar)
    saksi(c, x - 10 * s, y - 386 * s, 1.0 * s, k, q.g)
    if dallar > .3: part(c, union(*[ov(x + a * s, y + b_ * s, 40 * s, 32 * s) for a, b_ in ((-60, -92), (0, -80), (58, -94))]), C(0x5fc96b), C(0x3faa5a), C(0x24613a), 6, (6, 8))
    c.restore()


def sira(c, q, b, XS):
    for j, x in enumerate(XS): c.save(); c.translate(x, KG - 30); c.rotate(4 * math.sin(b * math.pi / 2)); tree(c, 0, 0, 1.75, 0x5fc96b, 0x3faa5a, kind=j % 2, fruit=0xff5a5f); c.restore()


def rc1(c, q):
    """agac sirasinda bir tuhaf agac: hepsi ayni ritimde sallanir"""
    b, f = q.b, q.f; c.save(); z = lerp(1.0, 1.12, seg(b, -4, 8)); cam(c, 960, 580, z); cayir(c, 12000, q.g, yol=False); sal = 4 * math.sin(b * math.pi / 2); sira(c, q, b, (180, 560, 1380, 1760))
    agac_t(c, q, 940, KG, 1.12, "kurnaz", sal, .72, look=(.8 * math.sin(b * .8), -.4)); u = (b + 4) / 12; drizzle(c, lerp(-250, 1000, ease(u)), 230 + 24 * math.sin(b), .95, "merak", q.g, look=(.6, .8)); c.restore()


def rc2(c, q):
    """yakin: sallanir; burnuna kelebek konar"""
    b, f = q.b - 8, q.f; hiz_zemin(c, f * .3, 0x8fe0a8, 0xa6ebba); sal = 7 * math.sin(b * math.pi / 2); agac_t(c, q, 860, 1330, 2.05, "gul" if b < 4 else "saskin", sal, .74, golge=False, look=(.2, -.1) if b < 3.5 else (.95, -.25))
    u = ease(seg(b, 1.2, 4)); a = math.radians(sal); nx, ny = 146 * 2.05, -302 * 2.05; nx, ny = nx * math.cos(a) - ny * math.sin(a), nx * math.sin(a) + ny * math.cos(a); x, y = lerp(1800, 860 + nx, u), lerp(180, 1330 + ny, u) + 60 * math.sin(b * 4) * (1 - u); kn = .35 + .65 * abs(math.sin(f * (.5 if u < 1 else .16)))
    c.save(); c.translate(x, y - 8); [part(c, ov(sx * 38 * kn, yy, 36 * kn, r), C(0xff8fbf), C(0xe0689c), C(0x7d1f4a), 6, (4, 5)) for sx in (-1, 1) for yy, r in ((-50, 38), (-8, 26))]; c.drawLine(0, -68, 0, 8, pen(C(0x5a2e6a), 14)); [c.drawLine(0, -68, sx * 20, -100, pen(C(0x5a2e6a), 5)) for sx in (-1, 1)]; c.restore()


def rc3(c, q):
    """bulut agaci gorur ve bayilir: agac sulanir!"""
    b, f = q.b - 16, q.f; c.save(); cam(c, 990, 540, 1.18); cayir(c, 12000, q.g, yol=False); sira(c, q, b, (400, 1560)); s = 1.12; X = 940; agac_t(c, q, X, KG, s, "mutlu" if b < 3 else "eyvah", 4 * math.sin(b * math.pi / 2) if b < 4 else 0, .76, look=(.2, -.95))
    x = lerp(lerp(1000, 1500, ease(seg(b, 0, 2.4))), X + 20, ease(seg(b, 3.2, 5))); e = "mutlu" if b < 2.4 else "merak" if b < 5 else "sevinc"
    drizzle(c, x, 230, lerp(.95, 1.25, k_(b, 5, 7.6)), e, q.g, face=1 if b < 2.4 else -1, dolu=k_(b, 5, 7.6), sis=.18 * k_(b, 5, 7.6), look=(.4, .8))
    if b > 4.6: [kalp(c, x + sx * (190 + 20 * math.sin(b * 3 + sx)), 190 - 60 * ((b * .5 + .3 * sx) % 1), 1.0 * back(cl((b - 4.6) * 1.4)), 0xff6f91) for sx in (-1, 1)]
    c.restore()


def rc4(c, q):
    """en buyuk FOS; yapraklar gider, basindaki saksida filiz"""
    b, f = q.b - 24, q.f; F1 = .6; v = seg(b, F1, F1 + 2); s = 1.25; X = 900; z = lerp(1.12, 1.42, k_(b, 4.4, 6.4)); c.save(); cam(c, lerp(950, 930, k_(b, 4.4, 6.4)), lerp(560, 480, k_(b, 4.4, 6.4)), z, 0, sars_(f, (F1 * 11.43,), 20), f); cayir(c, 12000, q.g, yol=False); sira(c, q, 0, (260, 1640))
    agac_t(c, q, X, KG, s, "sok" if b < 2.4 else "bezgin", 0, lerp(.76, .95, seg(b, 4, 6)), dallar=1 if b < F1 else 0, look=(.1, -.9)); islak(c, X, KG, s, "T", f, 10)
    if b < F1 + 3: tac(c, X, KG + 6, cl((b - F1) / 3), 380, 420)
    if b > F1:
        for j in range(26): a = -math.pi * rnd(j, 81); r = (300 + 700 * rnd(j, 82)) * out(v); xx, yy = X + r * math.cos(a), KG - 300 + r * math.sin(a) + 700 * v * v; c.save(); c.translate(xx, yy); c.rotate(f * 14 + 50 * j); c.drawPath(ov(0, 0, 26, 12), pen(C(0x24613a, 255 * (1 - v)), 9)); c.drawPath(ov(0, 0, 26, 12), fill(C(0x5fc96b), 1 - v)); c.restore()
    BY(c, q, X + 10, lerp(150, 235, k_(b, 4, 6)), KG - 470 * s, 1.15, "gayret" if b < F1 else "sevinc", 0 if b < F1 else 2.2 if b < F1 + 3 else .9, 120, look=(0, .9))
    if b > 5: isik(c, X + 10, KG - 470 * s, f, 7, 130)
    c.restore()


V("rain", 3, "TP", [(rc1, 12, [(b, "sil", .25) for b in range(0, 12, 2)]), (rc2, 8, [(1.4, "titre", .3), (4, "ding", .4)]), (rc3, 8, [(2.4, "sasir", .3), (5, "parilti", .4)]), (rc4, 8, [(.6, "fos", 1.1), (.7, "thump", .5), (5, "parilti", .35)])])


# =============================================== agacin cevresinde: kim kimi kovaliyor?
def rd1(c, q):
    f = q.f; th = f * .15 + .9; gec = lerp(.95, 5.55, ease(seg(f, 30, q.n))); c.save(); cam(c, 960, 590, 1.05); cayir(c, 13500, q.g, yol=False)
    def yer(a): d = math.sin(a); return 960 + 560 * math.cos(a), KG - 40 + 55 * d, d, -1 if d > 0 else 1
    L = []
    def t_():
        x, y, d, fc = yer(th); s = 1.02 + .12 * d; tut(c, q, "T", x, y, s, "eyvah" if f < 64 else "saskin", .9, fc, **{**kosu(q.g), "hn": (66, 0), "hf": (44, 0), "lean": 10})
    def d_():
        x, y, d, fc = yer(th - gec); drizzle(c, x, y - 560 + 40 * math.sin(f * .3), .9 + .1 * d, "gayret" if f < 64 else "merak", q.g, face=fc, kay=.22, look=(.9, .3)); yagmur(c, x, y - 500, y - 20, 70, f, 8, 10, 28)
    arka = [g_ for g_, a in ((t_, th), (d_, th - gec)) if math.sin(a) <= 0]; on_ = [g_ for g_ in (t_, d_) if g_ not in arka]
    for g_ in arka: g_()
    tree(c, 960, KG - 30, 2.7, 0x5fc96b, 0x3faa5a, kind=0, fruit=0xff5a5f)
    for g_ in on_: g_()
    speed(c, f, 5, .3); c.restore()


def rd2(c, q):
    """sirt sirta durur ikisi de; yavasca donerler: CEE! FOS"""
    f = q.f; D1, F1 = 34, 58; s = 1.2; X = lerp(620, 700, seg(f, 6, D1)); c.save(); cam(c, 930, 580, 1.12, 0, sars_(f, (F1,), 10), f); cayir(c, 14200, q.g, yol=False); tree(c, 1560, KG - 40, 2.2, 0x5fc96b, 0x3faa5a, fruit=0xff5a5f); fc = -1 if f < D1 else 1; a, yb, by = ustu("T", X, KG, s, 1); by = max(125, by)
    if f < D1: x, y, dfc, e = lerp(1240, 1130, seg(f, 6, D1)), 470, 1, "merak"
    elif f < F1: u = ease(seg(f, D1 + 10, F1)); x, y, dfc, e = lerp(1130, a, u), lerp(470, by, u), -1, "sok" if f < D1 + 8 else "sevinc"
    else: x, y, dfc, e = a, by, -1, "sevinc"
    if f >= F1: islak(c, X, KG, s, "T", f)
    tut(c, q, "T", X, KG, s, "kurnaz" if f < D1 else "sok" if f < D1 + 16 else "eyvah" if f < F1 else "bezgin", .9, fc, look=(.8 * math.sin(f * .2), 0) if f < D1 else (.7, -.1) if f < D1 + 12 else (.1, -.85), h=60 * math.sin(math.pi * seg(f, D1, D1 + 9)), **({} if f > D1 or f < 6 else yuru(q.g, .5)))
    BY(c, q, x, y, yb, .95, e, 0 if f < F1 else 1.9 if f < F1 + 22 else 1.0, 92, face=dfc, look=(.5, .5), hrot=0)
    c.restore()


S(rd1, 112, [], [(k, "pat", .3) for k in range(0, 112, 6)], m="kovala")
S(rd2, 96, [], [*[(k, "parmak", .6) for k in (8, 18, 28)], (34, "boing", .7), (58, "fos", 1.0), (72, "yagmur", .5)], m="-")