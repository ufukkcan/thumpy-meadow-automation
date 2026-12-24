"""Parcalari + onayli sesi yeniden kodlamadan birlestirir, sonra kullanicinin onayladigi videonun parmak iziyle karsilastirir.
python birlestir.py PARCA_KLASORU CIKTI.mp4"""
import sys
from fractions import Fraction
from pathlib import Path
import av
import numpy as np
import bolum as F

HERE = Path(__file__).parent


def iz(yol):
    c = av.open(yol); s = c.streams.video[0]; s.thread_type = "AUTO"; L = []; m = 0
    for f in c.decode(s):
        if m % 24 == 12: L.append(f.reformat(width=48, height=27, format="gray").to_ndarray()[:27, :48].copy())
        m += 1
    return np.array(L, np.uint8), m


def birlestir(D, OUT):
    o = av.open(OUT, "w", options={"movflags": "+faststart"})
    v = o.add_stream_from_template(av.open(f"{D}/c000_000.mp4").streams.video[0])
    ac = av.open(str(HERE / "ses.m4a")); sa = ac.streams.audio[0]; a = o.add_stream_from_template(sa)
    paket = (p for p in ac.demux(sa) if p.dts is not None); bek = next(paket, None); n = sira = 0; last = -99
    for i in range(len(F.Z.SH)):
        for f0, f1 in F.parca(i):
            c = av.open(f"{D}/c{i:03d}_{f0:03d}.mp4"); s = c.streams.video[0]
            assert s.frames == f1 - f0, (i, f0, s.frames)
            for p in c.demux(s):
                if p.dts is None: continue
                pts, dts = round(p.pts * s.time_base * 24) + n, sira - 2; sira += 1
                assert last < dts <= pts, (i, dts, pts, last)
                last = dts; p.time_base, p.pts, p.dts, p.duration, p.stream = Fraction(1, 24), pts, dts, 1, v; o.mux(p)
            c.close(); n += f1 - f0
            while bek is not None and float(bek.pts * bek.time_base) < n / 24:
                bek.stream = a; o.mux(bek); bek = next(paket, None)
    while bek is not None:
        bek.stream = a; o.mux(bek); bek = next(paket, None)
    o.close()


if __name__ == "__main__":
    birlestir(sys.argv[1], sys.argv[2])
    ref = np.load(HERE / "iz.npz")["iz"]; y, m = iz(sys.argv[2])
    c = av.open(sys.argv[2]); su = [float(s.duration * s.time_base) for s in (c.streams.video[0], c.streams.audio[0])]
    print("kare", m, "sure", su)
    assert m == 15035 and abs(su[0] - su[1]) < .1, "kare/sure farkli"
    assert y.shape == ref.shape, (y.shape, ref.shape)
    f = np.abs(y.astype(int) - ref.astype(int)).mean(axis=(1, 2))
    print("onayli videoya fark (0-255): ortalama", round(float(f.mean()), 3), "en buyuk", round(float(f.max()), 3), "saniye", int(f.argmax()))
    assert f.max() < 3, "onaylanan videodan farkli"
    print("AYNI VIDEO")
