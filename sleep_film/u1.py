"""Acilis + 1. Pajama Party + 2. I Can't Sleep"""
from gece import *
import film as F
from zaman import S, V
ORT = 0x8c94e4
AYL = ("r", 620, 300, 760, 0xc8ceff)
KOY, KOY2 = 0x3a3f9c, 0x454bb0                                  # gece fonu
AGIZ = dict(T=(100, -262), P=(66, -98), M=(90, -206), B=(14, -74))


def kosu(g):
    return dict(T.run(g / 11.0, 82, 84, 40), lean=16, hn=(104 + 16 * math.sin(g * .57), -34 + 14 * math.cos(g * .57)), hf=(92, -44 + 14 * math.sin(g * .57)), tail=.7 + .5 * math.sin(g * .57), look=(1, 0), dans=False)


def pkosu(g):
    return dict(T.run(g / 7.0, 40, 44, 50), lean=12, wind=1, hn=(0, 50 + 20 * math.sin(g * .6)), hf=(0, -10), look=(1, 0), dans=False)


def yuru(g, k=1.0, w="T"):
    return dict(T.run(g / (18 if w == "T" else 12), 44 * k, 30 * k, 18), dans=False)


def tip(b, w="T"):
    """parmak ucunda yurume, vurusa kilitli"""
    k = 1 if w == "T" else .62
    return dict(T.run(b / 2, 40 * k, 60 * k, 26), dans=False)


def zipla(f, per=16, h=70):
    return h * abs(math.sin(f / per * math.pi))


def yastik(c, x, y, s=1.0, rot=0, col=0xffffff, sh=0xdfe3f5):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    part(c, path(("M", -92, -48), ("Q", 0, -66, 92, -48), ("Q", 104, 0, 92, 48), ("Q", 0, 66, -92, 48), ("Q", -104, 0, -92, -48)), C(col), C(sh), C(0x6a5a9c), 6, (8, 8)); c.restore()


def sars_(f, L, k=12):
    """gumburtu anlarinda kamera sarsintisi"""
    return sum(k * math.exp(-(f - a) / 4) for a in L if f >= a)


def yas_(f, L):
    y = [f - a for a in L if f >= a]
    return min(y) if y else 99


# =============================================== ACILIS
def a1(c, q):
    f = q.f; L = (12, 42); y = yas_(f, L)
    c.save(); cam(c, 1430, 660, lerp(2.0, 2.5, k_(f, 0, 64)), 0, sars_(f, L, 7), f)
    m_oda(c, q.g, alt=.6); komodin(c, 1420, 900, 1.0, y, 0)
    isikli(c, ORT, [("r", 1470, 640, 330, 0xe8ecff)]); c.restore()
    if f >= 42:
        word(c, "BOOM!", 480, 330, 210 * back(seg(f, 42, 48)), 0xffffff, 0x1a1c4e, -8, 34)


def yorgan(c, q, h=0, eP="korku", eM="korku", bk=(.8, .1), yk=0):
    """Pip ile Momo ayni yatakta (Momo'nun yatagi), Blip yaninda uyur"""
    v = 3 * math.sin(q.f * 2.4) * (eP == "korku")
    x = YX["M"]
    yatakta(c, q, "B", "uyku", h=h, bas="takke"); yatak_arka(c, YX["P"], 930 - h); yatak_on(c, YX["P"], 930 - h, "P")
    yatak_arka(c, x, 930 - h)
    yk_kes(c, 930 - h); A(c, q, "M", x - 62 + v, 900 - h - yk, 1.1, eM, golge=False, look=bk, hn=(60, -30), hf=(30, -30)); A(c, q, "P", x + 62 - v, 838 - h - yk, 1.12, eP, golge=False, look=bk, hf=(0, 10)); c.restore()
    yatak_on(c, x, 930 - h, "M", 1, .1, q.f)


def a2(c, q):
    f = q.f; L = (8, 38)
    h = sum(70 * math.sin(seg(f, a, a + 13) * math.pi) for a in L)
    c.save(); cam(c, 960, 640, 1.35, 0, sars_(f, L), f); m_oda(c, q.g, alt=.7); yorgan(c, q, h); horul(c, YX["B"] + 14, 712 - h, q.g); isikli(c, ORT, [AYL, ("r", 1730, 880, 380, ILIK)]); c.restore()


def a3(c, q):
    """kapi: altinda ayak golgeleri, kol doner"""
    f = q.f; L = (6,)
    c.save(); cam(c, 1690, 640, lerp(1.5, 1.9, k_(f, 0, 60)), 0, sars_(f, L), f); m_oda(c, q.g, alt=1)
    d = lerp(-150, 0, ease(seg(f, 0, 26)))
    for k in (-52, 52):
        c.drawPath(ov(1730 + d + k, 853, 44, 12), fill(C(0x2a1c3e)))
    tokmak(c, 34 * ease(seg(f, 34, 52)) + 4 * math.sin(f * 2) * (f > 34))
    isikli(c, ORT, [("r", 1730, 880, 420, ILIK)]); c.restore()


def tokmak(c, a):
    c.save(); c.translate(1626, 610); c.rotate(a); c.drawLine(0, 0, 62, 0, pen(C(0x8a3a50), 30)); c.drawLine(0, 0, 62, 0, pen(C(0xffd83d), 17)); c.restore(); c.drawCircle(1626, 610, 20, fill(C(0xffd83d))); c.drawCircle(1626, 610, 20, pen(C(0x8a3a50), 6))


def a4(c, q):
    """Pip yorganin altindan bize fisildar"""
    f = q.f
    hiz_zemin(c, 0, KOY, KOY2)
    c.save(); c.translate(960, 0); c.scale(3.0, 3.0); yatak_arka(c, 0, 420, 1.35); A(c, q, "P", -14, 372 - 26 * out(seg(f, 0, 10)), 1.25, "korku" if q.n < 90 else "duz", look=(.1, 0), golge=False, **J("P", "bel")); yatak_on(c, 0, 442, "P", 1.35); c.restore()
    isikli(c, 0xa8b0f0, [("r", 960, 480, 760, 0xf0f2ff)])
    if q.n > 100 and f > q.n - 18:
        iris(c, lerp(1300, 0, ease(seg(f, q.n - 18, q.n - 4))), 960, 520, 0xff9ec4)


S(a1, 66, [], [(12, "guum", 1.0), (42, "guum", 1.3)], m="gergin")
S(a2, 66, [], [(8, "guum", 1.2), (38, "guum", 1.4), (20, "horul", .5)])
S(a3, 62, [], [(6, "guum", 1.5), (34, "gicir", .9)])
S(a4, 76, [(6, 0)], [], m="-")
S(a4, 122, [(5, 1)], [(104, "vuhu", .5)])


# =============================================== 1. PAJAMA PARTY
def p1(c, q):
    """alacakaranlik: yastiklariyla Momo'nun evine gelirler"""
    f = q.f; x = lerp(1500, 1050, f / q.n)
    c.save(); cam(c, lerp(1060, 860, k_(f, 0, q.n)), 590, 1.12); m_aksam(c, q.g, 1)
    A(c, q, "P", x - 250, 985, 1.1, "cosku", face=-1, **{**yuru(q.g, .7, "P"), "wind": .5}); yastik(c, x - 280, 846, .5, 10 + 6 * math.sin(f * .4))
    A(c, q, "T", x, 985, 1.1, "mutlu", face=-1, **yuru(q.g), hn=(60, -20), hf=(40, -30)); yastik(c, x - 70, 800, .85, 80 + 5 * math.sin(f * .3), 0xb9d8ff, 0x8fb8f0)
    A(c, q, "B", x + 330, 990, 1.05, "mutlu", face=-1, h=zipla(f, 14, 60), bas="takke", dans=False)
    c.restore()
    if f < 14: iris(c, lerp(0, 1300, ease(f / 13)), 960, 560, 0xff9ec4)


def salon(c, q, z=1.0, cx=960, cy=560, rot=0, sars=0, L=()):
    cam(c, cx, cy, z, rot, sars, q.f); m_salon(c, q.g, True)


def slight(c, k=1.0): isikli(c, 0xe6dcf8, [("r", 1740, 420, 700, 0xfff0d0), ("r", 960, 800, 900, 0xfff6e6)], k)


def p2(c, q):
    f = q.f
    c.save(); salon(c, q, lerp(1.5, 1.2, k_(f, 0, 40)), lerp(1080, 960, k_(f, 0, 40)), 660)
    A(c, q, "M", 1130, 975, 1.25, "cosku", face=-1, look=(.5, 0), **J("M", "kalk" if f > 8 else "salla", f))
    for w, x, d in (("T", 420, 0), ("P", 690, 8), ("B", 830, 14)):
        A(c, q, w, lerp(x - 700, x, out(seg(f, d, d + 26))), 985, 1.15, "mutlu", look=(.9, 0), **({"bas": "takke"} if w == "B" else {}))
    slight(c); c.restore()


def p3(c, q):
    f = q.f
    hiz_zemin(c, f, 0xff9ec4, 0xffb3d1)
    for w, x, d, sc in (("T", 420, 0, 1.45), ("P", 860, 3, 1.6), ("M", 1300, 1, 1.45), ("B", 1650, 5, 1.5)):
        A(c, q, w, x, 1000, sc, "cosku", h=zipla(f + d * 3, 18, 170), **J(w, "kalk", f + d), **({"bas": "takke"} if w == "B" else {}))
    confetti(c, f + 20, 50)


S(p1, 88, [], [(4, "can", .5), (30, "hop", .3), (58, "hop", .3)], m="hafif")
S(p2, 72, [(12, 2)], [(4, "kay", .4)])
S(p3, 52, [(4, 3)], [(4, "tada", .8), (18, "hop", .5), (36, "hop", .5)])


def fircala(c, q, w, x, y, s, face=1, col=0xff6f91, k=1.0, kop=1.0):
    ax, ay_ = AGIZ[w]; d = 16 * k * math.sin((q.b if q.b is not None else q.f / 5) * P2)
    mx, my = x + face * ax * s, y + ay_ * s
    if kop > .1: kopuk(c, mx - face * 8, my + 20 * s, 30 * s * kop, 7, 2, q.g)
    firca(c, mx + face * (24 * k + d), my + 12 * s, -78 * face, k, col)


def pa1(c, q):
    c.save(); cam(c, 960, 560, lerp(1.0, 1.08, q.f / q.n)); m_banyo(c, q.g); lavabo(c, 1000, 960, 1, q.g)
    A(c, q, "T", 330, 975, 1.2, "gul", look=(.5, .1), hn=(70, -36)); fircala(c, q, "T", 330, 975, 1.2, 1, 0x59c1ff, 1.7)
    A(c, q, "B", 720, 995, 1.15, "mutlu", bas="takke", dil=(4, 8)); fircala(c, q, "B", 720, 995, 1.15, 1, 0x8be36b, .8)
    A(c, q, "M", 1330, 975, 1.2, "mutlu", face=-1, look=(.6, 0), hn=(50, -40)); fircala(c, q, "M", 1330, 975, 1.2, -1, 0xb58bff, .85)
    A(c, q, "P", 1640, 990, 1.25, "mutlu", face=-1, look=(.6, 0), hn=(0, 60)); fircala(c, q, "P", 1640, 990, 1.25, -1, 0xffc93c, .75); c.restore()


def pa2(c, q):
    hiz_zemin(c, q.f, 0x7fe0e8, 0x9aeaf0)
    A(c, q, "P", 480, 1180, 2.9, "cosku", look=(.5, 0), hn=(0, 60), golge=False); fircala(c, q, "P", 480, 1180, 2.9, 1, 0xffc93c, 1.7)
    A(c, q, "B", 1400, 1190, 2.9, "mutlu", look=(-.4, 0), golge=False, bas="takke", dil=(10, 40)); fircala(c, q, "B", 1400, 1210, 2.9, 1, 0x8be36b, 1.7)


def pa3(c, q):
    """kopuk yukselir"""
    u = q.f / q.n
    c.save(); cam(c, 960, 560, 1.08); m_banyo(c, q.g)
    A(c, q, "T", 420, 975, 1.2, "gul", look=(.6, .3), hn=(70, -36)); fircala(c, q, "T", 420, 975, 1.2, 1, 0x59c1ff, 1.7, 1 + 1.6 * u)
    A(c, q, "M", 1280, 975, 1.2, "merak", face=-1, look=(.3, .8)); A(c, q, "P", 1560, 990, 1.25, "merak", face=-1, look=(.3, .8)); A(c, q, "B", 900, 995, 1.15, "sok", bas="takke", look=(0, .6))
    for k in range(9):
        kopuk(c, 90 + k * 220, 1130 - 260 * u - 50 * rnd(k, 1), 210, 8, k, q.g)
    c.restore()


def pa4(c, q):
    u = q.f / q.n
    hiz_zemin(c, q.f, 0x9ad8ff, 0xb0e2ff)
    A(c, q, "T", 860, 1420, 3.1, "gul", look=(.2, 0), golge=False)
    kopuk(c, 1150, 760, 210, 14, 5, q.g)
    for k in range(10):
        kopuk(c, 40 + k * 205, 1230 - 250 * u - 40 * rnd(k, 3), 230, 8, k + 4, q.g)
    for k in range(14):
        z = (q.f * .012 + rnd(k, 1)) % 1; r = 18 + 26 * rnd(k, 2); x, y = W * rnd(k, 3) + 30 * math.sin(q.f * .08 + k), 1100 - 1200 * z
        c.drawCircle(x, y, r, fill(C(0xffffff), .35)); c.drawCircle(x, y, r, pen(C(0xffffff), 5)); c.drawPath(ov(x - r * .4, y - r * .4, r * .22, r * .14, -30), fill(C(0xffffff)))


V("pajama", 1, "TPM", [(pa1, 12, [(b, "firca", .5) for b in range(4, 12)]), (pa2, 8, [(b, "firca", .4) for b in range(8)]), (pa3, 8, [(0, "kopuk", .6), (4, "kopuk", .6)]), (pa4, 8, [(4, "kopuk", .6)])])


def g1(c, q):
    """kopuk dalgasi evden gecer, hepsi ustunde kayar"""
    f = q.f; x = lerp(-900, 2700, (f / q.n) ** 1.1)
    c.save(); salon(c, q, 1.05, 960, 560, 2 * math.sin(f * .2))
    for k in range(9):
        kopuk(c, x - 760 + k * 170, 960 + 14 * math.sin(f * .5 + k), 190, 8, k, f)
    for w, dx, e in (("T", -330, "gul"), ("M", 60, "sok"), ("P", 360, "cosku"), ("B", -640, "mutlu")):
        A(c, q, w, x + dx, 870 + 16 * math.sin(f * .5 + dx), 1.15, e, golge=False, lean=-10 if w != "P" else 6, **{**J(w, "kalk", f), "wind": 1}, **({"bas": "takke"} if w == "B" else {}))
    for k in range(9):
        kopuk(c, x - 800 + k * 180, 1040 + 14 * math.sin(f * .5 + k), 150, 7, k + 20, f)
    slight(c); speed(c, f, 8, .4); c.restore()


S(g1, 78, [], [(2, "dalga", .9), (10, "vuhu", .6), (34, "kikir", .6)], m="kovala")


def pb1(c, q):
    c.save(); cam(c, 1000, 600, 1.35); m_banyo(c, q.g)
    A(c, q, "P", 1000, 700, 1.15, "gul", look=(.2, 0), golge=False, hn=(0, 120 + 20 * math.sin(q.b * P2)), hf=(0, 50)); lavabo(c, 1000, 990, 1, q.g); damla(c, 1000, 640, q.f, 8, 190)
    A(c, q, "M", 660, 990, 1.2, "mutlu", look=(.5, 0), hn=(50 + 14 * math.sin(q.b * P2 * 2), -70), hf=(20 + 14 * math.cos(q.b * P2 * 2), -80)); damla(c, 770, 740, q.f + 5, 7, 130)
    A(c, q, "B", 1390, 1000, 1.15, "mutlu", face=-1, bas="takke", dil=(-10, -40 + 20 * math.sin(q.b * P2)))
    c.restore()


def pb2(c, q):
    """Thumpy yuzunu kuvete daldirir"""
    f = q.f; u = q.b - 8
    d = ease(cl(u - 1)) * (1 - ease(cl(u - 6)))
    c.save(); cam(c, 1450, 620, 1.25); m_banyo(c, q.g)
    A(c, q, "T", 1230, 985, 1.2, "gul" if d < .5 else "uyku", lean=46 * d, look=(.6, .4), dans=False, head=(20 * d, 20 * d)); kopuk(c, 1610, 640, 180, 12, 3, q.g)
    if d > .6: damla(c, 1560, 600, f, 14, 260); [c.drawCircle(1560 + 60 * rnd(k, 1), 600 - ((f * 4 + k * 40) % 160), 16, pen(C(0x6fb0d8), 5)) for k in range(5)]
    A(c, q, "P", 960, 990, 1.2, "gul", look=(.8, 0)); c.restore()


def silkin(c, q, bas):
    """Thumpy silkelenir, Momo sirilsiklam"""
    f = q.f; u = q.b - bas
    c.save(); cam(c, 960, 600, 1.2, 0, 5, f); m_banyo(c, q.g)
    A(c, q, "T", 620, 985, 1.25, "gul", hrot=20 * math.sin(f * 1.5), lean=6 * math.sin(f * 1.5), dans=False, tail=math.sin(f * .9)); damla(c, 700, 640, f, 40, 900)
    A(c, q, "M", 1240, 985, 1.25, "sok", face=-1, look=(.6, 0), kabar=-ease(cl(u / 4)), dans=False); A(c, q, "P", 960, 990, 1.1, "sok", face=-1, wind=1); c.restore()


def pb4(c, q):
    """islak Momo -> PUF!"""
    u = q.b - 24; pf = u - 4
    hiz_zemin(c, q.f, 0xc3a8ff, 0xd0baff)
    A(c, q, "M", 960, 1010, 2.0, "eyvah" if pf < 0 else "cosku", look=(0, .2 if pf < 0 else 0), kabar=-1 if pf < 0 else 1.15 * back(cl(pf * 1.6)), dans=pf > 0, hn=(-10, -20 - 60 * (pf > 0)), hf=(20, -30 - 60 * (pf > 0)))
    if pf < 0: damla(c, 960, 640, q.f, 10, 260)
    if pf > 0: word(c, "POOF!", 1470, 260, 190 * back(cl(pf * 2)), 0xffffff, 0x5a4a78, 8, 34); A(c, q, "P", 420, 1000, 1.5, "sok", look=(.9, -.2), wind=1)


V("pajama", 2, "TPM", [(pb1, 12, [(4, "sula", .5), (8, "sula", .5)]), (pb2, 8, [(2, "splash_", .8), (4, "kopuk", .5)]), (lambda c, q: silkin(c, q, 16), 8, [(0, "silkele", .9), (4, "silkele", .8)]), (pb4, 8, [(4, "puf", 1.0), (4.2, "boing", .5)])])

COR = ((0xff6f91, 0xffffff), (0xffc93c, 0x59c1ff), (0x8be36b, 0xff8fbf))


def corap(c, x, y, s, k, rot=0):
    a, b = COR[k % 3]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    q = path(("M", -40, -210), ("L", 40, -210), ("L", 42, -70), ("C", 90, -64, 150, -50, 150, -20), ("Q", 150, 0, 120, 0), ("L", -20, 0), ("Q", -48, -6, -42, -70))
    part(c, q, C(a), C(a, 200), C(0x5a3f7a), 7, (8, 8)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for j in range(5): c.drawLine(-60, -190 + j * 38, 60, -190 + j * 38, pen(C(b), 13))
    c.drawPath(ov(140, -14, 38, 36), fill(C(b))); c.restore(); c.restore()


def pc1(c, q):
    """salonda kayma"""
    u = q.b
    c.save(); salon(c, q, 1.05, 960, 580)
    for w, f0, y, s in (("M", 0, 960, 1.1), ("T", 2.2, 985, 1.2), ("P", 4.1, 1005, 1.2), ("B", 5.6, 1010, 1.1)):
        a = (u * .5 + f0) ; x = 960 + 640 * math.sin(a); d = 1 if math.cos(a) > 0 else -1
        A(c, q, w, x, y, s, "cosku", face=d, lean=-12, look=(.8, 0), fn=(-20, 0), ff=(26, -6), dans=False, **{**J(w, "kalk", q.f), "wind": .7}, **({"bas": "takke"} if w == "B" else {}))
    slight(c); c.restore()


def pc2(c, q):
    hiz_zemin(c, q.f, 0xffd86a, 0xffe38f)
    for k in range(6):
        d = (q.b + (k % 2)) % 2
        corap(c, 210 + k * 290, 900 - 170 * max(0, math.sin(d * math.pi)), 1.5, k // 2, -16 * math.sin(d * math.pi))
    c.drawRect(R_(-10, 905, W + 10, H), fill(C(0xe0a878))); c.drawRect(R_(-10, 905, W + 10, 922), fill(C(0xbf8452)))


def pc3(c, q):
    """halka dansi"""
    j = int(q.b // 2) % 3; hiz_zemin(c, q.f, (0x8fc8ff, 0xff9ec4, 0x8fe0a8)[j], (0xa8d4ff, 0xffb3d1, 0xa6ebba)[j])
    L = [(w, q.b * .8 + k * P2 / 4) for k, w in enumerate("TPMB")]
    for w, a in sorted(L, key=lambda z: math.sin(z[1])):
        z = 1 + .28 * math.sin(a)
        A(c, q, w, 960 + 560 * math.cos(a), 900 + 120 * math.sin(a), 1.25 * z, "cosku" if w != "B" else "mutlu", face=1 if math.sin(a) < 0 else -1, **J(w, "dans", q.f), **({"bas": "takke"} if w == "B" else {}))


def pc4(c, q):
    """Blip ayakta uyuyakalir, kayarak cikar"""
    u = q.b - 24; x = lerp(420, 2300, ease(cl((u - 2.5) / 5)))
    c.save(); salon(c, q, 1.15, lerp(700, 1000, ease(cl(u / 6))), 640)
    A(c, q, "T", 1160, 985, 1.2, "merak", face=-1 if x < 1100 else 1, look=(.8, .3)); A(c, q, "M", 1480, 975, 1.15, "merak", face=-1 if x < 1400 else 1, look=(.8, .4)); A(c, q, "P", 900, 1000, 1.2, "merak", face=-1 if x < 900 else 1, look=(.8, 0))
    A(c, q, "B", x, 1010, 1.2, "mutlu" if u < 1.2 else "uyku", bas="takke", rot=0 if u < 1.6 else 9 * math.sin(u * 2), dans=False)
    if u > 1.6: horul(c, x + 16, 905, q.g)
    slight(c); c.restore()


V("pajama", 3, "TPM", [(pc1, 12, [(5, "kay", .3), (9, "kay", .3)]), (pc2, 8, [(b, "pat", .4) for b in range(8)]), (pc3, 8, [(4, "hop", .4)]), (pc4, 8, [(2, "horul", .7), (3, "kay", .4)])])


# yastik savasi
def tuyler(c, f, n=36, k0=0):
    for k in range(n):
        x = W * rnd(k + k0, 1) + 60 * math.sin(f * .07 + k); y = -100 + (f * (3 + 4 * rnd(k, 2)) + 1100 * rnd(k, 3)) % 1250
        c.save(); c.translate(x, y); c.rotate(40 * math.sin(f * .1 + k)); q = path(("M", -26, 0), ("Q", 0, -16, 28, 0), ("Q", 0, 12, -26, 0)); c.drawPath(q, pen(C(0x9a94c8), 5)); c.drawPath(q, fill(C(0xffffff))); c.drawLine(-34, 0, 20, 0, pen(C(0xc9c4e8), 3)); c.restore()


def y1(c, q):
    f = q.f; L = (16, 40, 64)
    c.save(); cam(c, 960, 600, 1.1, 0, sars_(f, (24, 48, 72), 8), f); m_oda(c, q.g, lamba=1, askı=1)
    for w in "BPM": yatakta(c, q, w, "uyku" if w == "B" else None, **({"bas": "takke"} if w == "B" else {}))
    A(c, q, "P", 640, 985 - 20, 1.25, "cosku", h=zipla(f, 16, 120), **J("P", "kalk", f)); A(c, q, "M", 1440, 980, 1.2, "gul", face=-1, h=zipla(f + 6, 18, 50), **J("M", "kalk", f)); A(c, q, "T", 1010, 1000, 1.2, "gul" if yas_(f, (24, 72)) > 10 else "sok", face=1 if f < 40 else -1, **J("T", "kalk", f))
    for k, a in enumerate(L):
        u = seg(f, a, a + 9)
        x0, x1 = ((680, 960), (1400, 1060), (680, 960))[k]
        if f < a + 26 and f >= a - 10: yastik(c, lerp(x0, x1, u) + (x0 - x1) * .5 * seg(f, a + 9, a + 26), lerp(760, 640, u) + 330 * seg(f, a + 9, a + 26) ** 2, .95, f * 22, (0xffe08a, 0xffb3d6, 0xffe08a)[k], (0xf0c050, 0xf08fbd, 0xf0c050)[k])
    isikli(c, 0xf2e8f2, [("r", 1380, 640, 700, 0xfff4da)]); c.restore(); tuyler(c, f)


S(y1, 96, [], [(14, "vup", .5), (25, "puf", .8), (38, "vup", .5), (49, "puf", .8), (62, "vup", .5), (73, "puf", .8), (80, "kikir", .6)], m="kovala")


def kirik_yatak(c, x, y, k):
    for d in (-1, 1):
        c.save(); c.clipRect(R_(x - 600, y - 700, x, y + 200) if d < 0 else R_(x, y - 700, x + 600, y + 200))
        c.rotate(d * -13 * k, x + d * 170, y); yatak_arka(c, x, y); yatak_on(c, x, y, "T"); c.restore()


def t1(c, q):
    """Thumpy yataga oturur: CAT!"""
    f = q.f; k = back(seg(f, 34, 42)) if f >= 34 else 0
    c.save(); cam(c, 1000, 620, 1.2, 0, sars_(f, (34,), 16), f); m_oda(c, q.g, lamba=1); yatakta(c, q, "B", "uyku", bas="takke"); horul(c, YX["B"] + 14, 712, q.g)
    A(c, q, "P", 640, 990, 1.15, "merak" if f < 34 else "sok", look=(.8, 0)); A(c, q, "M", 1460, 985, 1.15, "merak" if f < 34 else "sok", face=-1, look=(.8, 0))
    u = ease(seg(f, 8, 32)); kirik_yatak(c, 1040, 930, k)
    A(c, q, "T", 1040, lerp(985, 780, u) + 90 * k - 170 * math.sin(u * math.pi) * (u < 1), 1.15, "mutlu" if f < 34 else "eyvah", golge=False, hip=(0, 30 * u), fn=(36 * u, -14 * u), ff=(44 * u, -14 * u), look=(.3, .4 if f > 34 else 0), ayicik=1 if f > 8 else 0)
    if f >= 34: dust(c, 1040, 930, f - 34, 2.0, 3, 12); word(c, "CRACK!", 1500, 260, 180 * back(seg(f, 34, 40)), 0xffffff, 0x6a4228, 8, 34)
    isikli(c, 0xf2e8f2, [("r", 1380, 640, 700, 0xfff4da)]); c.restore()


def yk(c, q, w, e, col, s=2.4, x=960, y=1330, L=(), **kw):
    """yakin plan"""
    hiz_zemin(c, q.f * .4, *col); A(c, q, w, x, y, s, e, golge=False, **kw)
    if L: isikli(c, *L)


def t2(c, q): yk(c, q, "T", "mahcup", (0xffd08a, 0xffdca6), 2.5, 860, 1360, look=(.4, .3), ayicik=1)
def t3(c, q):
    c.save(); cam(c, 1180, 700, 1.5); m_oda(c, q.g, lamba=1); A(c, q, "M", 1240, 985, 1.2, "cosku", face=-1, look=(.8, -.2), **J("M", "goster", q.f)); A(c, q, "P", 960, 990, 1.15, "mutlu", look=(.8, 0)); isikli(c, 0xf2e8f2, [("r", 1380, 640, 700, 0xfff4da)]); c.restore()


def t4(c, q):
    """disaridan: ev Thumpy'ye kucuk: kafa disarida, ayaklar kapida"""
    f = q.f
    c.save(); cam(c, 960, 620, lerp(1.25, 1.05, k_(f, 0, 50))); X, Y, Z = 860, 850, 1.7
    m_gece(c, 0, q.g, 1600, 180, 90, patika=False)
    c.save(); c.clipRect(R_(X + 190 * Z, 0, 2600, 1300)); A(c, q, "T", X + 190 * Z + 20, Y + 40, 1.35, "gul" if f > 40 else "duz", face=-1, rot=-92, golge=False, dans=False, look=(.3, -.4)); c.restore()
    c.save(); cottage(c, X, Y, Z); c.restore()
    for k in (-1, 1): c.save(); c.translate(X + k * 44, Y + 14); c.rotate(-84 + 8 * math.sin(f * .2 + k)); T.bigfoot(c, 0, 0, 0, T.TB, T.TS); c.restore()
    for w, x in (("P", 250), ("M", 470)): A(c, q, w, x, 960, 1.05, "gul", look=(.9, -.2), h=zipla(f + x, 12, 26))
    isikli(c, 0xc0c4f0, [("r", X, 700, 620, ILIK), ("r", 1600, 180, 260, 0xffffff)]); c.restore()


def t5(c, q):
    """'Big ones are not scared' — gulus biraz solar"""
    f = q.f; e = "kararli" if f < 100 else "duz"
    c.save(); cam(c, 960, 640, 1.3); m_gece(c, 0, q.g, 1560, 190, 90, ev=lambda: cottage(c, 420, 830, 1.35), patika=False)
    A(c, q, "T", 960, 985, 1.25, blend(E["kararli"], {**E["uzgun"], "smile": .1}, k_(f, 112, 140)), look=(.5, 0), ayicik=1, **J("T", "tut" if f > 118 else "bel")); A(c, q, "P", 1400, 985, 1.1, "mutlu", face=-1, look=(.7, -.3)); A(c, q, "M", 1240, 975, 1.1, "mutlu", face=-1, look=(.7, -.2))
    isikli(c, 0xc0c4f0, [("r", 420, 700, 560, ILIK), ("r", 1560, 190, 240, 0xffffff), ("r", 1050, 750, 460, 0xe8e8ff)]); c.restore()


def iki_ev(c, q, xs, z=1.0, cx=960, cy=560, **kw):
    cam(c, cx, cy, z)
    m_gece(c, 0, q.g, 1010, 190, 95, ev=lambda: (cottage(c, 260, 830, .95), thev_dis(c, 1640, 826, .62, kw.get("isikv", 1))))
    isL = [("r", 260, 720, 330, ILIK), ("r", 1640, 690, 380, ILIK), ("r", 1010, 190, 300, 0xffffff)]
    return isL


def t6(c, q):
    """Thumpy eve gider; adimlar kuculerek uzaklasir"""
    f = q.f; x = lerp(480, 1420, f / q.n)
    c.save(); L = iki_ev(c, q, x)
    A(c, q, "T", x, 940, lerp(.72, .5, f / q.n), "duz", **{**yuru(q.g), "tail": -.3}, ayicik=1); A(c, q, "P", 300, 930, .6, "mutlu", **J("P", "salla", f)); A(c, q, "M", 400, 930, .6, "mutlu", **J("M", "salla", f))
    isikli(c, 0xc0c4f0, L); c.restore()


def t7(c, q):
    """kirmizi dugme = isik anahtari"""
    f = q.f; bas = seg(f, 66, 69) if q.n > 74 else 0
    k = seg(f, 52, 66); kar = q.n > 74 and f >= 68
    c.save(); cam(c, 1330, 560, 1.5); m_oda(c, q.g, lamba=0 if kar else 1); abone(c, 1360, 430, .95, bas, .4 + .4 * math.sin(f * .4))
    A(c, q, "P", lerp(1080, 1260, k), lerp(985, 660, k) - 60 * math.sin(k * math.pi), 1.25, "cosku" if f > 6 else "merak", look=(.7, -.7), golge=k == 0, **J("P", "kalk" if k else "goster", f)); A(c, q, "M", 1640, 985, 1.2, "merak" if f < 40 else "sok", face=-1, look=(.8, -.4), **J("M", "kalk" if 40 < f else "bel", f))
    isikli(c, 0xf2e8f2, [("r", 1380, 640, 700, 0xfff4da)]) if not kar else None; c.restore()
    if kar: c.drawRect(R_(0, 0, W, H), fill(C(0x0d1033), .93))


def gozler(c, x, y, s, look, lid, ln=0x2b2f7a, col=0xffd83d):
    p = {**T.D, "look": look, "lid": lid, "big": 1.05}
    for dx, r in ((-32, 24), (24, 21)):
        if lid > .9: c.drawPath(path(("M", x + (dx - r) * s, y), ("Q", x + dx * s, y + 12 * s, x + (dx + r) * s, y), close=False), pen(C(0x8f98e8), 5 * s))
        else: T.eye(c, x + dx * s, y, r * s, (r + 5) * s, p, C(0x0d1033), C(ln), 1, 5)


def t8(c, q):
    """karanlikta yalniz gozler"""
    f = q.f; c.drawRect(R_(0, 0, W, H), fill(C(0x0d1033)))
    kp = lambda a: 1.0 if (f - a) % 37 < 4 else 0
    gozler(c, 640, 640, 2.2, (.6 if f > 14 else -.3, 0), kp(9)); gozler(c, 1330, 520, 2.4, (-.8 if f > 8 else .2, .3), max(kp(22), .3 if f > 12 else 0))


S(t1, 84, [], [(10, "vup", .4), (34, "carp", 1.0), (35, "tak", .9), (48, "boing", .4)], m="hafif")
S(t2, 72, [(7, 4)])
S(t3, 48, [(6, 5)])
S(t4, 92, [], [(4, "yuksel", .3), (36, "kikir", .9), (62, "kikir", .7)])
S(t5, 158, [(8, 6)], m="mary")
S(t6, 110, [], [(a, "guum", .55 - .004 * a) for a in range(6, 108, 18)])
S(t7, 60, [(5, 7)], [(3, "parlak", .3)])
S(t7, 76, [], [(40, "vup", .4), (66, "tik", 1.0), (69, "dus2", .6)], m="-")
S(t8, 80, [(16, 8)], [(4, "pat", .3)])


# =============================================== 2. I CAN'T SLEEP
def c1(c, q):
    f = q.f
    c.save(); cam(c, 900, 610, lerp(1.0, 1.25, k_(f, 0, 70))); m_oda(c, q.g); komodin(c, 1420, 900, 1, 99, 0); yatakta(c, q, "B", "uyku", bas="takke"); horul(c, YX["B"] + 14, 712, q.g)
    yatakta(c, q, "P", "korku", look=(-.6 if f % 40 < 20 else .7, -.2)); yatakta(c, q, "M", "sakin", face=-1, look=(.6, 0)); isikli(c, ORT, [AYL]); c.restore()


def c2(c, q):
    """Super Pip pozu, pelerin dalgalanir"""
    f = q.f; hiz_zemin(c, f, 0x4a52c0, 0x5a63d0)
    A(c, q, "P", 960, 960 - 40, 2.6, "kararli" if not q.ses("P") else "cosku", h=20 * abs(math.sin(f * .15)), wind=1, look=(.4, -.1), **J("P", "kalk" if f > 60 else "bel", f)); yatak_on(c, 960, 1230, "P", 2.6)
    isik(c, 960, 640, f, 9, 520); isikli(c, 0xc0c8f8, [("r", 960, 560, 900, 0xffffff)])


def c3(c, q):
    """gicirti -> Pip Momo'nun yununde"""
    f = q.f; k = seg(f, 20, 27)
    c.save(); cam(c, 980, 660, 1.5, .8 * math.sin(f * 1.2) * (6 < f < 20)); m_oda(c, q.g); x, y = YX["M"], 930
    yatak_arka(c, YX["P"], y); 
    if k < 1: A(c, q, "P", lerp(YX["P"], x - 60, k), 830 - 230 * math.sin(k * math.pi), 1.1, "sok" if f > 8 else "kararli", golge=False, wind=1, look=(.6, -.5))
    yatak_on(c, YX["P"], y, "P"); yatak_arka(c, x, y); A(c, q, "M", x - 30, 900, 1.1, "sakin" if f < 27 else "gul", golge=False, face=-1, look=(.3, .6 if f > 27 else 0), pij=k < 1, kabar=.35 * (k >= 1))
    if k >= 1:
        v = 2.5 * math.sin(f * 2.6); kp = 1 if f % 30 < 3 else 0
        for dx, r in ((-22, 17), (20, 19)): T.eye(c, x - 18 + dx + v, 760, r, r + 4, {**T.D, "big": 1.15, "pup": .6, "lid": kp, "look": (.3 * math.sin(f * .2), 0)}, C(0xffffff), T.ML, 1, 5)
        part(c, path(("M", x - 30 + v, 782), ("Q", x - 16 + v, 772, x + 6 + v, 788), ("Q", x - 14 + v, 800, x - 30 + v, 782)), T.BK, T.BKS, T.PL, 4)
    yatak_on(c, x, y, "M"); isikli(c, ORT, [AYL, ("r", x, 740, 420, 0xd8dcff)]); c.restore()


S(c1, 76, [(30, 9)], [(6, "horul", .6), (52, "horul", .5)], m="ruya")
S(c2, 124, [(6, 10)], [(4, "can", .4)])
S(c3, 88, [], [(5, "gicir", .8), (20, "firla", .6), (28, "plop", .7), (52, "kikir", .4)], m="-")


def don(c, q, z=1.15):
    """Pip yatakta her vurusta baska yanlis pozda"""
    k = int(max(0, q.b) // 2) % 5; u = max(0, q.b) % 2; x = YX["P"]; sq = .2 * math.exp(-u * 5)
    c.save(); cam(c, 760, 640, z); m_oda(c, q.g); komodin(c, 1420, 900, 1, 99, 0)
    yatakta(c, q, "B", "uyku", bas="takke", dans=False); yatakta(c, q, "M", "sakin", face=-1, look=(.8, 0), dans=False); yatak_arka(c, x, 930)
    e = ("eyvah", "duz", "uzgun", "eyvah", "duz")[k]; kw = dict(dans=False, golge=False, sq=sq)
    if k == 0: A(c, q, "P", x, 830, 1.15, e, lean=-14, **kw)
    if k == 1: A(c, q, "P", x + 10, 790, 1.15, e, rot=180, **kw)                 # bas asagi
    if k == 2: A(c, q, "P", x + 110, 830, 1.15, e, rot=70, **kw)
    yatak_on(c, x, 930, "P", 1, .25 * (k == 3), q.f)
    if k == 3: A(c, q, "P", x - 30, 770, 1.15, e, rot=-80, cape=True, **kw)
    if k == 4: A(c, q, "P", x + 60, 1000, 1.15, e, rot=160, **kw)
    isikli(c, ORT, [AYL, ("r", x, 760, 420, 0xd8dcff)]); c.restore()


def ca2(c, q):
    """toss and turn: ustten, yorgana dolanir"""
    hiz_zemin(c, q.f * .3, KOY, KOY2); a = 26 * math.sin(q.b * math.pi / 2)
    c.save(); c.translate(960, 0); c.rotate(a * .25, 0, 700); c.scale(2.6, 2.6); yatak_arka(c, 0, 440, 1.2); A(c, q, "P", 0, 385, 1.2, "eyvah" if q.b % 4 < 2 else "duz", golge=False, lean=a, face=1 if a > 0 else -1, dans=False); yatak_on(c, 0, 440, "P", 1.2, .15, q.f); c.restore(); isikli(c, 0xb4bcf4, [("r", 960, 560, 800, 0xffffff)])


def ca3(c, q):
    """pillow on my belly: ustunde yastik kulesi"""
    n = 1 + min(4, int(q.b - 16)); hiz_zemin(c, q.f * .3, 0x6a5ac8, 0x7868d6)
    for k in range(n):
        yastik(c, 960 + 14 * math.sin(q.f * .2 + k), 700 - k * 118 - 40 * (1 - back(cl((q.b - 16 - k) * 2.5))) * 6, 2.0, 4 * math.sin(q.f * .15 + k * 2), (0xffffff, 0xffe08a, 0xb9d8ff, 0xffb3d6, 0xc8f0a8)[k], (0xdfe3f5, 0xf0c050, 0x8fb8f0, 0xf08fbd, 0x98cc78)[k])
    A(c, q, "P", 960, 1090, 2.2, "eyvah", golge=False, look=(0, -.7), dans=False, **J("P", "kalk", 0)); isikli(c, 0xc0c8f8, [("r", 960, 600, 900, 0xffffff)])


def ca4(c, q):
    """still awake: dev gozler"""
    hiz_zemin(c, q.f * .3, KOY, KOY2); b = 1 + .1 * abs(math.sin(q.b * math.pi))
    A(c, q, "P", 960, 1330, 4.2, "sok", golge=False, look=(0, 0), big=1.2 * b, pup=.5); isikli(c, 0xb4bcf4, [("r", 960, 620, 900, 0xffffff)])


V("cant", 1, "P", [(don, 12, [(b, "pat", .5) for b in (4, 6, 8, 10)]), (ca2, 8, [(0, "perde", .4), (4, "perde", .4)]), (ca3, 8, [(b, "puf", .3) for b in range(4)]), (ca4, 8, [(0, "sasir", .4), (4, "sasir", .4)])])


def dusun(c, q, ic):
    """alt: Pip yatakta; ust: hayal balonu"""
    c.save(); cam(c, 960, 700, 1.0); m_oda(c, q.g, askı=0); yatakta(c, q, "P", "merak", x=520, look=(.4, -.9), s=1.2); yatakta(c, q, "M", "uyku" if q.b < 20 else "merak", x=1500, face=-1, look=(.5, -.6), s=1.15); isikli(c, ORT, [AYL]); c.restore()
    for x, y, r in ((560, 560, 20), (620, 500, 32)): c.drawCircle(x, y, r + 7, fill(C(0x43276e))); c.drawCircle(x, y, r, fill(C(0xffffff)))
    L = [(480 + 960 * k / 6, 250 + 170 * math.sin(k * 1.1) * .3 + (-1) ** k * 40, 170) for k in range(7)] + [(960, 260, 260)]
    for x, y, r in L: c.drawCircle(x, y, r + 8, fill(C(0x43276e)))
    m = skia.Path()
    for x, y, r in L: m = skia.Op(m, ov(x, y, r, r), skia.PathOp.kUnion_PathOp)
    c.save(); c.clipPath(m, skia.ClipOp.kIntersect, True); c.drawRect(R_(0, 0, W, 700), grad(0, 520, 0xbfeaff, 0xf2fcff)); c.drawPath(ov(960, 560, 900, 170), fill(C(0x9be07a)))
    ic(); c.restore()


def cit(c, x, y, k=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    for yy in (-84, -42): c.drawRect(R_(-80, yy, 80, yy + 18), fill(C(0xd9a86a)))
    for xx in (-54, 0, 54): part(c, path(("M", xx - 15, 0), ("L", xx - 15, -104), ("L", xx, -124), ("L", xx + 15, -104), ("L", xx + 15, 0)), C(0xffdca0), C(0xe0b070), C(0x7a4a22), 5, (5, 0))
    c.restore()


def koyunlar(c, q, tak=False):
    cit(c, 960, 480, 1.0, 14 * math.sin(q.f * .5) * tak)
    if tak:
        A(c, q, "M", 960, 440, .8, "eyvah", golge=False, rot=16 * math.sin(q.f * .5), dans=False, fn=(-20, -16), ff=(30, -10), hf=(40, -40)); return
    for k in range(-1, 4):
        u = q.b / 2 - k * 1.0; x = 520 + 440 * u
        if 200 < x < 1700:
            h = 190 * max(0, math.sin(cl((x - 780) / 360) * math.pi))
            A(c, q, "M", x, 480, .72, "gul", golge=False, h=h, dans=False, **dict(T.run(q.f / 9, 30, 26, 20)), look=(.8, 0))


def cb1(c, q): dusun(c, q, lambda: koyunlar(c, q))
def cb2(c, q):
    """One, one, one!"""
    def ic():
        koyunlar(c, q)
    dusun(c, q, ic); b = q.b - 8
    for k, a in enumerate((0, 1, 2, 4, 5, 6)):
        if a <= b < a + .95: word(c, "1", (440, 960, 1480)[k % 3], 300, 300 * back(cl((b - a) * 4)), 0xffd83d, 0x43276e, (-8, 0, 8)[k % 3], 34)


def cb3(c, q):
    """There is only Momo: gercek Momo uyanir, Pip onu sayar"""
    c.save(); cam(c, 950, 640, 1.4); m_oda(c, q.g); yatakta(c, q, "P", "merak", look=(.9, 0), **J("P", "goster", q.f)); yatakta(c, q, "M", "merak", face=-1, look=(.8, 0)); isikli(c, ORT, [AYL, ("r", 950, 740, 620, 0xd8dcff)]); c.restore()


def cb4(c, q): dusun(c, q, lambda: koyunlar(c, q, True))


V("cant", 2, "P", [(cb1, 12, [(b, "hop", .4) for b in (5, 7, 9, 11)]), (cb2, 8, [(b, "tek", .7) for b in (0, 1, 2, 4, 5, 6)]), (cb3, 8, [(4, "sasir", .3)]), (cb4, 8, [(0, "gicir", .5), (4, "gicir", .5)])])


def cc1(c, q):
    """Blip'e egilirler"""
    c.save(); cam(c, 560, 640, 1.55); m_oda(c, q.g); yatakta(c, q, "B", "uyku", bas="takke", dans=False); yatak_arka(c, YX["P"], 930); A(c, q, "P", 640, 800, 1.15, "merak", face=-1, look=(.8, .2), golge=False); A(c, q, "M", 860, 880, 1.15, "merak", face=-1, look=(.8, .1), golge=False); yatak_on(c, YX["P"], 930, "P"); horul(c, YX["B"] + 14, 712, q.g, 1.2); isikli(c, ORT, [AYL, ("r", 560, 700, 520, 0xd8dcff)]); c.restore()


def cc2(c, q):
    hiz_zemin(c, 0, KOY, KOY2); A(c, q, "B", 960, 1130, 3.7, "uyku", golge=False, bas="takke", op=.5 * max(0, math.sin(q.g % 60 / 60 * math.pi)), dans=False); horul(c, 990, 830, q.g, 3.4, False)
    for k in range(3):
        v = (q.g / 70 + k / 3) % 1; word(c, "Z", 1330 + 330 * v, 560 - 420 * v, 260 * min(1, 6 * v) * min(1, 5 * (1 - v)), 0xffffff, 0x43276e, 12, 34)
    isikli(c, 0xb4bcf4, [("r", 960, 620, 900, 0xffffff)])


def duvar(c, q, k, z=1.1, cx=1000, P_="merak", M_="merak", yk_=0):
    """boynuzlu golge duvarda; k: belirme"""
    c.save(); cam(c, cx, 590, z); m_oda(c, q.g); komodin(c, 1420, 900, 1, 99, 0)
    golge_kat(c, .66 * k); mont(c, 1180, 900, 1.62, q.g); c.restore()
    yatakta(c, q, "B", "uyku", bas="takke", dans=False); yatakta(c, q, "P", P_, look=(.7, -.8), dy=yk_); yatakta(c, q, "M", M_, look=(.2, -.9), dy=yk_)
    isikli(c, ORT, [AYL, ("r", 1180, 420, 640 * k, 0xd8dcff)]); c.restore()


def cc3(c, q): duvar(c, q, ease(cl((q.b - 17) / 4)), 1.1)
def cc4(c, q):
    duvar(c, q, 1, lerp(1.1, 1.35, ease(cl((q.b - 24) / 5))), lerp(1000, 1030, ease(cl((q.b - 24) / 5))), "korku", "korku", 30 + 4 * math.sin(q.f * 2.3))


V("cant", 3, "P", [(cc1, 12, [(2, "horul", .4)]), (cc2, 8, [(0, "horul", .8), (4, "horul", .8)]), (cc3, 8, [(1, "koku", .5)]), (cc4, 8, [(0, "ohh", .5), (4, "titre", .4)])])
