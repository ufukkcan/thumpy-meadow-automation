"""4. Pip'in planlari + 5. Go away!"""
from y1 import *
from zaman import S


def parmak(c, x, y, s): pass


# =============================================== PIP'IN PLANLARI
def p1(c, q):
    """I have a plan!"""
    f = q.f; hiz_zemin(c, f, 0xffd86a, 0xffe38f); A(c, q, "P", 960, 1120, 3.6, "kararli" if f < 8 else "cosku", golge=False, wind=.8, look=(.2, -.2), hf=(0, 70 + 8 * math.sin(f * .5)), sq=wob(f, 6, -.1, 9, 8)); k = back(seg(f, 10, 20)); x, y = 1500, 330
    if k > 0: c.drawPath(ov(x, y, 150 * k, 150 * k), fill(C(0xffffff, 120))); part(c, ov(x, y - 14, 74 * k, 78 * k), C(0xfff08a), C(0xffd23f), C(0x8a5a12), 9, (10, 10)); part(c, rr(x - 34 * k, y + 60 * k, x + 34 * k, y + 116 * k, 12), C(0xc7cede), C(0x9aa4b8), C(0x8a5a12), 7); [c.drawLine(x + 190 * k * math.cos(a), y - 14 + 190 * k * math.sin(a), x + 236 * k * math.cos(a), y - 14 + 236 * k * math.sin(a), pen(C(0xffffff), 16)) for a in [-2.8 + .56 * j for j in range(9)]]


def oda(c, q, T_=True, M_=True, B_=True, e="merak", look=(.7, -.5), z=1.0, cx=960, cy=560, sars=0):
    mutfak(c, q, z, cx, cy, sars)
    if M_: A(c, q, "M", 1610, KG - 6, 1.12, e, face=-1, look=look, kabar=.2)
    if T_: tut(c, q, "T", 330, KG, 1.12, e, 2.0, look=look)
    if B_: simit(c, q, 1330, KG + 24, .8, -1)


def p2(c, q):
    """dev yaprakla yelpazeler; bulut keyif yapar"""
    f = q.f; v = math.sin(f * .62); c.save(); oda(c, q, z=1.1, cx=900, cy=600); x = 620 - 60 * seg(f, 10, q.n)
    A(c, q, "P", x, KG, 1.35, "kararli" if f < 50 else "eyvah", hn=(0, 60 + 18 * v), hf=(0, 40), lean=8 * v, wind=.5 + .5 * abs(v)); yelpaze(c, x + 50, KG - 110, 1.05, 34 + 30 * v)
    [c.drawPath(path(("M", x + 330 + 150 * ((f * .06 + k * .3) % 1), 470 + 70 * k), ("Q", x + 420 + 150 * ((f * .06 + k * .3) % 1), 450 + 70 * k, x + 480 + 150 * ((f * .06 + k * .3) % 1), 480 + 70 * k), close=False), pen(C(0xffffff, 220), 11)) for k in range(4)]
    drizzle(c, 1130, 420, 1.2, "huzur", q.g, hrot=5 * v, kay=.08 * v, sq=.03 * v); c.restore()


def p3(c, q):
    """bulut yerinde, Pip geriye ucar -> yastiklar"""
    f = q.f; u = f / 26; PF = 26; c.save(); cam(c, 960, 560, 1.0, 0, sars_(f, (PF,), 14), f); m_salon(c, q.g)
    Y = ((250, 930, 1.5, -8, 0xffe08a, 0xf0c050), (430, 950, 1.6, 10, 0xffb3d6, 0xf08fbd), (340, 840, 1.45, 4, 0xb9d8ff, 0x8fb8f0), (560, 900, 1.3, -14, 0xffffff, 0xdfe3f5)); pat = wob(f, PF, 60, 14, 10)
    if f < PF: x, y = lerp(1700, 390, u), 520 + 300 * u * u - 160 * math.sin(u * 3.14); A(c, q, "P", x, y, 1.6, "sok", rot=-30 - 300 * u, golge=False, wind=1, hn=(0, 130), hf=(0, 60)); yelpaze(c, lerp(1900, 900, u), 500 + 260 * u, .8, -500 * u); speed(c, f, 9, .5)
    for i, (x, y, z, r, a, b) in enumerate(Y): yastik(c, x + (x - 400) * abs(pat) / 100, y - abs(pat) * (1 + i * .3), z, r + pat * .3, a, b)
    if f >= PF: A(c, q, "P", 400, 905, 1.3, "uyku", rot=180, golge=False, hn=(0, 30), dans=False, y=0) if False else None; [c.drawLine(390 + k * 46, 800 + 8 * math.sin(f * .7 + k * 2), 384 + k * 58, 726 + 10 * math.sin(f * .7 + k * 2), pen(T.PL, 24)) or c.drawLine(390 + k * 46, 800 + 8 * math.sin(f * .7 + k * 2), 384 + k * 58, 726 + 10 * math.sin(f * .7 + k * 2), pen(T.BK, 12)) or [c.drawLine(384 + k * 58, 726 + 10 * math.sin(f * .7 + k * 2), 384 + k * 58 + d, 690 + 10 * math.sin(f * .7 + k * 2), pen(T.PL, 21)) or c.drawLine(384 + k * 58, 726 + 10 * math.sin(f * .7 + k * 2), 384 + k * 58 + d, 690 + 10 * math.sin(f * .7 + k * 2), pen(T.BK, 10)) for d in (-26, 2, 30)] for k in (0, 1)]
    if f >= PF: tuyler(c, f - PF + 40, 30); word(c, "POOF!", 1000, 330, 210 * back(seg(f, PF, PF + 7)), 0xffffff, 0x5a4a78, -6, 34)
    c.restore()


def p4(c, q):
    """hepsi birden ufler"""
    f = q.f; o = .35 + .25 * math.sin(f * .5); c.save(); mutfak(c, q, 1.05, 960, 580, 2)
    tut(c, q, "T", 380, KG, 1.15, dict(smile=-.2, op=.35, big=1.05, brow=10, browh=4), 2.0, look=(.9, -.5), sq=.05 * math.sin(f * .3)); A(c, q, "M", 720, KG, 1.1, dict(smile=-.2, op=.4, brow=8), look=(.9, -.6), lean=6); A(c, q, "P", 1000, KG + 14, 1.3, dict(smile=0, op=.5, brow=12), look=(.9, -.7), lean=-6, wind=.3); A(c, q, "B", 560, KG + 34, 1.0, dict(smile=0, op=.4, big=1.1), look=(.8, -.5))
    for k in range(9): u = (f * .05 + k / 9) % 1; a = 60 * math.sin(k * 2.2); c.drawPath(path(("M", lerp(560, 1240, u), lerp(700, 430, u) + a), ("Q", lerp(620, 1300, u), lerp(660, 400, u) + a, lerp(690, 1360, u), lerp(690, 420, u) + a), close=False), pen(C(0xffffff, 230 * math.sin(u * 3.14)), 12))
    drizzle(c, 1440, 380, 1.25, "sevinc" if f > 24 else "merak", q.g, hrot=8 * math.sin(f * .9), look=(-.5, .4), kay=.1 + .05 * math.sin(f * .7)); 
    if f > 26: kahkaha(c, 1440, 560, f, .9)
    c.restore()


def p5(c, q):
    """bulut derin nefes alir, geri ufler: herkes duvara yapisir"""
    f = q.f; BL = 26; n = back(seg(f, 4, 22)); g = cl((f - BL) / 4) * (1 - cl((f - 62) / 8)); c.save(); mutfak(c, q, 1.05, 960, 580, 8 * g)
    x0 = lerp(0, 1, out(cl((f - BL) / 10)))
    for w, a, b, y, z in (("M", 720, 250, 860, 1.0), ("P", 1000, 480, 700, 1.25), ("B", 560, 300, 520, 1.0), ("T", 380, 200, KG, 1.1)):
        d = cl((f - 66 - (y < 800) * 4) / 10); yy = lerp(lerp(KG, y, x0), KG, d * d); A(c, q, w, lerp(a, b, x0), yy, z, "sok" if f > BL else "merak", look=(.8, -.4), rot=-14 * g, golge=yy > KG - 30, wind=1.2 * g, ear=60 * g, hn=(0, 0), **{})
    saksi(c, 700, KG, 1.1, 2, q.g)
    if g > 0: [c.drawLine(1200 - 1200 * ((f * .09 + k * .21) % 1), 250 + 62 * k, 1200 - 1200 * ((f * .09 + k * .21) % 1) - 260, 260 + 66 * k, pen(C(0xffffff, 210 * g), 13)) for k in range(11)]
    drizzle(c, 1440, 380, 1.25, "gayret" if f < BL else dict(smile=-.2, op=.4, big=1.1, agizo=1, yanak=1) if f < 66 else "sok" if f < 74 else "mutlu", q.g, sis=.45 * n * (1 - x0) + .02, face=-1, look=(.6, .4), kay=.12 * g, dolu=0); c.restore()


def p6(c, q):
    """yastiklarin icinden: I have a new plan!"""
    f = q.f; k = back(seg(f, 6, 16)); c.save(); cam(c, 640, 640, 1.5); m_salon(c, q.g); yastik(c, 420, 960, 1.9, -8, 0xffe08a, 0xf0c050); yastik(c, 900, 960, 1.9, 9, 0xb9d8ff, 0x8fb8f0); A(c, q, "P", 660, 1010 - 90 * k + 90, 2.2, "cosku", golge=False, look=(.2, -.1), hf=(0, 60), hrot=5 * math.sin(f * .3)); yastik(c, 650, 1030, 2.2, 2, 0xffb3d6, 0xf08fbd); c.restore(); tuyler(c, f + 60, 16)


def p7(c, q):
    """plan 2: Momo sunger. siser, siser"""
    f = q.f; k = 4.1 * ease(seg(f, 16, q.n - 14)); c.save(); mutfak(c, q, 1.0, 960, 560, 0); x = 960; sc = 1.1
    dx = 300 * cl(k / 3); A(c, q, "T", 300 - dx * .55, KG, 1.1, "saskin" if k > 1.5 else "merak", look=(.8, 0), lean=-6 * cl(k - 2)); A(c, q, "P", 580 - dx * .95, KG + 8, 1.25, "cosku" if k < 2 else "eyvah", look=(.8, -.2), hf=(0, 40)); yk = KG - 0; c.drawPath(ov(x, KG + 10, 200 + 90 * k, 24 + 8 * k), fill(C(0x9adcff), .6)); A(c, q, "M", x, KG - max(0, (92 * (1 + .5 * k) - 128) * sc), sc, "merak" if k < 1 else "saskin" if k < 3 else "eyvah", kabar=k, look=(.3, -.6), dans=False, sq=.03 * math.sin(f * .5)); 
    A(c, q, "B", lerp(1420, 1610, cl(k / 3)), KG + 10, 1.1, "cosku", face=-1, h=zipla(f, 18, 60), look=(.6, -.3)); by = 175; BY(c, q, x + 50, by, max(300, KG - 334 * sc + 14 - max(0, (92 * (1 + .5 * k) - 128) * sc)), 1.05, "gayret" if k < 3.4 else "sevinc", 1.5 if f > 12 else 0, 100, look=(0, .8), dolu=1 - .8 * f / q.n); c.restore()


def bahce(c, q, z=1.0, cx=960, cy=560, sars=0, cm=2400, **kw): cam(c, cx, cy, z, 0, sars, q.f); cayir(c, cm, q.g, yol=False, **kw)


def p8(c, q):
    """disaridan: Momo kapiya sikismis. I don't like this plan."""
    f = q.f; t = 5 * math.sin(f * .5); c.save(); cam(c, 960, 610, 1.2); ev_on(c, q); ev_kapi(c, 1); c.save(); c.clipPath(rr(782, 326, 1138, 960, 44), skia.ClipOp.kIntersect, True); T.puff(c, [(960 + 170 * math.cos(a), 640 + 250 * math.sin(a), 130) for a in [j * .7 for j in range(9)]] + [(960, 640, 250)], T.MW, T.MS, T.ML, 7, 3, f); c.restore()
    A(c, q, "M", 900 + t, 985, 1.5, "bezgin", golge=False, look=(0, 0), kabar=1.75, dans=False, hf=(70, -20 + 14 * math.sin(f * .6)))
    A(c, q, "B", 1270, 885, 1.15, "gul", face=-1, golge=False, rot=-14, hn=(-20, -30), hf=(30, -30), dans=False, look=(.5, 0)); [dml(c, 760 + 100 * k, 840 + ((f * 8 + 60 * k) % 130), 11) for k in range(5)]; c.restore()


def p9(c, q):
    """FOSSS: dalga hepsini bahceye tasir"""
    f = q.f; x = lerp(-100, 2350, seg(f, 6, q.n) ** 1.1); c.save(); cam(c, 960, 580, 1.05, 2 * math.sin(f * .2), 5, f); cayir(c, 1200 + 8 * f, q.g, yol=False)
    p = lambda dy, a: [("M", -300, 1300), ("L", -300, 760 + dy)] + [("Q", -300 + (x + 300) * (j + .5) / 7, 740 + dy + (36 if j % 2 else -36) * math.sin(f * .4), -300 + (x + 300) * (j + 1) / 7, 760 + dy) for j in range(7)] + [("Q", x + 190, 770 + dy, x + 210, 940 + dy), ("Q", x + 130, 860 + dy, x + 90, 1300)]
    c.drawPath(path(*p(0, 0)), fill(C(0x5ab4f5)))
    for w, dx, e, z in (("B", -60, "cosku", 1.15), ("P", -300, "sok", 1.25), ("T", -620, "eyvah", 1.12), ("M", -960, "sok", 1.1)):
        A(c, q, w, x + dx, 850 + 22 * math.sin(f * .45 + dx), z, e, golge=False, lean=-8, wind=1, **J(w, "kalk", f))
        if w == "B": snorkel(c, x + dx, 850 + 22 * math.sin(f * .45 + dx), z)
        if w == "T": saksi(c, x + dx + 220, 800 + 26 * math.sin(f * .45 + 1), 1.0, 2.1, q.g, rot=12 * math.sin(f * .4))
    c.drawPath(path(*p(110, 0)), fill(C(0x7cc8ff), .92)); [c.drawCircle(-200 + (x + 380) * rnd(k, 1), 860 + 200 * rnd(k, 2), 12 + 16 * rnd(k, 3), fill(C(0xffffff), .8)) for k in range(26)]; sicra(c, x + 190, 800, f, 14, 220); drizzle(c, x - 420, 260 + 30 * math.sin(f * .3), 1.1, "sevinc", q.g, look=(.3, .7)); speed(c, f, 6, .4); c.restore()


def p10(c, q):
    """plan 3: dev semsiye + kirmizi dugme"""
    f = q.f; c.save(); bahce(c, q, lerp(1.15, 1.75, k_(f, 18, 44)), lerp(960, 860, k_(f, 18, 44)), lerp(600, 760, k_(f, 18, 44))); r = lerp(-40, 0, back(seg(f, 0, 14))); semsiye(c, 1010, KG + 130, 1.0, 0, 0, r, 0, f, 0, True, .5 + .5 * math.sin(f * .35))
    A(c, q, "T", 260, KG, 1.1, "merak", look=(.8, -.2)); A(c, q, "M", 1500, KG, 1.1, "merak", face=-1, look=(.7, -.2)); A(c, q, "P", lerp(300, 690, k_(f, 4, 22)), KG + 10, 1.4, "merak" if f < 26 else "cosku", look=(.8, -.45), wind=.2, h=0 if f < 70 else zipla(f, 10, 30), hf=(0, 40 if f > 30 else 0)); drizzle(c, 1330, 300, 1.0, "merak", q.g, look=(-.6, .7)); c.restore()


def p11(c, q):
    """Pip dugmeye ziplar: klik"""
    f = q.f; B0 = 16; bas = cl((f - B0) / 3); hiz_zemin(c, 0, 0x59c1ff, 0x7fd0ff); c.drawLine(960, -100, 960, 1200, pen(C(0x5a3f7a), 84)); c.drawLine(960, -100, 960, 1200, pen(C(0xffc93c), 56)); abone(c, 960, 700, 2.7, bas, .6 * (1 - bas)); y = lerp(-250, 560, (f / B0) ** 2) if f < B0 else 640 - 60 * math.sin(seg(f, B0, q.n) * 3) * 0
    A(c, q, "P", 960, y, 2.6, "cosku", golge=False, wind=1 if f < B0 else .1, sq=wob(f, B0, .22, 9, 8), hn=(0, 120) if f < B0 else (0, 20), hf=(0, 60), look=(0, .3)); 
    if f >= B0: word(c, "CLICK!", 1560, 330, 190 * back(seg(f, B0, B0 + 6)), 0xffffff, 0x6d0d24, 9, 32)


def p12(c, q):
    """semsiye TERS acilir: koca kase, dolar... devrilir"""
    f = q.f; AC, DV = 10, 74; ac = back(seg(f, AC, AC + 9)); su = ease(seg(f, 24, 66)); r = 0 if f < DV else 62 * ease(seg(f, DV, DV + 10)); t = 4 * math.sin(f * .9) * seg(f, 50, DV) * (f < DV); c.save(); bahce(c, q, 1.0, 960, 560, sars_(f, (AC, DV + 10), 9)); X = 900
    semsiye(c, X, KG + 130, .95, max(.02, ac) if f < AC else ac, 1 if f >= AC else 0, r + t, su if f < DV + 4 else 0, f, 1); L = (("T", 330, 1.1, 1), ("P", 610, 1.25, 1), ("M", 1330, 1.1, -1), ("B", 1560, 1.15, -1)); isl = f > DV + 10
    for w, x, z, fc in L: A(c, q, w, x, KG + (10 if w in "PB" else 0), z, ("cosku" if f < 24 else "saskin" if f < DV else "sok") if w != "B" else "cosku", face=fc, look=(.3, -.8), dans=False)
    BY(c, q, X + 10, 112, 318, .95, "sevinc", 1.6 if 22 < f < DV else 0, 110, look=(0, .8))
    if DV + 3 <= f < DV + 10:
        k = seg(f, DV + 3, DV + 10); m = union(*[ov(lerp(1180, 960, k) + (a_ - 3) * lerp(60, 210, k), lerp(360, 860, k * k) + 40 * math.sin(a_ * 1.9) + 26 * abs(a_ - 3) * (1 - k), lerp(80, 170, k), lerp(90, 130, k)) for a_ in range(7)]); c.drawPath(m, pen(C(0x2f7fd0), 13)); c.drawPath(m, fill(C(0x8fd4ff), .92)); [c.drawPath(ov(960 + (a_ - 3) * 190 * k + 90 * (1 - k), lerp(330, 800, k * k), 30, 12, -14), fill(C(0xffffff), .85)) for a_ in range(1, 6)]
    if f >= DV + 9: k = seg(f, DV + 9, DV + 27); c.drawPath(ov(960, 1010, 900 * ease(cl(k * 2)), 62), fill(C(0x9adcff), .75)); tac(c, 960, 1010, .12 + .86 * k, 760, 620, 13, .8)
    if f >= DV + 8: word(c, "SPLASH!", 960, 300, 250 * back(seg(f, DV + 8, DV + 15)), 0xffffff, 0x1f5fb0, -5, 40)
    c.restore()


def p13(c, q):
    """sessizlik... birbirlerine bakarlar... kahkaha. Blip semsiyede kurek ceker"""
    f = q.f; G = 40; g = f >= G; c.save(); bahce(c, q, 1.05, 960, 600); c.drawPath(ov(960, KG + 26, 900, 60), fill(C(0x7cc8ff), .75))
    c.save(); c.translate(1500, KG + 20 + 5 * math.sin(f * .2)); c.rotate(3 * math.sin(f * .15)); n = 6
    if f > 10: A(c, q, "B", 0, -60, 1.1, "cosku" if g else "duz", golge=False, face=-1, hf=(40, -30 + 20 * math.sin(f * .3)), hn=(-10, -20 + 20 * math.sin(f * .3))); snorkel(c, 0, -60, 1.1, -1); kasik(c, -90, -40 + 14 * math.sin(f * .3), 200 + 24 * math.sin(f * .3), .9)
    for k in range(n): a, b = -260 + 520 * k / n, -260 + 520 * (k + 1) / n; part(c, path(("M", 0, 40), ("Q", a * .95, 30, a, -90), ("Q", (a + b) / 2, -78, b, -90), ("Q", b * .95, 30, 0, 40)), C((0xff6f91, 0xffc93c, 0x59c1ff, 0x8be36b, 0xb58bff, 0xff9d3c)[k]), C((0xff6f91, 0xffc93c, 0x59c1ff, 0x8be36b, 0xb58bff, 0xff9d3c)[k], 215), C(0x5a3f7a), 7, (5, 6))
    c.restore()
    lk = lambda i: ((.9, 0), (-.9, 0), (0, 0), (.9, 0))[(int(f // 11) + i) % 4]
    for i, (w, x, z, fc) in enumerate((("T", 360, 1.15, 1), ("P", 760, 1.35, 1), ("M", 1120, 1.15, -1))):
        s_ = 5 * math.sin(f * 1.1 + i) if g else 0; A(c, q, w, x, KG + 8, z, "gul" if g else "bezgin", face=fc, look=lk(i) if not g else (.2, 0), sq=.05 * abs(math.sin(f * .55 + i)) if g else 0, hrot=s_, dans=False, **(dict(kabar=-.8) if w == "M" else {})); islak(c, x, KG + 8, z, w, f, 8)
    drizzle(c, 940, 260, 1.15, "merak" if not g else "sevinc", q.g, hrot=8 * math.sin(f * .9) if g else 0, look=(0, .7)); 
    if g: yagmur(c, 940, 340, 520, 150, f, 9, 11, 16); kahkaha(c, 760, 900, f, 1.1)
    c.restore()


def p14(c, q):
    """Are you wet too? Thumps up!"""
    f = q.f; hiz_zemin(c, f * .4, 0x8fe0a8, 0xa6ebba); k = back(seg(f, 34, 46)); A(c, q, "T", 700, 1330, 2.75, "gul", golge=False, look=(.15, 0), hn=(0, 0), lean=-3); islak(c, 700, 1330, 2.7, "T", f, 8)
    if f > 33:
        basparmak(c, lerp(2300, 1430, k), 760, 1.75, -4 + 3 * math.sin(f * .25)); u = seg(f, 60, 72)
        if 60 <= f < 72: dml(c, 1440, lerp(-40, 385, u * u), 30)
        elif f >= 72: sicra(c, 1440, 390, min(f - 72, 13), 11, 170); dml(c, 1440 + 60 * out(seg(f, 74, 96)), 392 + 130 * seg(f, 76, 100) ** 2, 24)


def p15(c, q):
    """minik semsiye: Thumpy kuru... bulut da altina girer"""
    f = q.f; c.save(); mutfak(c, q, 1.1, 960, 560); X = 700; u = ease(seg(f, 34, 62)); T_ = lerp(1500, X + 70, u); y = lerp(330, 428, u); FS = 84
    A(c, q, "P", 1400, KG + 10, 1.25, "gul" if f < 60 else "eyvah", face=-1, look=(.7, -.4), hf=(0, 50)); sx, sy = X + 236, KG - 262
    A(c, q, "T", X, KG, 1.2, "gul" if f < 62 else "saskin" if f < FS else "bezgin", look=(.2, 0) if f < 62 else (.35, -.85), hn=(90, -20), hf=(112, -40)); saksi(c, X + 370, KG + 6, 1.0, 2, q.g)
    if u > .02 and f < 62: yagmur(c, T_, y + 70, 860, 80, f, 7, 10, 26)
    if f >= 62: yagdir(c, f, X + 70, y + 50, KG - 440, .8, 0 if f < FS else 1.6, 100)
    drizzle(c, T_, y, .74, "merak" if f < 62 else "mutlu" if f < FS else "sevinc", q.g, look=(-.4, .5) if f < 62 else (0, .7), hrot=0, sq=wob(f, 62, .1, 9, 7)); c.save(); c.translate(sx, sy); k = back(seg(f, 0, 10)); semsiye(c, 0, 0, 1.0 * k, 1, 0, 0, 0, f, dugme=False); c.restore()
    part(c, ov(X + 236, KG - 236, 27, 25), T.TB, T.TS, T.TL, 7, (5, 5)); c.restore()


def p16(c, q):
    """kelebek agi: bulut agdan puf puf suzulur; ag Blip'e gecer"""
    f = q.f; V_ = 40; r = lerp(-70, 58, ease(seg(f, V_ - 8, V_))); c.save(); mutfak(c, q, 1.1, 960, 580, sars_(f, (V_,), 8)); X = lerp(300, 760, ease(seg(f, 4, 30))); 
    if f < V_: drizzle(c, 1120, 560, 1.0, "merak", q.g, look=(-.7, .3), face=1)
    A(c, q, "T", 260, KG, 1.1, "merak", look=(.8, -.1)); A(c, q, "M", 1640, KG, 1.1, "merak", face=-1, look=(.7, -.1)); hB = 0
    A(c, q, "B", 1180, KG + 10, 1.2, "cosku" if f < V_ else "duz", face=-1, look=(-.6, -.3) if f < V_ else (0, 0)); tip = {**{k: v for k, v in yuru(q.g, .6, "P").items() if k != "dans"}} if f < 30 else {}
    A(c, q, "P", X, KG + 10, 1.4, "kararli" if f < V_ else "cosku" if f < 62 else "sok", look=(.8, -.4) if f < 62 else (.7, .1), hn=(0, 50), hf=(0, 40), **tip)
    if f < V_: file_(c, X + 60, KG - 90, 1.15, r, f)
    else:
        file_(c, 1180, KG - 330, 1.15, 180, f)
        for k in range(16):
            v = cl((f - V_ - k * .9) / 24); a = k * 2.4; px, py = lerp(1180 + 60 * math.cos(a), 1180 + 40 * math.cos(a), v), lerp(860, 420 + 30 * math.sin(a), ease(v)); c.drawCircle(px + 70 * math.sin(v * 6 + k), py, 34 + 20 * v, fill(C(0xffffff), 1 if v < 1 else 0))
        if f > V_ + 34: drizzle(c, 1180, 400, 1.0 * back(seg(f, V_ + 34, V_ + 42)), "sevinc", q.g, look=(-.4, .6)); kahkaha(c, 1180, 560, f, .8)
    c.restore()


S(p1, 56, [(10, 8)], [(4, "boing", .3), (12, "ding", .6)], m="hafif")
S(p2, 94, [], [(k, "vup", .45) for k in range(4, 94, 10)])
S(p3, 66, [], [(0, "firla", .6), (26, "puf", 1.0), (30, "kikir", .4)])
S(p6, 58, [(18, 9)], [(8, "pop", .6)])
S(p4, 74, [], [(0, "ohh", .6), (24, "ohh", .5), (30, "kikir", .5), (50, "ohh", .5)])
S(p5, 86, [], [(6, "yuksel", .4), (27, "dalga", 1.0), (68, "pat", .6), (73, "pat", .5), (76, "tak", .4)])
S(p15, 122, [], [(2, "vup", .5), (8, "ding", .4), (62, "hop", .4), (84, "fos", 1.0), (92, "yagmur", .5)])
S(p16, 108, [], [(k, "pat", .2) for k in range(4, 30, 6)] + [(33, "vup", .7), (40, "tak", .6), (44, "tis", .6), (74, "ding", .5), (76, "kikir", .5)])
S(p7, 116, [], [(12, "fos", .5), *yag_fx(116, .45, 20), (30, "vicik", .6), (52, "vicik", .7), (74, "vicik", .8), (96, "vicik", .9)])
S(p8, 70, [(20, 10)], [(4, "gicir", .7)])
S(p9, 88, [], [(0, "fos", 1.0), (4, "dalga", 1.0), (30, "vuhu", .6), (50, "sicra", .5)], m="kovala")
S(p10, 100, [(30, 11)], [(2, "vup", .5), (28, "parlak", .5)], m="hafif")
S(p11, 40, [], [(0, "firla", .4), (16, "tik", 1.2), (18, "boing", .4)])
S(p12, 108, [], [(10, "vup", .8), (11, "tak", .7), *yag_fx(74, .5, 24), (72, "gicir", .5), (82, "fos", 1.2), (84, "sicra", .9)])
S(p13, 112, [], [(6, "d1", .7), (18, "d3", .7), (30, "d2", .7), (41, "kikir", .8), (56, "kikir", .7), (72, "kikir", .7), (90, "kikir", .5)], m="-")
S(p14, 108, [(8, 12)], [(36, "tada", .6), (72, "plop", .8)], m="hafif")


# =============================================== GO AWAY!
CM5 = 5200
def camur(c, x, y, s):
    c.drawPath(ov(x, y, 170 * s, 34 * s), fill(C(0x8a5a36))); c.drawPath(ov(x - 40 * s, y - 6 * s, 90 * s, 16 * s), fill(C(0xa8744a)))


def saksiyat(c, q, x, y, s, k=2.9, r=74): c.save(); c.translate(x, y); c.rotate(r); saksi(c, 0, 0, s, k, q.g); c.restore()


def g1_(c, q):
    """gulme biter: Thumpy yerdeki saksiyi gorur"""
    f = q.f; c.save(); bahce(c, q, lerp(1.0, 1.45, k_(f, 34, 60)), lerp(960, 900, k_(f, 34, 60)), lerp(590, 760, k_(f, 34, 60)), cm=CM5); camur(c, 1130, KG + 10, 1.0); saksiyat(c, q, 1050, KG - 20, 1.2)
    A(c, q, "T", 640, KG, 1.15, "gul" if f < 30 else "saskin" if f < 62 else "uzgun", look=(.2, 0) if f < 30 else (.8, .8), hrot=5 * math.sin(f * .9) if f < 26 else 6); A(c, q, "P", 1500, KG + 10, 1.25, "gul" if f < 50 else "merak", face=-1, look=(.7, .4)); drizzle(c, 1300, 300, 1.05, "sevinc" if f < 40 else "merak", q.g, face=-1, look=(.4, .8)); c.restore()


def g2_(c, q):
    """yakin: camur tasmis, saksi devrik; tomurcuk var (Thumpy camura bakiyor)"""
    f = q.f; c.save(); bahce(c, q, 1.0, 960, 560, cm=CM5); c.drawRect(R_(-50, 640, 2000, 1200), grad(640, 1080, 0x7fd66c, 0x4fb85f)); camur(c, 1080, 930, 3.0); saksiyat(c, q, 760, 860, 4.0); isik(c, 1230, 690, f, 5, 130, 0xffffff)
    for k in range(3): u = seg(f, 6 + 12 * k, 40 + 12 * k); c.drawPath(ov(1200 + 130 * k, 930 + 30 * u, 60 + 60 * u, 14 + 8 * u), fill(C(0x8a5a36)))
    c.restore()


def g3_(c, q):
    """Drizzle yardima yaklasir, bir damla daha"""
    f = q.f; c.save(); bahce(c, q, 1.35, 1000, 640, cm=CM5); camur(c, 1130, KG + 10, 1.0); saksiyat(c, q, 1050, KG - 20, 1.2); A(c, q, "T", 640, KG, 1.15, "uzgun", look=(.8, .6)); x = lerp(1450, 1110, k_(f, 0, 30)); y = lerp(330, 560, k_(f, 0, 30)); drizzle(c, x, y, .95, "mutlu", q.g, face=-1, look=(.2, .8))
    if f > 34: u = seg(f, 34, 48); dml(c, 1130, lerp(620, KG - 10, u * u), 15, a=1 if u < 1 else 0)
    if f >= 48: sicra(c, 1130, KG, min(13, f - 48), 9, 100)
    c.restore()


def g4_(c, q):
    """No! Stop it! Go away! + THUMP"""
    f = q.f; TH = 78; hiz_zemin(c, f, 0xff9a7a, 0xffb094); c.save(); cam(c, 960, 540, 1.0, 0, sars_(f, (TH,), 22), f); h = 90 * math.sin(seg(f, TH - 12, TH) * math.pi) if f < TH else 0
    A(c, q, "T", 820, 1360 - h, 2.7, dict(E["bagir"], brow=20, browh=-4, lid=.12, smile=-.3, op=.3), golge=False, look=(.5, -.35), hn=(-10, 30), hf=(90, -90 + 10 * math.sin(f * .7)), dans=False, hrot=4 * math.sin(f * .6))
    if f >= TH: word(c, "THUMP!", 1390, 860, 230 * back(seg(f, TH, TH + 6)), 0xffffff, 0x7a1f2a, -7, 40)
    c.restore()


def g5_(c, q):
    """Drizzle irkilir, griye doner, kuculur"""
    f = q.f; k = ease(seg(f, 26, 74)); c.drawRect(R_(0, 0, W, H), grad(0, H, *[karis(a, b, k) for a, b in ((0x7fcfff, 0x9fb0cc), (0xd6f1ff, 0xd3dbe8))])); x = 960 + (5 * math.sin(f * 2.2) if f < 26 else 0)
    if f < 26: drizzle(c, x, 520, 2.7, "sok", f, sq=wob(f, 0, .14, 8, 8), look=(-.3, .2))
    else: drizzle(c, x, 520 + 40 * k, lerp(2.7, 2.5, k), {**DE["uzgun"], "gri": k, "boy": lerp(1, .62, k), "yas": 1 if f > 84 else 0, "smile": lerp(-.2, -.9, k)}, f, look=(-.2, lerp(.1, .75, k)))


def g6_(c, q):
    """tek damla: gozyasi. Arkasini doner, uzaklasir. Bye-bye, cloud."""
    f = q.f; u = ease(seg(f, 34, 128)); c.save(); bahce(c, q, 1.05, 960, 580, cm=CM5); c.drawRect(R_(-900, -900, 2900, 2000), fill(C(0x6a7aa8), .10)); camur(c, 700, KG + 10, .8); saksiyat(c, q, 620, KG - 20, 1.0)
    A(c, q, "T", 330, KG, 1.12, "bezgin", look=(.7, -.4), hn=(30, -6), hf=(20, -14)); A(c, q, "P", 900, KG + 12, 1.25, "merak", look=(.6, -.7)); A(c, q, "M", 1180, KG, 1.08, "uzgun", look=(.6, -.7)); y0 = q.ses("B") > .04; e = "duz" if f < 70 else "uzgun"; A(c, q, "B", 1450, KG + 14, 1.2, e, look=(.5, -.7), hf=(10, -40 + 16 * math.sin(f * .35)) if f > 80 else (0, 0))
    if f < 66: snorkel(c, 1450, KG + 14 - 60 * ease(seg(f, 50, 66)), 1.2)
    else: c.save(); c.translate(1590, KG + 40); c.rotate(70); snorkel(c, 0, 90, .9); c.restore()
    drizzle(c, lerp(900, 2080, u), lerp(360, 200, u), .95, {**DE["uzgun"], "yas": 1 if f > 6 else 0}, q.g, face=1, look=(.5, .6)); c.restore()


S(g1_, 84, [], [(4, "kikir", .5), (32, "sasir", .4), (58, "dus2", .4)])
S(g2_, 60, [], [(4, "koku", .4)], m="uzgun")
S(g3_, 64, [], [(48, "d2", .9)])
S(g4_, 104, [(6, 13)], [(78, "thump", 1.3)], m="-")
S(g5_, 112, [], [(0, "ic", .8), (30, "dus", .35), (92, "d3", .8)])
S(g6_, 140, [(84, 14)], [(12, "d3", .7), (40, "ic", .5)], m="uzgun")


def g7_(c, q):
    """gunes acar: Hooray!"""
    f = q.f; rays(c, 960, 260, 0xffe08a, 0xffeeb0, f * .012); sun(c, 960, 230, 150, 0xffd23f, True, f * 2); grass(c, 0, 850, 0x8fe07a, 0x4fb85f); [A(c, q, w, x, 1000, z, "cosku", h=zipla(f + d, 18, 130), look=(0, -.1), **J(w, "kalk", f + d)) for w, x, z, d in (("T", 420, 1.2, 0), ("M", 1480, 1.2, 6), ("P", 940, 1.55, 11))]


def g8_(c, q):
    """top, havlu, gozluk"""
    f = q.f; c.save(); bahce(c, q, 1.0, 960, 580, cm=CM5 + 900); part(c, path(("M", 1180, 940), ("L", 1760, 940), ("L", 1830, 1030), ("L", 1110, 1030)), C(0xff8fbf), C(0xe0689c), C(0x7d1f4a), 7); [c.drawLine(1240 + 130 * k, 944, 1200 + 150 * k, 1026, pen(C(0xffffff), 26)) for k in range(4)]
    A(c, q, "M", 1470, 1010, 1.15, "huzur", look=(0, 0)); gozluk(c, "M", 1470, 1010 + 1.2 * math.sin(q.g * .17), 1.15); u = (f / 44) % 1; d = int(f // 22) % 2; v = (f % 22) / 22; xx = lerp(430, 900, v if d == 0 else 1 - v); yy = 700 - 330 * math.sin(v * math.pi)
    A(c, q, "T", 330, KG, 1.12, "gul", look=(.7, -.3), **J("T", "salla" if v < .25 and d == 0 or v > .75 and d else "goster", f)); gozluk(c, "T", 330, KG, 1.12, 1, 0xffc93c); A(c, q, "P", 960, KG + 8, 1.35, "gul", face=-1, look=(.7, -.4), h=60 * math.sin(v * 3.14) if v > .5 and d == 0 else 0, hf=(0, 40)); gozluk(c, "P", 960, KG + 8 - (60 * math.sin(v * 3.14) if v > .5 and d == 0 else 0), 1.35, -1, 0x59c1ff); top_(c, xx, yy, 62, f * 14); c.restore()


def g9_(c, q):
    """gunes kavurur; Momo pofuduk firin, Pip golge arar ama bulut yok"""
    f = q.f; c.save(); bahce(c, q, lerp(1.0, 1.1, f / q.n), 960, 600, cm=CM5 + 900, gok=SICAK); sun(c, 1600, 170, 130 + 16 * math.sin(f * .3), 0xffb02e, True, f * 2); X = 960 + 330 * math.sin(f * .06); A(c, q, "M", 460, KG, 1.3, dict(smile=-.4, op=.45, lid=.35, brow=-12), kabar=.9, look=(0, .2)); ter(c, 560, 640, 1.2, f, 6); d = math.cos(f * .06) > 0
    A(c, q, "P", X, KG + 10, 1.3, "eyvah", face=1 if d else -1, look=(.2, -.9), hn=(0, 110), hf=(0, 60), **{k: v for k, v in yuru(q.g, .8, "P").items() if k != "dans"}); ter(c, X, 790, .8, f + 9); A(c, q, "T", 1480, KG, 1.12, dict(smile=-.3, op=.5, lid=.4, brow=-8), face=-1, look=(.2, .4)); ter(c, 1430, 610, 1.2, f + 15, 5); c.restore(); sicak(c, f, seg(f, 0, 20))


def g16_(c, q):
    """dondurma erir; Blip kuru simitte"""
    f = q.f; e = ease(seg(f, 10, 50)); c.save(); bahce(c, q, 1.15, 960, 620, cm=CM5 + 900, gok=SICAK); sun(c, 1600, 170, 120, 0xffb02e, True, f * 2); A(c, q, "T", 560, KG, 1.2, "gul" if f < 22 else "saskin" if f < 58 else "uzgun", look=(.75, .2), hn=(90, -20), hf=(60, -20)); dondurma(c, 690, KG - 170, 1.25, e); part(c, ov(690, KG - 160, 25, 23), T.TB, T.TS, T.TL, 7, (5, 5))
    if f > 30: c.drawPath(ov(720, KG + 24, 110 * seg(f, 30, 60), 17 * seg(f, 30, 60)), fill(C(0xffa3cc)))
    if 26 < f < 60: dml(c, 690, lerp(KG - 150, KG + 10, ((f - 26) / 9) % 1), 9)
    A(c, q, "P", 1010, KG + 10, 1.25, dict(smile=-.2, op=.45, lid=.35), face=-1, look=(.6, .2), hn=(0, 30 + 40 * math.sin(f * .8))); ter(c, 1010, 800, .8, f); simit(c, q, 1420, KG + 20, .95, -1, "bezgin", look=(0, .5)); c.restore(); sicak(c, f)


def g10_(c, q):
    """Blip'in birikintisi kuculur, pit! My puddle!"""
    f = q.f; k = 1 - ease(seg(f, 8, 46)); hiz_zemin(c, 0, 0xffd98a, 0xffe2a4); c.drawPath(ov(960, 1010, 900, 150), fill(C(0x7fd66c)))
    if k > .02: c.drawPath(ov(960, 1000, 560 * k, 82 * k), fill(C(0x6fc6ff))); c.drawPath(ov(960 - 180 * k, 985, 120 * k, 14 * k), fill(C(0xffffff), .8)); [c.drawPath(path(("M", 700 + 170 * j, 940 - 160 * ((f * .03 + j * .3) % 1)), ("q" if False else "Q", 730 + 170 * j, 900 - 160 * ((f * .03 + j * .3) % 1), 700 + 170 * j, 860 - 160 * ((f * .03 + j * .3) % 1)), close=False), pen(C(0xffffff, 170), 12)) for j in range(4)]
    A(c, q, "B", 960, 1000, 3.1, "huzur" if f < 18 else "saskin" if f < 50 else "uzgun", golge=False, look=(0, .9), dans=False); 
    if 46 <= f < 60: isik(c, 960, 1000, f, 5, 60, 0xffffff)
    sicak(c, f, .8)


def g11_(c, q):
    """tomurcuk boynunu bukmus: Oh no. My flower is thirsty!"""
    f = q.f; hiz_zemin(c, 0, 0xffc48a, 0xffd3a6); A(c, q, "T", 640, 1330, 2.5, "sok" if f < 26 else "uzgun", golge=False, look=(.75, .35), dans=False, hn=(90, -20), hf=(60, -30)); saksi(c, 1230, 1010, 3.6, 3.0, q.g, egik=.35 + .65 * ease(seg(f, 4, 40))); part(c, ov(1085, 850, 74, 66), T.TB, T.TS, T.TL, 13, (10, 10)); sicak(c, f, .7)


def g12_(c, q):
    """sulama kabi bombos"""
    f = q.f; r = 48 * ease(seg(f, 6, 18)); sl = 5 * math.sin(f * 1.3) * (24 < f < 44); c.save(); bahce(c, q, 1.3, 960, 660, cm=CM5 + 900, gok=SICAK); saksi(c, 1160, KG, 1.6, 3.0, q.g, egik=1); A(c, q, "T", 560, KG, 1.2, "merak" if f < 40 else "uzgun", look=(.8, .1), hn=(120, -60), hf=(110, -70)); sulama(c, 850 + sl, 720 + sl, 1.15, r + sl); A(c, q, "P", 1480, KG + 10, 1.25, "merak", face=-1, look=(.6, 0)); c.restore()
    if f > 46: c.save(); c.translate(1090, 560); word(c, "?", 0, -40, 150 * back(seg(f, 46, 54)), 0xffffff, 0x43276e, 8, 28); c.restore()


def g13_(c, q):
    """dordu gokyuzune bakar: bombos mavi"""
    f = q.f; c.save(); cam(c, 960, lerp(700, 120, k_(f, 4, 44)), 1.0); sky(c, 0x4fbaff, 0xd9f4ff); c.drawRect(R_(-900, -900, 2900, 10), fill(C(0x4fbaff))); sun(c, 1640, -190, 110, 0xffd23f, True, f); hills(c, 700, 900, 120, 330, 0x8fdf8c, 0x6cc873, 1); grass(c, CM5 + 900, 940, 0x8fe07a, 0x4fb85f); [A(c, q, w, x, 1060, z, "uzgun", face=fc, look=(.1, -.95), hrot=-14) for w, x, z, fc in (("T", 470, 1.0, 1), ("P", 800, 1.15, 1), ("M", 1100, 1.0, -1), ("B", 1400, 1.05, -1))]; c.restore()


def g14_(c, q):
    """Momo: Who gave it water?"""
    f = q.f; hiz_zemin(c, 0, 0xc3a8ff, 0xd0baff); A(c, q, "M", 900, 1330, 2.9, "merak", golge=False, look=(.55, .3), hn=(20, -70), hf=(40, -30), dans=False, hrot=6); 


def g15_(c, q):
    """uzun sessizlik; Thumpy ayaklarina bakar: The little cloud."""
    f = q.f; c.save(); bahce(c, q, lerp(1.35, 1.6, f / q.n), 900, 640, cm=CM5 + 900, gok=SICAK); saksi(c, 1130, KG, 1.4, 3.0, q.g, egik=1); A(c, q, "T", 800, KG, 1.3, dict(E["uzgun"], look=(.2, .95)) if f < 58 else dict(E["uzgun"], look=(.3, -.5), lid=.1), dans=False, hrot=10 * (1 - k_(f, 52, 62)), hn=(10, 10)); c.restore()


S(g7_, 82, [(12, 15)], [(0, "parilti", .5), (0, "tada", .4)], m="coskulu")
S(g8_, 100, [], [(k, "pat", .5) for k in range(0, 100, 22)])
S(g9_, 90, [], [(4, "yuksel", .25), (50, "ohh", .5)], m="sinsi")
S(g16_, 90, [], [(12, "koku", .3), (30, "d1", .4), (40, "d2", .4), (50, "d1", .4), (62, "dus2", .4)])
S(g10_, 84, [(56, 16)], [(10, "tis", .5), (46, "pop", .9)])
S(g11_, 100, [(14, 17)], [(4, "koku", .5)], m="-")
S(g12_, 72, [], [(6, "gicir", .3), (26, "tek", .6), (32, "tek", .6), (38, "tek", .6), (47, "pop", .3)])
S(g13_, 70, [], [(6, "huu", .3)], m="uzgun")
S(g14_, 50, [(10, 18)], [])
S(g15_, 104, [(66, 19)], [])
