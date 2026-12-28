"""5. Gece yuruyusu + 6. TAP TAP TAP + Ninni + Veda"""
from u2 import *
from gece import _hex
GORT = 0x9aa2ec
ALT = 0xffe9a0


# =============================================== 5. GECE YURUYUSU
def adim(b, w="T", k=1.0):
    r = {"T": (54, 46, 24), "M": (30, 34, 24), "P": (24, 30, 30)}[w]
    return dict(T.run(b / 2, r[0] * k, r[1] * k, r[2]), dans=False)


def kafile(c, q, x, y, s=1.0, lider="M", dur=False, e="mutlu", eB="uyku", on=1, bak=(.8, 0), aci=8, blip=True, boy=1100):
    """el ele: Blip (kuyrukta, uyur) - Thumpy - ... - lider (fenerli). Doner: huzme"""
    b = q.b if q.b is not None else q.g / 12
    st = lambda w, d: dict(dans=False) if dur else adim(b + d, w)
    e = e if isinstance(e, dict) else dict(T=e, P=e, M=e)
    if blip:
        A(c, q, "B", x - 345 * s, y + 6, 1.0 * s, eB, bas="suzgec", h=0 if dur else 34 * s * abs(math.sin(b * math.pi / 2)), dans=False, hf=(30, -44)); horul(c, x - 330 * s, y - 100 * s, q.g, .8 * s)
    iki, uc = ("P", "M") if lider == "M" else ("M", "P")
    A(c, q, "T", x, y, 1.08 * s, e["T"], look=bak, **{**st("T", 0), "hf": (56, 16), "tail": .1})
    ko = dict(P=dict(hn=(0, 96), hf=(0, 10)), M=dict(hn=(-50, -24), hf=(20, -20)))
    A(c, q, iki, x + 232 * s, y, (1.12 if iki == "P" else 1.0) * s, e[iki], look=bak, **{**st(iki, .5), **ko[iki]})
    l = FM(c, q, x + 455 * s, y, (1.0 if uc == "M" else 1.15) * s, e[uc], aci + 5 * math.sin(b), on, 1, w=uc, boy=boy, yari=15, look=bak, **({"hn": (34, -34)} if uc == "M" else {"hn": (0, -92), "wind": .5}), **st(uc, .25))
    return l


def gisik(c, L=(), ayx=1500, ayy=210, ort=GORT, al=.13):
    huzmeli(c, ort, [("r", ayx, ayy, 420, 0xffffff), ("r", 960, 860, 900, 0xc4ccff), *L], al)


def n1(c, q):
    """evden cikis"""
    f = q.f; k = ease(seg(f, 10, 70))
    c.save(); cam(c, lerp(700, 900, k), 620, lerp(1.45, 1.1, k)); m_gece(c, 0, q.g, ev=lambda: cottage(c, 420, 862, 1.5), patika=True)
    l = kafile(c, q, lerp(420, 760, k), 950, .95, "M", f > 74, "merak" if f < 80 else "duz", on=f > 30, bak=(.8, -.2)); gisik(c, [l, ("r", 420, 760, 420, ILIK)]); c.restore()


def yuruyus(c, q, lider="M", e="mutlu", z=1.0, cy=560, x=720, bas=0, **kw):
    cm = bas + q.b * 62
    c.save(); cam(c, 960, cy, z); m_gece(c, cm, q.g); l = kafile(c, q, x, 950, 1.0, lider, False, e, **kw); gisik(c, [l]); c.restore(); fg(c, cm, 0x24305f, 1050, 1.7)


def na1(c, q): yuruyus(c, q, "M", dict(T="duz", P="mutlu", M="mutlu"), lerp(1.0, 1.12, (q.b + 4) / 12), 600)


def na2(c, q):
    """el ele yakin: Thumpy'nin parmagi, Pip'in kanadi"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x2c2f86, 0x7a63c4)); yildiz(c, q.g, 70, 800); ay(c, 1240, 260, 150); hills(c, q.b * 20, 900, 160, 500, 0x4d56a8, 0x3f4796); s = 16 * math.sin(q.b * math.pi / 2)
    A(c, q, "T", 560, 1330 + abs(s) * .5, 2.25, blend(E["duz"], E["mutlu"], cl((q.b - 10) / 3)), look=(.7, .5), golge=False, dans=False, hrot=s * .25, hf=(70, -10 + s)); A(c, q, "P", 1240, 1130 - abs(s), 2.5, "mutlu", look=(-.5, -.5), golge=False, dans=False, hrot=-s * .3, hn=(0, 86 - s), face=1)
    if q.b > 12: kalp(c, 960, 470 - 10 * (q.b - 12), .9 * back(cl((q.b - 12) * 1.4)), 0xff8fb8)
    isikli(c, 0xc4caf8, [("r", 1240, 260, 500, 0xffffff), ("r", 900, 700, 700, 0xffffff)])


def na3(c, q):
    """iki parlak nokta!"""
    u = q.b - 16; k = ease(cl(u / 1.5)); c.save(); cam(c, 1060, 640, 1.15); m_gece(c, 560, q.g)
    golet(c, 1560, 965, 1.0, q.g, 0); parlak(c, 1560, 958, .9 * k, 1 if u % 3 > .2 else .1); l = kafile(c, q, 640, 950, 1.0, "M", True, "sok" if u > 1 else "merak", bak=(.9, .2), aci=4, boy=700); gisik(c, [l, ("r", 1560, 950, 300 * k, 0xfff0b0)], ort=0x7c86dc); c.restore()


def golet(c, x, y, s, f, yans=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(ov(0, 6, 300, 62), fill(C(0x2f4a78))); c.drawPath(ov(0, 0, 288, 54), fill(C(0x4f86c8))); c.drawPath(ov(-20, -8, 240, 36), fill(C(0x6aa2dc)))
    for k in range(3): u = (f / 50 + k / 3) % 1; c.drawPath(ov(0, 0, 270 * u, 48 * u), pen(C(0xffffff, 130 * (1 - u)), 5))
    if yans:
        for dx, r in ((-70, 46), (80, 38)): v = 5 * math.sin(f * .2 + dx); c.drawPath(ov(dx + v, 0, r * 1.25, r * .52), fill(C(0xfff3c4), .95 * yans)); c.drawLine(dx - r, r * .75, dx + r, r * .75, pen(C(0xfff3c4, 160 * yans), 6))
    for k in (-1, 1):
        for j in range(3): c.drawLine(k * (270 + 16 * j), 20, k * (276 + 26 * j), -90 + 22 * j, pen(C(0x3f8f7a), 10));
    c.restore()


def kaplum(c, x, y, s, f, face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s); ln = C(0x2f5a3a); v = 8 * math.sin(f * .3)
    for dx, d in ((-70, v), (64, -v)): part(c, ov(dx + d, -16, 24, 20), C(0xa8e08a), C(0x7fc065), ln, 6, (4, 4))
    part(c, ov(136, -62 + 3 * math.sin(f * .2), 38, 34), C(0xa8e08a), C(0x7fc065), ln, 6, (6, 6)); p = {**T.D, "look": (.5, 0), "lid": .3}; T.eye(c, 146, -72, 11, 13, p, C(0xa8e08a), ln, 1, 4); c.drawPath(path(("M", 138, -48), ("Q", 152, -40, 164, -50), close=False), pen(ln, 5))
    q = path(("M", -118, -22), ("C", -110, -150, 104, -150, 112, -22), ("Q", 0, -4, -118, -22)); part(c, q, C(0xe0a860), C(0xb97f40), ln, 7, (12, 10))
    for dx, dy in ((-58, -58), (0, -86), (56, -58), (0, -40)): c.drawPath(ov(dx, dy, 22, 15), fill(C(0xb97f40)))
    c.restore()


def na4(c, q):
    """su yansimasiymis; Blip kaplumbagaya biner"""
    u = q.b - 24; c.save(); cam(c, 1000, 680, 1.25); m_gece(c, 560, q.g); golet(c, 1330, 975, 1.05, q.g, 1)
    l = FM(c, q, 1010, 955, 1.05, "gul", 30, 1, 1, look=(.8, .6), dans=True, boy=800, h=zipla(q.f, 13, 24)); A(c, q, "P", 820, 960, 1.15, "gul", look=(.8, .5), h=zipla(q.f + 4, 12, 40), **J("P", "kalk", q.f)); A(c, q, "T", 580, 955, 1.1, "gul", look=(.8, .6))
    x = lerp(180, 830, cl(u / 8)); kaplum(c, x, 1040, 1.1, q.g); A(c, q, "B", x - 4, 924, .95, "uyku", bas="suzgec", dans=False, golge=False); horul(c, x + 12, 830, q.g, .8)
    gisik(c, [l, ("r", 1330, 960, 420, 0xffffff)]); c.restore()


S(n1, 104, [], [(30, "tik", .8), (50, "cir", .5), (12, "kapi", .5)], m="ruya")
AD4 = [(b, "guum", .30) for b in range(0, 12, 2)]
V("brave", 1, "TPM", [(na1, 12, AD4), (na2, 8, []), (na3, 8, [(1, "sasir", .5)]), (na4, 8, [(0, "ding", .5), (2, "kikir", .6), (4, "pat", .3)])])


def baykus(c, x, y, s, f, ac=1.0):
    """uyku takkeli minik baykus"""
    c.save(); c.translate(x, y); c.scale(s, s); ln = C(0x4a3560)
    part(c, ov(0, -70, 66, 78), C(0xc9a0e0), C(0xa57cc8), ln, 7, (10, 8)); c.drawPath(ov(0, -48, 42, 48), fill(C(0xf3e2ff)))
    for k in range(3): c.drawPath(path(("M", -22 + 22 * k - 9, -50 + 12 * (k % 2)), ("Q", -22 + 22 * k, -38 + 12 * (k % 2), -13 + 22 * k, -50 + 12 * (k % 2)), close=False), pen(C(0xa57cc8), 5))
    for d in (-1, 1): part(c, ov(d * 62, -62, 18, 46, -10 * d + d * 10 * math.sin(f * .3)), C(0xa57cc8), C(0x8a62b0), ln, 6, (4, 4)); part(c, ov(d * 20, 4, 14, 9), C(0xffc93c), C(0xe8a91e), ln, 5)
    p = {**T.D, "lid": 1 - ac if ac < 1 else 0, "look": (0, .2), "pup": 1.1}
    for d in (-1, 1): T.eye(c, d * 27, -102, 25, 27, p, C(0xc9a0e0), ln, 1, 6)
    part(c, path(("M", -9, -84), ("L", 9, -84), ("L", 0, -66)), C(0xffc93c), C(0xe8a91e), ln, 4)
    part(c, path(("M", -56, -136), ("Q", 0, -172, 56, -136), ("Q", 60, -210, 104, -196), ("Q", 40, -250, -56, -136)), C(0x59b8f0), C(0x3a93c9), ln, 6, (6, 6)); part(c, ov(106, -192, 14, 14), C(0xffffff), C(0xdfe3f5), ln, 5); c.restore()


def ng1(c, q):
    """agacta iki goz -> uykulu baykus: huu"""
    f = q.f; on = f >= 40; c.drawRect(R_(0, 0, W, H), grad(0, H, 0x23266e, 0x5a4aa8)); yildiz(c, q.g, 60, 700)
    for x, y, r in ((1420, 120, 330), (1750, 300, 330), (1130, 40, 260), (1500, 420, 200)): c.drawCircle(x, y, r, fill(C(0x2f6580))); c.drawCircle(x - 16, y - 20, r * .9, fill(C(0x3f7f96)))
    c.drawPath(path(("M", 1960, 640), ("Q", 1500, 560, 1040, 640), close=False), pen(C(0x3f2f4a), 62)); c.drawPath(path(("M", 1960, 640), ("Q", 1500, 560, 1040, 640), close=False), pen(C(0x7a5a68), 40))
    ac = (1 if f < 62 else .35 if f < 92 else .1); baykus(c, 1320, 590, 2.0, f, ac)
    A(c, q, "T", 380, 1330, 1.9, "sok" if f < 46 else "mutlu", golge=False, look=(.8, -.6)); A(c, q, "P", 730, 1100, 1.9, "sok" if f < 46 else "gul", golge=False, look=(.8, -.8)); l = FM(c, q, 960, 1240, 1.6, "sok" if f < 46 else "mutlu", -58, on, 1, golge=False, look=(.6, -.9), yari=20, boy=900)
    if not on: isikli(c, 0x4a52a8, [("r", 600, 900, 700, 0xc4ccff)]); parlak(c, 1320, 388, 1.0, 1 if f % 30 > 3 else .1)
    else: huzmeli(c, 0x8a92e4, [l, ("r", 1320, 480, 420, 0xffffff), ("r", 600, 900, 760, 0xdfe4ff)])


S(ng1, 112, [], [(6, "sasir", .4), (40, "tik", .8), (52, "huu", .8), (94, "huu", .5)], m="ruya")


def nb1(c, q):
    """Pip yutkunur, feneri alir, one gecer"""
    u = q.b + 4; k = ease(cl((u - 4) / 4)); c.save(); cam(c, 980, 650, 1.35); m_gece(c, 900, q.g)
    A(c, q, "T", 560, 950, 1.1, "duz" if u < 8 else "mutlu", look=(.8, .4)); A(c, q, "M", 820, 950, 1.05, "mutlu", look=(.8, .2), dans=False, hf=(50, -30)); al = u > 4
    e = "korku" if u < 4 else "kararli"
    if not al: A(c, q, "P", 1060, 955, 1.3, e, face=-1, look=(.6, -.2), dans=False); hx, hy_ = 930, 830; fener(c, hx, hy_, -8, .95, 1); l = ("k", hx + 40, hy_, -8, 1100, 15, ILIK)
    else: l = FM(c, q, 1060 + 170 * k, 955, 1.3, e, 2, 1, 1, w="P", look=(.8, 0), hn=(0, -92), wind=k, **adim(q.b, "P"));
    gisik(c, [l]); c.restore()


def nb2(c, q):
    """Pip onde, pelerin dalgalanir"""
    cm = q.b * 90; c.drawRect(R_(0, 0, W, H), grad(0, H, 0x2c2f86, 0x8a6fd0)); yildiz(c, q.g, 80, 900); ay(c, 420, 300, 170); hills(c, cm, 940, 160, 500, 0x3a6a90, 0x2f5a7f)
    l = FM(c, q, 960, 1180 - 30 * abs(math.sin(q.b * math.pi)), 3.0, "kararli", -4, 1, 1, w="P", golge=False, look=(.7, -.1), hn=(0, -92), wind=1, dans=False, boy=1500, yari=18)
    huzmeli(c, 0xb8c0f6, [l, ("r", 420, 300, 500, 0xffffff), ("r", 960, 800, 700, 0xffffff)])


def nb3(c, q):
    """dev ayin onunde yuruyen siluet"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x1f2266, 0x8a6fd0)); yildiz(c, q.g, 90, 900); ay(c, 960, 520, 420)
    p = path(("M", -100, 1200), ("L", -100, 960), ("Q", 960, 780, 2020, 960), ("L", 2020, 1200)); golge_kat(c, .98, 0x14163f); c.drawPath(p, fill(C(0)))
    u = (q.b - 16) / 8; x = lerp(620, 1220, u); s = .78; b = q.b
    yy = lambda xx: 960 - 90 * (1 - ((xx - 960) / 1060) ** 2) + 4
    for w, dx, sc in (("B", -300, .85), ("T", 0, .95), ("M", 205, .85), ("P", 385, 1.05)):
        kw = dict(bas="suzgec", h=30 * abs(math.sin(b * math.pi / 2)), dans=False, hf=(30, -44)) if w == "B" else adim(b, w)
        A(c, q, w, x + dx * s * 1.1, yy(x + dx * s * 1.1), s * sc * 1.25, "mutlu", golge=False, **kw)
    c.restore(); ates(c, q.g, 24, 0, 1920, 500, 1000, 1.0)


def nb4(c, q): yuruyus(c, q, "P", dict(T="mutlu", P="kararli", M="mutlu"), 1.1, 600, 700, 1300)


V("brave", 2, "TPM", [(nb1, 12, [(3, "yut", .7), (4, "tak", .3)]), (nb2, 8, []), (nb3, 8, []), (nb4, 8, [(b, "guum", .30) for b in range(0, 8, 2)])])


def ng2(c, q):
    """Blip horlayinca karahindiba tohumlari gokyuzune ucar"""
    f = q.f; c.drawRect(R_(0, 0, W, H), grad(0, H, 0x23266e, 0x7a63c4)); yildiz(c, q.g, 70, 800); ay(c, 1500, 260, 140); hills(c, 200, 900, 150, 420, 0x3a6a90, 0x2f5a7f); c.drawRect(R_(0, 960, W, H), fill(C(0x35706f)))
    for k in range(9):
        x = 700 + k * 140; h = 330 + 120 * rnd(k, 1); a = 18 * seg(f, 26, 34) * math.exp(-max(0, f - 34) / 30); x1 = x + h * math.sin(math.radians(a)); y1 = 1010 - h
        c.drawPath(path(("M", x, 1080), ("Q", x, 1010 - h * .5, x1, y1), close=False), pen(C(0x5aa58c), 10)); u = f - 28 - k * 4
        c.drawCircle(x1, y1, 12, fill(C(0xe8d8b0)))
        for j in range(12):
            q_ = j * P2 / 12; d = 46
            if u < 0: px, py, al = x1 + d * math.cos(q_), y1 + d * math.sin(q_), 1
            else: px, py, al = x1 + d * math.cos(q_) + u * (9 + 5 * rnd(j, k)), y1 + d * math.sin(q_) - u * (3 + 5 * rnd(j, k + 9)) + 14 * math.sin(u * .15 + j), 1
            if u < 0: c.drawLine(x1, y1, px, py, pen(C(0xffffff, 170), 3))
            c.drawCircle(px, py, 13, fill(C(0xfff6d0), .35)); c.drawCircle(px, py, 6, fill(C(0xffffff)))
    A(c, q, "B", 330, 1030, 2.4, "uyku", bas="suzgec", dans=False, op=.7 if 24 < f < 44 else 0); horul(c, 360, 830, q.g, 2.0); isikli(c, 0xc4caf8, [("r", 1500, 260, 500, 0xffffff), ("r", 700, 700, 900, 0xffffff)])


def ng3(c, q):
    """tohumlar etraflarinda; hepsi yukari bakar"""
    f = q.f; c.save(); cam(c, 1000, 620, lerp(1.25, 1.1, k_(f, 0, 70))); m_gece(c, 1700, q.g)
    A(c, q, "T", 640, 950, 1.15, "cosku", look=(.3, -.9)); A(c, q, "M", 1000, 950, 1.1, "cosku", look=(.3, -.9)); A(c, q, "P", 1260, 955, 1.3, "cosku", look=(0, -.9), **J("P", "kalk", f), wind=.5); gisik(c); c.restore()
    for k in range(46):
        x, y = (W * rnd(k, 1) + f * (3 + 3 * rnd(k, 2))) % 2000, 900 * rnd(k, 3) - f * 1.2 + 24 * math.sin(f * .08 + k); r = 5 + 5 * rnd(k, 4); c.drawCircle(x, y, r * 2.4, fill(C(0xfff6d0), .3)); c.drawCircle(x, y, r, fill(C(0xffffff)))
        c.drawLine(x, y, x - 6, y + 22, pen(C(0xffffff, 170), 3))


S(ng2, 92, [], [(20, "horul", .9), (28, "gir", .5), (40, "parilti", .5)], m="ruya")
S(ng3, 78, [], [(10, "parlak", .3)])


def nc1(c, q):
    """ayaklar: buyuk, kucuk; vurusta"""
    b = q.b; c.drawRect(R_(0, 0, W, H), grad(0, H, 0x3f3f9c, 0x7a63c4)); c.drawRect(R_(0, 860, W, H), fill(C(0xb9a8d8))); c.drawRect(R_(0, 840, W, 868), fill(C(0x5aa58c)))
    for k, x in strip(b * 120, 1, 260): c.drawPath(ov(x, 960 + 60 * rnd(k, 1), 40, 14), fill(C(0x9a88c0)))
    c.save(); c.clipRect(R_(0, 0, W, H))
    A(c, q, "T", 400, 930, 4.5, "mutlu", golge=False, hip=(0, -10), **{k: v for k, v in adim(b).items() if k != "hip"}); A(c, q, "M", 1130, 945, 4.7, "mutlu", golge=False, **adim(b + .5, "M")); A(c, q, "P", 1620, 960, 4.4, "mutlu", golge=False, **adim(b, "P")); c.restore()
    isikli(c, 0xc4caf8, [("r", 960, 820, 1000, 0xffffff)])


def nc2(c, q):
    """hepsi birlikte ziplar"""
    c.save(); cam(c, 960, 600, 1.15); m_gece(c, 2300, q.g, 960, 230, 130)
    for w, x, d, s in (("T", 480, 0, 1.25), ("P", 860, .25, 1.4), ("M", 1200, .5, 1.25)): A(c, q, w, x, 955, s, "cosku", h=110 * abs(math.sin((q.b + d) * math.pi / 2)), **J(w, "kalk", q.f))
    A(c, q, "B", 1510, 960, 1.25, "uyku", bas="suzgec", dans=False, h=90 * abs(math.sin((q.b + .7) * math.pi / 2))); gisik(c, (), 960, 230, 0xb0b8f4); c.restore()


def tepe(c, q, k, sal):
    """tepede birlesik golge canavar"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x23266e, 0x7a63c4)); yildiz(c, q.g, 80, 700); m = path(("M", -200, 1100), ("C", 200, 200, 1700, 60, 2150, 1100)); part(c, m, C(0x8fa6e8), C(0x6f86cc), C(0x3f4796), 6, (20, 10))
    c.save(); c.clipPath(m, skia.ClipOp.kIntersect, True); golge_kat(c, .8 * k, 0x23266e); s = 1.12; X, Y = 1040, 1000; g = q.g; a = 22 * math.sin(g * .3) * sal
    A(c, q, "T", X, Y, s * 1.2, "gul", golge=False, dans=False, hn=(-62, -100 + a), hf=(44, -126 - a)); A(c, q, "P", X + 40, Y - 385 * s, s * .95, "gul", golge=False, dans=False, hn=(0, 140 + a), hf=(0, 62)); A(c, q, "M", X + 270, Y, s * 1.0, "gul", golge=False, dans=False, hf=(34 + a * .6, -126)); A(c, q, "B", X - 290, Y, s * 1.1, "uyku", bas="suzgec", golge=False, dans=False); c.restore()
    ex, ey = X + 36 * s, Y - 250 * s
    for d, r in ((-46, 40), (46, 34)): c.drawCircle(ex + d, ey, r, fill(C(0xf4f6ff), k)); c.drawCircle(ex + d - 12, ey + 10, r * .45, fill(C(0x23266e), k))
    c.drawPath(path(("M", ex - 70, ey + 74), ("Q", ex, ey + 150, ex + 90, ey + 70), ("Q", ex, ey + 104, ex - 70, ey + 74)), fill(C(0xf4f6ff), k)); c.restore()
    c.drawRect(R_(-10, 990, W + 10, H + 10), fill(C(0x35706f)))


def nc3(c, q):
    k = ease(cl((q.b - 16) / 2.5)); tepe(c, q, k, 0); A(c, q, "P", 330, 1040, 1.3, "sok" if q.b > 17 else "mutlu", look=(.8, -.7)); A(c, q, "M", 170, 1035, 1.1, "sok" if q.b > 17 else "mutlu", look=(.8, -.7)); isikli(c, 0xb0b8f4, [("r", 1060, 560, 900 * k, 0xffffff), ("r", 260, 940, 420, 0xffffff)])


def nc4(c, q):
    tepe(c, q, 1, 1); A(c, q, "P", 330, 1040, 1.3, "gul", look=(.8, -.7), **J("P", "salla", q.f)); A(c, q, "M", 170, 1035, 1.1, "gul", look=(.8, -.7), **J("M", "salla", q.f)); isikli(c, 0xc4caf8, [("r", 1060, 560, 900, 0xffffff), ("r", 260, 940, 420, 0xffffff)])
    for k in range(5): kalp(c, 700 + 190 * k, 170 + 40 * math.sin(q.f * .15 + k), .7, 0xffb3d6, .9)


V("brave", 3, "TPM", [(nc1, 12, [(b, "guum", .30) for b in range(0, 12, 2)] + [(b, "pat", .3) for b in range(1, 12, 2)]), (nc2, 8, [(b, "hop", .3) for b in range(0, 8, 2)]), (nc3, 8, [(1, "koku", .5)]), (nc4, 8, [(0, "kikir", .8), (4, "kikir", .5)])])


def n4(c, q):
    """Thumpy'nin dev evi; Thumpy Pip'in arkasina saklanir"""
    f = q.f; k = k_(f, 0, 90); c.save(); cam(c, lerp(900, 1100, k), lerp(480, 640, k), lerp(1.0, 1.35, k)); m_gece(c, 2700, q.g, 420, 200, 100, ev=lambda: thev_dis(c, 1330, 862, 1.18, .8))
    A(c, q, "T", 640, 950, 1.15, "korku", look=(.8, -.2), dans=False, sq=.10, hn=(70, -30), hf=(60, -40)); A(c, q, "M", 480, 955, 1.0, "merak", look=(.8, -.3)); l = FM(c, q, 860, 955, 1.2, "merak", -12, 1, 1, w="P", hn=(0, -92), look=(.8, -.4), boy=700); A(c, q, "B", 290, 960, 1.0, "uyku", bas="suzgec", dans=False); horul(c, 305, 860, q.g, .8)
    gisik(c, [l, ("r", 1330, 700, 420, ILIK)], 420, 200); c.restore()


S(n4, 104, [], [(10, "titre", .3), (60, "gicir", .5)], m="sinsi")


# =============================================== 6. TAP TAP TAP
def ev(c, q, L=(), perde=1.0, ort=ORT, z=1.0, cx=960, cy=540, sars=0, golge=None, disari=None):
    c.save(); cam(c, cx, cy, z, 0, sars, q.f); m_thev(c, q.g, perde, disari, golge)


def kanat(c, q, k, x=960, y=690, s=3.4, uc=1):
    golge_kat(c, .62 * k); A(c, q, "D", x, y + 10 * math.sin(q.f * .3), s, "duz", golge=False, dans=False, uc=uc); c.restore()


def h1(c, q):
    """dev odada minicik iceri giris"""
    f = q.f; x = lerp(-500, 700, seg(f, 0, 90)); ev(c, q, z=lerp(1.0, 1.1, k_(f, 0, 90)), cy=580); dev_yatak_arka(c, 1480, 1000); dev_yatak_on(c, 1480, 1000, 0, f)
    l = kafile(c, q, x, 1015, .86, "P", False, dict(T="korku", P="merak", M="merak"), bak=(.8, -.4), aci=-12, boy=900); huzmeli(c, ORT, [("r", 960, 380, 520, 0xffe8b0), l, ("r", x, 880, 460, 0xdfe4ff)]); c.restore()


def saklan(c, q, dy=(0, 0, 0, 0), e="korku", bak=(.6, -.5), y=1000, x=480, hB=0):
    """dev yorganin ardindan bakan dortlu"""
    dev_yatak_arka(c, x, y); yk_kes(c, y)
    A(c, q, "T", x - 60, y + 20 + dy[0], 1.12, e, golge=False, look=bak, dans=False); A(c, q, "M", x - 270, y - 40 + dy[1], 1.12, e, golge=False, look=bak, dans=False); A(c, q, "P", x + 150, y - 175 + dy[2], 1.2, e, golge=False, look=bak, dans=False); A(c, q, "B", x + 310, y - 190 + dy[3], 1.05, "uyku", bas="suzgec", golge=False, dans=False); c.restore(); dev_yatak_on(c, x, y, 0, q.f)


def h2(c, q):
    """yorganin ardindan birer birer kafalar cikar"""
    f = q.f; ev(c, q, z=1.35, cx=700, cy=640); saklan(c, q, [420 * (1 - back(seg(f, a, a + 9))) for a in (12, 26, 40, 54)], "merak", (.4, -.3)); isikli(c, ORT, [("r", 960, 380, 520, 0xffe8b0), ("r", 480, 760, 560, 0xdfe4ff)]); c.restore()


def h3(c, q):
    """tap tap tap"""
    f = q.f; L = (12, 26, 40); z = lerp(1.5, 1.8, k_(f, 0, 70)); ev(c, q, z=z, cx=960, cy=390, sars=sars_(f, L, 6)); kanat(c, q, .0); isikli(c, ORT, [("r", 960, 380, 560, 0xffe8b0)]); c.restore()
    for k, a in enumerate(L):
        if a <= f: word(c, "TAP!", (520, 1000, 1430)[k], (300, 520, 760)[k], 200 * back(seg(f, a, a + 5)), 0xffffff, 0x43276e, (-8, 5, -6)[k], 32)


def h4(c, q):
    """That's it! That's the monster!"""
    f = q.f; ev(c, q, z=1.6, cx=600, cy=700); v = 3 * math.sin(f * 2.3); saklan(c, q, (v, 0, 0, 0), "korku", (.7, -.6)); isikli(c, ORT, [("r", 960, 380, 520, 0xffe8b0), ("r", 480, 760, 620, 0xe8ecff)]); c.restore()


def h5(c, q):
    """perdede dev kanatli golge"""
    f = q.f; k = ease(seg(f, 0, 34)); ev(c, q, z=lerp(1.15, 1.35, k_(f, 0, 90)), cx=840, cy=500, golge=lambda: kanat(c, q, k, 960, lerp(600, 720, k), lerp(1.6, 3.9, k))); saklan(c, q, (20, 20, 20, 0), "korku", (.8, -.8)); isikli(c, ORT, [("r", 960, 380, 640, 0xfff0c0)]); c.restore()


def h6(c, q):
    """hepsi Pip'e bakar; Pip yutkunur"""
    f = q.f; hiz_zemin(c, 0, KOY, KOY2); y = 6 * math.sin(seg(f, 44, 54) * math.pi); don_ = f > 14
    A(c, q, "T", 420, 1300, 2.0, "merak", golge=False, look=(.8 if don_ else .2, .5 if don_ else -.6)); A(c, q, "M", 1500, 1290, 1.95, "merak", golge=False, face=-1, look=(.8 if don_ else -.2, .4 if don_ else -.6)); A(c, q, "P", 960, 1090 + 3 * y, 2.4, "korku" if f > 26 else "duz", golge=False, look=((0, 0) if f < 26 else (-.8, -.3) if f < 40 else (.8, -.3) if f < 54 else (0, 0)), sq=.006 * y)
    isikli(c, 0xb4bcf4, [("r", 960, 640, 900, 0xffffff)])


def h7(c, q):
    """I'm scared. But I can go. — Thumpy tek parmagiyla tutar"""
    f = q.f; t = ease(seg(f, 20, 40)); hiz_zemin(c, 0, 0x5a4fb8, 0x6860c8); l = FM(c, q, 1010, 1120, 2.7, blend(E["korku"], E["kararli"], k_(f, 34, 56)), 3, 1, 1, w="P", golge=False, hn=(0, -92), look=(.7, -.1), boy=1300, wind=.5 * t)
    A(c, q, "T", 330, 1350, 2.1, "korku" if f < 40 else "merak", golge=False, look=(.8, .2), hf=(lerp(30, 118, t), lerp(40, -8, t))); huzmeli(c, 0xb0b8f4, [l, ("r", 900, 640, 860, 0xffffff)])


def h8(c, q):
    """perdeye yuruyus, fenerle"""
    f = q.f; x = lerp(330, 1080, seg(f, 0, 96)); ev(c, q, z=1.12, cx=900, cy=560, golge=lambda: kanat(c, q, 1, 960, 720, 3.9)); s = q.g / 9
    A(c, q, "T", x - 330, 1015, 1.15, "korku", look=(.8, -.5), **{**adim(s), "hf": (70, 10)}); A(c, q, "M", x - 620, 1000, 1.05, "korku", look=(.8, -.5), **adim(s + .5, "M")); l = FM(c, q, x, 1020, 1.3, "kararli", -46, 1, 1, w="P", look=(.6, -.7), hn=(0, -120), boy=620, **adim(s, "P")); huzmeli(c, ORT, [("r", 960, 380, 600, 0xfff0c0), l, ("r", x - 200, 860, 460, 0xdfe4ff)]); c.restore()


def ucel(c, q, e, bak, z=1.1, cy=560, xs=(420, 700, 1330), P_=None):
    A(c, q, "T", xs[0], 1015, 1.25, e, look=bak); A(c, q, "P", xs[1], 1020, 1.35, P_ or e, look=bak); A(c, q, "M", xs[2], 1005, 1.2, e, face=-1, look=bak)


def h9(c, q):
    """perde acilir: kimse yok"""
    f = q.f; k = 1 - ease(seg(f, 14, 30)); ev(c, q, z=1.12, cx=920, cy=560, perde=k, golge=lambda: kanat(c, q, 1, 960, 720, 3.9) if f < 14 else None); ucel(c, q, "korku" if f < 34 else "merak", (.5, -.8) if f < 46 else ((-.6, -.6) if f < 62 else (.7, -.6))); isikli(c, ORT, [("r", 960, 380, 700, 0xe8ecff), ("r", 900, 860, 620, 0xdfe4ff)]); c.restore()
    if f > 44: soru(c, 960, 300, 1.1 * back(seg(f, 44, 52)), 6 * math.sin(f * .2))


def pervaz(c, q, y=900):
    """pencere onu yakin: gece gogu + pervaz"""
    c.drawRect(R_(-900, -900, W + 900, H + 900), grad(0, H, 0x23266e, 0x8a6fd0)); yildiz(c, q.g, 70, 800); ay(c, 1560, 260, 130); c.drawPath(ov(500, 1010, 900, 200), fill(C(0x3f7f8a))); c.drawPath(ov(1600, 1030, 800, 200), fill(C(0x35707f)))
    c.drawRect(R_(-10, y, W + 10, H + 10), fill(C(0xe0c9a8))); c.drawRect(R_(-10, y, W + 10, y + 66), fill(C(0xffffff))); c.drawRect(R_(-10, y + 60, W + 10, y + 72), fill(C(0xc9a880)))


def h10(c, q):
    """tap. asagi: minicik Dot"""
    f = q.f; L = (8, 22); k = ease(seg(f, 34, 74)); c.save(); cam(c, lerp(960, 960, k), lerp(300, 800, k), lerp(1.0, 3.2, k)); pervaz(c, q); A(c, q, "D", 960, 902, .95, "uzgun", look=(0, .3), dans=False); isikli(c, 0xb4bcf4, [("r", 960, 860, 320, 0xffffff), ("r", 1560, 260, 400, 0xffffff)]); c.restore()
    for a, x in ((8, 640), (22, 1240)):
        if a <= f < a + 18: word(c, "tap", x, 330, 150 * back(seg(f, a, a + 4)), 0xffffff, 0x43276e, -6 if x < 900 else 6, 26)


def dy_(c, q, e, parla=0.0, s=5.2, x=960, y=905, L=(), **kw):
    pervaz(c, q); A(c, q, "D", x, y, s, e, dans=False, parla=parla, **kw); isikli(c, 0xb4bcf4 if parla < .5 else 0xd8dcff, [("r", x, y - 300, 700, 0xffffff), ("r", x - 26 * s, y - 34 * s, 620 * parla, 0xfff0a0), *L])


def h11(c, q):
    """Hello. My light went out..."""
    f = q.f; e = "duz" if f < 34 else "uzgun"; k = max(0, math.sin((f - 40) * .8)) * (40 < f < 52) * .5; dy_(c, q, e, k, look=(.1, -.1) if f < 34 else (-.5, .5) if f < 84 else (.2, .1), hrot=6 * math.sin(f * .1))


def h12(c, q): f = q.f; hiz_zemin(c, 0, 0x8a7ae0, 0x9888ea); A(c, q, "T", 760, 1390, 2.6, "merak" if f < 14 else {**E["cosku"], "op": .1}, golge=False, look=(.7, .6), **J("T", "tut")); A(c, q, "P", 1460, 1100, 2.0, "gul", golge=False, face=-1, look=(.7, .3)); isikli(c, 0xd8dcff, [("r", 900, 640, 900, 0xffffff)])


def h12b(c, q):
    """fenerin onunde minik Dot = duvarda dev golge; fener kayinca golge kuculur"""
    f = q.f; k = ease(seg(f, 44, 74)); c.save(); cam(c, 960, 560, 1.0); m_thev(c, q.g, 1, golge=lambda: kanat(c, q, 1, 1040, lerp(760, 610, k), lerp(4.2, 1.2, k)))
    A(c, q, "P", 250, 1020, 1.4, "merak" if f < 50 else "gul", look=(.8, -.6)); l = FM(c, q, 520, 1010, 1.25, "merak" if f < 50 else "gul", -30 , 1, 1, look=(.8, -.5), yari=22, boy=1100, hn=(40, -60)); A(c, q, "D", lerp(690, 930, k), lerp(800, 640, k), .8, "mutlu", golge=False, dans=False, uc=1); A(c, q, "T", 1480, 1015, 1.3, "merak" if f < 50 else "gul", face=-1, look=(.8, -.6))
    huzmeli(c, 0x9aa2ec, [l, ("r", 960, 400, 640, 0xfff4d0), ("r", 960, 900, 900, 0xdfe4ff)]); c.restore()


def h13(c, q): f = q.f; dy_(c, q, "kararli" if f < 40 else "cosku", 0, look=(.3, 0), hrot=-6 if f < 40 else 5 * math.sin(f * .3), h=0 if f < 44 else 60 * abs(math.sin((f - 44) * .3)), uc=f >= 44)


def h14(c, q):
    """1) Pip kanadiyla ovar: gidiklanir"""
    f = q.f; r = 18 < f < 78; fl = max(0, math.sin(f * .55)) * (f > 34) * (f < 92) * .9; pervaz(c, q); A(c, q, "P", 560, 1080, 3.0, "kararli" if f < 90 else "eyvah", golge=False, look=(.8, .2), hf=(0, -20 + 26 * math.sin(f * 1.1) * r)); A(c, q, "D", 1160 + 8 * math.sin(f * 1.3) * r, 905, 3.6, "gul" if r and f > 24 else "uzgun" if f > 92 else "merak", dans=False, parla=fl, look=(-.4, .1), hrot=10 * math.sin(f * .9) * r)
    isikli(c, 0xb4bcf4, [("r", 900, 700, 800, 0xffffff), ("r", 1070, 780, 560 * fl, 0xfff0a0)])
    if 30 < f < 78:
        for k in range(3): u = ((f - 30) / 18 + k / 3) % 1; word(c, "hee!", 1330 + 160 * k, 520 - 200 * u, 100 * math.sin(math.pi * u), 0xffffff, 0x43276e, -8 + 8 * k, 20)


def h15(c, q):
    """2) Momo yunune sarar: iceriden isik sizar, soner"""
    f = q.f; hiz_zemin(c, 0, 0x5a4fb8, 0x6860c8); ic = f > 22; p = math.sin(seg(f, 30, 84) * math.pi) ** .6 if ic else 0
    A(c, q, "M", 960, 1170, 2.9, "sakin" if f < 86 else "eyvah", golge=False, look=(0, .9), kabar=.25 + .12 * p, dans=False, pij=not ic, hn=(-96, -40), hf=(10, -40)); y = 905
    if not ic: A(c, q, "D", 1420 - 380 * ease(seg(f, 0, 22)), 960 - 120 * math.sin(seg(f, 0, 22) * math.pi), 1.7, "merak", golge=False, dans=False, uc=1)
    else:
        for r, a in ((300, .16), (200, .24), (110, .4)): c.drawCircle(960, 790, r * (.7 + .3 * p), fill(C(0xffe070), a * p))
        px = {**T.D, "lid": 1 if f % 40 < 4 else 0, "look": (0, -.3)}; [T.eye(c, 940 + dx, 760, r, r + 5, px, C(0xffb487), C(0x5a3f7a), 1, 5) for dx, r in ((-28, 22), (28, 24))]
    isikli(c, 0xa8b0f0, [("r", 960, 480, 560, 0xffffff), ("r", 960, 780, 700 * p, 0xffe890)])


def h16(c, q):
    """3) Blip uykusunda dev gegirir"""
    f = q.f; g = 30 <= f < 54; hiz_zemin(c, f * 3 if g else 0, 0x3f7a68, 0x4a8a76); sc = 3.2 * (1 + .10 * seg(f, 10, 28) * (f < 30)); v = 10 * math.sin(f * 2.9) * g
    A(c, q, "B", 700 + v, 1100, sc, {**E["uyku"], "op": 1.0 if g else 0, "smile": .2 if g else .5}, bas="suzgec", dans=False, golge=False, sq=-.10 * seg(f, 10, 28) * (f < 30) + wob(f, 54, .08, 9, 8));
    A(c, q, "D", 1560 + (60 * seg(f, 30, 36) * (f < 54)), 1010, 2.2, "sok" if g else "merak", dans=False, golge=False, lean=0, face=-1, hrot=-24 * g, look=(.6, -.2))
    if g: word(c, "BUUURP!", 1290 + v, 300, 230 * back(seg(f, 30, 36)), 0xb5f07a, 0x1f4a2a, -7 + 2 * math.sin(f * 1.5), 34); speed(c, f, 12, .4)
    isikli(c, 0xc4ccf8, [("r", 800, 700, 1000, 0xffffff)])


def h17(c, q):
    """sessizlik: hepsi donakalir, goz kirpar"""
    f = q.f; c.save(); ev(c, q, perde=0, z=1.1, cx=960, cy=580); ucel(c, q, {**E["sok"], "op": 0, "smile": 0}, (.3, .2), xs=(330, 640, 1290)); A(c, q, "B", 1620, 1020, 1.25, "uyku", bas="suzgec", dans=False); A(c, q, "D", 960, 602, .9, "merak", golge=False, dans=False); isikli(c, ORT, [("r", 960, 380, 700, 0xe8ecff), ("r", 960, 880, 800, 0xdfe4ff)]); c.restore(); c.restore()


def h18(c, q):
    """Dot kikirdar, isik titrer, buyur"""
    f = q.f; k = seg(f, 16, 100); fl = cl(k * 1.2 + .28 * math.sin(f * .9) * (k < .8)) if f > 12 else 0
    dy_(c, q, "mutlu" if f < 12 else "gul", fl, 4.8 + .8 * k, hrot=9 * math.sin(f * .8) * (f > 10), h=26 * abs(math.sin(f * .4)) * (f > 40), uc=f > 40)
    if f > 86: c.drawRect(R_(0, 0, W, H), fill(C(0xfff6c8), .85 * seg(f, 86, 96)))
    if 10 < f < 86:
        for j in range(3): u = ((f - 10) / 20 + j / 3) % 1; word(c, "hee!", (420, 1480, 1600)[j], 560 - 240 * u, 120 * math.sin(math.pi * u), 0xffffff, 0x43276e, (-10, 8, 12)[j], 24)


def h19(c, q):
    """My light! It likes to laugh!"""
    f = q.f; c.save(); ev(c, q, perde=0, z=1.3, cx=960, cy=560); ucel(c, q, "gul", (.5, -.4), xs=(420, 660, 1290)); A(c, q, "D", 960, 560 - 50 * abs(math.sin(f * .2)), 1.7, "cosku", golge=False, dans=False, parla=1, uc=1); isik(c, 960, 460, f, 9, 260); isikli(c, 0xb0b0ec, [("r", 940, 500, 900, 0xfff0b0)]); c.restore()


AILE = ((0xffb487, 0xf0935f),)


def suru(c, f, n, t0=0.0, hiz=1.0, cx=960, cy=400):
    """pencereden spiral halinde giren ates bocekleri"""
    for k in range(n):
        u = cl((f - t0 - k * .55) / 60 * hiz)
        if u <= 0: continue
        a = rnd(k, 1) * P2 + f * .012 * (1 + rnd(k, 5)); tx, ty = cx + 1050 * (rnd(k, 2) - .5) * 1.9, 540 + 900 * (rnd(k, 3) - .5) * 1.15
        x = lerp(cx + 60 * math.cos(a), tx + 40 * math.sin(f * .03 + k), out(u)) + 160 * math.sin(u * math.pi) * math.cos(a + 5 * u); y = lerp(cy + 60 * math.sin(a), ty + 30 * math.sin(f * .04 + k * 1.7), out(u)) + 120 * math.sin(u * math.pi) * math.sin(a + 5 * u)
        z = .6 + .4 * math.sin(f * .13 + k * 2.1); r = 6 + 6 * rnd(k, 4)
        for q_, al in ((5, .10), (2.7, .28), (1, 1)): c.drawCircle(x, y, r * q_, fill(C(0xffe97a if q_ > 1 else 0xfffbd8), al * z))


def h20(c, q):
    """yuzlerce ates bocegi: Dot'un ailesi"""
    f = q.f; k = ease(seg(f, 20, 100)); ev(c, q, perde=0, z=lerp(1.25, 1.0, k_(f, 0, 120)), cy=560, disari=lambda: ates(c, f, 40, 640, 1280, 160, 640, .8, 50))
    ucel(c, q, "merak" if f < 24 else "cosku", (.3, -.8), xs=(330, 640, 1330)); A(c, q, "B", 1640, 1015, 1.2, "uyku", bas="suzgec", dans=False); A(c, q, "D", 960, 560, 1.2, "cosku", golge=False, dans=False, parla=1, uc=1)
    for j, (dx, dy) in enumerate(((-230, -70), (210, -110), (-120, -190), (130, 20))): u = back(seg(f, 30 + 9 * j, 48 + 9 * j)); (A(c, q, "D", 960 + dx * u, 440 + dy * u + 14 * math.sin(f * .15 + j), .9 + .2 * (j % 2), "gul", golge=False, dans=False, parla=1, uc=1, face=1 if dx < 0 else -1) if u > .05 else None)
    isikli(c, _hex(ORT, 0xfff2d0, k), [("r", 960, 420, 760, 0xfff0b0)]); suru(c, f, 150, 14); c.restore()


def h21(c, q):
    """Oh! The dark is beautiful!"""
    f = q.f; c.drawRect(R_(0, 0, W, H), grad(0, H, 0x2c2f86, 0x8a6fd0)); yildiz(c, q.g, 60, 900); ates(c, q.g, 46, 0, 1920, 60, 1040, 1.5)
    A(c, q, "T", 400, 1330, 2.1, "cosku", golge=False, look=(.5, -.6)); A(c, q, "M", 1560, 1300, 1.95, "cosku", golge=False, face=-1, look=(.5, -.6)); A(c, q, "P", 980, 1120, 2.7, "cosku", golge=False, look=(.3, -.7), wind=.4, **J("P", "goster" if f < 40 else "kalk", f)); isikli(c, 0xc8c4f0, [("r", 960, 640, 900, 0xfff4d0)]); ates(c, q.g, 12, 0, 1920, 60, 1040, 2.6, 80)


def h22(c, q):
    """cayir ikinci bir gokyuzu"""
    f = q.f; k = k_(f, 0, q.n); c.save(); cam(c, 960, lerp(600, 520, k), lerp(1.2, 1.0, k)); m_gece(c, 3300, q.g, 1480, 190, 120, ev=lambda: thev_dis(c, 430, 850, .62), patika=False)
    for w, x, s in (("T", 860, .72), ("P", 1010, .8), ("M", 1130, .72), ("B", 720, .72)): A(c, q, w, x, 945, s, "cosku" if w != "B" else "uyku", look=(.4, -.7), **({"bas": "suzgec"} if w == "B" else {}))
    isikli(c, 0xb0b4f0, [("r", 1480, 190, 460, 0xffffff), ("r", 960, 900, 900, 0xffeeb0), ("r", 430, 700, 300, ILIK)]); ates(c, q.g, 190, -100, 2020, 560, 1100, 1.0); ates(c, q.g, 26, -100, 2020, 420, 1080, 2.0, 300); c.restore()


def halka(c, f, n, fn, r=9):
    for k in range(n):
        x, y = fn(k / n); z = .7 + .3 * math.sin(f * .2 + k)
        for q_, al in ((4.5, .12), (2.4, .32), (1, 1)): c.drawCircle(x, y, r * q_, fill(C(0xffe97a if q_ > 1 else 0xfffbd8), al * z))


def kalpnok(u, s, cx, cy):
    t = u * P2; return cx + 16 * s * math.sin(t) ** 3, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))


def h23(c, q):
    """isik dansi: odada"""
    f = q.f; b = f / 10; ev(c, q, perde=0, z=1.12 + .03 * math.sin(b * math.pi), cy=580)
    for w, x, d in (("T", 480, 0), ("P", 830, .5), ("M", 1180, .25), ("B", 1500, .7)): A(c, q, w, x + 40 * math.sin((b + d) * math.pi / 2), 1010, 1.35 if w != "P" else 1.5, "gul" if w != "B" else "uyku", h=(70 if w != "B" else 40) * abs(math.sin((b + d) * math.pi)), face=1 if int(b / 2 + d) % 2 else -1, **(J(w, "dans", f) if w != "B" else {"bas": "suzgec"}))
    isikli(c, 0xf0dcc8, [("r", 960, 500, 1000, 0xfff8dc)]); halka(c, f, 46, lambda u: (960 + 820 * math.cos(u * P2 + f * .03), 420 + 250 * math.sin(u * P2 + f * .03) + 40 * math.sin(u * 6 * P2 + f * .2))); A(c, q, "D", 960 + 300 * math.cos(f * .1), 330 + 90 * math.sin(f * .2), 1.4, "cosku", golge=False, dans=False, parla=1, uc=1, face=1 if math.sin(f * .1) < 0 else -1); c.restore()


def h24(c, q):
    """gokyuzunde once yildiz, sonra kalp"""
    f = q.f; k = ease(seg(f, 44, 66)); c.drawRect(R_(0, 0, W, H), grad(0, H, 0x1f2266, 0x7a63c4)); yildiz(c, q.g, 80, 900); r0 = 300 * back(seg(f, 0, 22)); nb = 1 + .06 * math.sin(f * .63)
    def nok(u):
        a = u * 10; i = int(a); t = a - i; pt = lambda j: ((r0 if j % 2 == 0 else r0 * .46) * math.cos(-math.pi / 2 + j * math.pi / 5), (r0 if j % 2 == 0 else r0 * .46) * math.sin(-math.pi / 2 + j * math.pi / 5)); (xa, ya), (xb, yb) = pt(i), pt(i + 1); x1, y1 = 960 + lerp(xa, xb, t), 400 + lerp(ya, yb, t); x2, y2 = kalpnok(u, 19 * nb, 960, 350); return lerp(x1, x2, k), lerp(y1, y2, k)
    halka(c, f, 90, nok, 10); ates(c, q.g, 30, 0, 1920, 500, 1080, 1.2)
    for w, x, s in (("T", 420, 1.6), ("P", 860, 1.75), ("M", 1300, 1.55)): A(c, q, w, x, 1130, s, "cosku", golge=False, look=(.4, -.9), h=zipla(f + x, 14, 30), **J(w, "kalk", f))
    A(c, q, "B", 1650, 1120, 1.5, "uyku", bas="suzgec", dans=False, golge=False); isikli(c, 0xd0ccf4, [("r", 960, 420, 900, 0xffffff), ("r", 960, 1000, 900, 0xfff0c0)])


S(h1, 96, [], [(a, "pat", .35) for a in range(6, 94, 11)])
S(h2, 82, [], [(12, "pop", .6), (26, "pop", .6), (40, "pop", .6), (54, "plop", .7), (66, "horul", .5)])
S(h3, 72, [], [(12, "tikcam", 1.0), (26, "tikcam", 1.0), (40, "tikcam", 1.1)], m="-")
S(h4, 78, [(6, 33)], [(2, "titre", .3)], m="gergin")
S(h5, 92, [], [(4, "koku", .7), (50, "tikcam", .8), (62, "tikcam", .8)])
S(h6, 80, [], [(14, "sasir", .3), (44, "yut", 1.0)], m="-")
S(h7, 88, [(18, 34)], m="uzgun")
S(h8, 100, [], [(70, "tikcam", .7)], m="sinsi")
S(h9, 88, [], [(14, "perde", .8), (46, "sasir", .5)], m="-")
S(h10, 92, [], [(8, "tikcam", .8), (22, "tikcam", .8), (60, "ding", .5)])
S(h11, 136, [(8, 35)], m="uzgun")
S(h12, 74, [(8, 36)])
S(h12b, 92, [], [(44, "kay", .4), (76, "kikir", .7)], m="hafif")
S(h13, 84, [(6, 37)], [(48, "hop", .4)])
S(h14, 110, [], [(20, "sil", .5), (32, "sil", .5), (44, "sil", .5), (56, "sil", .5), (34, "kikir", .5), (92, "dus2", .5)])
S(h15, 106, [], [(4, "vup", .3), (22, "plop", .6), (32, "parilti", .5), (84, "dus2", .5)])
S(h16, 74, [], [(10, "yuksel", .4), (30, "gegir", 1.3)], m="-")
S(h17, 40, [], [(14, "tek", .5), (28, "tek", .5)])
S(h18, 100, [], [(10, "kikir", .7), (34, "kikir", .8), (62, "kikir", .9), (84, "parilti", 1.0)], m="ruya")
S(h19, 86, [(8, 38)])
S(h20, 124, [], [(16, "parilti", .7), (50, "parlak", .5)])
S(h21, 80, [(10, 39)])
S(h22, 132, [], [(20, "cir", .35), (80, "cir", .3)])
S(h23, 110, [], [(a, "hop", .25) for a in range(0, 110, 20)] + [(60, "kikir", .5)], m="coskulu")
S(h24, 110, [], [(2, "parilti", .5), (48, "parilti", .7), (66, "tada", .5)])


# =============================================== NINNI
def dev4(c, q, eT="mutlu", eM="mutlu", eP="mutlu", eB="uyku", eD="mutlu", parla=1.0, z=1.0, cx=960, cy=560, lk=(.3, 0), pel=0.0, onu=None, ort=0x9a94dc, ism=1.0, fen=False, dD=0, esne=0):
    """hepsi dev yatakta"""
    c.save(); cam(c, cx, cy, z); m_thev(c, q.g, 0, disari=lambda: ates(c, q.g, 22, 640, 1280, 200, 620, .7, 9)); X, Y = 960, 1080; n = 4 * math.sin(q.g * .07)
    dev_yatak_arka(c, X, Y); yk_kes(c, Y)
    A(c, q, "T", X - 40, Y + 10 + n * .5, 1.2, eT, golge=False, look=lk, dans=False, ayicik=0); A(c, q, "M", X - 290, Y - 30 + n * .4, 1.15, eM, golge=False, look=lk, dans=False, **({"op": esne} if esne else {})); A(c, q, "B", X + 320, Y - 190 + n * .3, 1.15, eB, golge=False, bas="takke", dans=False); A(c, q, "P", X + 165, Y - 178 + n * .4, 1.25, eP, golge=False, look=lk, dans=False, cape=pel < .5, face=-1); c.restore()
    dev_yatak_on(c, X, Y, 0, q.g, -262); T.ayicik(c, X - 170, Y - 262, 1.15, -8)
    A(c, q, "D", X + 50, Y - 168 + dD, 1.0, eD, golge=False, dans=False, parla=parla, look=lk)
    if pel: c.save(); c.translate(10, 70); part(c, path(("M", X + 2, Y - 296), ("Q", X + 26, Y - 304, X + 52, Y - 292), ("Q", X + 78, Y - 250, X + 84, Y - 212), ("Q", X + 40, Y - 196, X - 14, Y - 212), ("Q", X - 12, Y - 262, X + 2, Y - 296)), T.RED, T.REDS, C(0x7d1730), 5, (5, 8)); c.restore()
    if onu: onu(X, Y)
    L = [("r", X + 14, Y - 270, 640 * ism * (.5 + .5 * parla), 0xfff0b4), ("r", 960, 380, 440, 0xd8dcff)]
    if fen: fener(c, X - 250, Y - 236, -20, 1.0, 1); L.append(("k", X - 210, Y - 250, -20, 900, 16, ILIK))
    huzmeli(c, ort, L, .08)
    if eB == "uyku": horul(c, X + 336, Y - 296, q.g, .9)
    c.restore()


def j1(c, q):
    """My bed is just right now."""
    f = q.f; dev4(c, q, "sakin" if f < 14 else "mutlu", "mutlu", "mutlu", z=lerp(1.0, 1.25, k_(f, 0, 90)), cy=lerp(560, 700, k_(f, 0, 90)), lk=(.4, .1), fen=True, ort=0xb8b0e8)


S(j1, 96, [(22, 40)], [(2, "perde", .5), (66, "cir", .3)], m="ruya")
NS = "TPM"


def l1(c, q): dev4(c, q, "sakin", "sakin", "mutlu", z=lerp(1.25, 1.4, (q.b + 4) / 12), cy=lerp(700, 760, (q.b + 4) / 12), fen=True, ort=0xb0a8e4)


def l2(c, q):
    """Pip pelerinini Dot'un ustune orter"""
    u = q.b - 8; k = ease(cl((u - 1) / 2.5)); c.drawRect(R_(0, 0, W, H), grad(0, H, 0x4a52b0, 0x7a6ad0)); dev_yatak_on(c, 960, 1500, 0, q.g, -640); g = 3 * math.sin(q.g * .07)
    A(c, q, "P", 460, 1020 + g, 2.7, "huzur", golge=False, dans=False, cape=k < .15, look=(.8, .4), hf=(0, lerp(26, -6, k))); A(c, q, "D", 1220, 930 + g, 3.4, "mutlu" if k < .9 else "huzur", golge=False, dans=False, parla=1, look=(-.6, -.2))
    if k > .15:
        x, y = lerp(700, 1200, k), lerp(720, 800, k) - 140 * math.sin(k * math.pi); part(c, path(("M", x - 130, y - 90), ("Q", x, y - 130, x + 110, y - 80), ("Q", x + 190, y + 20, x + 210, y + 150), ("Q", x + 30, y + 190, x - 170, y + 150), ("Q", x - 170, y + 10, x - 130, y - 90)), T.RED, T.REDS, C(0x7d1730), 8, (14, 16))
    isikli(c, 0xb0a8e4, [("r", 1130, 780, 900, 0xfff0b4)])


def l3(c, q):
    """Moon is up and stars are near"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x1f2266, 0x7a63c4)); yildiz(c, q.g, 120, 1000); ay(c, 1240, 400, 220); u = (q.b - 16) / 8
    for x, y in ((1165, 385), (1300, 385)): c.drawPath(path(("M", x - 32, y), ("Q", x, y + 26, x + 32, y), close=False), pen(C(0xc9a85a), 10))
    c.drawPath(path(("M", 1200, 460), ("Q", 1236, 492, 1272, 460), close=False), pen(C(0xc9a85a), 10))
    for k in range(5): takla_yildiz(c, 260 + 150 * k, 240 + 90 * math.sin(k * 2.2) + 10 * math.sin(q.g * .08 + k), 40 + 8 * math.sin(q.g * .15 + k), 0xfff3a8, 1)
    for k, (x, y, s) in enumerate(((300, 760, 1.5), (900, 860, 1.9), (1600, 740, 1.6))): cloud(c, x + 60 * u * (1 + k % 2), y, s, 0x8a86d8, .8, 0x6f6cc0)
    ates(c, q.g, 26, 0, 1920, 500, 1080, 1.2)


def l4(c, q):
    """All your friends are sleeping here: yatak boyunca kayar, Momo esner"""
    u = (q.b - 24) / 8; es = max(0, math.sin(cl((q.b - 26) / 4) * math.pi)); dev4(c, q, "huzur", {**E["huzur"], "lid": .35 + .6 * es}, "huzur", eD="huzur", z=1.9, cx=lerp(1250, 720, ease(u)), cy=830, pel=1, ort=0xa89fe0, esne=es * .8)


def l5(c, q):
    """fener kapanir: oda Dot'un isigiyla parlar"""
    on = q.b < 35; dev4(c, q, "huzur", "huzur", "huzur", eD="huzur", z=1.12, cy=620, pel=1, fen=on, ort=0xa89fe0 if on else 0x7a78cc, ism=1 if on else 1.25)


def l6(c, q): dev4(c, q, "huzur", {**E["huzur"], "lid": min(.97, .35 + .16 * max(0, q.b - 40)), "op": 0}, "huzur", eD="huzur", z=1.8, cx=820, cy=810, pel=1, ort=0x7a78cc, ism=1.2)


V("light", 1, NS, [(l1, 12, []), (l2, 8, [(1, "perde", .3)]), (l3, 8, [(0, "parlak", .2)]), (l4, 8, []), (l5, 8, [(3, "tik", .5)]), (l6, 8, [])])


def m1(c, q):
    """Big ones can be frightened too: Thumpy ayicigina sarilir"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x3f4498, 0x6a5cc0)); g = 4 * math.sin(q.g * .07); part(c, rr(260, 420, 1660, 1100, 160), C(0xffffff), C(0xdfe6fb), C(0x8a86b0), 9, (20, 20))
    A(c, q, "T", 880, 1420 + g, 2.7, "huzur", golge=False, dans=False, look=(.6, .3), ayicik=1.2, hn=(60, -40), hf=(70, -30)); A(c, q, "P", 1500, 1130 + g, 2.0, "huzur", golge=False, dans=False, cape=False, face=-1, look=(.7, -.3)); isikli(c, 0x9a94dc, [("r", 1240, 860, 1000, 0xfff0b4)])


def m2(c, q):
    """Hold my hand: iki el"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x7fb4ff, 0x4f8de0));
    for i in range(8):
        for j in range(5): takla_yildiz(c, 80 + i * 270 + 135 * (j % 2), 90 + 230 * j, 44, 0xffffff, .5)
    k = ease(cl((q.b - 8) / 3)); g = 5 * math.sin(q.g * .07); hx, hy_ = lerp(430, 800, k), 905 + g; part(c, rr(700, 180, 2100, 1240, 180), C(0xffffff), C(0xdfe6fb), C(0x8a86b0), 9, (20, 20))
    A(c, q, "P", 1330, 1210 + g, 3.7, "huzur", golge=False, dans=False, cape=False, face=-1, look=(.6, .5), hf=(0, lerp(20, -10, k)), hrot=-4 * k)
    p = path(("M", -80, 1075), ("Q", hx - 420, 1095, hx - 60, hy_ + 10), close=False); c.drawPath(p, pen(T.TL, 172)); c.drawPath(p, pen(T.PJ, 150))
    for j in range(7): x = -40 + (hx - 60) * j / 7; y = 1078 - (145 * (j / 7) ** 2); c.drawLine(x, y - 66, x + 14, y + 66, pen(T.PJ2, 26))
    part(c, ov(hx, hy_, 122, 108), T.TB, T.TS, T.TL, 11, (18, 16)); part(c, ov(hx + 96, hy_ - 44, 60, 36, -18), T.TB, T.TS, T.TL, 11, (8, 8)); c.drawPath(ov(hx + 60, hy_ - 34, 60, 40, -18), fill(T.TB))
    if k > .6: c.save(); c.translate(1180, 1000 + g); c.rotate(194); part(c, path(("M", 0, -44), ("C", 90, -80, 230, -46, 250, 10), ("C", 190, 70, 70, 70, 0, 44)), T.PS, T.PS, T.PL, 11); c.restore()
    if k >= 1: kalp(c, 640, 420 - 14 * (q.b - 11), 1.4 * back(cl((q.b - 11) * 1.5)), 0xff9ec4)
    isikli(c, 0xa09ae0, [("r", 980, 700, 1000, 0xfff0c0)])


def m3(c, q):
    """Dark is just the day asleep: gunes tepenin ardinda uyur"""
    sky(c, 0x1f2266, 0x4a45a8, 0xb06ab8); yildiz(c, q.g, 80, 560); y = 640 + 10 * math.sin(q.g * .07); sun(c, 960, y, 220, 0xffc86a, True, q.g * .3); T_ = C(0xb0701a)
    for x in (880, 1040): c.drawPath(path(("M", x - 40, y - 20), ("Q", x, y + 14, x + 40, y - 20), close=False), pen(T_, 12))
    c.drawPath(path(("M", 915, y + 56), ("Q", 960, y + 92, 1005, y + 56), close=False), pen(T_, 12)); [c.drawPath(ov(x, y + 40, 34, 20), fill(C(0xff8f6a), .7)) for x in (830, 1090)]
    part(c, path(("M", 770, y - 110), ("Q", 960, y - 270, 1150, y - 110), ("Q", 1160, y - 330, 1330, y - 260), ("Q", 1150, y - 470, 770, y - 110)), C(0x7f8ff5), C(0x5f6fd8), C(0x3a3560), 9, (12, 10)); part(c, ov(1336, y - 250, 40, 40), C(0xffffff), C(0xdfe3f5), C(0x3a3560), 8)
    for k in range(3): v = (q.g / 80 + k / 3) % 1; word(c, "Z", 1180 + 190 * v, y - 60 - 280 * v, 140 * min(1, 6 * v) * min(1, 5 * (1 - v)), 0xffffff, 0x43276e, 10, 26)
    hills(c, 300, 830, 150, 700, 0x4d56a8, 0x3f4796); hills(c, 900, 940, 110, 520, 0x3a6a90, 0x2f5a7f, 1); ates(c, q.g, 24, 0, 1920, 700, 1080, 1.1)


def m4(c, q):
    """Stars are lamps the night will keep"""
    u = (q.b - 24) / 8; c.save(); cam(c, 960, 540, lerp(1.0, 1.15, u)); m_gece(c, 3600, q.g, 300, 180, 100, ev=lambda: thev_dis(c, 1080, 862, 1.0, 1), patika=False); isikli(c, 0xb0b4f0, [("r", 1080, 700, 460, ILIK), ("r", 300, 180, 380, 0xffffff), ("r", 960, 960, 900, 0xe8dcc0)]); c.restore()
    for k in range(16): x = W * rnd(k, 71); y = 60 + 420 * rnd(k, 72); s = 14 + 12 * math.sin(q.g * .1 + k); c.drawCircle(x, y, 44, fill(C(0xfff3a8), .12)); takla_yildiz(c, x, y, max(6, s), 0xfff3a8, 1)
    ates(c, q.g, 70, -100, 2020, 700, 1080, 1.1)


def m5(c, q):
    t = min(.97, .35 + .16 * max(0, q.b - 33)); d = min(.97, .35 + .2 * max(0, q.b - 36)); dev4(c, q, {**E["huzur"], "lid": t}, "uyku", "huzur", eD={**E["huzur"], "lid": d}, z=1.6, cx=960, cy=800, pel=1, ort=0x7a78cc, ism=1.2, parla=1 - .25 * cl((q.b - 36) / 4))


def m6(c, q):
    """en son Pip uyur; kamera uzaklasir"""
    p = min(.97, .35 + .16 * max(0, q.b - 42)); u = ease((q.b - 40) / 8); dev4(c, q, "uyku", "uyku", {**E["huzur"], "lid": p}, eD="uyku", z=lerp(1.9, 1.0, u), cx=lerp(1120, 960, u), cy=lerp(860, 560, u), pel=1, ort=0x7472c4, ism=1.2, parla=.75)


V("light", 2, NS, [(m1, 12, []), (m2, 8, [(3, "can", .2)]), (m3, 8, []), (m4, 8, [(0, "parlak", .2)]), (m5, 8, []), (m6, 8, [])])


# =============================================== VEDA + ABONE 2
def v1(c, q):
    """Blip uyanir: Good morning! ... Oh."""
    f = q.f; e = "uyku" if f < 22 else "cosku" if f < 72 else "merak" if f < 112 else "mahcup"; bak = (0, 0) if f < 72 else (-.9, 0) if f < 90 else (.9, -.2) if f < 108 else (0, 0)
    c.save(); cam(c, 1180, 860, lerp(1.9, 2.4, k_(f, 0, 30))); m_thev(c, q.g, 0); X, Y = 960, 1080; dev_yatak_arka(c, X, Y); yk_kes(c, Y); n = 3 * math.sin(q.g * .07); A(c, q, "T", X - 40, Y + 10 + n, 1.2, "uyku", golge=False); A(c, q, "P", X + 165, Y - 178 + n, 1.25, "uyku", golge=False, face=-1, cape=False)
    A(c, q, "B", X + 320, Y - 190 - 40 * back(seg(f, 22, 30)) + 14 * seg(f, 112, 118), 1.2, e, golge=False, bas="takke", look=bak, sq=wob(f, 22, -.14, 9, 8), **(J("B", "kalk", f) if 26 < f < 72 else {})); c.restore(); dev_yatak_on(c, X, Y, 0, q.g, -262)
    if f < 20: horul(c, X + 336, Y - 296, q.g, .9)
    isikli(c, 0x7a78cc, [("r", 960, 800, 560, 0xfff0b4), ("r", 1280, 820, 330, 0xe8ecff)]); c.restore()


def v2(c, q):
    """fisilti + minik kirmizi dugme"""
    f = q.f; bas = seg(f, 146, 149) * (1 - seg(f, 156, 160)); k = back(seg(f, 34, 44)); c.drawRect(R_(0, 0, W, H), grad(0, H, 0x3a3f94, 0x5f54b4))
    A(c, q, "B", 960, 1090, 3.6, "mutlu" if f > 22 else "duz", golge=False, bas="takke", dans=False, look=(0, 0) if f < 120 else (-.7, .5), hf=(lerp(0, -36, k_(f, 2, 10) * (1 - k_(f, 26, 36))), lerp(0, -56, k_(f, 2, 10) * (1 - k_(f, 26, 36)))), hn=(-26, -30 + 16 * bas) if f > 34 else (0, 0))
    if f > 34: abone(c, 430, 800, 1.45 * k, bas, .4 + .4 * math.sin(f * .35))
    if 4 < f < 30: word(c, "Shh!", 1420, 330, 170 * back(seg(f, 4, 10)), 0xffffff, 0x43276e, 8, 30)
    isikli(c, 0xb0b0ec, [("r", 960, 700, 800, 0xffffff), ("r", 430, 800, 460, 0xffffff)])
    if f >= 150: c.drawRect(R_(0, 0, W, H), fill(C(0x0d1033), .96))


def v3(c, q):
    """karanlikta Dot isiktan kalp cizer"""
    f = q.f; c.drawRect(R_(0, 0, W, H), fill(C(0x0d1033))); u = ease(seg(f, 8, 66)); N = int(120 * u); sn = 1 - seg(f, 112, 130)
    for j in range(N):
        x, y = kalpnok(j / 120, 19, 960, 500); a = sn * (.8 + .2 * math.sin(f * .2 + j))
        for r, al in ((34, .07), (18, .2), (8, 1)): c.drawCircle(x, y, r, fill(C(0xffe97a if r > 8 else 0xfffbd8), al * a))
    x, y = kalpnok(min(u, .999), 19, 960, 500)
    if f > 66: x, y = 960, lerp(y, 590, ease(seg(f, 66, 82)))
    c.saveLayer(None, fill(C(0xffffff), sn)); A(c, q, "D", x + 14, y + 60, 1.35, "mutlu" if f < 84 else "gul", golge=False, dans=False, parla=1, uc=1, look=(0, 0)); c.restore()


S(v1, 132, [(26, 41), (112, 42)], [(20, "pop", .5), (74, "cir", .3), (92, "cir", .3)], m="ruya")
S(v2, 164, [(8, 43)], [(36, "pop", .4), (147, "tik", 1.0)])
S(v3, 132, [], [(8, "parilti", .5), (66, "ding", .5)])
