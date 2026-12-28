"""Zaman cizelgesi: S() cekim, V() sarki kitasi. Resim (bolum.py) ve ses (ses_tam.py) ayni listeleri okur."""
import json
from pathlib import Path
import numpy as np
import songs

FPS = 24
HERE = Path(__file__).parent
REP = json.loads((HERE / "r/replikler.json").read_text(encoding="utf-8"))
VOX = np.load(HERE / "r/vox.npz")
BPM = dict(pajama=("mulberry", 132), cant=("jacques", 108), pop=("weasel", 126), brave=("london", 120), light=("twinkle", 92))
SH, DLG, SFX, KITA, YATAK = [], [], [], [], []
_g = [0]


def boy(i):
    return len(VOX[f"e{i}"])


def S(fn, n, d=(), x=(), m=None, ad=None):
    """fn(c, q); n kare; d: (kare, replik); x: (kare, efekt, kazanc); m: muzik yatagi buradan baslar ('-' sessiz)"""
    g = _g[0]
    if m:
        YATAK.append([g, m])
    SH.append(dict(fn=fn, n=n, g=g, kita=None, ad=ad))
    for a, i in d:
        DLG.append((g + a, i))
    for e in x:
        SFX.append((g + e[0], e[1], e[2] if len(e) > 2 else 1.0))
    _g[0] = g + n


def V(ad, k, soyle, cekimler):
    """cekimler: (fn, vurus, [efektler: (vurus, ad, kazanc)]); toplam = 4 + 8*satir. Ilk 4 vurus giris."""
    key, bpm = BPM[ad]
    f = FPS * 60 / bpm
    L = songs.MELODIES[key]["lines"]
    g0, b = _g[0], 0
    assert abs(sum(x[1] for x in cekimler) - 4 - 8 * len(L)) < 1e-6, (ad, k, sum(x[1] for x in cekimler), 4 + 8 * len(L))
    YATAK.append([g0, "kita"])
    kt = dict(ad=ad, k=k, g=g0, f=f, n=len(L), key=key, bpm=bpm, soyle=soyle)
    KITA.append(kt)
    for c in cekimler:
        a, z = g0 + round(b * f), g0 + round((b + c[1]) * f)
        SH.append(dict(fn=c[0], n=z - a, g=a, kita=kt, ad=None))
        for e in (c[2] if len(c) > 2 else ()):
            SFX.append((a + round(e[0] * f), e[1], e[2] if len(e) > 2 else 1.0))
        b += c[1]
    _g[0] = g0 + round(b * f)


def kur():
    """agiz acikligi dizileri"""
    n = _g[0] + 5
    env = {w: np.zeros(n) for w in "TPMBD"}
    for g, i in DLG:
        e = VOX[f"e{i}"]
        for w in REP[i]["kim"]:
            m = min(len(e), n - g)
            env[w][g:g + m] = np.maximum(env[w][g:g + m], e[:m])
    nota = np.zeros(n)
    for v in KITA:
        t = v["g"] + 4 * v["f"]
        for li, L in enumerate(songs.MELODIES[v["key"]]["lines"]):
            u = t + li * 8 * v["f"]
            for _, d in L:
                L_ = d * v["f"]
                for q in range(int(u), int(u + L_) + 1):
                    x = (q - u) / L_
                    if 0 <= x < 1:
                        nota[q] = max(nota[q], min(1, x * L_ / 2.0 + .3) * (1 - .75 * max(0, (x - .55) / .45)))
                u += L_
    return env, nota, _g[0]


def denetle():
    top = _g[0]
    for a, b in zip(DLG, DLG[1:]):
        if a[0] + boy(a[1]) > b[0]:
            print("REPLIK CAKISMASI", a, boy(a[1]), b)
    for g, i in DLG:
        for v in KITA:
            s0, s1 = v["g"] + 4 * v["f"] - 2, v["g"] + (4 + 8 * v["n"]) * v["f"] - 6
            if g < s1 and g + boy(i) > s0:
                print("REPLIK SARKIYA GIRIYOR", i, REP[i]["metin"])
        ck = [q for q in SH if q["g"] <= g < q["g"] + q["n"]][0]
        if g + boy(i) > ck["g"] + ck["n"] + 4:
            print("replik cekimi asiyor:", i, REP[i]["metin"], g + boy(i) - ck["g"] - ck["n"], "kare")
    yok = set(range(len(REP))) - {i for _, i in DLG}
    print("cekim", len(SH), "sure", f"{top // 24 // 60}:{top / 24 % 60:04.1f}", "kullanilmayan replik", yok or "yok")