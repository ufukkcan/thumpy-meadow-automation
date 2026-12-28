"""3. Who's There? + 4. BOOM! BOOM!"""
from u1 import *
MAVI = 0xd8dcff


def FM(c, q, x, y, s, e, a, on=1, face=1, hn=(40, -30), w="M", yari=15, boy=1700, **kw):
    """fenerli oyuncu; doner: isik haritasi parcasi (huzme)"""
    A(c, q, w, x, y, s, e, face=face, hn=hn, **kw)
    if w == "M": hx, hy_ = 14 + hn[0], -106 + hn[1]
    elif w == "T": hx, hy_ = 14 + hn[0], -176 + hn[1]
    else:
        r = math.radians(100 + hn[1]); hx, hy_ = -22 + 66 * math.cos(r), -96 + 66 * math.sin(r)
    hx, hy_ = x + face * s * hx, y - kw.get("h", 0) + s * hy_; k = .95 * s if w != "P" else .72 * s
    fener(c, hx, hy_, a, k, on)
    r = math.radians(a)
    return ("k", hx + 40 * k * math.cos(r), hy_ + 40 * k * math.sin(r), a, boy * on, yari, ILIK)


def huzmeli(c, ort, L, al=.13):
    isikli(c, ort, L)
    for l in L:
        if l[0] == "k" and l[4] > 1: isin(c, *l[1:6], al)


# =============================================== 3. WHO'S THERE?
def w1(c, q): duvar(c, q, 1, lerp(1.35, 1.5, q.f / q.n), 1020, "korku", "merak", 26 + 4 * math.sin(q.f * 2.3))


ARA = ((760, 0), (1010, 1), (1260, 2))


def havuc(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x7a3f1a)
    for a in (-24, 0, 24): c.save(); c.rotate(a, 0, -60); part(c, ov(0, -96, 13, 40), C(0x7ddf6a), C(0x4fae4a), C(0x2f6b3a), 5, (3, 3)); c.restore()
    part(c, path(("M", -36, -60), ("Q", 0, -84, 36, -60), ("Q", 26, 30, 0, 90), ("Q", -26, 30, -36, -60)), C(0xff9d3c), C(0xe87a24), ln, 6, (8, 4)); c.restore()


def ordek(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); ln = C(0x6a5a9c)
    part(c, ov(0, 0, 62, 48), C(0xffd83d), C(0xf0b01e), ln, 6, (8, 8)); part(c, ov(40, -52, 36, 34), C(0xffd83d), C(0xf0b01e), ln, 6, (6, 6)); c.drawCircle(52, -60, 6, fill(ln)); part(c, ov(80, -46, 20, 11), C(0xff8a2a), C(0xe0641a), ln, 5); c.restore()


def w2(c, q):
    """Momo komodinde fener arar: havuc, ordek, corap havada ucar"""
    f = q.f
    c.save(); cam(c, 1240, 640, 1.45); m_oda(c, q.g); yatakta(c, q, "P", "korku", look=(.9, 0), dy=20)
    yatakta(c, q, "M", "merak", look=(.8, .3), hf=(60 + 14 * math.sin(f * .9), 10), hn=(40, 0)); komodin(c, 1420, 900, 1, 99, 0)
    for k, a in enumerate((40, 58, 76)):
        u = (f - a) / 34
        if 0 <= u <= 1:
            x, y, r = 1380 - 560 * u + 60 * k, 720 - 460 * math.sin(math.pi * (u * .86 + .06)) + 160 * u, f * (13 + 4 * k)
            if k == 0: havuc(c, x, y, .9, r)
            elif k == 1: ordek(c, x, y, .9, r)
            else: corap(c, x, y + 60, .6, 0, r)
    isikli(c, ORT, [AYL, ("r", 1260, 700, 560, MAVI)]); c.restore()


def w3(c, q):
    """fener yanar: Momo'nun yuzu alttan aydinlik; Pip ondan korkar"""
    f = q.f; on = f >= 14
    if f < 14:
        c.drawRect(R_(0, 0, W, H), fill(C(0x0d1033))); gozler(c, 960, 480, 2.6, (.1, .2), 0); return
    j = f >= 62; hiz_zemin(c, 0, 0x2a2f86, 0x31378f)
    c.save(); cam(c, 960, 560, 1 + .05 * back(seg(f, 14, 20)))
    A(c, q, "M", 1180 if j else 940, 1330, 2.5, "gul" if j else ("kurnaz" if f < 40 else "merak"), golge=False, look=(-.8, .3) if j else (0, 0), face=1 if not j else -1, hrot=0)
    mx = 1180 if j else 1040
    if not j: fener(c, 1050, 1010, -90, 2.0, 1); isikli(c, 0x565cb8, [("k", 1050, 960, -92, 1000, 26, 0xfff0a8)])
    else:
        A(c, q, "P", 470, 900, 2.0, "sok", golge=False, h=140 * math.sin(seg(f, 62, 84) * math.pi), look=(.8, -.3), wind=1, **J("P", "kalk", f)); fener(c, 1010, 1000, 200, 1.9, 1); isikli(c, 0x8088d8, [("k", 980, 990, 200, 1300, 30, 0xfff0a8), ("r", 1150, 500, 600, 0xfff0d0)])
    c.restore()


S(w1, 86, [(12, 11)], [(8, "titre", .4)], m="sinsi")
S(w2, 118, [(6, 12)], [(38, "gir", .4), (44, "vup", .4), (62, "vup", .4), (80, "vup", .4), (72, "pop", .4), (100, "plop", .5)])
S(w3, 104, [], [(13, "tik", 1.0), (15, "sasir", .4), (62, "firla", .6), (70, "boing", .5), (84, "kikir", .7)])


def golgeli_mont(c, x, y, s, f, k):
    """k=1: kapkara siluet, parlak dugmeler; k=0: gercek mont"""
    if k:
        golge_kat(c, .97, 0x14163f); mont(c, x, y, s, f); c.restore()
        for yy in (-480 + 110, -480 + 180, -480 + 250): c.drawCircle(x + 6 * s, y + yy * s, 9 * s, fill(C(0xffe88a), .9))
    else: mont(c, x, y, s, f)


def po1(c, q):
    """fenerle duvara dogru"""
    x = lerp(980, 640, cl((q.b + 4) / 12))
    c.save(); cam(c, lerp(760, 620, cl((q.b + 4) / 12)), 620, 1.3); m_oda(c, q.g, askı=0); yatakta(c, q, "B", "uyku", bas="takke", dans=False); horul(c, YX["B"] + 14, 712, q.g)
    golgeli_mont(c, 90, 960, 1.35, q.g, 1)
    A(c, q, "P", x + 190, 1010, 1.15, "korku", face=-1, look=(.8, -.2), **tip(q.b, "P")); l = FM(c, q, x, 1000, 1.15, "merak", 196 + 5 * math.sin(q.b), 1, -1, look=(.8, -.2), **{k: v for k, v in tip(q.b + .5, "M").items() if k != "hn"}, boy=420, yari=17)
    huzmeli(c, ORT, [AYL, ("r", x + 60, 800, 330, MAVI), l]); c.restore()


def po2(c, q):
    """alttan bakis: dev ve tuylu"""
    hiz_zemin(c, 0, 0x343a96, 0x3d43a4); b = 1 + .03 * math.sin(q.b * math.pi)
    c.save(); c.translate(1180, 1190); c.scale(b, 1 / b); golgeli_mont(c, 0, 0, 2.15, q.g, 1); c.restore()
    A(c, q, "P", 330, 1010, 1.5, "korku", look=(.8, -.9)); A(c, q, "M", 620, 1000, 1.3, "sok", look=(.8, -.9), hf=(-30, -30))
    isikli(c, 0xaab2f2, [("r", 480, 820, 520, 0xffffff)])


def tiptoe(c, q, a, b, sira=("M", "P"), yon=1, siluet=False):
    """parmak ucunda gecis: tip / toe yazilari vurusta"""
    u = (q.b % 8) / 8; hiz_zemin(c, 0, a, b); c.drawRect(R_(-10, 920, W + 10, H + 10), fill(C(_hx(a, .72))))
    k = int(q.b % 8); t = q.b % 1
    if siluet: golge_kat(c, .98, 0x14163f)
    for i, w in enumerate(sira):
        x = 960 + yon * (lerp(-520, 420, u) - i * 330)
        A(c, q, w, x, 930, 1.75 if w == "M" else 1.8, "korku" if i else "merak", face=yon, look=(.8, 0), sq=.05 * math.cos(q.b * P2), **{**tip(q.b + i * .5, w), "hn": (30, -40) if w == "M" else (0, 60), "hf": (30, -40) if w == "M" else (0, 30)})
    if siluet: c.restore()
    if k in (0, 2, 4, 6) or t < .9:
        word(c, "tip" if k % 2 == 0 else "toe", 960 - yon * 560 + (k % 4) * yon * 370, 230 + 60 * (k % 2), 150 * back(cl(t * 4)), 0xffffff, 0x43276e, (-8, 6)[k % 2], 30)


def _hx(a, k): return sum(int(((a >> s) & 255) * k) << s for s in (16, 8, 0))
def po3(c, q): tiptoe(c, q, 0x4a52c0, 0x5a63d0, yon=-1)


def patpop(c, q, x=1450, y=230):
    u = q.b - 24
    if u < 3: word(c, "POP!", x, y, 270 * back(cl(u * 4)), 0xffd83d, 0x43276e, 8, 34)


def po4(c, q):
    """POP: mont!"""
    u = q.b - 24
    c.save(); cam(c, 560, 620, 1.3 + .1 * math.exp(-u * 3)); m_oda(c, q.g, askı=0); yatakta(c, q, "B", "uyku", bas="takke", dans=False); golgeli_mont(c, 150, 960, 1.35, q.g, 0)
    e = "sok" if u < 2 else "gul"
    l = FM(c, q, 640, 1000, 1.15, e, 192, 1, -1, look=(.8, -.2), yari=26, boy=1100); A(c, q, "P", 900, 1010, 1.15, e, face=-1, look=(.8, -.2), h=70 * abs(math.sin(u * math.pi)) * (u > 2), **J("P", "kalk" if u > 2 else "bel", q.f))
    huzmeli(c, 0xb0b8f4, [AYL, ("r", 760, 800, 460, 0xffffff), l]); c.restore(); patpop(c, q, 1430, 230)


TIPX = [(b, "parmak", .8) for b in range(8)]
V("pop", 1, "PM", [(po1, 12, []), (po2, 8, [(1, "koku", .5)]), (po3, 8, TIPX), (po4, 8, [(0, "patlat", 1.0), (0, "tik", .9), (4, "kikir", .6)])])


def w4(c, q):
    """Ha! I was not scared!"""
    f = q.f; hiz_zemin(c, f, 0x5a63d0, 0x6b74dc)
    A(c, q, "P", 960, 1150, 3.2, "kararli" if q.ses("P") < .04 else "cosku", golge=False, wind=.7, look=(.3 if f < 66 else -.8, -.1), **J("P", "bel", f))


def mont_yuru(c, q, x, y, s, face=1, g=0, kafa=0.0):
    """icinde Pip olan yuruyen mont"""
    r = T.run(g / 12, 26, 26, 20)
    for fx, fy, col in ((*r["ff"], T.BKS), (*r["fn"], T.BK)):
        for a in (-4, 13, 30): c.drawLine(x + face * (fx * s), y + fy * s - 6, x + face * (fx + 36 - a * .3) * s, y + (fy - 9 + a * .55) * s, pen(T.PL, 17));
        for a in (-4, 13, 30): c.drawLine(x + face * (fx * s), y + fy * s - 6, x + face * (fx + 36 - a * .3) * s, y + (fy - 9 + a * .55) * s, pen(col, 9))
    if kafa: A(c, q, "P", x, y - 330 * s + 70 * (1 - kafa), 1.05 * s / .8, "cosku", face=face, golge=False, look=(.5, .1))
    c.save(); c.translate(x, y - 372 * s); c.rotate(5 * math.sin(g * .5), 0, 340 * s); mont_govde(c, 0, 0, s, g, .5 + .4 * math.sin(g * .3)); c.restore()


def w5(c, q):
    """mont Pip'in ustune duser"""
    f = q.f; u = seg(f, 22, 34)
    c.save(); cam(c, 460, 640, 1.45, 0, sars_(f, (34,), 10), f); m_oda(c, q.g, askı=0); yatakta(c, q, "B", "uyku", bas="takke")
    c.save(); c.translate(130, 900); mont(c, 0, 0, 1.0, q.g, dus=1); c.restore()
    if u < 1: A(c, q, "P", 330, 1010, 1.15, "gul" if f < 18 else "merak", face=-1, look=(.7, -.6 if f < 22 else -1), h=zipla(f, 10, 24) if f < 18 else 0)
    if u < 1:
        c.save(); c.translate(lerp(130, 330, ease(u)), lerp(420, 640, u * u)); c.rotate(18 * math.sin(min(f, 30) * .6) if f > 10 else 0); mont_govde(c, 0, 0, 1, q.g, u); c.restore()
    else:
        sq = wob(f, 34, .12, 9, 8); c.save(); c.translate(330, 1010); c.scale(1 + sq, 1 - sq); mont_yuru(c, q, 0, 0, .95, 1, 0); c.restore(); dust(c, 330, 1000, f - 34, 1.6, 2)
    isikli(c, 0xb0b8f4, [AYL, ("r", 300, 740, 560, 0xffffff)]); c.restore()


def w6(c, q):
    """yuruyen mont Momo'yu kovalar gibi"""
    f = q.f; x = lerp(300, 1010, seg(f, 0, 100)); j = f >= 46; mx = 1300 + (200 * out(seg(f, 50, 66)))
    c.save(); cam(c, lerp(820, 1100, k_(f, 20, 80)), 630, 1.3); m_oda(c, q.g, askı=0); c.save(); mont(c, 130, 900, 1.0, q.g, dus=1); c.restore()
    for w in "BPM": yatakta(c, q, w, "uyku" if w == "B" else None, **({"bas": "takke"} if w == "B" else {}))
    A(c, q, "M", mx, 1000, 1.2, "mutlu" if not j else "korku", face=1 if not j else -1, look=(.6, -.2), h=110 * math.sin(seg(f, 46, 62) * math.pi), **(J("M", "kalk", f) if j else {}))
    mont_yuru(c, q, x, 1015, 1.0, 1, f)
    if j: soru(c, mx + 20, 480, 1.0 * back(seg(f, 60, 68)), 6, "!") if "!" in F._Y else None
    isikli(c, 0xb0b8f4, [AYL, ("r", 960, 760, 760, 0xffffff)]); c.restore()


def w7(c, q):
    """Pip'in kafasi montun yakasindan cikar"""
    f = q.f; k = back(seg(f, 10, 20)); hiz_zemin(c, f, 0x6a5ac8, 0x7868d6)
    c.save(); c.translate(700, 1090); mont_yuru(c, q, 0, 0, 1.75, 1, 0, max(.01, k)); c.restore()
    A(c, q, "M", 1420, 1080, 2.0, "korku" if f < 22 else "gul", face=-1, look=(.7, -.2), h=zipla(f, 10, 30) * (f > 24))


S(w4, 78, [(6, 13)], [(66, "sasir", .3)], m="hafif")
S(w5, 62, [], [(10, "gicir", .5), (22, "vup", .6), (34, "puf", .8)])
S(w6, 104, [], [(a, "pat", .6) for a in range(4, 100, 12)] + [(46, "firla", .5), (50, "boing", .4)], m="kovala")
S(w7, 72, [], [(12, "plop", .9), (26, "kikir", .9)], m="hafif")


# yatagin alti
def altbak(c, q, k, goz=1.0, acik=0.0):
    """yatagin altindan yakin gorunum; k: karanlik"""
    c.drawRect(R_(-10, -10, W + 10, H + 10), grad(0, 1080, 0xbfd4ff, 0xe6dcff)); c.drawRect(R_(-10, 800, W + 10, H + 10), grad(800, 1080, 0xe8b890, 0xc99468))
    c.drawRect(R_(120, 300, 1800, 905), fill(C(_hx2(0x10122f, 0x6a62a8, acik))))
    if acik: c.drawRect(R_(120, 800, 1800, 905), fill(C(0xb98a78, 255 * acik)))
    for x in (150, 1770): c.drawLine(x, 300, x, 930, pen(C(0x6a4228), 74)); c.drawLine(x, 300, x, 930, pen(C(0xb97a3c), 52))


def _hx2(a, b, k): return sum(int(lerp((a >> s) & 255, (b >> s) & 255, k)) << s for s in (16, 8, 0))


def ortu(c, f):
    """sarkan battaniye"""
    q = path(("M", -40, -40), ("L", W + 40, -40), ("L", W + 40, 380), ("Q", 1700, 470, 1440, 400), ("Q", 1200, 470, 960, 400), ("Q", 700, 470, 480, 400), ("Q", 220, 470, -40, 380))
    part(c, q, C(0xffd83d), C(0xf0b01e), C(0x5a3f7a), 9, (0, 18))
    for i in range(9):
        for j in range(2): takla_yildiz(c, 80 + i * 230 + 115 * j, 110 + 150 * j, 38, 0xffffff, .75)


def parlak(c, x, y, s, k=1.0):
    for dx in (-52, 52):
        c.drawCircle(x + dx * s, y, 30 * s * k, fill(C(0xffe88a))); c.drawCircle(x + dx * s + 9 * s, y - 10 * s, 10 * s * k, fill(C(0xffffff)))


def pu1(c, q):
    """yataktan bas asagi bakarlar; altta iki cift isilti"""
    u = q.b + 4; altbak(c, q, 1); k = ease(cl(u - 5)); kp = 0 if (q.g % 50) < 4 else 1
    for x, a in ((1180, 0), (1430, 1)): parlak(c, x, 740, .8, k * kp)
    d = 420 * (1 - ease(cl(u / 3)))
    A(c, q, "P", 420, 250 - d, 1.5, "merak" if u < 5 else "korku", rot=0, golge=False, dans=False, look=(.7, -.5)) if 0 else None
    for w, x, y, s in (("P", 430, 370, 1.7), ("M", 800, 230, 1.55)):
        c.save(); c.translate(x, y - d + 8 * math.sin(q.b * math.pi)); c.rotate(180); A(c, q, w, 0, 0, s, "merak" if u < 5 else "korku", golge=False, dans=False, face=-1, look=(.8, -.4), cape=False) if w == "P" else A(c, q, w, 0, 0, s, "merak" if u < 5 else "sok", golge=False, dans=False, face=-1, look=(.8, -.4)); c.restore()
    ortu(c, q.f); isikli(c, 0x9aa2ec, [("r", 600, 560, 560, 0xe8ecff), ("r", 1300, 740, 330 * k, 0xc8ccff)])


def pu2(c, q):
    """It has shiny eyes now: gozler buyur, parlar"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x0d0f2c, 0x1b1e52)); z = 1.5 + .12 * q.b % 8 * 0 + .5 * cl((q.b - 8) / 8)
    kp = 0 if 3.6 < q.b % 8 < 3.95 else 1
    for x, a in ((560, 0), (1360, 1)):
        for r, al in ((330, .10), (220, .14)): c.drawCircle(x, 560, r * z / 1.5, fill(C(0xffe88a), al))
        parlak(c, x, 560, 1.25 * z, kp)
        isik(c, x, 560, q.f + a * 9, 6, 260)


def pu3(c, q): tiptoe(c, q, 0x7a5ac8, 0x8a6ad6, ("P", "M"), 1)


def pu4(c, q):
    """POP: tavsan terlikler"""
    u = q.b - 24; altbak(c, q, 0, 1, 1); ortu(c, q.f)
    for k, x in ((0, 850), (1, 1260)): terlik(c, x, 880 - 60 * abs(math.sin(u * math.pi)) * (u > 2) + 0, 2.3, q.g + 9 * k, 1, 1 if k == 0 else -1)
    l = FM(c, q, 330, 1070, 1.5, "sok" if u < 2 else "cosku", -14, 1, 1, look=(.9, -.1), yari=30, boy=1500)
    A(c, q, "P", 1660, 1070, 1.6, "sok" if u < 2 else "gul", face=-1, look=(.9, 0))
    huzmeli(c, 0xb8c0f6, [l, ("r", 1060, 760, 760, 0xffffff)], .10); patpop(c, q, 1060, 220)


def w8(c, q):
    """Oh! Those are my slippers! + terlikleri giyer"""
    f = q.f; g = f >= 70; hiz_zemin(c, f, 0xff9ec4, 0xffb3d1)
    A(c, q, "M", 960, 1010, 2.0, "cosku" if f < 60 else "gul", look=(0, .8 if f < 12 else 0), h=zipla(f, 14, 90) * g, **J("M", "bel" if f < 8 else "kalk" if g else "tut", f))
    if g:
        h = zipla(f, 14, 90)
        for x in (900, 1030): terlik(c, x, 1030 - h, 1.0, f, 1)
        for k in range(6): kalp(c, 300 + 260 * k, 300 + 80 * math.sin(f * .2 + k), 1.0 + .3 * math.sin(f * .3 + k), 0xffffff, .8)
    else:
        for x in (700, 1230): terlik(c, x, 1030, 1.5, f, 1, 1 if x < 900 else -1)


def pusu(c, q):
    """iki parlak goz: yatagin altindan fisiltili giris"""
    f = q.f; c.save(); cam(c, 800, lerp(620, 760, k_(f, 0, 50)), lerp(1.2, 1.9, k_(f, 0, 60))); m_oda(c, q.g)
    for w in "BPM": yatakta(c, q, w, "uyku" if w == "B" else None, **({"bas": "takke"} if w == "B" else {}))
    A(c, q, "P", 560, 1040, 1.1, "gul" if f < 34 else "merak", look=(.6, .5) if f > 34 else (.5, 0)); A(c, q, "M", 1040, 1035, 1.05, "gul" if f < 34 else "merak", face=-1, look=(.6, .6) if f > 34 else (.5, 0))
    c.drawPath(ov(760, 912, 120, 17), fill(C(0x10122f))); parlak(c, 760, 911, .32 * back(seg(f, 32, 40))) if f > 32 and (f % 40) > 3 else None
    isikli(c, ORT, [AYL, ("r", 800, 860, 420, MAVI)]); c.restore()


S(pusu, 74, [], [(32, "sasir", .5), (34, "can", .3)], m="sinsi")
V("pop", 2, "PM", [(pu1, 12, [(1, "vup", .4)]), (pu2, 8, [(0, "ding", .4), (4, "ding", .4)]), (pu3, 8, TIPX), (pu4, 8, [(0, "patlat", 1.0), (0, "tik", .9), (4, "kikir", .5)])])
S(w8, 128, [(8, 14)], [(72, "pop", .6), (76, "boing", .4), (90, "boing", .4), (104, "boing", .4), (92, "kikir", .5)], m="hafif")


def w9(c, q):
    """Blip'in yatagi bos: yorgan cukuru, takke yerinde"""
    f = q.f
    c.save(); cam(c, 520, 650, lerp(1.3, 1.6, k_(f, 0, 60))); m_oda(c, q.g); yatakta(c, q, "B", None)
    c.save(); c.translate(390, 800); part(c, path(("M", -58, 0), ("Q", 0, -36, 58, 0), ("Q", 40, -68, -30, -90), ("Q", -90, -94, -116, -44), ("Q", -80, -64, -58, 0)), C(0xff7f9f), C(0xe05a80), GL, 5, (6, 6)); c.restore()
    l = FM(c, q, 930, 1000, 1.15, "merak", 194, 1, -1, look=(.9, 0), yari=20, boy=900); A(c, q, "P", 690, 1010, 1.15, "sok" if f > 6 else "duz", face=-1, look=(.9, -.3), **J("P", "goster"))
    huzmeli(c, ORT, [AYL, ("r", 760, 820, 420, MAVI), l]); c.restore()


def w10(c, q):
    """mutfaktan ses: tin tin blup"""
    f = q.f; hiz_zemin(c, 0, KOY, KOY2); d = f > 14
    A(c, q, "P", 620, 1190, 2.4, "merak" if d else "duz", golge=False, look=(.9, -.4) if d else (0, 0), lean=8 * d); A(c, q, "M", 1130, 1230, 2.2, "merak" if d else "duz", golge=False, look=(.9, -.4) if d else (0, 0), ear=30 * d + 8 * math.sin(f * .8))
    for k, a in enumerate((16, 30, 44, 62)):
        if a <= f < a + 26: word(c, "clank", (1580, 1700, 1560, 1690)[k], (260, 420, 560, 330)[k], 130 * back(seg(f, a, a + 5)), 0xffffff, 0x43276e, (-8, 7, -5, 9)[k], 26)
    isikli(c, 0xb4bcf4, [("r", 900, 640, 860, 0xffffff)])


S(w9, 70, [(8, 15)], [(4, "sasir", .4), (30, "cir", .5)], m="-")
S(w10, 84, [], [(16, "tin", .6), (30, "tin", .7), (44, "tin", .7), (62, "plop", .7)], m="sinsi")


def bliptas(c, q, x, y, s=1.0, f=0, golge_=False):
    """uyurgezer Blip: suzgec, kasik, bos tencere (taburede)"""
    a = f * .2
    c.save(); c.translate(x, y); c.scale(s, s)
    A(c, q, "B", 0, 0, 1.25, "uyku", bas="suzgec", dans=False, golge=False, hf=(40 + 26 * math.cos(a), -46 + 8 * math.sin(a)), hn=(56, -30))
    c.restore()


def masali(c, q, x=1040, y=900):
    """tabure ustunde Blip + masada tencere"""
    masa(c, x - 60, x + 560, 760)
    part(c, rr(x - 330, y - 150, x - 110, y - 120, 12), C(0xd99a5a), C(0xb97a3c), C(0x6a4228), 6)
    for d in (-300, -140): c.drawLine(x - 0 + d, y - 120, x + d, y + 40, pen(C(0x6a4228), 26)); c.drawLine(x + d, y - 120, x + d, y + 40, pen(C(0xb97a3c), 14))
    tencere(c, x + 90, 752, 1.25, q.g); bliptas(c, q, x - 190, y - 150, 1.15, q.g)


def ph1(c, q):
    """karanlik salon, fenerle"""
    x = lerp(300, 1150, cl((q.b + 4) / 12))
    c.save(); cam(c, x + 200, 620, 1.25); m_salon(c, q.g, True)
    A(c, q, "P", x - 170, 1010, 1.15, "korku", look=(.8, 0), **tip(q.b, "P")); l = FM(c, q, x, 1000, 1.15, "merak", 4 + 9 * math.sin(q.b * .8), 1, 1, look=(.8, 0), **{k: v for k, v in tip(q.b + .5, "M").items() if k != "hn"})
    huzmeli(c, ORT, [("r", 1420, 330, 460, 0xc8ceff), ("r", x, 800, 320, MAVI), l]); c.restore()


def ph2(c, q):
    """duvarda dev golge: suzgecli kafa, kasik, tencere"""
    c.save(); cam(c, 900, 560, 1.0); m_mutfak(c, q.g, gece=True); b = 1 + .03 * math.sin(q.b * P2)
    golge_kat(c, .72); c.save(); c.translate(1010, 800); c.scale(2.6 * b, 2.6 / b); bliptas(c, q, 0, 0, 1.0, q.g); c.restore(); tencere(c, 1330, 800, 2.4, q.g); c.restore()
    A(c, q, "P", 260, 1010, 1.25, "korku", look=(.8, -.8)); A(c, q, "M", 520, 1000, 1.2, "sok", look=(.8, -.8), hf=(-20, -30))
    isikli(c, ORT, [("r", 1050, 460, 800, 0xf0ecff)]); c.restore()
    for a, x, y, r in ((8, 560, 210, -8), (10, 1560, 180, 8), (12, 620, 300, -5)):
        if a <= q.b < a + 1.8: word(c, "clank", x, y, 150 * back(cl((q.b - a) * 4)), 0xffffff, 0x43276e, r, 28)
    if q.b >= 14:
        for k in range(5): z = cl((q.b - 14) / 2); c.drawCircle(1330 + 50 * math.sin(k * 2), 520 - 260 * z - 40 * k, 16 + 5 * k, pen(C(0xffffff), 6))


def ph3(c, q):
    """ayin onunde siluetler"""
    c.drawRect(R_(0, 0, W, H), grad(0, H, 0x2c2f86, 0x8a6fd0)); yildiz(c, q.g, 60, 700); ay(c, 960, 480, 330); u = (q.b - 16) / 8
    golge_kat(c, .98, 0x14163f); c.drawRect(R_(-10, 900, W + 10, H + 10), fill(C(0)))
    for i, w in enumerate("MP"): A(c, q, w, lerp(640, 1520, u) - i * 430, 905, 1.35, "merak", golge=False, sq=.05 * math.cos(q.b * P2), **{**tip(q.b + i * .5, w), "hn": (30, -40) if w == "M" else (0, 60)})
    c.restore(); k = int(q.b % 8); t = q.b % 1; word(c, "tip" if k % 2 == 0 else "toe", 300 + 1320 * (k % 2), 240 + 90 * (k // 2 % 2), 150 * back(cl(t * 4)), 0xffffff, 0x43276e, (-8, 6)[k % 2], 30)


def ph4(c, q):
    u = q.b - 24
    c.save(); cam(c, 1010, 620, 1.25 + .1 * math.exp(-u * 3)); m_mutfak(c, q.g, gece=True); masali(c, q); horul(c, 862, 640, q.g, 1.2)
    l = FM(c, q, 420, 1010, 1.2, "sok" if u < 2 else "gul", -12, 1, 1, look=(.8, -.2), yari=26, boy=1400); A(c, q, "P", 1600, 1010, 1.25, "sok" if u < 2 else "gul", face=-1, look=(.8, -.3), h=60 * abs(math.sin(u * math.pi)) * (u > 2))
    huzmeli(c, 0xb0b8f4, [l, ("r", 960, 700, 700, 0xffffff)], .10); c.restore(); patpop(c, q, 420, 210)


V("pop", 3, "PM", [(ph1, 12, []), (ph2, 8, [(0, "tin", .6), (2, "tin", .6), (4, "tin", .6), (6, "kopuk", .7)]), (ph3, 8, TIPX), (ph4, 8, [(0, "patlat", 1.0), (0, "tik", .9), (2, "horul", .7)])])


def w11(c, q):
    f = q.f
    c.save(); cam(c, 850, 660, 1.5); m_mutfak(c, q.g, gece=True); masali(c, q); horul(c, 862, 640, q.g, 1.1); A(c, q, "M", 560, 1010, 1.25, "sakin", look=(.8, -.4), hf=(12, -66)); A(c, q, "P", 330, 1015, 1.2, "merak", look=(.9, -.3)); isikli(c, 0xb0b8f4, [("r", 760, 720, 700, 0xffffff)]); c.restore()


def balonlu(c, q, x, y, r, f):
    c.drawCircle(x, y, r, fill(C(0xd8f4ff), .4)); c.drawCircle(x, y, r, pen(C(0x6fb0d8), 8)); c.drawPath(ov(x - r * .45, y - r * .45, r * .2, r * .13, -40), fill(C(0xffffff), .95)); c.drawPath(ov(x + r * .5, y + r * .5, r * .09, r * .06, -40), fill(C(0xffffff), .8))


def w12(c, q):
    """horul balonu devlesir, Blip'i havaya kaldirir"""
    f = q.f; r = 30 + 150 * ease(seg(f, 0, 44)); up = 300 * ease(seg(f, 40, 90)); sx = 60 * math.sin(f * .05) * seg(f, 50, 80)
    c.save(); cam(c, 900, lerp(640, 500, k_(f, 40, 90)), 1.2); m_mutfak(c, q.g, gece=True); masa(c, 980, 1600, 760); tencere(c, 1130, 752, 1.25, 0, False)
    x, y = 850 + sx, 760 - up
    A(c, q, "B", x, y, 1.4, "uyku", bas="suzgec", dans=False, golge=False, rot=8 * math.sin(f * .1), hn=(-10, 10), hf=(20, 10 + 10 * math.sin(f * .2)), uzun=seg(f, 44, 60)); balonlu(c, q, x + 40 + r * .7, y - 118 - r * .5, r, f)
    if f < 46: part(c, rr(740, 760, 960, 790, 12), C(0xd99a5a), C(0xb97a3c), C(0x6a4228), 6); [c.drawLine(k, 790, k, 940, pen(C(0x6a4228), 26)) or c.drawLine(k, 790, k, 940, pen(C(0xb97a3c), 14)) for k in (770, 930)]
    else: part(c, rr(740, 760, 960, 790, 12), C(0xd99a5a), C(0xb97a3c), C(0x6a4228), 6); [c.drawLine(k, 790, k, 940, pen(C(0x6a4228), 26)) or c.drawLine(k, 790, k, 940, pen(C(0xb97a3c), 14)) for k in (770, 930)]
    A(c, q, "P", 420, 1010, 1.25, "merak" if f < 40 else "cosku", look=(.8, -.4 - .5 * seg(f, 40, 70)), **(J("P", "goster") if f > 50 else {})); A(c, q, "M", 1500, 1010, 1.2, "merak" if f < 40 else "gul", face=-1, look=(.8, -.4 - .5 * seg(f, 40, 70)))
    isikli(c, 0xb0b8f4, [("r", 900, 600, 860, 0xffffff)]); c.restore()


def w13(c, q):
    """No monsters!"""
    f = q.f; g = f > 88
    c.save(); cam(c, 900, 640, 1.35); m_mutfak(c, q.g, gece=True)
    A(c, q, "P", 720, 1000, 1.45, "gul" if g else "mutlu", look=(.6, -.2), h=zipla(f, 10, 40) * g, **J("P", "kalk" if g else "bel", f)); A(c, q, "M", 1090, 990, 1.35, "gul" if g else "sakin", face=-1, look=(.6, 0), h=zipla(f + 5, 12, 36) * g, **J("M", "kalk" if g else "bel", f))
    y = 470 + 20 * math.sin(f * .1); A(c, q, "B", 1480, y, 1.0, "uyku", bas="suzgec", dans=False, golge=False, uzun=1); balonlu(c, q, 1560, y - 170, 120, f)
    isikli(c, 0xb8c0f6, [("r", 920, 700, 860, 0xffffff)]); c.restore()


S(w11, 88, [(10, 16)], [(2, "horul", .6), (70, "horul", .5)], m="ruya")
S(w12, 122, [], [(2, "yuksel", .5), (44, "dus2", .4), (52, "ohh", .3), (90, "horul", .5)])
S(w13, 124, [(8, 17), (56, 18)], [(86, "kikir", .9), (104, "kikir", .8)], m="hafif")


# =============================================== 4. BOOM! BOOM!
def b1(c, q):
    """masadaki bardak: acilis anina donduk"""
    f = q.f; L = (30, 66)
    c.save(); cam(c, 900, 640, lerp(1.9, 2.4, k_(f, 0, 90)), 0, sars_(f, L, 8), f); m_mutfak(c, q.g, gece=True, sars=.6 * (yas_(f, L) < 14)); masa(c); bardak(c, 900, 750, 1.15, yas_(f, L)); isikli(c, ORT, [("r", 900, 620, 340, 0xf4f6ff)]); c.restore()
    if 66 <= f: word(c, "BOOM!", 470, 300, 210 * back(seg(f, 66, 72)), 0xffffff, 0x1a1c4e, -8, 34)


def b2(c, q):
    """balon patlar; Blip duser ama uyanmaz"""
    f = q.f; L = (8, 48); p = f >= 48; y = 560 if not p else min(1000, 560 + 2.6 * (f - 48) ** 2)
    c.save(); cam(c, 940, 620, 1.25, 0, sars_(f, L, 14), f); m_mutfak(c, q.g, gece=True, sars=1.0 * (yas_(f, L) < 16))
    A(c, q, "B", 960, y, 1.35, "uyku", bas="suzgec", dans=False, golge=y > 990, uzun=0 if y > 990 else 1, sq=wob(f, 61, .18, 8, 7))
    if not p: balonlu(c, q, 1080, y - 210, 150, f)
    elif f < 58: burst(c, 1080, 350, 120 * back(seg(f, 48, 54)), 220 * back(seg(f, 48, 54)), 9, 0xffffff); word(c, "POP!", 1080, 340, 130, 0xffd83d, 0x43276e, 6, 26)
    if f > 66: horul(c, 980, 890, q.g)
    A(c, q, "P", 520, 1010, 1.3, "sok" if f > 8 else "gul", look=(.8, -.2), h=80 * math.sin(seg(f, 8, 20) * math.pi)); A(c, q, "M", 1420, 1000, 1.25, "sok" if f > 8 else "gul", face=-1, look=(.8, -.2), h=80 * math.sin(seg(f, 8, 20) * math.pi))
    isikli(c, ORT, [("r", 960, 700, 760, 0xe8ecff)]); c.restore()


def b3(c, q): yk(c, q, "P", "korku", (KOY, KOY2), 3.2, 930, 1170, [0xb4bcf4, [("r", 960, 620, 900, 0xffffff)]], look=(.1, -.1))
def b3b(c, q): yk(c, q, "M", "korku", (0x4a3f9c, 0x554aae), 2.9, 900, 1390, [0xb4bcf4, [("r", 960, 620, 900, 0xffffff)]], look=(.1, -.1), hf=(-10, -40))


def b4(c, q):
    """Blip'i tasiyarak kosu"""
    f = q.f; x = lerp(100, 1900, ease(seg(f, 22, q.n)) ** 1.0) if f > 22 else 100 + 0 * f; L = (52, 84)
    c.save(); cam(c, x + 260, 620, 1.2, 0, sars_(f, L, 12), f); m_salon(c, q.g, True); hb = 12 * abs(math.sin(f * .6))
    A(c, q, "M", x + 420, 1000, 1.2, "eyvah" if f > 22 else "sok", **{**(pkosu(q.g) if f > 22 else {}), "hn": (20, -110), "hf": (20, -120)}); A(c, q, "P", x + 130, 1010, 1.3, "eyvah" if f > 22 else "bagir", **{**(pkosu(q.g) if f > 22 else {"look": (.8, 0)}), "hn": (0, 150)})
    A(c, q, "B", x + 270, 690 - hb, 1.15, "uyku", bas="suzgec", dans=False, golge=False, rot=-4 + 5 * math.sin(f * .6)); horul(c, x + 290, 590 - hb, q.g)
    isikli(c, ORT, [("r", 1420, 330, 460, 0xc8ceff), ("r", x + 300, 780, 620, 0xe8ecff)]); c.restore()
    if f > 26: speed(c, f, 10, .35)


def b5(c, q):
    """her BOOM'da yatak ziplar, havada kosar gibi kalirlar"""
    f = q.f; L = (10, 40, 70); h = sum(120 * math.sin(seg(f, a, a + 22) * math.pi) for a in L)
    c.save(); cam(c, 960, 620, 1.25, 0, sars_(f, L, 14), f); m_oda(c, q.g, alt=.4 + .3 * seg(f, 40, 90)); y = 930 - h * .7; x = YX["M"]
    yatakta(c, q, "B", "uyku", h=h * .7, bas="suzgec"); yatak_arka(c, YX["P"], y); yatak_on(c, YX["P"], y, "P"); yatak_arka(c, x, y); g = q.g
    yk_kes(c, y); A(c, q, "M", x - 62, 900 - h * 1.25, 1.1, "korku", golge=False, look=(.8, .1), dans=False, **(dict(T.run(g / 6, 30, 26, 20)) if h > 40 else {}), **J("M", "kalk", f)); A(c, q, "P", x + 62, 838 - h * 1.5, 1.12, "korku", golge=False, look=(.8, .1), dans=False, **(dict(T.run(g / 5, 30, 26, 20)) if h > 40 else {}), **J("P", "kalk", f)); c.restore(); yatak_on(c, x, y, "M", 1, .1, f)
    horul(c, YX["B"] + 14, 712 - h * .7, q.g); isikli(c, ORT, [AYL, ("r", 1730, 880, 420, ILIK)]); c.restore()


def b6(c, q):
    f = q.f; L = (8, 40)
    c.save(); cam(c, 1690, 700, lerp(1.6, 1.8, k_(f, 0, 70)), 0, sars_(f, L, 12), f); m_oda(c, q.g, alt=1); d = -190 + 95 * (seg(f, 6, 10) + seg(f, 38, 42))
    for k, a in ((-52, 8), (52, 40)): c.drawPath(ov(1730 + d + k, 853 - 0, 44, 12), fill(C(0x2a1c3e)))
    tokmak(c, 0); isikli(c, ORT, [("r", 1730, 880, 440, ILIK)]); c.restore()


def devgolge(c, q, x, y, s, al=.7):
    """iki kafali, dort kollu: Thumpy + yastik + ayicik"""
    golge_kat(c, al); g = q.g
    c.save(); c.translate(x, y); c.scale(s, s)
    A(c, q, "T", 0, 0, 1.0, "duz", golge=False, dans=False, face=-1, hn=(70, -30), hf=(60, -80)); T.ayicik(c, -200, -318 + 6 * math.sin(g * .13), 2.5, -8); yastik(c, 40, -150, 1.5, 80); c.restore(); c.restore()


def b7(c, q):
    """golge duvarda buyur"""
    f = q.f; k = ease(seg(f, 0, 70)); L = (20, 64)
    c.save(); cam(c, 960, 540, 1.0, 0, sars_(f, L, 12), f); m_oda(c, q.g, alt=1); devgolge(c, q, lerp(1500, 1130, k), 900, lerp(.9, 1.75, k)); yatakta(c, q, "B", "uyku", bas="suzgec"); yatak_arka(c, YX["P"], 930); yatak_on(c, YX["P"], 930, "P")
    x = YX["M"]; yatak_arka(c, x, 930); v = 3 * math.sin(f * 2.4); yk_kes(c, 930); A(c, q, "M", x - 62 + v, 925, 1.1, "korku", golge=False, look=(0, -.9)); A(c, q, "P", x + 62 - v, 865, 1.12, "korku", golge=False, look=(0, -.9)); c.restore(); yatak_on(c, x, 930, "M", 1, .1, f)
    isikli(c, ORT, [AYL, ("r", 1200, 420, 900, 0xf4ecff), ("r", 1730, 860, 400, ILIK)]); c.restore()


def b8(c, q):
    """I am scared. / Me too. Hold my hand."""
    f = q.f; t = ease(seg(f, 118, 136)); hiz_zemin(c, 0, KOY, KOY2)
    c.save(); c.translate(960, 0); c.scale(2.5, 2.5); yatak_arka(c, 0, 420, 1.5); v = 1.2 * math.sin(f * 2.4) * (1 - t)
    A(c, q, "M", -130, 402, 1.15, "korku" if f < 74 else {**E["sakin"], "browh": 10, "brow": -10}, golge=False, look=(.8, 0), hf=(lerp(10, 58, t), lerp(10, -34, t))); A(c, q, "P", 142 + v, 268, 1.2, "uzgun" if f < 92 else "merak", golge=False, face=-1, look=(.8, -.2), hf=(0, lerp(-10, 14, t)))
    if t > .8: kalp(c, 6, 230 - 14 * seg(f, 136, 160), .34 * back(seg(f, 134, 144)), 0xff7fa8)
    yatak_on(c, 0, 442, "M", 1.5); c.restore(); isikli(c, 0xa8b0f0, [("r", 960, 520, 860, 0xf4f0ff)])


def b9(c, q):
    """kol doner, kapi acilir: siluet"""
    f = q.f; k = ease(seg(f, 34, 64))
    def ic(): golge_kat(c, .95, 0x2a1c3e); A(c, q, "T", 1735, 880, 1.02, "duz", face=-1, golge=False, dans=False); T.ayicik(c, 1652, 620, 1.3, -8); c.restore()
    c.save(); cam(c, 1690, 610, lerp(1.7, 1.45, k_(f, 34, 70)) + .16 * seg(f, 0, 34) * (1 - k_(f, 34, 70)), 0, 2.2 * (f < 34), f); m_oda(c, q.g, kapi=k, kapida=ic)
    if k < .05: tokmak(c, 36 * ease(seg(f, 6, 26)) + 5 * math.sin(f * 1.7) * (f > 4))
    isikli(c, ORT, [("r", 1730, 640, 300 + 700 * k, ILIK)]); c.restore()


def b10(c, q, w):
    f = q.f; b = {"P": (0xffb52e, 0xffc75a), "M": (0xff8fbf, 0xffa6cc), "T": (0x6fd09a, 0x86dcab)}[w]
    hiz_zemin(c, f * 6, *b); v = 9 * math.sin(f * 2.7); s, y = {"P": (3.4, 1180), "M": (2.9, 1390), "T": (2.4, 1330)}[w]
    A(c, q, w, 960 - (90 if w == "T" else 0) + v, y, s * (1 + .08 * back(seg(f, 0, 6))), {**E["sok"], "op": 1}, golge=False, **J(w, "kalk", f * 2), wind=1); speed(c, f, 6, .3)


def kilim(c, x, y, s=1.0, f=0, tit=0.0, goz=0.0, look=(0, 0)):
    """minik kilimin altinda Thumpy: ayaklar ve kuyruk disarida"""
    v = 4 * tit * math.sin(f * 2.5); c.save(); c.translate(x + v, y); c.scale(s, s)
    for k in (0, 1): c.save(); c.translate(250 + 40 * k, -44 - 6 * k); c.rotate(-70 + 10 * k + 6 * tit * math.sin(f * .8 + k)); c.scale(1.35, 1.35); T.bigfoot(c, 0, 0, 0, T.TB if k else T.TS, T.TS); c.restore()
    part(c, path(("M", -220, 0), ("C", -330, 0, -420, -60, -430, -170), ("C", -390, -110, -330, -120, -210, -130)), T.TB, T.TS, T.TL, 8, (4, 12))
    q = path(("M", -300, 0), ("C", -290, -150, -200, -290, 0, -300), ("C", 200, -290, 290, -150, 300, 0), ("Q", 0, 30, -300, 0))
    part(c, q, C(0xb79cf5), C(0x9278dc), C(0x43276e), 8, (14, 12)); c.save(); c.clipPath(q, skia.ClipOp.kIntersect, True)
    for r, col in ((250, 0xd9caff), (150, 0xff9ec4), (70, 0xfff0a8)): c.drawPath(ov(0, -130, r * 1.05, r * .8), pen(C(col), 26))
    c.restore()
    for k in range(-7, 8): c.drawLine(k * 42, 4 + 12 * (1 - (k / 7) ** 2), k * 42, 30 + 12 * (1 - (k / 7) ** 2), pen(C(0x43276e), 12)); c.drawLine(k * 42, 4 + 12 * (1 - (k / 7) ** 2), k * 42, 28 + 12 * (1 - (k / 7) ** 2), pen(C(0xfff0d8), 6))
    if goz:
        c.drawPath(ov(-60, -40, 130, 56 * goz), fill(C(0x1c1440))); kp = .98 if f % 47 < 4 else 0
        p = {**T.D, "look": look, "lid": kp, "big": 1.1, "pup": .7}
        for dx, r in ((-104, 30), (-26, 27)):
            if kp: c.drawLine(dx - r, -40, dx + r, -40, pen(C(0x9fe8b8), 6))
            else: T.eye(c, dx, -44, r, (r + 5) * goz, p, C(0x1c1440), T.TL, 1, 5)
    c.restore()


def b11(c, q):
    """dev Thumpy minicik kilimin altina dalar"""
    f = q.f; u = seg(f, 14, 32); g = f >= 32
    c.save(); cam(c, 1120, 660, 1.2, 0, sars_(f, (32,), 16), f); m_oda(c, q.g, kapi=1, lamba=1)
    for w in "BPM": yatakta(c, q, w, "uyku" if w == "B" else None, **({"bas": "suzgec"} if w == "B" else {}))
    if not g: A(c, q, "T", lerp(1560, 1120, ease(u)), 1010 - 220 * math.sin(u * math.pi), 1.3, "eyvah", face=-1, golge=u == 0, rot=-60 * u, dans=False, **J("T", "kalk", f)); part(c, ov(1120, 1016, 210, 24), C(0xff9ec4), C(0xe0689c), C(0x43276e), 6)
    else: kilim(c, 1120, 1030, 1.0 + .06 * wob(f, 32, 1, 9, 8), f, 1); dust(c, 1120, 1030, f - 32, 2.4, 3, 12)
    A(c, q, "P", 700, 1010, 1.2, "sok" if f < 50 else "merak", look=(.8, .1)); A(c, q, "M", 480, 1000, 1.15, "sok" if f < 50 else "merak", look=(.8, .1))
    isikli(c, 0xb8c0f6, [AYL, ("r", 1650, 640, 900, ILIK)]); c.restore()


def odak(c, q, z=1.35, cx=1000, cy=700):
    cam(c, cx, cy, z); m_oda(c, q.g, kapi=1, lamba=1)
    for w in "BPM": yatakta(c, q, w, "uyku" if w == "B" else None, **({"bas": "suzgec"} if w == "B" else {}))


def olight(c): isikli(c, 0xc4caf8, [AYL, ("r", 1650, 640, 1000, ILIK)])


def b12(c, q):
    """Thumpy? It was you!"""
    f = q.f; c.save(); odak(c, q, 1.4, 950, 720); kilim(c, 1130, 1030, 1.0, f, .4, ease(seg(f, 50, 62)), (-.6, -.2)); A(c, q, "P", 680, 1015, 1.35, "merak" if f < 6 else "cosku", look=(.8, .1), **J("P", "goster")); A(c, q, "M", 430, 1000, 1.2, "merak", look=(.8, .1)); olight(c); c.restore()


def b13(c, q):
    """Is the monster gone? / What monster? / The monster at my house!"""
    f = q.f; c.save(); odak(c, q, lerp(1.4, 1.6, k_(f, 0, 100)), 950, 730); kilim(c, 1130, 1030, 1.0, f, .5, 1, (-.7, -.3)); A(c, q, "P", 680, 1015, 1.3, "merak", look=(.8, .1)); A(c, q, "M", 430, 1000, 1.2, "merak", look=(.8, .1)); olight(c); c.restore()


def b14(c, q):
    """animsama: evinde camda tikirti, kanatli golge"""
    f = q.f; L = (14, 26, 38); kac = f >= 60
    c.save(); cam(c, 900, 560, 1.1); m_thev(c, q.g, 1, golge=lambda: (golge_kat(c, .55 * seg(f, 6, 30)), A(c, q, "D", 960, 700, 3.4, "duz", golge=False, dans=False, uc=1), c.restore()))
    dev_yatak_arka(c, 480, 1000)
    if not kac: A(c, q, "T", 480, 975 - 0, 1.35, "korku" if f > 14 else "duz", golge=False, look=(.8, -.4), ayicik=0)
    dev_yatak_on(c, 480, 1000, 0, f)
    if kac: x = 480 - 1500 * seg(f, 60, 82) ** 1.3; A(c, q, "T", x, 1000, 1.3, "sok", face=-1, ayicik=1.2, **{**kosu(q.g)}); dust(c, 480, 1000, f - 60, 2.4, 1, 12)
    isikli(c, 0x9aa0ea, [("r", 960, 380, 620, 0xfff4d8)])
    c.restore(); c.drawRect(R_(0, 0, W, H), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(960, 540), 1150, [C(0xffffff, 0), C(0xffffff, 0), C(0xffffff, 255)], [0, .72, 1])))
    for a in L:
        if a <= f < a + 11: word(c, "tap", 1420 + 60 * (a == 26), 260 + 90 * L.index(a), 130 * back(seg(f, a, a + 4)), 0xffffff, 0x43276e, 6, 26)


def b15(c, q):
    """BEGENI: kilimin altindan basparmak buyur"""
    f = q.f; k = seg(f, 14, 40); z = ease(seg(f, 62, 86))
    hiz_zemin(c, f * (1 + z), 0xffc93c, 0xffd96a); kilim(c, 700, 1030, 1.5, f, .5, 1, (.5, -.3))
    if k > 0: basparmak(c, lerp(1230, 1010, z), lerp(1250 - 330 * back(k), 620, z), lerp(1.0, 2.35, z), 3 * math.sin(f * 1.3) * (1 - z) - 6 + 5 * math.sin(f * .25) * z)
    if z > .8: confetti(c, f - 74, 60)


def b16(c, q):
    """I'm big. But I am scared too."""
    f = q.f; c.save(); cam(c, 1040, 720, lerp(1.5, 1.7, q.f / q.n)); m_oda(c, q.g, kapi=1, lamba=1); part(c, ov(1130, 1018, 300, 34), C(0xb79cf5), C(0x9278dc), C(0x43276e), 6)
    A(c, q, "T", 1110, 1010, 1.3, "uzgun", face=-1, look=(.3, .8), ayicik=1.1, hn=(70, -20), hf=(56, -40), tail=-.6, dans=False); A(c, q, "P", 780, 1015, 1.25, "duz", look=(.8, -.5)); A(c, q, "M", 620, 1000, 1.15, "duz", look=(.8, -.5)); olight(c); c.restore()


def b17(c, q):
    """Me too. And I'm Super Pip!"""
    f = q.f; hiz_zemin(c, 0, 0x8a7ae0, 0x9888ea); A(c, q, "T", 1370, 1180, 1.95, blend(E["uzgun"], E["mutlu"], k_(f, 40, 66)), face=-1, golge=False, look=(.5, .5), dans=False, ayicik=1); A(c, q, "P", 640, 1020, 2.3, "sakin" if f < 30 else "cosku", golge=False, look=(.8, -.5), wind=.4, **J("P", "goster" if f < 40 else "kalk", f)); isikli(c, 0xe0e0fc, [("r", 960, 600, 900, 0xffffff)])


def b18(c, q):
    """Then let's go together! — eller ust uste"""
    f = q.f; g = f > 42; hiz_zemin(c, f, 0x59b8f0, 0x74c6f6)
    for w, x, s, fc in (("T", 480, 1.7, 1), ("P", 960, 2.0, 1), ("M", 1430, 1.75, -1)): A(c, q, w, x, 1060, s, "cosku" if g else "mutlu", face=fc, look=(.5, -.2), h=zipla(f, 12, 80) * g, **({"ayicik": 1} if w == "T" else {}), **J(w, "kalk" if g else "tut", f))


S(b1, 90, [], [(30, "guum", 1.1), (66, "guum", 1.5)], m="-")
S(b2, 84, [], [(8, "guum", 1.7), (10, "tin", .6), (14, "tin", .5), (48, "guum", 1.8), (49, "patlat", .8), (61, "plop", .7), (68, "horul", .6)], m="gergin")
S(b3, 42, [(8, 19)])
S(b3b, 46, [(6, 20)])
S(b4, 100, [(2, 21)], [(24, "firla", .5), (52, "guum", 1.7), (84, "guum", 1.7)], m="kovala")
S(b5, 98, [], [(10, "guum", 1.8), (12, "boing", .5), (40, "guum", 1.8), (42, "boing", .5), (70, "guum", 1.9), (72, "boing", .5)])
S(b6, 66, [], [(8, "guum", 1.6), (40, "guum", 1.7)], m="gergin")
S(b7, 92, [], [(20, "guum", 1.5), (64, "guum", 1.6), (30, "koku", .5)])
S(b8, 172, [(8, 22), (72, 23)], [(136, "can", .4)], m="uzgun")
S(b9, 74, [], [(6, "gicir", 1.0), (34, "kapi", 1.0)], m="-")
S(lambda c, q: b10(c, q, "P"), 26, [(2, 24)], [(0, "tik", .8), (1, "firla", .5)], m="kovala")
S(lambda c, q: b10(c, q, "M"), 26, [(2, 24)], [(1, "firla", .5)])
S(lambda c, q: b10(c, q, "T"), 28, [(2, 24)], [(1, "firla", .5)])
S(b11, 76, [], [(14, "vuhu", .5), (32, "carp", 1.0), (34, "boing", .5)])
S(b12, 74, [(8, 25)], [(52, "sasir", .3)], m="hafif")
S(b13, 128, [(8, 26), (48, 27), (80, 28)])
S(b14, 88, [], [(14, "tikcam", .8), (26, "tikcam", .8), (38, "tikcam", .8), (60, "firla", .7), (64, "guum", .8), (74, "guum", .7)], m="sinsi")
S(b15, 124, [(6, 29)], [(18, "pop", .7), (62, "yuksel", .4), (84, "tada", .9)], m="coskulu")
S(b16, 98, [(12, 30)], m="uzgun")
S(b17, 86, [(10, 31)])
S(b18, 74, [(6, 32)], [(42, "tada", .8), (44, "hop", .4), (56, "hop", .4)], m="hafif")
