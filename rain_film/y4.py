"""8. Gokkusagi + 5. sarki: Rain, Rain, Come and Play + saklambac + veda"""
from y3 import *
from zaman import S, V
CM8 = 13000
AKS = (0xff9d8a, 0xffe6b0)


def cay8(c, q, cm=CM8, gk=1.0, gok=(0x6fcbff, 0xe6f8ff), y=800, gx=960, gy=830, gr=900, gn=1, sy_=170, ev=None):
    """cayir; gokkusagi tepelerin arkasinda"""
    sky(c, *gok)
    if gn: sun(c, 1600, sy_, 84, t=q.g)
    if gk > .01: gokkusagi(c, gx, gy, gr, gk, 42, .85)
    hills(c, 100 + cm * .12, 720, 200, 420, 0xa6e3df, 0x8fd6c4); hills(c, 700 + cm * .3, 800, 170, 330, 0x8fdf8c, 0x6cc873, 1)
    for k, x in strip(cm, .3, 270): tree(c, x, hy(x, 700 + cm * .3, 800, 170, 330, 1) + 24, .8 + .35 * rnd(k, 5), 0x5fc96b, 0x3faa5a, kind=0 if rnd(k, 4) < .6 else 1, fruit=0xff5a5f if rnd(k, 6) < .5 else None)
    grass(c, cm, y, 0x8fe07a, 0x4fb85f)
    if ev: cottage(c, ev[0], ev[1], ev[2])


def cicekler(c, q, n, k, y0=860, y1=1060, x0=-60, x1=1980, seed=0):
    """cayira fiskiran cicekler; k 0..1 dalga"""
    L = sorted(((lerp(y0, y1, rnd(j, 71 + seed)), lerp(x0, x1, (j + rnd(j, 72 + seed)) / n), j) for j in range(n)))
    for y, x, j in L:
        m = back(cl(k * 2.2 - 1.2 * rnd(j, 73 + seed))); z = lerp(.8, 1.35, (y - y0) / max(1, y1 - y0))
        if m <= .02: continue
        if j % 3 == 0: papatya(c, x, y, z * .9, m, q.f)
        else: c.save(); c.translate(x, y); c.rotate(5 * math.sin(q.g * .1 + j)); D_cicek(c, 0, 0, z * 1.5 * m, (0xff6f91, 0xffc93c, 0xb58bff, 0xff9d3c, 0xff5f6e)[j % 5]); c.restore()


from dekor import cicek as D_cicek


def golet(c, q, x, y, rx, ry, ayna=None, dalga=1.0):
    """su birikintisi; ayna(): ters cizilecek yansima (y ekseni kiyida)"""
    m = ov(x, y, rx, ry); c.drawPath(m, pen(C(0x3f9a5a), 16)); c.save(); c.clipPath(m, skia.ClipOp.kIntersect, True); c.drawRect(R_(x - rx, y - ry, x + rx, y + ry), grad(y - ry, y + ry, 0xbfeaff, 0x5ab4f5))
    if ayna: c.save(); c.translate(0, 2 * (y - ry * .72)); c.scale(1, -1); ayna(); c.restore(); c.drawRect(R_(x - rx, y - ry, x + rx, y + ry), fill(C(0x9ad8ff), .32))
    for k in range(4): w = rx * (.16 + .1 * rnd(k, 81)); xx, yy = x + rx * .75 * (rnd(k, 82) * 2 - 1) + 12 * math.sin(q.g * .08 + k), y + ry * .7 * (rnd(k, 83) * 2 - 1); c.drawPath(ov(xx, yy, w, 5), fill(C(0xffffff), .6))
    for k in range(3 if dalga else 0): u = (q.g / 34 + k / 3) % 1; c.drawPath(ov(x + rx * .5 * math.sin(k * 2.1), y + ry * .3 * math.cos(k * 3), 90 * u + 8, (90 * u + 8) * .24), pen(C(0xffffff, 190 * (1 - u)), 6))
    c.restore()


def hepsi8(c, q, xs, y=KG, e="cosku", z=1.0, sira="TPMB", face=(1, 1, 1, 1), look=(.2, -.4), jest=None, hh=None, yag=1, **kw):
    for i, (w, x, fc) in enumerate(zip(sira, xs, face)):
        zz = dict(T=1.1, P=1.25, M=1.1, B=1.15)[w] * z; h = hh(i, w) if hh else 0; A(c, q, w, x, y + (10 if w in "PB" else 0), zz, e if not isinstance(e, dict) else e[w], face=fc, look=look, h=h, yag=yag, **(J(w, jest, q.f + 7 * i) if jest else {}), **kw)
        if w == "B" and yag: snorkel(c, x, y + 10 - h, zz, fc)


# =============================================== GOKKUSAGI
def r1_(c, q):
    """derin nefes: kocaman, bembeyaz"""
    f = q.f; u = ease(seg(f, 8, 50)); k = back(seg(f, 58, 72)); sky(c, 0x59bdff, 0xe3f8ff); rays(c, 960, 520, 0x8fd8ff, 0xb4e6ff, f * .012); z = lerp(1.2, 2.35, u) + .35 * k; drizzle(c, 960, 560 - 30 * u, z, dict(DE["gayret"], dolu=0, op=.35 if f < 50 else 0, sis=.22 * u - .1 * k) if f < 58 else "sevinc", q.g, sq=-.10 * u + .16 * math.sin(k * math.pi), look=(0, -.2), hrot=0)
    for j in range(12):
        if f < 50: a = j * .52; v = ((f * .035 + j * .37) % 1); c.drawLine(960 + (900 - 560 * v) * math.cos(a), 540 + (600 - 330 * v) * math.sin(a), 960 + (820 - 560 * v) * math.cos(a), 540 + (550 - 330 * v) * math.sin(a), pen(C(0xffffff, 230 * v * u), 10))
    if f > 58: isik(c, 960, 540, f, 16, 620, 0xffffff)


def r2_(c, q):
    """yumusak yagmur; tomurcuk acar, eve tepeden bakan dev aycicegi"""
    f = q.f; F0 = 58; u = ease(seg(f, F0, F0 + 44)); ac = back(seg(f, F0 + 32, F0 + 50), 1.4); tt = 3 * math.sin(f * 1.5) * seg(f, 38, F0) * (f < F0 + 4); h = 760 * u; z = lerp(1.35, .76, u)
    c.save(); cam(c, lerp(960, 1010, u), lerp(700, 480, u), z, 0, sars_(f, (F0,), 8), f); cay8(c, q, CM8, 0, ev=(1560, 850, 1.05)); c.drawRect(R_(-900, 1070, 2900, 2200), fill(C(0x4fb85f))); X = 960
    if u > .01: dev_cicek(c, X, KG - 80, h, ac, q.g, .5 + .5 * u)
    saksi(c, X, KG + 6, 1.5, 3.0 if u < .02 else 0, q.g, rot=tt); [hepsi8(c, q, (560, 1290, 330, 1520), KG + 20, "merak" if f < F0 else "cosku", look=(.6, -.2) if f < F0 else (.4, -.95), face=(1, -1, 1, -1), yag=0)]
    drizzle(c, X + 400 * u, lerp(495, 40, u), lerp(1.08, 1.4, u), "huzur" if f < F0 else "sevinc", q.g, look=(0, .7)); yagmur(c, X, lerp(510, -110, u), KG - 150, lerp(150, 700, u), f, int(lerp(16, 46, u)), 11, 14); isik(c, X, lerp(780, 200, u), f, 9, lerp(170, 380, u), 0xffffff); c.restore()


def r3_(c, q):
    """gunes yagmurun icinden gecer; gokkusagi butun gogu kaplar"""
    f = q.f; k = ease(seg(f, 22, 84)); c.save(); cam(c, 960, lerp(600, 540, k), lerp(1.12, 1.0, ease(seg(f, 0, q.n))), 0, 0, f); cay8(c, q, CM8 + 40, k, gr=880, gy=850, ev=(1560, 850, .8))
    for j in range(7): a = 2.2 + .17 * j; c.drawPath(path(("M", 1600, 170), ("L", 1600 + 1900 * math.cos(a), 170 + 1900 * math.sin(a)), ("L", 1600 + 1900 * math.cos(a + .07), 170 + 1900 * math.sin(a + .07))), fill(C(0xfff6c8), .20 + .06 * math.sin(f * .1 + j)))
    dev_cicek(c, 1130, 900, 470, 1, q.g, .62); saksi(c, 1130, 945, .95, 0, q.g)
    for w, x, zz in (("M", 420, .62), ("T", 600, .66), ("P", 780, .72), ("B", 915, .66)): A(c, q, w, x, 970, zz, "cosku" if f > 40 else "merak", look=(.35, -.95), hrot=-10)
    drizzle(c, lerp(960, 640, k), 330 - 40 * math.sin(k * math.pi), .95, "sevinc", q.g, look=(.2, .4)); yagmur(c, 960, -40, 1000, 960, f, 46, 7, 13); isik(c, 960, 420, f, 12, 760, 0xffffff) if f > 60 else None; c.restore()


def r4_(c, q):
    """Pip: Wow! Sun and rain made a rainbow!"""
    f = q.f; sky(c, 0x6fcbff, 0xe6f8ff); gokkusagi(c, 1000, 1010, 1060, 1, 74, .95); sun(c, 1700, 190, 110, t=f); A(c, q, "P", 860, 1120, 3.6, "cosku", golge=False, look=(.3, -.5), hn=(0, 80 + 24 * math.sin(f * .4)), hf=(0, 40), wind=.4, dans=False); yagmur(c, 960, -60, 1100, 980, f, 16, 10, 15)


S(r1_, 88, [], [(8, "yuksel", .5), (58, "parlak", .6), (58, "ding", .4)], m="-")
S(r2_, 142, [], [(6, "yagmur", .25), (40, "titre", .5), (58, "firla", .7), (90, "patlat", .5), (92, "parilti", .8)], m="ruya")
S(r3_, 132, [], [(22, "yuksel", .35), (60, "parlak", .8), (84, "ding", .5)])
S(r4_, 100, [(10, 26)], [(2, "ding", .3)])


# =============================================== DRIZZLE ISE YARAR (sicakta ozledikleri uc sey)
def n1_(c, q):
    """Blip'in kuruyan birikintisi dolar"""
    f = q.f; k = ease(seg(f, 16, 52)); hiz_zemin(c, 0, 0x9ad8ff, 0xb0e2ff); c.drawPath(ov(960, 1010, 900, 150), fill(C(0x7fd66c))); golet(c, q, 960, 1000, 60 + 620 * k, 8 + 86 * k); hh = 380 * math.sin(seg(f, 56, 76) * math.pi); drizzle(c, 960 + 330 * ease(seg(f, 50, 62)), 200, 1.3, "sevinc", q.g, look=(-.2, .8))
    if f < 54: yagmur(c, 960, 290, 960, 150, f, 18, 14, 34)
    A(c, q, "B", lerp(420, 960, ease(seg(f, 56, 76))), 985 - hh + (0 if f < 76 else 10), 2.6, "uzgun" if f < 18 else "cosku" if f < 76 else "huzur", golge=False, dans=False, look=(.7, .3), uzun=1 if 58 < f < 74 else 0)
    if f >= 76: tac(c, 960, 1000, seg(f, 75, 92), 330, 330)


def n2_(c, q):
    """Pip'e golge"""
    f = q.f; k = ease(seg(f, 14, 32)); c.save(); cam(c, 960, 620, 1.2); cay8(c, q, CM8 + 700, 0, SICAK if False else (0xffd07a, 0xfff0c8)); sun(c, 1500, 210, 120 + 8 * math.sin(f * .3), 0xffb02e, True, f * 2); x = lerp(1900, 900, k); c.drawPath(ov(900, KG + 14, 300 * k, 36 * k), fill(C(0x1f5a4a), .35)); A(c, q, "P", 900, KG + 10, 1.7, "eyvah" if f < 26 else "gul", look=(.4, -.7) if f < 40 else (0, 0), hn=(0, 30) if f > 40 else (0, 100), hf=(0, 10), lean=-8 * seg(f, 40, 50))
    if f < 26: ter(c, 900, 760, 1, f)
    if f > 44: gozluk(c, "P", 900 - 12, KG + 10, 1.7)
    drizzle(c, x, 420, 1.45, "mutlu", q.g, look=(-.2, .8), hrot=0); c.restore()


def n3_(c, q):
    """Momo pofuduk firin: tiss, serinler"""
    f = q.f; k = seg(f, 24, 60); hiz_zemin(c, 0, karis(0xffb27a, 0xa8dcff, k), karis(0xffc090, 0xbce6ff, k)); c.drawPath(ov(960, 1090, 1100, 190), fill(C(0x7fd66c))); A(c, q, "M", 900, 1030, 2.0, dict(smile=-.4, op=.45, lid=.35, brow=-12) if f < 30 else "huzur" if f < 66 else "cosku", kabar=.9 - .5 * k, look=(.1, -.3), dans=False); drizzle(c, 960, 190, 1.35, "mutlu", q.g, look=(-.1, .8))
    if f < 22: ter(c, 980, 520, 1.6, f, 5)
    if f > 16: yagmur(c, 950, 280, 480, 170, f, 14, 12, 26)
    if 24 < f < 70:
        for j in range(9): v = (f * .03 + j / 9) % 1; c.drawCircle(960 + 330 * (rnd(j, 5) - .5) * (1 + v), 470 - 330 * v, 30 + 56 * v, fill(C(0xffffff), .75 * (1 - v) * (1 - seg(f, 54, 70))))


S(n1_, 96, [], [(10, "yagmur", .45), (30, "yagmur", .4), (56, "hop", .6), (76, "sicra", .9), (84, "kikir", .4)], m="hafif")
S(n2_, 78, [], [(14, "vup", .4), (32, "ohh", .5), (44, "ding", .4)])
S(n3_, 84, [], [(16, "yagmur", .4), (24, "tis", .9), (60, "ohh", .4)])


def giy(w, a, b, s, y, ad): 
    def fn(c, q):
        f = q.f; k = back(seg(f, 0, 9), 1.6); hiz_zemin(c, f, a, b); A(c, q, w, 960, y, s * (.8 + .2 * k), "cosku", golge=False, look=(.2, -.1), yag=1, sq=wob(f, 0, .16, 8, 7), dans=False, **J(w, "kalk", f)); 
        if w == "B": snorkel(c, 960, y, s * (.8 + .2 * k))
        isik(c, 960, 560, f, 9, 520, 0xffffff)
    fn.__name__ = ad; return fn


S(giy("P", 0x9ad8ff, 0xb4e4ff, 3.2, 990, "z1"), 22, [], [(0, "pop", .8), (3, "tik", .3)], m="coskulu")
S(giy("M", 0xffc8e0, 0xffd8ea, 2.5, 1010, "z2"), 22, [], [(0, "pop", .8), (3, "tik", .3)])
S(giy("B", 0xb8ecc0, 0xc8f2ce, 3.6, 960, "z3"), 22, [], [(0, "pop", .8), (3, "tik", .3)])
S(giy("T", 0xffd86a, 0xffe38f, 1.95, 1020, "z4"), 34, [], [(0, "pop", .9), (3, "tada", .5)])


# =============================================== RAIN, RAIN, COME AND PLAY (132)
def pa1(c, q):
    """yagmurda yuruyus: Drizzle onde"""
    b = q.b; st = lambda i, w: 46 * abs(math.sin((b + .25 * i) * math.pi)); c.save(); cam(c, 960, 555, 1.04); cay8(c, q, CM8 + 1600 + q.f * 4, 1); hepsi8(c, q, (330, 720, 1060, 1390), hh=st, jest="dans"); drizzle(c, 1620, 330 + 24 * math.sin(b * math.pi), 1.15, "sevinc", q.g, look=(-.4, .5)); yagmur(c, 960, -40, 1040, 980, q.f, 40, 9, 24); c.restore()


def pa2(c, q):
    """gokkusagi birikintide yansir"""
    b = q.b - 8; c.save(); cam(c, 960, 560, lerp(1.12, 1.0, ease(b / 8))); cay8(c, q, CM8 + 2500, ease(cl((b + .5) / 3)), y=700, gy=730, gr=760); al = lambda: (gokkusagi(c, 960, 800, 640, ease(cl((b + .5) / 3)), 40, .9), [A(c, q, w, x, 790, z, "cosku", yag=1, golge=False) for w, x, z in (("T", 560, .8), ("P", 830, .9), ("M", 1090, .8), ("B", 1340, .85))])
    golet(c, q, 960, 950, 830, 170, al); [A(c, q, w, x, 800, z, "cosku", yag=1, look=(.1, .7)) for w, x, z in (("T", 560, .8), ("P", 830, .9), ("M", 1090, .8), ("B", 1340, .85))]; snorkel(c, 1340, 800, .85); drizzle(c, 300, 300, 1.0, "sevinc", q.g, look=(.6, .6)); yagmur(c, 960, -40, 900, 960, q.f, 26, 7, 20); c.restore()


def pa3(c, q):
    """splash and dance: iki sirali dans"""
    b = q.b - 16; j = int(b) % 2; c.save(); cam(c, 960, 640, 1.25, 1.5 * math.sin(b * math.pi)); cay8(c, q, CM8 + 3300, 1); golet(c, q, 960, 1000, 1000, 74); sx = 60 * math.sin(b * math.pi / 2)
    for i, (w, x, z) in enumerate((("T", 440, 1.15), ("P", 860, 1.45), ("M", 1210, 1.2), ("B", 1530, 1.35))):
        u = (b + .5 * (i % 2)) % 1; h = 80 * math.sin(u * math.pi); A(c, q, w, x + sx, 985, z, "cosku", h=h, face=1 if int(b / 2 + i) % 2 else -1, yag=1, dans=False, hrot=6 * math.sin(b * math.pi + i), **J(w, "dans", q.f + 9 * i)); tac(c, x + sx, 1000, (u + .02) % 1 * 1.6 if u < .6 else 0, 90, 130, 5)
        if w == "B": snorkel(c, x + sx, 985 - h, z, 1 if int(b / 2 + i) % 2 else -1)
    c.restore()


def pa4(c, q):
    """Thumpy, Drizzle'a minik sapka takar"""
    b = q.b - 24; k = back(cl((b - 1.6) / .8), 1.5); hiz_zemin(c, q.f, 0x9ad8ff, 0xb0e2ff); gokkusagi(c, 960, 1250, 1120, 1, 60, .55); A(c, q, "T", 470, 1330, 2.4, "cosku", golge=False, look=(.75, -.1), yag=1, hn=(90, -80 - 40 * (b < 2)), hf=(110, -90 - 60 * (b < 2)), dans=False); y = 520 + 14 * math.sin(b * math.pi); e = "merak" if b < 2 else "sevinc"; drizzle(c, 1300, y, 2.0, e, q.g, face=-1, look=(.6, -.3) if b < 2 else (.4, .2), hrot=0); T.sapka(c, 1310, lerp(120, y - 128, k), 1.1, T.YAG["T"][0], T.YAG["T"][1], C(0x7a5a12), -8 + 3 * math.sin(b * math.pi)); yagmur(c, 1300, y + 120, 1120, 210, q.f, 18, 14, 26)
    if b > 2.4: isik(c, 1300, 420, q.f, 9, 380, 0xffffff)


V("play", 1, "TPM", [(pa1, 12, [(b, "yagmur", .22) for b in range(0, 12, 3)]), (pa2, 8, [(1, "parlak", .4)]), (pa3, 8, [(b, ("plop", "splat")[b % 2], .35) for b in range(8)]), (pa4, 8, [(1.8, "pop", .6), (2.4, "ding", .4)])])


def pb1(c, q):
    """cizmeler yakin: vurusta plip plop"""
    b = q.b; c.save(); cam(c, 960, 850, 2.1); cay8(c, q, CM8 + 4200, 0); golet(c, q, 960, 1010, 760, 60)
    for i, (w, x, z) in enumerate((("T", 620, 1.25), ("P", 905, 1.7), ("M", 1110, 1.35), ("B", 1310, 1.4))):
        u = (b - .5 * i) % 2; h = 95 * math.sin(cl(u / .9) * math.pi); A(c, q, w, x, 990, z, "cosku", h=h, yag=1, dans=False); tac(c, x + (20 if w == "T" else 0), 1005, cl((u - .9) / .9) if u > .9 else 0, 80, 120, 5)
        if w == "B": snorkel(c, x, 990 - h, z)
    c.restore()


def pb2(c, q):
    """en buyuk birikinti: kamera acilir"""
    b = q.b - 8; u = ease(cl((b - 1) / 4)); c.save(); cam(c, lerp(560, 960, u), lerp(800, 560, u), lerp(2.0, 1.0, u)); cay8(c, q, CM8 + 5000, 1, y=720, gy=760, gr=820); golet(c, q, 1150, 940, 860, 150, lambda: gokkusagi(c, 1150, 830, 700, 1, 40, .9))
    for w, x, z, y in (("M", 90, .72, 850), ("T", 260, .78, 870), ("P", 430, .85, 900), ("B", 560, .72, 935)): A(c, q, w, x, y, z, "saskin" if b < 5 else "cosku", look=(.9, .4), yag=1)
    snorkel(c, 560, 935, .72); c.restore()
    if b > 5.5: isik(c, 1150, 760, q.f, 10, 620, 0xffffff)


def pb3(c, q):
    """sirayla: plip, plop, splas"""
    b = q.b - 16; j = min(2, int(b / 2.667)); t = b - 2.667 * j; w = "PMB"[j]; z = (2.4, 1.9, 2.5)[j]; r, hh = ((150, 150), (260, 280), (430, 460))[j]; ln = 1.2; u = cl(t / ln); c.save(); cam(c, 960, 560, 1.0, 0, 6 * (j + 1) * math.exp(-(t - ln) * 5) if t > ln else 0, q.f); cay8(c, q, CM8 + 5200 + 300 * j, 1, y=640, gn=0, gx=960, gy=760, gr=860); golet(c, q, 960, 960, 900, 170); h = 420 * math.sin(math.pi * (.35 + .65 * u)); A(c, q, w, lerp(560, 960, u), 985, z, "cosku", h=h if t < ln else 0, golge=False, yag=1, dans=False, look=(.3, .3), uzun=1 if t < ln and w == "B" else 0, **J(w, "kalk", q.f))
    if w == "B": snorkel(c, lerp(560, 960, u), 985 - (h if t < ln else 0), z)
    if t > ln: tac(c, 960, 990, (t - ln) / 1.45, r, hh); word(c, ("plip", "plop", "SPLASH!")[j], 1440, 420, (150, 190, 230)[j] * back(cl((t - ln) * 5)), 0xffffff, 0x3f5bb5, (-6, 5, -4)[j], 34)
    c.restore()


def pb4(c, q):
    """Thumpy kosar, herkes kacar: THUMP!"""
    b = q.b - 24; X = 1080; T0, T1 = 2.6, 4.0; f = q.f; t = b - T1; c.save(); cam(c, 960, 560, 1.0, 0, 34 * math.exp(-t * 2.2) if t > 0 else 0, f); cay8(c, q, CM8 + 6400, 1, y=680, gy=800); golet(c, q, X, 950, 760, 150)
    if t < 0:
        for w, x, z in (("P", 900, 1.0), ("M", 1130, .9), ("B", 1330, .9)): k = ease(cl((b - .6) / 2.4)); A(c, q, w, x + 1500 * k * (1 if x > 1000 else 1), 860, z, "eyvah", face=1, yag=1, golge=False, dans=False, **({} if w == "B" else {k_: v for k_, v in (pkosu(q.g) if w == "P" else mkosu(q.g)).items() if k_ != "dans"}))
    if b < T0: x = lerp(-420, 460, b / T0); A(c, q, "T", x, 1000, 1.45, "cosku", yag=1, **kosu(q.g))
    elif t < 0: u = (b - T0) / (T1 - T0); A(c, q, "T", lerp(460, X, u), 1000, lerp(1.45, 1.7, u), "cosku", h=290 * math.sin(u * math.pi) ** .8, yag=1, dans=False, golge=False, rot=-10 * (1 - u), **J("T", "kalk", f))
    else: A(c, q, "T", X, 1000, 1.7, "cosku", yag=1, dans=False, golge=False, sq=wob(t, 0, .25, .9, 1), **J("T", "kalk", f)); tac(c, X, 1010, t / 2.6, 760, 1000, 11, .8); word(c, "THUMP!", 960, 330, 330 * back(cl(t * 3)), 0xffffff, 0x3f5bb5, -5, 44)
    c.restore()
    if t > 1.0: su_yuzey(c, lerp(1150, -120, ease(cl((t - 1.0) / 1.6))), f, .9)


V("play", 2, "TPM", [(pb1, 12, [(b, ("plop", "splat")[b % 2], .16) for b in range(0, 12)]), (pb2, 8, [(1, "vuhu", .4), (5.5, "ding", .5)]), (pb3, 8, [(1.2, "d3", .8), (3.87, "plop", .6), (6.53, "sicra", .5)]), (pb4, 8, [*[(k * .5, "pat", .5) for k in range(5)], (2.6, "firla", .5), (4, "thump", 1.2), (4, "sicra", .6), (4.6, "splash_", .45)])])


def pc1(c, q):
    """su ekrandan akar; sirilsiklam kahkaha, Thumpy buluta sarilir"""
    b = q.b; f = q.f; y = lerp(-120, 1200, ease(cl((b + 4) / 2.6))); c.save(); cam(c, 960, 600, lerp(1.12, 1.2, (b + 4) / 12)); cay8(c, q, CM8 + 6400, 1); golet(c, q, 960, 1010, 940, 60)
    for w, x, z, fc in (("P", 900, 1.3, 1), ("M", 1230, 1.15, -1), ("B", 1540, 1.25, -1)): A(c, q, w, x, KG + 6, z, "gul", face=fc, yag=1, look=(.4, -.2), **(J(w, "kalk", f) if b > 1 else {})); islak(c, x, KG + 6, z, w, f, 5)
    snorkel(c, 1540, KG + 6, 1.25, -1); X = 480; k = back(cl((b - 1) / 1.5)); A(c, q, "T", X, KG, 1.25, "gul" if b < 1 else "huzur", yag=1, look=(.7, .1), hn=(70 * k + 20, -46 * k), hf=(76 * k, -64 * k)); drizzle(c, lerp(760, 640, k), lerp(200, 700, k) if b < 8 else 700, .85, "mutlu", q.g, look=(-.5, -.3), hrot=6 * math.sin(b * math.pi)); kalp(c, 640, 480 - 10 * math.sin(b * 3), 1.1 * k, 0xff6f91) if b > 1.6 else None; c.restore()
    if y < 1150: c.save(); c.translate(0, 0); c.drawPath(path(("M", -20, H + 40), ("L", -20, y), *[("Q", -20 + 220 * (k + .5), y + (90 if k % 2 else -70), -20 + 220 * (k + 1), y) for k in range(9)], ("L", 1980, H + 40)), fill(C(0x7cc8ff), .85)); c.restore()
    for j in range(8): v = cl((b + 3 - .25 * rnd(j, 3) * 4) / (3 + 3 * rnd(j, 4))); dml(c, 140 + 230 * j, 100 + 800 * rnd(j, 6) + 340 * v * v, 24 + 14 * rnd(j, 7), a=.8 * (1 - v)) if v < 1 and b > -2.5 else None


def pc2(c, q):
    """cicekler fiskirir, hepsi sallanir"""
    b = q.b - 8; c.save(); cam(c, 960, 560, 1.05); cay8(c, q, CM8 + 7400, 1); cicekler(c, q, 26, cl(b / 5), 850, 930); sal = 9 * math.sin(b * math.pi / 2); hepsi8(c, q, (400, 780, 1120, 1450), z=1.0, rot=sal, jest="salla"); drizzle(c, 960 + 560 * math.sin(b * .8), 250, 1.0, "sevinc", q.g, look=(0, .8)); yagmur(c, 960 + 560 * math.sin(b * .8), 320, 900, 110, q.f, 12, 9, 22); cicekler(c, q, 16, cl((b - .8) / 5), 1040, 1075, seed=5); c.restore()


def pc3(c, q):
    """come again another day: bu kez davet; dondururler"""
    b = q.b - 16; hiz_zemin(c, q.f * 2, 0xffd6ea, 0xffe4f2); a0 = b * math.pi / 4
    P_ = [(w, a0 + i * P2 / 4) for i, w in enumerate("TPMB")]
    for w, a in sorted(P_, key=lambda t: math.sin(t[1])): x, y = 960 + 560 * math.cos(a), 935 + 95 * math.sin(a); z = dict(T=1.5, P=1.7, M=1.5, B=1.6)[w] * (.92 + .13 * math.sin(a)); A(c, q, w, x, y, z, "cosku", face=1 if x < 960 else -1, yag=1, look=(.6, -.4), **J(w, "kalk", q.f)); snorkel(c, x, y, z, 1 if x < 960 else -1) if w == "B" and q.b % 1 > 2 else None
    drizzle(c, 960, 215 + 20 * math.sin(b * math.pi), 1.3, "sevinc", q.g, hrot=8 * math.sin(b * math.pi), look=(0, .4)); [kalp(c, 960 + 420 * math.cos(j * 1.26 + b * .4), 250 + 170 * math.sin(j * 1.26 + b * .4), 1.0 + .2 * math.sin(b * P2 + j), (0xff6f91, 0xffc93c, 0x59c1ff, 0xb58bff, 0x8be36b)[j]) for j in range(5)]


def genis(c, q, k, z, gok=(0x6fcbff, 0xe6f8ff)):
    cam(c, 960, 540, z); cay8(c, q, CM8 + 40, 1, gok=gok, gr=880, gy=850, ev=(1590, 850, .8)); cicekler(c, q, 34, k, 840, 935); dev_cicek(c, 1240, 900, 500, 1, q.g, .66); saksi(c, 1240, 945, 1.0, 0, q.g)


def pc4(c, q):
    """genis plan: cicekler, gokkusagi, dordu ve bulut"""
    b = q.b - 24; c.save(); genis(c, q, 1, lerp(1.25, 1.0, ease(b / 8))); [A(c, q, w, x, 975, z, "cosku", yag=1, look=(.2, -.3), **J(w, "kalk", q.f + i * 6)) for i, (w, x, z) in enumerate((("M", 410, .72), ("T", 620, .78), ("P", 830, .85), ("B", 1000, .78)))]; snorkel(c, 1000, 975, .78); drizzle(c, 720, 400 + 14 * math.sin(b * math.pi), 1.1, "sevinc", q.g, look=(.1, .6)); cicekler(c, q, 22, 1, 1030, 1075, seed=9); isik(c, 960, 420, q.f, 12, 800, 0xffffff); c.restore()


V("play", 3, "TPM", [(pc1, 12, [(-0, "vuhu", .4), (4.6, "kikir", .4)]), (pc2, 8, [(b, "pop", .3) for b in range(0, 6)]), (pc3, 8, [(4, "parlak", .3)]), (pc4, 8, [(1, "ding", .3)])])


# =============================================== SAKLAMBAC (acilistaki saklanmanin oyun hali)
def gozlu_saman(c, q, x, y, s, look, adim=0):
    f = q.f; [T.bot(c, x + sx * 90 * s - 10, y - 30 * s - (26 * max(0, math.sin(f * .5 + (sx > 0) * math.pi)) if adim else 0), 0, .95 * s, T.YAG["T"][2], T.YAG["T"][3], T.TL) for sx in (-1, 1)]; saman(c, x, y - 34 * s, s, .03 * math.sin(f * .5) if adim else 0); [T.eye(c, x + d * s, y - 230 * s, 25 * s, 30 * s, {**T.D, "look": look}, C(0xffd95a), C(0x9a6a12), 1, 6) for d in (-32, 34)]


def e1_(c, q):
    """saman yigini parmak ucunda yurur; Drizzle arar"""
    f = q.f; c.save(); cam(c, 960, 590, 1.08); cay8(c, q, CM8 + 8600, 1); cicekler(c, q, 16, 1, 850, 910); yur = f < 34 or 66 < f; x = lerp(300, 560, seg(f, 0, 34)) + 260 * seg(f, 66, 100); d = 1200 + 260 * math.sin(f * .07); cali(c, 1620, KG + 10, 1.0); A(c, q, "P", 1620, KG - 130, 1.0, "gul", golge=False, look=(-.8, 0), face=1); cali(c, 1620, KG + 40, 1.0)
    gozlu_saman(c, q, x, KG + 20, 1.2, (.9, -.5) if not yur else (.8, 0), yur); drizzle(c, d, 420, 1.15, "merak", q.g, face=1 if math.cos(f * .07) > 0 else -1, look=(.8, .4)); c.restore()


def e2_(c, q):
    """buldu! FOS, kahkaha"""
    f = q.f; F0 = 40; c.save(); cam(c, 900, 590, 1.12, 0, sars_(f, (F0,), 8), f); cay8(c, q, CM8 + 8900, 1); X = 760
    if f < F0: gozlu_saman(c, q, X, KG + 20, 1.3, (.7, -.8)); drizzle(c, lerp(1500, X + 40, ease(seg(f, 0, 26))), lerp(420, 330, ease(seg(f, 0, 26))), 1.05, "merak" if f < 28 else "sevinc", q.g, face=-1, look=(.3, .8))
    else:
        g = 1.8 if f < F0 + 26 else .8; c.drawPath(ov(X, KG + 14, 330, 46), fill(C(0xeab33a))); A(c, q, "T", X, KG + 6, 1.3, "gul", yag=1, look=(.1, -.5), dans=False, **J("T", "kalk", f)); [c.drawLine(X - 300 + 40 * j, KG + 6 - 20 * rnd(j, 4), X - 260 + 40 * j + 20 * rnd(j, 5), KG - 24 - 20 * rnd(j, 6), pen(C(0xd99a24), 9)) for j in range(15)]; [c.drawLine(X + (900 * rnd(j, 7) - 450) * seg(f, F0, F0 + 16), KG - 330 + 300 * rnd(j, 8) - 160 * math.sin(seg(f, F0, F0 + 16) * 3.14), X + (900 * rnd(j, 7) - 450) * seg(f, F0, F0 + 16) + 44, KG - 340 + 300 * rnd(j, 8) - 160 * math.sin(seg(f, F0, F0 + 16) * 3.14), pen(C(0xffd95a), 9)) for j in range(20)] if f < F0 + 16 else None; BY(c, q, X + 70, 270, KG - 520, 1.0, "sevinc", g, look=(-.1, .8)); kahkaha(c, X + 470, KG - 130, f, 1.1)
    c.restore()


def e3_(c, q):
    """simdi Drizzle saklanir: Momo'nun yunu gibi"""
    f = q.f; bak_ = 34 < f < 62; c.save(); cam(c, 960, 600, 1.12); cay8(c, q, CM8 + 9800, 1); cicekler(c, q, 14, 1, 850, 910); X = 1180
    drizzle(c, X - 120, KG - 330, 1.15, "huzur" if not bak_ else "mutlu", q.g, look=(-.9, .2), hrot=0) if False else None
    A(c, q, "T", 400, KG, 1.15, "merak", yag=1, look=(.9 * math.sin(f * .12), .2), face=1); papatya(c, 700, KG + 20, 1.4, 1, f); A(c, q, "P", 820, KG + 14, 1.35, "merak", yag=1, face=-1, look=(.6, .7), lean=16); A(c, q, "M", X, KG, 1.3, "merak", look=(.8 * math.sin(f * .1 + 1), -.1), face=1); drizzle(c, X + 18, KG - 505, 1.12, dict(DE["mutlu"], op=0, lid=.98 if not bak_ else 0), q.g, look=(-.9, .3), hrot=0); A(c, q, "B", 1600, KG + 14, 1.25, "gul" if f > 40 else "merak", face=-1, look=(.6, -.7) if f > 40 else (.2, .2)); c.restore()


def e4_(c, q):
    """tek damla Momo'nun burnuna: herkes guler"""
    f = q.f; D1 = 26; hiz_zemin(c, 0 if f < D1 else f, 0xffc8e0, 0xffd8ea); A(c, q, "M", 900, 1330, 2.7, "merak" if f < D1 else "saskin" if f < D1 + 14 else "gul", golge=False, look=(.4, -.2) if f < D1 else (.1, -.95), dans=False); yy = 1330 - 334 * 2.7; drizzle(c, 930, yy - 30, 2.2, dict(DE["mutlu"], op=0) if f < D1 + 14 else "sevinc", q.g, look=(.3, .9), hrot=0)
    if 12 < f < D1: u = seg(f, 12, D1); dml(c, 1180, lerp(600, 770, u * u), 20)
    if D1 <= f < D1 + 14: sicra(c, 1180, 770, f - D1, 8, 110)
    if f > D1 + 14: kahkaha(c, 1420, 900, f, 1.6)


S(e1_, 104, [], [*[(k, "pat", .3) for k in range(2, 34, 6)], (36, "sasir", .4), *[(k, "pat", .3) for k in range(68, 104, 6)]], m="sinsi")
S(e2_, 104, [], [(28, "ding", .5), (40, "fos", 1.0), (42, "puf", .4), (50, "kikir", .7), (74, "kikir", .5)], m="hafif")
S(e3_, 92, [], [(4, "sil", .3), (34, "pop", .4), (44, "kikir", .3)])
S(e4_, 76, [], [(26, "d3", 1.0), (42, "kikir", .8), (58, "kikir", .5)])


# =============================================== nakarat bir kez daha: semsiye kayigi + gokkusagi kaydiragi
def pd1(c, q):
    """ters semsiye kayik olur"""
    b = q.b; f = q.f; c.save(); cam(c, 960, 560, 1.0); cay8(c, q, CM8 + 10600 + f * 2, 1, y=640, gy=760, gr=840); y = 800; c.drawRect(R_(-100, y, W + 100, H + 100), grad(y, H, 0xa8e0ff, 0x4aa8f0)); X = 900 + 40 * math.sin(b * math.pi / 4); r = 4 * math.sin(b * math.pi / 2); c.save(); c.translate(X, 880 + 10 * math.sin(b * math.pi)); c.rotate(r)
    for w, x, z, yy in (("M", -230, 1.05, 20), ("T", 0, 1.1, 40), ("P", 240, 1.25, 10)): A(c, q, w, x, yy, z, "cosku", golge=False, yag=1, look=(.6, -.2), **J(w, "kalk" if w != "P" else "goster", f))
    n = 6; cols = (0xff6f91, 0xffc93c, 0x59c1ff, 0x8be36b, 0xb58bff, 0xff9d3c); R = 470
    for k in range(n): a0, b0 = -R + 2 * R * k / n, -R + 2 * R * (k + 1) / n; part(c, path(("M", a0, -60), ("Q", (a0 + b0) / 2, -34, b0, -60), ("Q", b0 * .9, 110, 0, 150), ("Q", a0 * .9, 110, a0, -60)), C(cols[k]), C(cols[k], 215), C(0x5a3f7a), 8, (6, 6))
    c.restore(); A(c, q, "B", 1640, 930 + 8 * math.sin(b * math.pi), 1.3, "cosku", golge=False, face=-1, **J("B", "kalk", f)); snorkel(c, 1640, 930 + 8 * math.sin(b * math.pi), 1.3, -1); c.drawPath(path(("M", 1350, 860), ("Q", 1450, 960, 1590, 890), close=False), pen(C(0xb97a3c), 12)); drizzle(c, 420, 270, 1.15, "sevinc", q.g, look=(.6, .6), yanak=1)
    for j in range(5): v = 0; c.drawPath(path(("M", -60, 930 + 34 * j), *[("Q", -60 + 130 * (k + .5), 930 + 34 * j + (20 if (k + j) % 2 else -20) * math.cos(f * .1 + j), -60 + 130 * (k + 1), 930 + 34 * j) for k in range(17)], ("L", 2150, 1200), ("L", -60, 1200)), fill(C((0x7cc8ff, 0x6dbef8)[j % 2]), .5))
    yagmur(c, 960, -40, 1000, 980, f, 26, 8, 22); c.restore()


def kaydirak(c, q, b, w_, hiz):
    """gokkusagi seridi, kameraya dogru akar"""
    f = q.f; P0, P1 = (-200, 150), (2120, 960); 
    for j, col in enumerate((0xff5f6e, 0xff9d3c, 0xffd83d, 0x6fdc6a, 0x59b8ff, 0xa884ff)): c.drawPath(path(("M", -200, 430 + 66 * j), ("Q", 900, 470 + 66 * j, 2120, 960 + 66 * j), ("L", 2120, 1030 + 66 * j), ("Q", 900, 540 + 66 * j, -200, 498 + 66 * j)), fill(C(col)))
    for k in range(9): u = ((k / 9 + f * hiz) % 1); x = -200 + 2320 * u; y = (1 - u) ** 2 * 430 + 2 * u * (1 - u) * 470 + u * u * 960; c.drawLine(x, y + 40 + 40 * (k % 6), x - 170, y + 40 + 40 * (k % 6) - 60 * u - 14, pen(C(0xffffff, 200), 9))


def pd2(c, q):
    """gokkusagindan kayarlar"""
    b = q.b - 8; f = q.f; sky(c, 0x59bdff, 0xd9f4ff); sun(c, 1640, 190, 100, t=f); [cloud(c, (300 + 520 * k - f * 9) % 2500 - 250, 900 + 60 * (k % 2), 1.3) for k in range(5)]; kaydirak(c, q, b, 0, .02)
    for i, (w, u0, z) in enumerate((("B", .72, 1.1), ("P", .54, 1.25), ("M", .355, 1.05), ("T", .17, 1.05))): u = u0 + .03 * math.sin(b * math.pi / 2 + i); x = -200 + 2320 * u; y = (1 - u) ** 2 * 430 + 2 * u * (1 - u) * 470 + u * u * 960 + 150; A(c, q, w, x, y, z, "cosku", golge=False, yag=1, rot=8 + 16 * u, h=10 * abs(math.sin(b * math.pi + i)), look=(.9, .2), wind=.8, **J(w, "kalk", f + 5 * i))
    drizzle(c, 1500, 300 + 20 * math.sin(b * math.pi), 1.0, "sevinc", q.g, kay=-.2, look=(.7, .4)); speed(c, f, 9, .4)


def pd3(c, q):
    """ucu birikintiye: teker teker lop"""
    b = q.b - 16; f = q.f; c.save(); cam(c, 960, 560, 1.0); cay8(c, q, CM8 + 12000, 0, y=680); 
    for j, col in enumerate((0xff5f6e, 0xff9d3c, 0xffd83d, 0x6fdc6a, 0x59b8ff, 0xa884ff)): c.drawPath(path(("M", -60, 60 + 50 * j), ("Q", 420, 330 + 50 * j, 640, 760 + 34 * j), close=False), pen(C(col), 54))
    golet(c, q, 1080, 960, 800, 140); X = (1500, 1240, 960, 700)
    for i, (w, z) in enumerate((("B", 1.3), ("P", 1.45), ("M", 1.2), ("T", 1.25))):
        t = b - 1.7 * i
        if t < 0: continue
        if t < .8: u = t / .8; x, y, r = lerp(-60, X[i], u), lerp(60, 990, u) - 200 * math.sin(u * math.pi), 20 * (1 - u)
        else: x, y, r = X[i], 990, 0
        A(c, q, w, x, y, z, "cosku", golge=False, yag=1, rot=r, sq=wob(t, .8, .18, .7, .7) if t > .8 else 0, **J(w, "kalk", f)); tac(c, X[i], 1000, (t - .8) / 1.3 if .8 < t < 2.1 else 0, 170 + 60 * (i == 3), 230 + 170 * (i == 3))
        if w == "B": snorkel(c, x, y, z)
    drizzle(c, 1500, 250, 1.1, "sevinc", q.g, look=(-.4, .7)); c.restore()


def pd4(c, q):
    """final poz"""
    b = q.b - 24; k = back(cl(b / 1.2)); hiz_zemin(c, q.f, 0x9ad8ff, 0xb0e2ff); gokkusagi(c, 960, 1060, 940, ease(cl(b / 3)), 58, .95); c.drawPath(ov(960, 1130, 1300, 190), fill(C(0x7fd66c))); hepsi8(c, q, (430, 1220, 760, 1530), 1000 + 300 * (1 - k), z=1.35, jest="kalk", face=(1, -1, 1, -1), hh=lambda i, w: 40 * abs(math.sin((b + .5 * (i % 2)) * math.pi))); drizzle(c, 960, 270, 1.7, "sevinc", q.g, look=(0, .3)); confetti(c, q.f, 40)


V("play", 1, "TPM", [(pd1, 12, [(b, "dalga", .3) for b in (0, 5)]), (pd2, 8, [(0, "vuhu", .6), (4, "vuhu", .5)]), (pd3, 8, [(.8 + 1.7 * i, ("plop", "plop", "splat", "sicra")[i], .8) for i in range(4)]), (pd4, 8, [(0, "tada", .5), (6, "kikir", .4)])])


# =============================================== VEDA
HAV = dict(T=(0x59c1ff, 0x2f9fe0), P=(0xff8fbf, 0xe0689c), M=(0xffc93c, 0xe8a91e), B=(0xff9d3c, 0xe87a24))


def havlu(c, w, x, y, s, face=1, h=0):
    """omuzdan sarili havlu"""
    a, b = HAV[w]; c.save(); c.translate(x, y - h); c.scale(s * face, s); ln = C(0x5a3f7a)
    q = dict(T=path(("M", -78, -206), ("Q", 0, -168, 84, -206), ("Q", 118, -120, 96, -48), ("Q", 0, -20, -98, -46), ("Q", -112, -130, -78, -206)), P=path(("M", -48, -84), ("Q", 0, -62, 50, -84), ("Q", 72, -44, 58, -18), ("Q", 0, -4, -60, -18), ("Q", -70, -50, -48, -84)),
             M=path(("M", -74, -168), ("Q", 0, -132, 74, -168), ("Q", 104, -100, 88, -40), ("Q", 0, -16, -92, -40), ("Q", -104, -104, -74, -168)), B=path(("M", -78, -66), ("Q", 0, -36, 78, -66), ("Q", 104, -30, 92, 2), ("L", -92, 2), ("Q", -104, -30, -78, -66)))[w]
    part(c, q, C(a), C(b), ln, 6, (8, 8)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True); d = dict(T=-74, P=-32, M=-66, B=-16)[w]; z = dict(T=1, P=.6, M=.9, B=.6)[w]; [c.drawPath(path(("M", -140, d + j * 22 * z), ("Q", 0, d + 26 * z + j * 22 * z, 140, d + j * 22 * z), close=False), pen(C(0xffffff, 220), 9 * z)) for j in (0, 1)]; c.restore(); c.restore()


def filizcik(c, x, y, s, f):
    sw = 4 * math.sin(f * .12); c.save(); c.translate(x, y); c.scale(s, s); c.drawLine(0, 6, sw, -34, pen(C(0x2f7a3a), 13)); c.drawLine(0, 6, sw, -34, pen(C(0x55b844), 6)); [part(c, path(("M", sw, -32), ("Q", sw + k * 14, -62, sw + k * 44, -56), ("Q", sw + k * 34, -28, sw, -32)), C(0x7fdc5a), C(0x55b844), C(0x2f7a3a), 5, (2, 4)) for k in (-1, 1)]; c.restore()


def aksam(c, q, z=1.0, cx=960, cy=560, cm=CM8 + 40):
    cam(c, cx, cy, z, 0, 0, q.f); sky(c, *AKS); sun(c, 480, 560, 130, 0xffd27a, True, q.g); hills(c, 100 + cm * .12, 720, 200, 420, 0xe8b8c8, 0xd8a0b8); hills(c, 700 + cm * .3, 800, 170, 330, 0x9ad07a, 0x74b468, 1)
    for k, x in strip(cm, .3, 270): tree(c, x, hy(x, 700 + cm * .3, 800, 170, 330, 1) + 24, .8 + .35 * rnd(k, 5), 0x6dbb5c, 0x4a9a50, kind=0 if rnd(k, 4) < .6 else 1)
    grass(c, cm, 800, 0x9ad46a, 0x5fae58); cottage(c, 1620, 850, .85); cicekler(c, q, 26, 1, 840, 930)


AY = (("M", 560, 1.05, 1), ("T", 860, 1.1, 1), ("P", 1330, 1.25, -1), ("B", 1540, 1.15, -1))


def dortaks(c, q, e, look, sapka_=True, el_=None):
    dev_cicek(c, 1110, 900, 640, 1, q.g, .85); saksi(c, 1110, KG - 10, 1.25, 0, q.g)
    for w, x, z, fc in AY:
        A(c, q, w, x, KG + (10 if w in "PB" else 0), z, e, face=fc, look=(look[0] * fc, look[1]), dans=False, **(J(w, el_, q.f) if el_ else {})); havlu(c, w, x, KG + (10 if w in "PB" else 0), z, fc)
        if w == "B": filizcik(c, x, KG + 10 - 132 * z, .7 * z, q.g)


def v1_(c, q):
    """aksam, havlular, aycicegi"""
    f = q.f; c.save(); aksam(c, q, lerp(1.0, 1.1, ease(f / q.n)), 960, 570); dortaks(c, q, "huzur" if f > 50 else "mutlu", (.1, -.6)); drizzle(c, 860, 330, 1.0, "mutlu", q.g, look=(.1, .7)); c.restore()


def v2_(c, q):
    """uzaklasir... durur... geri doner!"""
    f = q.f; u = ease(seg(f, 8, 62)); g = back(seg(f, 88, 106), 1.1); c.save(); aksam(c, q, 1.05, 960, 550); dortaks(c, q, "uzgun" if f < 92 else "cosku", (-.7 if 20 < f < 100 else 0, -.7), el_="salla" if 24 < f < 74 else None); x = lerp(lerp(860, 170, u), 800, g); y = lerp(lerp(330, 250, u), 300, g); drizzle(c, x, y, lerp(lerp(1.0, .72, u), 1.1, g), "mutlu" if f < 62 else "merak" if f < 88 else "sevinc", q.g, face=-1 if f < 74 else 1, look=(.4, .3) if f < 74 else (.8, .5), kay=.25 * math.sin(seg(f, 88, 104) * math.pi), hrot=0); c.restore()


def v3_(c, q):
    """Blip'in basinda filiz; FOS! Best day ever!"""
    f = q.f; F0 = 48; hiz_zemin(c, 0 if f < F0 else f, 0xffc98a, 0xffd8a4); X, Y0 = 960, 1010; e = "merak" if f < F0 else "cosku"; A(c, q, "B", X, Y0, 3.1, e, golge=False, look=(0, -.95) if f < F0 else (0, 0), dans=False, sq=wob(f, F0, .1, 9, 8), **(J("B", "kalk", f) if f > F0 + 4 else {})); havlu(c, "B", X, Y0, 3.1); filizcik(c, X, Y0 - 132 * 3.1, 2.3, q.g); 
    if f < 26: isik(c, X, 560, f, 5, 170, 0xffffff)
    y = lerp(-240, 225, back(seg(f, 18, 36), 1.1)); g = 1.7 if F0 <= f < F0 + 24 else .7 if f >= F0 + 24 else 0; yagdir(c, f, X, y + 80, Y0 - 146 * 3.1 - 60, 1.5, g, 120); drizzle(c, X, y, 1.5, "mutlu" if f < F0 else "sevinc", q.g, look=(0, .85))


def v4_(c, q):
    """Drizzle damlayla dugmeye basar; Bye-bye!"""
    f = q.f; D1 = 52; k = back(seg(f, 4, 16)); bas = 1 if D1 <= f < D1 + 9 else 0; c.save(); aksam(c, q, 1.0, 960, 560); gokkusagi(c, 960, 830, 900, 1, 40, .28)
    A(c, q, "M", 1540, KG + 10, 1.15, "cosku", face=-1, look=(.2, 0), **(J("M", "salla", f) if f > D1 + 8 else {})); A(c, q, "P", 1790, KG + 14, 1.3, "cosku", face=-1, look=(.2, 0), **(J("P", "salla", f) if f > D1 + 8 else {})); A(c, q, "T", 520, 1090, 1.75, "cosku", golge=False, look=(.15, 0), dans=False, **(J("T", "salla", f) if f > D1 + 8 else J("T", "goster"))); A(c, q, "B", 180, KG + 30, 1.3, "gul", look=(.5, 0), **(J("B", "salla", f) if f > D1 + 8 else {})); filizcik(c, 180, KG + 30 - 172, .9, q.g)
    c.restore(); c.save(); c.translate(1130, 560); c.scale(k, k); abone(c, 0, 0, 1.55, bas, 1 if f > D1 and (f // 5) % 2 == 0 and f < D1 + 34 else 0); c.restore(); drizzle(c, 1130, 210, 1.35, "gayret" if 30 < f < D1 else "sevinc", q.g, look=(0, .8), dolu=.6 if 30 < f < D1 else 0)
    if 38 < f < D1: dml(c, 1130, lerp(310, 480, seg(f, 38, D1) ** 2), 30)
    if D1 <= f < D1 + 14: sicra(c, 1130, 490, f - D1, 14, 220)
    if f > D1: isik(c, 1130, 540, f, 9, 420, 0xffffff)
    if f > q.n - 26: iris(c, 1200 * (1 - ease(seg(f, q.n - 26, q.n - 5))), 620, 700, 0x59c1ff)


S(v1_, 104, [], [(4, "ohh", .4), (20, "cir", .4)], m="mary")
S(v2_, 122, [], [(10, "dus", .2), (66, "sasir", .4), (88, "firla", .5), (104, "ding", .5)])
S(v3_, 104, [(66, 27)], [(4, "pop", .4), (20, "vup", .4), (48, "fos", .9), (52, "kikir", .4)])
S(v4_, 150, [(14, 28)], [(5, "pop", .5), (39, "d2", .6), (52, "tik", 1.2), (54, "parilti", .7), (104, "kikir", .4)], m="hafif")
