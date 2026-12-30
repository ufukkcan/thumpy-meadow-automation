"""6. Drizzle nerede? + 7. Saksinin sirri"""
from y2 import *
from zaman import S, V
CM6 = 7600


def tepeler(c, q, z=1.0, cx=960, cy=560, cm=CM6, y=800): cam(c, cx, cy, z, 0, 0, q.f); cayir(c, cm, q.g, y=y, yol=False)


def dortlu(c, q, xs, y=KG, e="merak", z=1.0, look=(.5, -.6), face=(1, 1, 1, 1), sira="TPMB", yur=0.0, saks=True, egik=1.0, **kw):
    for w, x, fc in zip(sira, xs, face):
        zz = dict(T=1.1, P=1.25, M=1.1, B=1.15)[w] * z; ee = e if not isinstance(e, dict) or w not in e else e[w]; yk = dict(yuru(q.g, .8, w)) if yur else {}
        yk.pop("dans", None); hh = zipla(q.f, 16, 40) * (w == "B") * (yur > 0)
        if w == "T" and saks: tut(c, q, "T", x, y, zz, ee, 3.0, fc, look=look, egik=egik, **yk, **kw)
        else: A(c, q, w, x, y + (10 if w in "PB" else 0), zz, ee, face=fc, look=look, h=hh, **yk, **kw)


# arama (sarkidan once)
def f1(c, q):
    """durbunle ararlar"""
    f = q.f; c.save(); tepeler(c, q, 1.15, 960, 600); dortlu(c, q, (420, 800, 1160, 1500), e="merak", look=(.8 * math.sin(f * .1), -.6), face=(1, 1, -1, -1)); hx = 800 + 6 * math.sin(f * .2); 
    c.save(); c.translate(842, 850); c.rotate(-14 + 8 * math.sin(f * .1)); ln = C(0x3a3550); [part(c, rr(0, yy, 110, yy + 40, 10), C(0x9a6bff), C(0x7a4fe0), ln, 6) or part(c, rr(96, yy - 6, 124, yy + 46, 8), C(0xffc93c), C(0xe8a91e), ln, 6) for yy in (-44, 2)]; c.restore(); c.restore()


def f2(c, q):
    """durbunden: bos gok, ucan kelebek; bulut yok"""
    f = q.f; c.save(); cam(c, 960 + 260 * math.sin(f * .06), 540, 1.0); sky(c, 0x59bdff, 0xd9f4ff); hills(c, 400, 980, 200, 420, 0x8fdf8c, 0x6cc873, 1); x, y = 1000 + 300 * math.sin(f * .07), 460 + 90 * math.sin(f * .19); fl = abs(math.sin(f * .7)); [part(c, ov(x + sx * 46 * fl, y - 20, 48 * fl + 6, 54, sx * 20), C(0xff9ec4), C(0xf080b0), C(0x7d1f4a), 7) or part(c, ov(x + sx * 36 * fl, y + 40, 34 * fl + 5, 38, sx * -14), C(0xffd83d), C(0xf0b01e), C(0x7d1f4a), 7) for sx in (-1, 1)]; c.drawLine(x, y - 50, x, y + 60, pen(C(0x5a3f7a), 18)); c.restore()
    m = path(("M", -10, -10), ("L", W + 10, -10), ("L", W + 10, H + 10), ("L", -10, H + 10)); c.drawPath(skia.Op(m, union(ov(640, 540, 480, 480), ov(1280, 540, 480, 480)), skia.PathOp.kDifference_PathOp), fill(C(0x2a2440)))


S(f1, 84, [], [(6, "vup", .3), (40, "sasir", .3)], m="uzgun")
S(f2, 76, [], [(20, "civ", .3), (54, "dus2", .3)])


# =============================================== WHERE HAS MY LITTLE CLOUD GONE (104)
def wa1(c, q):
    """tepede cagirirlar"""
    b = q.b; sal = 26 * math.sin(b * math.pi / 2); c.save(); tepeler(c, q, lerp(1.0, 1.12, (b + 4) / 12), 960, 590, CM6 + 600); dortlu(c, q, (420 + sal * .4, 790 + sal * .4, 1130 + sal * .4, 1450 + sal * .4), e="uzgun", look=(.4 * math.sin(b * .8), -.6)); c.restore()


def wa2(c, q):
    """yanlis bulutlar: pamuk seker, kopuk"""
    b = q.b - 8; j = 0 if b < 4 else 1; u = b % 4; hiz_zemin(c, 0, *((0x9ad8ff, 0xb0e2ff), (0xffc8e0, 0xffd8ea))[j]); e = "cosku" if u < 2 else "uzgun"
    if j == 0:
        A(c, q, "P", 820, 1100, 3.4, e, golge=False, look=(.8, -.2), hf=(0, 60)); c.drawLine(1330, 560, 1330, 960, pen(C(0x8a8a9a), 30)); c.drawLine(1330, 560, 1330, 960, pen(C(0xffffff), 16)); T.puff(c, [(1330 + a, 430 + bb, r) for a, bb, r in ((-110, 30, 92), (100, 40, 88), (-50, -70, 100), (60, -80, 96), (0, 40, 120))], C(0xffc3e0), C(0xf5a0cc), C(0xb0588a), 9, 2, q.f)
        if u > 2.6: c.drawCircle(1210, 520, 52, fill(C(0xffb3d6)))
    else:
        A(c, q, "B", 820, 980, 3.3, e, golge=False, look=(.8, 0)); kopuk(c, 1390, 560, 250, 16, 5, q.g, 1 if u < 2.2 else max(.0, 1 - (u - 2.2) * 1.2))
        if u > 2.2: [c.drawCircle(1390 + (170 + 130 * (u - 2.2)) * math.cos(k * .7), 560 + (150 + 110 * (u - 2.2)) * math.sin(k * .7), 12 * max(0, 1 - (u - 2.2) / 1.8), fill(C(0xffffff))) for k in range(9)]


def wa3(c, q):
    """sky is blue, sun is hot: yorgun yuruyus"""
    b = q.b - 16; c.save(); cam(c, 960, 570, 1.05); cayir(c, CM6 + 1500 + q.f * 3, q.g, yol=False, gok=SICAK); sun(c, 1600, 170, 128 + 8 * math.sin(b * P2), 0xffb02e, True, q.f * 2); dortlu(c, q, (1330, 960, 620, 280), e=dict(E["uzgun"], op=.2), yur=1, look=(.6, .3)); [ter(c, x, 640, 1, q.f + x) for x in (1380, 980, 690)]; c.restore(); sicak(c, q.f, .8)


def wa4(c, q):
    """Thumpy pofuduk beyaz seyi kucaklar... Momo'ymus"""
    b = q.b - 24; k = b >= 3.6; c.save(); cam(c, 960, 600, lerp(1.5, 1.2, ease(cl((b - 3.2) * 2)))); cayir(c, CM6 + 2400, q.g, yol=False); x = lerp(300, 760, ease(cl(b / 1.8)))
    if not k: T.puff(c, [(1010 + 110 * math.cos(a * .57), 800 + 84 * math.sin(a * .57), 56) for a in range(11)] + [(1010, 800, 118)], T.MW, T.MS, T.ML, 8, 2, q.f)
    else: A(c, q, "M", 1000, 985, 1.4, "saskin", face=1 if b < 5 else -1, look=(.6, -.2), kabar=.5, dans=False, hrot=-6)
    A(c, q, "T", x, KG + 14, 1.3, "cosku" if b < 1.8 else "huzur" if not k else "mahcup" if b > 5.4 else "sok", look=(.8, 0), hn=(120, -30) if b > 1.6 else (60, -20), hf=(110, -40), lean=9 if 1.6 < b < 3.8 else 0); 
    if 1.8 < b < 3.6: kalp(c, 930, 470 - 30 * (b - 1.8), 1.3, 0xff8fbf)
    c.restore()


V("where", 1, "TPM", [(wa1, 12, []), (wa2, 8, [(0, "ding", .3), (2.4, "dus2", .4), (4, "ding", .3), (6.4, "kopuk", .5)]), (wa3, 8, [(2, "ohh", .3), (6, "ohh", .3)]), (wa4, 8, [(1.7, "vicik", .4), (3.6, "sasir", .5)])])


def yerde(c, q): c.drawRect(R_(-100, -100, W + 100, H + 100), grad(0, H, 0x8fe07a, 0x5cc068)); [c.drawLine(80 + 210 * k + 60 * rnd(k, 5), 120 + 900 * rnd(k, 6), 92 + 210 * k + 60 * rnd(k, 5) + 10, 84 + 900 * rnd(k, 6), pen(C(0x4fb85f), 9)) for k in range(12)]


def islakiz(c, x, y, s=1.0): c.drawPath(ov(x, y, 46 * s, 16 * s), fill(C(0x3f9a5a), .55)); c.drawPath(ov(x - 8 * s, y - 3 * s, 22 * s, 6 * s), fill(C(0xc8f0ff), .8))


def wb1(c, q):
    """Blip yerde islak nokta bulur; yaninda papatya acar"""
    b = q.b; yerde(c, q); A(c, q, "B", lerp(-300, 560, ease(cl((b + 4) / 4))), 900, 2.7, "merak" if b < 4 else "cosku", golge=False, look=(.7, .7), h=zipla(q.f, 14, 60) if b < 0 else 0); islakiz(c, 1180, 860, 2.4); papatya(c, 1330, 850, 2.6, back(cl((b - 2.4) / 1.4)), q.f); islakiz(c, 1620, 720, 1.6); papatya(c, 1720, 710, 1.7, back(cl((b - 4.6) / 1.4)), q.f)
    if b > 4: isik(c, 1330, 640, q.f, 6, 130)


def wb2(c, q):
    """papatya izini takip"""
    b = q.b - 8; c.save(); cam(c, 960, 570, 1.04); cayir(c, CM6 + 3300 + q.f * 3.2, q.g, yol=False); dortlu(c, q, (980, 640, 330, 1290), e=dict(T="merak", P="merak", M="merak", B="cosku"), yur=1, look=(.7, .5)); L = CM6 + 3300 + q.f * 3.2
    for k in range(40): x = CM6 + 3000 + k * 150 - L; islakiz(c, x, 1020, 1.0) if -100 < x < 2000 else None; papatya(c, x + 40, 1030, 1.0, back(cl((1560 - x) / 160)), q.f) if -100 < x < 2000 else None
    c.restore()


def wb3(c, q):
    """drip drop here, drip drop there: yakin; damla vurusta duser, papatya acar"""
    b = q.b - 16; yerde(c, q); P_ = ((330, 700, 2.0), (760, 900, 2.3), (1190, 640, 1.9), (1610, 880, 2.3))
    for k, (x, y, z) in enumerate(P_):
        t = b - 2 * k; islakiz(c, x, y, z * .9) if t > .5 else None; papatya(c, x + 40, y, z * .95, back(cl((t - .6) / .8)), q.f)
        if 0 <= t < .5: dml(c, x, lerp(-60, y, (t * 2) ** 2), 26)
        if .5 <= t < 1.4: sicra(c, x, y, int((t - .5) * 15), 8, 130); word(c, ("drip", "drop", "drip", "drop")[k], x, y - 330, 130 * back(cl((t - .5) * 4)), 0xffffff, 0x3f5bb5, (-7, 6, -5, 7)[k], 26)


def tepe_agac(c, q, z=1.0, cx=960, cy=560, gol=True):
    cam(c, cx, cy, z, 0, 0, q.f); sky(c, 0x8fc4ff, 0xffe3c0); hills(c, 300, 760, 170, 420, 0xb9d8f0, 0xa0c8dc); m = path(("M", -900, 1100), ("C", 300, 1080, 700, 760, 1180, 760), ("C", 1600, 760, 1900, 1000, 2900, 1100), ("L", 2900, 2200), ("L", -900, 2200)); c.drawPath(m, grad(740, 1100, 0x8fe07a, 0x4fb85f)); kovuk(c, 1230, 790, .82)


def wb4(c, q):
    """iz tepeye cikar: yasli agac, kovuk"""
    b = q.b - 24; c.save(); tepe_agac(c, q, lerp(1.0, 1.14, b / 8), 1000, 560)
    for k in range(9): x = 120 + 105 * k; y = lerp(1068, 800, ease(k / 8.6)); islakiz(c, x, y + 14, .6); papatya(c, x + 20, y + 12, .75, 1, q.f)
    for i, w in enumerate("BPTM"): x = lerp(-250, 760, cl(b / 8)) - i * 175 + 60; y = 1090 - 300 * ease(cl((x + 100) / 1050)); A(c, q, w, x, y, dict(T=.55, P=.65, M=.55, B=.6)[w], "merak", look=(.7, -.4), golge=False, **({k: v for k, v in yuru(q.g, .5, w).items() if k != "dans"}))
    c.restore()


V("where", 2, "TPM", [(wb1, 12, [(2.6, "pop", .5), (4.8, "pop", .5)]), (wb2, 8, [(b, "pop", .25) for b in range(0, 8, 2)]), (wb3, 8, [(.5, "d1", .9), (2.5, "d3", .9), (4.5, "d2", .9), (6.5, "d3", .9)]), (wb4, 8, [])])


def kovuk_ic(c, q, x=960, y=560):
    """kovugun ici: koyu, yumusak isik"""
    c.drawRect(R_(-100, -100, W + 100, H + 100), fill(C(0x4a2e1c))); [c.drawPath(ov(960, 560, 1000 - 130 * k, 640 - 84 * k), fill(C(_h))) for k, _h in enumerate((0x553622, 0x603e28, 0x6c472e, 0x785034))]; [c.drawPath(path(("M", -50, 160 + 190 * k), ("Q", 500, 110 + 190 * k + 40 * (k % 2), 960, 170 + 190 * k), ("Q", 1500, 230 + 190 * k, 1980, 150 + 190 * k), close=False), pen(C(0x3f2616, 90), 12)) for k in range(5)]; c.drawPath(ov(960, 960, 620, 110), fill(C(0x6fa85a))); c.drawPath(ov(960, 950, 520, 80), fill(C(0x86c06c)))


def h1_(c, q):
    """hik... damla... hik... damla"""
    f = q.f; kovuk_ic(c, q); u = f % 40; hk = math.exp(-u / 4) if f > 8 else 0; c.drawPath(ov(960, 950, 130, 26), fill(C(0x9adcff), .8)); drizzle(c, 960, 640 - 22 * hk, 2.6, {**DE["uzgun"], "yas": 0}, q.g, sq=-.10 * hk, look=(-.1, .75)); [dml(c, 960 + dx, 690 + 3 * math.sin(f * .2), 15) for dx in (-48, 80)]
    if u > 12: v = cl((u - 12) / 14); dml(c, 975, lerp(790, 940, v * v), 19, a=1 if v < 1 else 0)
    if u > 26: sicra(c, 975, 940, u - 26, 7, 90)


def h2_(c, q):
    """dort kafa kovuktan bakar"""
    f = q.f; c.drawRect(R_(0, 0, W, H), fill(C(0x4a2e1c))); m = ov(960, 560, 860, 520); c.drawPath(m, grad(0, H, 0x9fd8ff, 0xe3f8ff)); c.save(); c.clipPath(m, skia.ClipOp.kIntersect, True); k = back(seg(f, 2, 12)); dy = 500 * (1 - k)
    A(c, q, "T", 480, 1390 + dy, 2.3, "merak", golge=False, look=(.4, .5)); A(c, q, "M", 1430, 1330 + dy * 1.1, 2.3, "uzgun" if f > 60 else "merak", golge=False, face=-1, look=(.5, .5)); A(c, q, "P", 930, 1010 + dy * 1.2, 2.5, "cosku" if f < 40 else "uzgun", golge=False, look=(.1, .6)); A(c, q, "B", 960, 1190 + dy * 1.3, 2.0, "merak", golge=False, look=(0, .5)); c.restore(); c.drawPath(m, pen(C(0x2a180e), 40)); c.drawPath(m, pen(C(0xd99a5a), 14))


S(h1_, 100, [], [(8, "ic", .6), (34, "d3", .7), (48, "ic", .6), (74, "d2", .7), (88, "ic", .5)], m="-")
S(h2_, 130, [(10, 20), (62, 21)], [(2, "pat", .4)], m="uzgun")


# =============================================== SAKSININ SIRRI
def yer(c, q, z, cx, cy): tepe_agac(c, q, z, cx, cy)


def s1_(c, q):
    """Thumpy saksiyi yere koyar"""
    f = q.f; u = ease(seg(f, 34, 54)); c.save(); tepe_agac(c, q, 1.3, 960, 640); A(c, q, "P", 330, 1010, .95, "uzgun", look=(.8, -.2)); A(c, q, "M", 180, 1060, .9, "uzgun", look=(.8, -.2)); X = lerp(480, 640, ease(seg(f, 0, 28)))
    A(c, q, "T", X, 960, .92, "uzgun", look=(.8, .2), lean=26 * u * (1 - seg(f, 60, 74)), hn=(66, 8 + 40 * u), hf=(44, 30 * u), **({k: v for k, v in yuru(q.g).items() if k != "dans"} if f < 28 else {})); a = el("T", X, 960, .92); saksi(c, lerp(a[0], 900, u), lerp(a[1], 905, u), .92, 3, q.g, egik=1); drizzle(c, 1230, 640, .72, "uzgun", q.g, face=-1, look=(.2, .7)); c.restore()


def s2_(c, q):
    """gozyasi saksiya duser; tomurcuk basini kaldirir"""
    f = q.f; D1 = 34; eg = 1 - .55 * back(seg(f, D1 + 4, D1 + 26), 1.2); c.drawRect(R_(0, 0, W, H), grad(0, H, 0xa8d8ff, 0xffe9cc)); c.drawPath(ov(960, 1130, 1200, 240), fill(C(0x7fd66c))); saksi(c, 960, 1010, 4.2, 3, q.g, egik=eg); drizzle(c, 1050, 190, 1.6, "uzgun", q.g, face=-1, look=(-.1, .8), yas=0)
    if 14 < f < D1: u = seg(f, 14, D1); dml(c, 960, lerp(290, 730, u * u), 26)
    if f >= D1: sicra(c, 960, 735, f - D1, 10, 170) if f - D1 < 14 else None; isik(c, 1040, 560, f, 7, 190)


def s3_(c, q):
    """Thumpy donar; ikinci damla, tomurcuk dogrulur"""
    f = q.f; hiz_zemin(c, 0, 0xa8d8ff, 0xbce2ff); D1 = 40; eg = .45 * (1 - back(seg(f, D1 + 3, D1 + 20), 1.3)); A(c, q, "T", 560, 1330, 2.45, "sok" if f < D1 else "cosku", golge=False, look=(.75, .35 if f < D1 + 6 else .1), dans=False); saksi(c, 1330, 1030, 3.4, 3, q.g, egik=max(0, eg))
    if 20 < f < D1: u = seg(f, 20, D1); dml(c, 1330, lerp(-60, 800, u * u), 26)
    if f >= D1: sicra(c, 1330, 800, min(13, f - D1), 10, 160) if f - D1 < 14 else None; isik(c, 1330, 640, f, 9, 230)


def s4_(c, q):
    """It was not me. It was my flower!"""
    f = q.f; hiz_zemin(c, f, 0xffd86a, 0xffe38f); A(c, q, "T", 700, 1330, 2.6, "saskin" if f < 40 else "cosku", golge=False, look=(0, -.1) if f < 40 else (.8, .1), hn=(0, 0) if f < 40 else (30, 0), hf=(10, -10) if f < 40 else (100, -50), dans=False); k = back(seg(f, 36, 48)); saksi(c, 1400, 1040 + 500 * (1 - k), 3.4, 3, q.g); 
    if f > 44: isik(c, 1400, 650, f, 9, 260, 0xffffff)


S(s1_, 90, [], [(6, "pat", .3), (22, "pat", .3), (54, "tak", .3)])
S(s2_, 92, [], [(34, "d3", 1.0), (38, "parilti", .6)], m="-")
S(s3_, 84, [], [(4, "sasir", .5), (40, "d3", 1.0), (44, "parilti", .7)])
S(s4_, 96, [(8, 22)], [(38, "tada", .6)], m="hafif")


# ---- THUMPY HAD A LITTLE SEED (112)
def sa1(c, q):
    """tohum ekilir"""
    b = q.b; c.save(); cam(c, 900, 620, 1.25); cayir(c, 1500, q.g, yol=False); u = cl((b - 1) / 2.4); A(c, q, "T", 640, KG, 1.25, "mutlu" if b < 5 else "cosku", look=(.75, .3), hn=(90, -30 if b < 3.4 else 6), hf=(60, 0)); saksi(c, 960, KG, 1.7, 0, q.g)
    if b < 3.4: c.drawPath(ov(860 + 100 * u, 760 + 90 * u * u, 11, 15, 20), fill(C(0x5a3a22)))
    c.restore(); ani(c)


def sa2(c, q):
    """her sabah bakar: gunes dogar batar, hicbir sey yok"""
    b = q.b - 8; u = (b % 2.667) / 2.667; k = math.sin(u * math.pi); c.save(); cam(c, 960, 560, 1.0); sky(c, karis(0x3a3f94, 0x6fcbff, cl(k * 2.2)), karis(0x8a6ac0, 0xd9f4ff, cl(k * 2.2))); sun(c, lerp(200, 1720, u), 900 - 700 * k, 90, t=q.f); hills(c, 700, 860, 170, 330, 0x8fdf8c, 0x6cc873, 1); grass(c, 1500, 840, 0x8fe07a, 0x4fb85f); saksi(c, 1090, 1010, 2.2, 0, q.g); j = int(b / 2.667); A(c, q, "T", 660, 1010, 1.4, ("cosku", "merak", "uzgun")[min(2, j)], look=(.75, .3), lean=12 * k, dans=False); c.restore(); ani(c)


def sa3(c, q):
    """yukaridan Drizzle gorur"""
    b = q.b - 16; c.save(); cam(c, 960, 540, 1.0); sky(c, 0x59bdff, 0xc9f0ff); c.drawPath(ov(700, 1500, 1500, 760), grad(740, 1080, 0x8fe07a, 0x4fb85f)); tree(c, 180, 860, .7, 0x5fc96b, 0x3faa5a); tree(c, 1180, 830, .6, 0x5fc96b, 0x3faa5a, kind=1); A(c, q, "T", 560, 900, .5, "uzgun", dans=False); saksi(c, 680, 900, .5, 0, q.g); drizzle(c, 1330, 360, 2.2, "merak" if b < 4 else "uzgun", q.g, face=-1, look=(.6, .8), gri=0, boy=1, yas=0, **({"smile": -.5} if b >= 4 else {})); c.restore(); ani(c)


def sa4(c, q):
    """Drizzle karar verir: yardim edecegim!"""
    b = q.b - 24; hiz_zemin(c, q.f, 0x8fd0ff, 0xa8dcff); k = ease(cl((b - 1) / 2.5)); drizzle(c, 960, 520, 2.6, "merak" if b < 1 else "gayret" if b < 5 else "sevinc", q.g, sis=.16 * k, dolu=k, hrot=5 * math.sin(b * math.pi), look=(0, .3)); [dml(c, 960 + 520 * math.cos(a) * (1.5 - k), 520 + 380 * math.sin(a) * (1.5 - k), 18, a=1 - k) for a in [j * .63 for j in range(10)]]; ani(c)


V("seed", 1, "TPM", [(sa1, 12, [(3.4, "pop", .5)]), (sa2, 8, [(0, "can", .2), (2.7, "can", .2), (5.3, "can", .2)]), (sa3, 8, []), (sa4, 8, [(1, "yuksel", .3), (5, "ding", .5)])])


def sirri(c, q, k, arka, yakin=True):
    """ayni FOS'lar, kamera saksida"""
    arka(); saksi(c, 1130, 1030, 3.7, k, q.g); yagdir(c, q.f, 1130, -80, 640, 2.4, 1.5, 100); isik(c, 1130, 640, q.f, 5, 220)


def sb1(c, q):
    """cayir -> saman"""
    b = q.b; c.save()
    if b < 4: cam(c, 960, 560, 1.0); cayir(c, 0, q.g, yol=False); sirri(c, q, lerp(0, .6, ease(cl((b + 3) / 5))), lambda: A(c, q, "T", 560, 1250, 2.2, "bezgin", golge=False, look=(.1, -.8)))
    else: cam(c, 960, 560, 1.0); cayir(c, 900, q.g, yol=False); sirri(c, q, lerp(.6, 1.0, ease(cl((b - 4) / 3))), lambda: (saman(c, 560, 1090, 2.1, .03 * math.sin(q.f * .4)), T.eye(c, 520, 700, 40, 46, {**T.D, "look": (.7, .2)}, C(0xffd95a), C(0x9a6a12), 1, 6), T.eye(c, 620, 700, 40, 46, {**T.D, "look": (.7, .2)}, C(0xffd95a), C(0x9a6a12), 1, 6)))
    c.restore(); ani(c)


def sb2(c, q):
    """agac kiligi: saksi kafada"""
    b = q.b - 8; c.save(); cam(c, 960, 560, 1.0); cayir(c, 1900, q.g, yol=False); A(c, q, "T", 860, 1560, 2.5, "sakin", golge=False, look=(.1, -.7), hn=(-90, -120), hf=(80, -130), dans=False); r = 8 * math.sin(b * math.pi / 2); dal(c, 640, 960, -24 + r, 1.8); dal(c, 1330, 940, 26 + r, 1.8); saksi(c, 870, 640, 2.7, lerp(1, 1.6, ease(cl(b / 5))), q.g); yagdir(c, q.f, 900, -120, 380, 2.3, 1.6, 110); isik(c, 880, 380, q.f, 5, 200); c.restore(); ani(c)


def sb3(c, q):
    """mutfakta masa: sandvic + saksi"""
    b = q.b - 16; c.save(); cam(c, 960, 560, 1.0); c.drawRect(R_(-100, -100, W + 100, H + 100), grad(0, H, 0xfff0c4, 0xffdba6)); [c.drawRect(R_(x, -100, x + 90, 900), fill(C(0xfff7dc), .6)) for x in range(-30, W, 180)]; masa(c, -100, 2020, 900); A(c, q, "T", 330, 1370, 2.1, "bezgin", golge=False, look=(.5, -.6)); masa(c, -100, 2020, 900); sandvic(c, 660, 915, 1.6, 0, 1); saksi(c, 1200, 925, 3.4, lerp(1.6, 2.2, ease(cl(b / 5))), q.g); yagdir(c, q.f, 1200, -80, 560, 2.3, 1.5, 110); isik(c, 1200, 560, q.f, 6, 230); c.restore(); ani(c)


def sb4(c, q):
    """hepsi arka arkaya: tohum -> tomurcuk"""
    b = q.b - 24; hiz_zemin(c, q.f, 0x8fe0a8, 0xa6ebba); k = min(3, .3 + 2.9 * ease(cl(b / 6))); saksi(c, 960, 1010, 4.0, k, q.g, rot=3 * math.sin(b * math.pi)); isik(c, 960, 560, q.f, 12, 420, 0xffffff); drizzle(c, 430, 250, 1.3, "sevinc", q.g, look=(.8, .6)); yagmur(c, 960, -40, lerp(760, 480, cl(b / 6)), 170, q.f, 14, 15, 26); ani(c, 1 - cl((b - 6) / 1.5))


V("seed", 2, "TPM", [(sb1, 12, [(0, "yagmur", .4), (4, "fos", .5), (8, "yagmur", .4)]), (sb2, 8, [(0, "fos", .5), (3, "yagmur", .4)]), (sb3, 8, [(0, "fos", .5), (3, "yagmur", .4)]), (sb4, 8, [(0, "yuksel", .4), (6, "parilti", .5)])])


def sc1(c, q):
    """We were wrong: dordu basi onde"""
    b = q.b; c.save(); cam(c, 960, 600, lerp(1.0, 1.12, (b + 4) / 12)); cayir(c, CM6 + 5200, q.g, yol=False, gok=(0x8fc4ff, 0xffe3c0)); [A(c, q, w, x, KG + (10 if w in "PB" else 0), z, "uzgun", face=fc, look=(.2, .7), hrot=8) for w, x, z, fc in (("T", 420, 1.15, 1), ("P", 800, 1.3, 1), ("M", 1140, 1.15, 1), ("B", 1470, 1.2, -1))]; c.restore()


def sc2(c, q):
    """sorry now, sorry now: sirayla ozur"""
    b = q.b - 8; j = min(3, int(b // 2)); w = "PMBT"[j]; hiz_zemin(c, 0, *((0x9ad8ff, 0xb0e2ff), (0xffc8e0, 0xffd8ea), (0xb8ecc0, 0xc8f2ce), (0xffdca8, 0xffe6c0))[j]); s_ = dict(T=2.5, P=3.5, M=2.8, B=3.3)[w]; y = dict(T=1330, P=1090, M=1330, B=1030)[w]; A(c, q, w, 900, y, s_, "uzgun", golge=False, look=(.2, .1), **J(w, "bel" if w == "B" else "goster", q.f)); kalp(c, 1500, 420 + 12 * math.sin(q.f * .2), 2.0 * back(cl((b % 2) * 2)), 0xff8fbf)


def parmakli(c, q, k, x=860):
    """Thumpy'nin uzanan kocaman parmagi; ucu (x, 640)"""
    p = path(("M", -80, 1010), ("Q", x - 640, 960, x - 330, 760), close=False); c.drawPath(p, pen(T.TL, 214)); c.drawPath(p, pen(T.TB, 188)); part(c, ov(x - 290, 730, 150, 132), T.TB, T.TS, T.TL, 11, (18, 18)); q_ = path(("M", x - 250, 660), ("L", x - 20, 640), close=False); c.drawPath(q_, pen(T.TL, 112)); c.drawPath(q_, pen(T.TB, 90)); [part(c, ov(x - 210 + 12 * j, 748 + 56 * j, 62, 40), T.TB, T.TS, T.TL, 9, (8, 8)) for j in range(2)]; c.drawPath(ov(x - 2, 622, 24, 14), fill(T.TH_, .9))


def sc3(c, q):
    """parmagini uzatir; Drizzle once geri cekilir"""
    b = q.b - 16; c.drawRect(R_(0, 0, W, H), grad(0, H, 0x9fd0ff, 0xffe9cc)); parmakli(c, q, 1, lerp(420, 900, ease(cl(b / 2.5)))); g = ease(cl((b - 1.5) / 1.5)) * (1 - ease(cl((b - 4.6) / 3))); drizzle(c, 1340 + 190 * g, 560, 2.0, "uzgun", q.g, face=-1, look=(.7, .1), yas=0, smile=-.8 + .6 * cl((b - 4.6) / 3))


def sc4(c, q):
    """konar; griden beyaza doner"""
    b = q.b - 24; k = 1 - ease(cl((b - 2.4) / 3)); c.drawRect(R_(0, 0, W, H), grad(0, H, karis(0xffd98a, 0x9fd0ff, k), karis(0xfff3d0, 0xffe9cc, k))); 
    if k < .6: isin(c, 960, 470, 18, .5 * (1 - k), q.f * .01) if False else isik(c, 960, 440, q.f, 12, 480, 0xffffff)
    u = ease(cl(b / 2)); parmakli(c, q, 1, 940); ok = b > 4.6; drizzle(c, lerp(1340, 960, u), lerp(560, 470, u) - 40 * math.sin(u * math.pi), 2.0, {**DE["mutlu" if ok else "uzgun"], "gri": k, "boy": lerp(1.0, .62, k), "yas": 0, **({} if ok else {"smile": lerp(.5, -.4, k), "lid": .28 * k, "brow": -20 * k})}, q.g, look=(-.4, .2), hrot=0)


V("seed", 3, "TPM", [(sc1, 12, []), (sc2, 8, [(b, "can", .2) for b in (0, 2, 4, 6)]), (sc3, 8, [(2, "ic", .4)]), (sc4, 8, [(2, "pop", .3), (3, "parilti", .6)])])


def s5_(c, q):
    """I'm sorry, little cloud."""
    f = q.f; hiz_zemin(c, 0, 0xffe0b0, 0xffe8c4); A(c, q, "T", 560, 1330, 2.4, dict(E["sakin"], brow=-10, browh=8), golge=False, look=(.75, -.1), hn=(90, -60), hf=(100, -70), dans=False); drizzle(c, 1290, 480 + 10 * math.sin(f * .1), 1.7, "mutlu" if f > 50 else "merak", q.g, face=-1, look=(.6, .1), hrot=0); 
    if f > 58: kalp(c, 1010, 330 - f * .6 + 30, 1.6 * back(seg(f, 58, 68)), 0xff6f91)


def s6_(c, q):
    """What is your name?"""
    f = q.f; hiz_zemin(c, 0, 0xc3a8ff, 0xd0baff); A(c, q, "M", 760, 1330, 2.8, "mutlu", golge=False, look=(.7, -.2), dans=False, hrot=5, hn=(30, -50)); drizzle(c, 1450, 460, 1.3, "merak", q.g, face=-1, look=(.6, .3))


def s7_(c, q):
    """damlalarla yere bir damla cizer"""
    f = q.f; yerde(c, q); u = ease(seg(f, 10, 74)); N = 26; X, Y = 960, 640
    def nk(t):
        a = t * P2 - math.pi / 2; r = 250; x = r * .72 * math.cos(a) * (1 - .0); y = r * .95 * math.sin(a); 
        if y < 0: x *= max(0, 1 - (abs(y) / (r * .95)) ** 1.6) ** .8; y *= 1.35
        return X + x, Y + y * .8
    for k in range(int(N * u)): x, y = nk(k / N); c.drawPath(ov(x, y, 32, 17), fill(C(0x3f9a5a), .6)); c.drawPath(ov(x, y - 3, 27, 13), fill(C(0x7cc8ff))); c.drawPath(ov(x - 7, y - 6, 9, 4), fill(C(0xffffff)))
    x, y = nk(min(u, .999)); cy_ = y - 330
    if f > 74: x, cy_ = lerp(x, 1480, ease(seg(f, 74, 88))), lerp(cy_, 330, ease(seg(f, 74, 88)))
    elif f > 8: v = (f % 5) / 5; dml(c, x, lerp(cy_ + 90, y, v), 13)
    drizzle(c, x, cy_, 1.25, "gayret" if f < 74 else "sevinc", q.g, look=(0, .8), dolu=.5 if f < 74 else 0)
    if f > 78: isik(c, X, Y, f, 8, 300)


def s8_(c, q):
    """Blip: Drizzle!"""
    f = q.f; hiz_zemin(c, f, 0x8fe0a8, 0xa6ebba); A(c, q, "B", 640, 960, 2.9, "cosku", golge=False, look=(.6, -.2), h=zipla(f, 18, 60), **J("B", "kalk", f)); drizzle(c, 1370, 430 - zipla(f, 18, 40), 1.6, "sevinc", q.g, face=-1, look=(.5, .2)); k = back(seg(f, 10, 20)); word(c, "Drizzle", 1330, 860, 210 * k, 0xffffff, 0x3f5bb5, -4, 38)


S(s5_, 92, [(12, 23)], [(58, "pop", .4)], m="mary")
S(s6_, 54, [(10, 24)], [])
S(s7_, 100, [], [(k, ("d1", "d2", "d3")[k // 6 % 3], .5) for k in range(12, 74, 6)] + [(78, "parilti", .5)])
S(s8_, 60, [(8, 25)], [(10, "tada", .6)])
