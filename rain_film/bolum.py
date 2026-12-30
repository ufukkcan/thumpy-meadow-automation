"""Tam bolum: tum cekimler. izgara CIKTI.jpg a b [adim] | render KLASOR [a b] | plan"""
import sys
import skia
import numpy as np
import dekor as D
import zaman as Z
import yagmur
for ad in ("y0", "y1", "y2", "y3", "y4"):
    try:
        __import__(ad)
    except ModuleNotFoundError as e:
        if e.name != ad:
            raise
ENV, NOTA, TOP = Z.kur()
KAY = next(s['g'] for s in Z.SH if s['fn'].__name__ == 'k1')           # k1 ve sonrasi acilissiz cizildi: kendi sayacini korur
W, H, FPS = 1920, 1080, 24


def kare(i, f, sf):
    s = Z.SH[i]
    k = s["kita"]
    g = s["g"] + f
    o = KAY if s["g"] >= KAY else 0
    D.ENV.update({w: e[o:] for w, e in ENV.items()}); D.NOTA = NOTA[o:]
    q = D.Q(f, s["n"], g - o, (g - k["g"]) / k["f"] - 4 if k else None, k["soyle"] if k else "")
    c = sf.getCanvas()
    c.save(); c.scale(sf.width() / W, sf.height() / H); c.clear(D.C(0xffffff))
    s["fn"](c, q)
    c.restore()
    return sf


def rgb(sf):
    return np.ascontiguousarray(sf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])


def parca(i, k=40):
    n = Z.SH[i]["n"]
    return [(a, min(n, a + k)) for a in range(0, n, k)]


def ciz(a):
    i, f0, f1, D_ = a
    import av
    sf = skia.Surface(W, H)
    o = av.open(f"{D_}/c{i:03d}_{f0:03d}.mp4", "w")
    st = o.add_stream("libx264", rate=FPS)
    st.width, st.height, st.pix_fmt = W, H, "yuv420p"
    st.options = {"crf": "18", "preset": "veryfast"}; st.thread_count = 2
    for f in range(f0, f1):
        for p in st.encode(av.VideoFrame.from_ndarray(rgb(kare(i, f, sf)), format="rgb24")):
            o.mux(p)
    for p in st.encode():
        o.mux(p)
    o.close()
    return f1 - f0


def kucuk(a):
    i, f = a
    sf = skia.Surface(384, 216)
    try:
        return rgb(kare(i, f, sf))
    except Exception as e:
        import traceback
        tb = traceback.extract_tb(e.__traceback__)[-1]
        print('HATA cekim', i, 'kare', f, repr(e)[:160], tb.filename[-9:], tb.lineno, flush=True)
        return np.zeros((216, 384, 3), np.uint8)


if __name__ == "__main__":
    import multiprocessing as mp
    Z.denetle()
    if sys.argv[1] == "izgara":
        from PIL import Image, ImageDraw
        per = int(sys.argv[5]) if len(sys.argv) > 5 else 3
        SEC = [i for i, s in enumerate(Z.SH) if s['fn'].__name__ in sys.argv[3].split(',')] if not sys.argv[3].isdigit() else range(int(sys.argv[3]), min(int(sys.argv[4]), len(Z.SH)))
        L = [(i, min(Z.SH[i]["n"] - 1, int((j + .5) * Z.SH[i]["n"] / per))) for i in SEC for j in range(per)]
        with mp.Pool(6) as p:
            R = p.map(kucuk, L, 2)
        cols = 6
        g = Image.new("RGB", (cols * 384, -(-len(R) // cols) * 216))
        for k, (r, (i, f)) in enumerate(zip(R, L)):
            im = Image.fromarray(r); ImageDraw.Draw(im).text((5, 3), f"{i}:{f}", fill=(255, 0, 255)); g.paste(im, (k % cols * 384, k // cols * 216))
        g.save(sys.argv[2], quality=86)
    elif sys.argv[1] == "render":
        a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(Z.SH))
        J = [(i, *r, sys.argv[2]) for i in range(a, min(b, len(Z.SH))) for r in parca(i)]
        with mp.Pool(10) as p:
            print("kare", sum(p.imap_unordered(ciz, J, 1)))